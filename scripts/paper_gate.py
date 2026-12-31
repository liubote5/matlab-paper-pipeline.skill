#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
paper_gate.py — IEEE / Elsevier Author-Year Word & LaTeX 论文交付终审校验（Final Verification）自动化脚本

对应 references/paper_gate.md 第 3 节：
  G1 静态扫描：
     - Word (.docx)：模板残留、空白作者栏、默认页眉页脚、LaTeX 文本泄漏、全文档零反斜杠残留
       （.bbl \\bibinfo / tabular 列声明 / vs.\\ ）、表格透明无底纹（SHD_COUNT=0）、英文稿零
       CJK 混入与零原始双连字符、正文 Markdown 反引号泄漏、方括号前漏空格、标题/摘要含数学符号或引文
     - LaTeX (.tex)：模板残留、表格环境内裸 %（未转义百分号）、正文 Markdown 反引号 ` 泄漏、
       英文稿零 CJK 混入、标题/摘要含数学符号或引文
  G2 渲染核查：Word COM 导出 PDF -> 逐页 PNG；自动检测缺字方框/替换符与页末异常留白
     （支持 --skip-visual 仅在用户明确放行视觉检查时跳过）
  G3 引文核查：支持 --cite-style ieee（首现递增与 1:1、Related Work 子节互斥、按功能控频、
     格式规范）与 --cite-style author-year（Elsevier Author-Year 引文与 References 覆盖核查）
  G4 Zotero 条目数与 REFERENCES 1:1（传入 --zotero-count）

用法：
  python -B paper_gate.py paper.docx [--tex paper.tex] [--cite-style {ieee,author-year}]
                          [--roles roles.json] [--render out_dir | --skip-visual]
                          [--dpi 200] [--zotero-count N] [--report gate_report.md]
  python -B paper_gate.py paper.tex [--cite-style {ieee,author-year}] [--report gate_report.md]

依赖：仅标准库即可完成 G1/G3/G4；G2 需 pywin32 + Microsoft Word，渲染优先使用 PyMuPDF（未安装时自动回退至 pdftoppm + pdftotext）。
退出码：全部通过为 0，否则为 1。
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
sys.dont_write_bytecode = True
import zipfile
import xml.etree.ElementTree as ET
from collections import OrderedDict, defaultdict
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"

# ----------------------------------------------------------------------------
# 规则词典（可按目标模板增补）
# ----------------------------------------------------------------------------
TEMPLATE_PATTERNS = [
    r"click (or tap )?here", r"type (your )?(text|title) here", r"insert .{0,30} here",
    r"lorem ipsum", r"paper title", r"first a\. author", r"second b\. author",
    r"third c\. author", r"this paragraph of the first footnote", r"write the date on which",
    r"\bXX+\b", r"\bTODO\b", r"\bTBD\b", r"单击(或点击)?此处", r"请(在此)?输入", r"此处(填写|输入)",
    r"作者姓名", r"论文题目", r"\(Subtitle\)", r"Author Name",
]
LATEX_PATTERNS = [
    r"\$[^$\n]{1,80}\$",
    r"\\(frac|alpha|beta|gamma|delta|theta|lambda|mu|sigma|mathrm|mathbf|mathcal|text|sum|prod|cite|ref|label|begin|end|left|right|times|cdot|leq|geq|max|min|ln|log|operatorname)\b",
    r"[A-Za-z0-9]\^\{", r"[A-Za-z0-9]_\{",
]
MATH_CHARS = r"[=<>±×÷∑∏∫∈∉≤≥≈≠∞√∂∇^_$\\\u0391-\u03A9\u03B1-\u03C9]"
CITE_GROUP = r"\[(\d+(?:\s*[–\-—]\s*\d+)?(?:\s*,\s*\d+(?:\s*[–\-—]\s*\d+)?)*)\]"
REF_HEAD = re.compile(r"^(references|参考文献)$", re.I)
RW_HEAD = re.compile(r"related work|literature review|相关工作|文献综述|研究现状", re.I)
INTRO_HEAD = re.compile(r"introduction|引言|绪论", re.I)
METHOD_HEAD = re.compile(r"method|approach|proposed|framework|方法|模型与算法", re.I)
SETUP_HEAD = re.compile(r"setup|settings|experimental design|实验设置|实验配置", re.I)
ZERO_CITE_DEFAULT = r"result|conclusion|结果|结论"
MD_BACKTICK_PATTERNS = [
    r"```",
    r"(?<![\\`])`(?!`)(?=\S)([^`\n]{1,120}?)(?<=\S)(?<!\\)`(?!`)(?=$|[^A-Za-z0-9])",
    r"(?<=[A-Za-z0-9_)\]}])`(?!`)",
]
TEX_VERBATIM_BEGIN = re.compile(r"\\begin\{(verbatim|lstlisting|minted)\*?\}")
TEX_VERBATIM_END = re.compile(r"\\end\{(verbatim|lstlisting|minted)\*?\}")
TEX_TABULAR_BEGIN = re.compile(r"\\begin\{(tabular\*?|tabularx|longtable)\}")
TEX_TABULAR_END = re.compile(r"\\end\{(tabular\*?|tabularx|longtable)\}")
TEX_UNESCAPED_PCT = re.compile(r"(?<!\\)(?:\\\\)*%")
TEX_CHARCODE_CMD = re.compile(r"\\(?:cat|lc|uc|math|sf|del)code\b")
TEX_TABLE_STRUCT = re.compile(
    r"^\\(?:begin|end|toprule|midrule|bottomrule|hline|cline|cmidrule|addlinespace|label|centering)\b"
)


# ----------------------------------------------------------------------------
# docx 解析（仅标准库）
# ----------------------------------------------------------------------------
def para_text(p):
    """仅收集普通文本 run（w:t），不含 OMML 公式内 m:t。"""
    return "".join(t.text or "" for t in p.iter(W + "t"))


def para_style(p):
    ppr = p.find(W + "pPr")
    if ppr is not None:
        st = ppr.find(W + "pStyle")
        if st is not None:
            return st.get(W + "val", "")
    return ""


def has_numbering(p):
    ppr = p.find(W + "pPr")
    return ppr is not None and ppr.find(W + "numPr") is not None


def load_docx(path):
    with zipfile.ZipFile(path) as z:
        zip_ok = z.testzip() is None
        doc_root = ET.fromstring(z.read("word/document.xml"))
        body = doc_root.find(W + "body")
        shd_filled = []
        for shd in doc_root.iter(W + "shd"):
            fill = (shd.get(W + "fill") or "").strip().lower()
            val = (shd.get(W + "val") or "").strip().lower()
            if fill and fill not in ("auto", "none", "ffffff") and val != "clear":
                shd_filled.append(fill)
        omml_total = len(list(doc_root.iter(M + "oMath")))
        paras = []
        for p in body.iter(W + "p"):
            paras.append({
                "text": para_text(p).strip(),
                "style": para_style(p),
                "num": has_numbering(p),
                "omml": p.find(".//" + M + "oMath") is not None,
            })
        hf = {}
        for name in z.namelist():
            if re.match(r"word/(header|footer)\d*\.xml$", name):
                root = ET.fromstring(z.read(name))
                hf[name] = " ".join(para_text(p) for p in root.iter(W + "p")).strip()
    meta = {"zip_ok": zip_ok, "shd_filled": shd_filled, "omml_total": omml_total}
    return paras, hf, meta


# ----------------------------------------------------------------------------
# 章节识别
# ----------------------------------------------------------------------------
def heading_level(p):
    s, t = p["style"].lower(), p["text"]
    if not t or len(t) > 100:
        return 0
    m = re.search(r"heading\s*(\d)|标题\s*(\d)", s)
    if m:
        return int(m.group(1) or m.group(2))
    if re.match(r"^[IVX]+\.\s+\S", t) and not t.endswith("."):
        return 1
    if re.match(r"^[A-H]\.\s+[A-Z]", t) and not t.endswith("."):
        return 2
    if re.match(r"^\d+\.\s+[A-Z]", t) and len(t) <= 65 and not t.endswith("."):
        return 1
    if re.match(r"^\d+\.\d+\.?\s+\S", t) and len(t) <= 75 and not t.endswith("."):
        return 2
    if re.match(r"^\d+\s+\S", t) and len(t) <= 30 and not re.search(r"[。.,，]$", t):
        return 1
    return 0


def segment(paras):
    """返回 [(L1, L2, text, idx)] 正文段落与参考文献条目列表。"""
    body, refs, l1, l2, in_ref = [], [], "", "", False
    for i, p in enumerate(paras):
        t = p["text"]
        if REF_HEAD.match(t):
            in_ref = True
            continue
        if in_ref:
            if re.match(r"^(biograph|appendix|附录|作者简介)", t, re.I):
                break
            if t:
                refs.append(p)
            continue
        lv = heading_level(p)
        if lv == 1:
            l1, l2 = t, ""
            continue
        if lv == 2:
            l2 = t
            continue
        if t:
            body.append((l1, l2, t, i))
    return body, refs


def ref_entries(refs):
    numbered = [(int(m.group(1)), r["text"]) for r in refs
                if (m := re.match(r"^\[(\d+)\]", r["text"]))]
    if numbered:
        return numbered
    return [(k + 1, r["text"]) for k, r in enumerate(refs)]


# ----------------------------------------------------------------------------
# 引文解析
# ----------------------------------------------------------------------------
def expand(group):
    nums = []
    for part in re.split(r"\s*,\s*", group):
        if re.search(r"[–\-—]", part):
            a, b = [int(x) for x in re.split(r"\s*[–\-—]\s*", part)]
            nums.extend(range(a, b + 1))
        else:
            nums.append(int(part))
    return nums


DASH = r"[–\-—]"


def clusters(text):
    """同处多引：相邻方括号组以逗号或 IEEE 区间连字符（[6]–[8]）相连视为同一簇。
    返回 [(raw, groups, nums, pos, has_range)]。"""
    out = []
    for m in re.finditer(rf"{CITE_GROUP}(?:\s*(?:,|{DASH})\s*{CITE_GROUP})*", text):
        raw = m.group(0)
        groups = re.findall(CITE_GROUP, raw)
        seps = re.findall(rf"\]\s*(,|{DASH})\s*\[", raw)
        nums, has_range = expand(groups[0]), False
        for sep, g in zip(seps, groups[1:]):
            nxt = expand(g)
            if re.fullmatch(DASH, sep):
                has_range = True
                nums.extend(range(nums[-1] + 1, nxt[0]))
            nums.extend(nxt)
        out.append((raw, groups, nums, m.start(), has_range))
    return out


# ----------------------------------------------------------------------------
# 门禁
# ----------------------------------------------------------------------------
class Gate:
    def __init__(self):
        self.items = OrderedDict()

    def add(self, key, ok, detail=""):
        self.items[key] = (ok, detail)

    def passed(self):
        return all(ok for ok, _ in self.items.values())

    def markdown(self):
        lines = ["| 检查项 | 结果 | 说明 |", "|---|---|---|"]
        for k, (ok, d) in self.items.items():
            d = d.replace("|", "\\|").replace("\n", "<br>")
            lines.append(f"| {k} | {'PASS' if ok else 'FAIL'} | {d} |")
        return "\n".join(lines)


def hits(texts, patterns, flags=re.I, limit=8):
    found = []
    for t in texts:
        for pat in patterns:
            for m in re.finditer(pat, t, flags):
                s = max(0, m.start() - 20)
                found.append(f"`{t[s:m.end() + 20]}`")
                if len(found) >= limit:
                    return found
    return found


def g1_static(paras, hf, body, meta, cite_style, gate):
    all_text = [p["text"] for p in paras if p["text"]]
    gate.add("G1-0 文档 ZIP 完整性", meta["zip_ok"], f"OMML 公式总数 {meta['omml_total']}")

    r = hits(all_text + list(hf.values()), TEMPLATE_PATTERNS)
    gate.add("G1-a 模板残留（正文/页眉页脚）", not r, "; ".join(r))

    empty_author = [p["style"] for p in paras if re.search(r"author", p["style"], re.I) and not p["text"]]
    gate.add("G1-b 空白作者栏", not empty_author, f"{len(empty_author)} 个空白作者样式段落" if empty_author else "")

    empty_hf = [n for n, t in hf.items() if "footer" in n and re.fullmatch(r"\s*", t or "")]
    gate.add("G1-c 默认/空白页脚提示", True,
             ("提示：" + ", ".join(empty_hf) + " 为空，确认是否需页码") if empty_hf else "")

    r = hits(all_text, LATEX_PATTERNS + [r"\u00BF", r"@\{\}", r"\\bibinfo", r"\\"], flags=0)
    gate.add("G1-d 原始 LaTeX/反斜杠/表列声明泄漏", not r, "; ".join(r))

    if cite_style == "ieee":
        r = hits([b[2] for b in body], [r"[A-Za-z0-9\)][\[]\d"], flags=0)
        gate.add("G1-e 方括号前漏空格（word[1]）", not r, "; ".join(r))

    gate.add("G1-g 表格透明无底纹（SHD_COUNT=0）", not meta["shd_filled"],
             f"发现 {len(meta['shd_filled'])} 处底纹填充: {sorted(set(meta['shd_filled']))[:5]}" if meta["shd_filled"] else "")

    r_dd = hits(all_text, [r"--"], flags=0)
    gate.add("G1-h 零未转换双连字符（--）", not r_dd, "; ".join(r_dd))

    r_bt = hits(all_text, MD_BACKTICK_PATTERNS, flags=0)
    gate.add("G1-j 正文零 Markdown 反引号（`）泄漏", not r_bt, "; ".join(r_bt))

    # 若正文以英文为主（CJK 占比 < 2%），检查正文与参考文献中零中文字符混入
    total_chars = sum(len(t) for t in all_text) or 1
    cjk_chars = sum(len(re.findall(r"[\u4e00-\u9fff]", t)) for t in all_text)
    if cjk_chars / total_chars < 0.02:
        r_cjk = hits(all_text, [r"[\u4e00-\u9fff]+"], flags=0)
        gate.add("G1-i 英文稿零中文字符混入", not r_cjk, "; ".join(r_cjk))

    title = next((p for p in paras if p["text"] and re.search(r"title", p["style"], re.I)),
                 next((p for p in paras if p["text"]), None))
    abstract = []
    for idx_p, p in enumerate(paras):
        if re.match(r"^(abstract|摘\s*要)$", p["text"], re.I) and idx_p + 1 < len(paras):
            abstract.append(paras[idx_p + 1])
        elif re.match(r"^(abstract|摘\s*要)\s*[:：—\-–]", p["text"], re.I) or re.search(r"abstract", p["style"], re.I):
            abstract.append(p)
    probs = []
    for tag, p in [("Title", title)] + [("Abstract", a) for a in abstract]:
        if p is None:
            continue
        txt = re.sub(r"^(abstract|摘\s*要)\s*[—\-–:：]*", "", p["text"], flags=re.I)
        if p["omml"]:
            probs.append(f"{tag} 含 OMML 公式")
        if re.search(CITE_GROUP, txt):
            probs.append(f"{tag} 含引文编号")
        m = re.search(MATH_CHARS, txt)
        if m:
            probs.append(f"{tag} 含数学符号 `{m.group(0)}`")
    if not abstract:
        probs.append("未识别到 Abstract 段落")
    gate.add("G1-f 标题/摘要无数学符号与引文", not probs, "; ".join(probs))


def g3_author_year(body, refs, zero_pat, gate):
    n_ref = len(refs)
    ref_keys = []
    for r in refs:
        t = r["text"]
        m_yr = re.search(r"\b(19\d{2}|20\d{2}[a-z]?)\b", t)
        surname = re.split(r"[,(\s]", t, maxsplit=1)[0].strip()
        if surname.lower() == "van" and len(t.split()) > 1:
            surname = "van " + re.split(r"[,(\s]", t.split()[1])[0]
        ref_keys.append((surname, m_yr.group(1) if m_yr else "", t))

    body_text_by_sec = [(l1, l2, text) for l1, l2, text, _ in body if l1]
    full_body = "\n".join(text for _, _, text in body_text_by_sec)

    uncited = []
    occ = OrderedDict()
    for idx_r, (sur, yr, _) in enumerate(ref_keys, 1):
        label = f"{sur} ({yr})" if yr else sur
        if not sur or not yr:
            continue
        pat = re.compile(
            rf"\b{re.escape(sur)}\b"
            rf"(?:\s+et\s+al\.|\s+(?:and|&)\s+[A-Za-z\u00C0-\u024F\-'’]+(?:\s+[A-Za-z\u00C0-\u024F\-'’]+)?)?"
            rf"\s*[\(,]\s*(?:[^();]{{0,30}}[,\s])?{re.escape(yr)}\b",
            re.I,
        )
        locs = []
        for l1, l2, text in body_text_by_sec:
            if pat.search(text):
                locs.append((l1, l2))
        occ[label] = locs
        if not locs and not pat.search(full_body):
            uncited.append(label)

    gate.add("G3-1 Author-Year 引文与 References 覆盖核查", not uncited,
             f"References {n_ref} 条; 未在正文匹配: {', '.join(uncited[:8])}" if uncited else f"References {n_ref} 条全部在正文有引文锚点")

    # Related Work 子节互斥核查
    sub = defaultdict(set)
    for label, locs in occ.items():
        for l1, l2 in locs:
            if RW_HEAD.search(l1 or ""):
                sub[l2 or "(无子节)"].add(label)
    inter = []
    keys = list(sub)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            # 忽略综述对比表子节（2.4 Comparison / Positioning）
            if re.search(r"compar|position|summary|对比|定位", keys[i] + " " + keys[j], re.I):
                continue
            c = sub[keys[i]] & sub[keys[j]]
            if c:
                inter.append(f"「{keys[i]}」∩「{keys[j]}」= {sorted(c)}")
    gate.add("G3-2 Related Work 述评子节引文互斥", not inter,
             ("未识别到 Related Work 章节" if not sub else f"{len(sub)} 个子节; ") + "; ".join(inter))

    # 零引用章节（如 Conclusion）核查
    zero_re = re.compile(r"conclusion|结论", re.I) if zero_pat == ZERO_CITE_DEFAULT else re.compile(zero_pat, re.I)
    zero_err = []
    for label, locs in occ.items():
        for l1, l2 in locs:
            if zero_re.search(l1 or "") or zero_re.search(l2 or ""):
                zero_err.append(f"{label} 出现在「{l2 or l1}」")
                break
    gate.add("G3-3 结论等零引用章节无引文", not zero_err, "; ".join(zero_err[:12]))

    dist = ["| 文献 | 命中段落数 | 章节分布 |", "|---|---|---|"]
    for label, locs in occ.items():
        where = "; ".join(OrderedDict.fromkeys((l2 or l1 or "?") for l1, l2 in locs))
        dist.append(f"| {label} | {len(locs)} | {where} |")
    return n_ref, "\n".join(dist)


def g3_citations(body, refs, roles, zero_pat, gate):
    entries = ref_entries(refs)
    n_ref = len(entries)
    seq, occ = [], defaultdict(list)  # occ[n] = [(L1, L2)]
    fmt_err, order_err = [], []
    for l1, l2, text, _ in body:
        if not l1:  # 题名/作者/摘要等前置部分不计入编号序列（摘要引文由 G1-f 拦截）
            continue
        for raw, groups, nums, pos, has_range in clusters(text):
            for n in nums:
                occ[n].append((l1, l2))
                if n not in seq:
                    seq.append(n)
            # 规则 4：格式
            if any("," in g or re.search(DASH, g) for g in groups):
                fmt_err.append(f"`{raw}` IEEE 须独立方括号（[1], [2] 或 [1]–[3]）")
            if nums != sorted(nums) or len(set(nums)) != len(nums):
                fmt_err.append(f"`{raw}` 非升序或重复")
            sn = sorted(set(nums))
            run = 1
            for a, b in zip(sn, sn[1:]):
                run = run + 1 if b == a + 1 else 1
                if run >= 3 and not has_range:
                    fmt_err.append(f"`{raw}` 连续 ≥3 篇应合并为 [a]–[b]")
                    break
            before = text[max(0, pos - 2):pos]
            before_ctx = text[max(0, pos - 12):pos]
            if re.search(r"[.,;:。，；：]\s*$", before) and not re.search(r"\bet\s+al\.\s*$", before_ctx, re.I):
                fmt_err.append(f"`{text[max(0, pos - 15):pos + len(raw)]}` 标点应位于方括号之后")

    # 规则 1：首现递增 + 1:1
    expected = list(range(1, len(seq) + 1))
    if seq != expected:
        bad = next((i for i, (a, b) in enumerate(zip(seq, expected)) if a != b), len(expected))
        order_err.append(f"首现序列在第 {bad + 1} 篇偏离：实际 {seq[max(0, bad - 2):bad + 3]}")
    ref_nums = [k for k, _ in entries]
    if ref_nums != list(range(1, n_ref + 1)):
        order_err.append("REFERENCES 列表编号不连续")
    dangling = sorted(set(seq) - set(range(1, n_ref + 1)))
    uncited = sorted(set(range(1, n_ref + 1)) - set(seq))
    if dangling:
        order_err.append(f"悬空引文（列表无此条）：{dangling}")
    if uncited:
        order_err.append(f"列表中未被引用：{uncited}")
    gate.add("G3-1 首现递增与 REFERENCES 1:1", not order_err,
             f"正文引用 {len(seq)} 篇 / 列表 {n_ref} 条; " + "; ".join(order_err))

    # 规则 2：Related Work 子节互斥
    sub = defaultdict(set)
    for n, locs in occ.items():
        for l1, l2 in locs:
            if RW_HEAD.search(l1 or ""):
                sub[l2 or "(无子节)"].add(n)
    inter = []
    keys = list(sub)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            c = sub[keys[i]] & sub[keys[j]]
            if c:
                inter.append(f"「{keys[i]}」∩「{keys[j]}」= {sorted(c)}")
    gate.add("G3-2 Related Work 子节引文互斥", not inter,
             ("未识别到 Related Work 章节" if not sub else f"{len(sub)} 个子节; ") + "; ".join(inter))

    # 规则 3：按功能控频
    zero_re = re.compile(zero_pat, re.I)
    freq_err = []
    for n, locs in sorted(occ.items()):
        for l1, l2 in locs:
            if (zero_re.search(l1 or "") or zero_re.search(l2 or "")) and not SETUP_HEAD.search(l2 or ""):
                freq_err.append(f"[{n}] 出现在零引用章节「{l2 or l1}」")
                break
    if roles:
        for n in roles.get("survey", []):
            if len(occ.get(n, [])) != 1:
                freq_err.append(f"综述 [{n}] 引用 {len(occ.get(n, []))} 次（须 1 次）")
        for n in roles.get("dataset", []):
            locs = occ.get(n, [])
            if len(locs) > 2:
                freq_err.append(f"数据集 [{n}] 引用 {len(locs)} 次（≤2）")
            for l1, l2 in locs:
                if not (INTRO_HEAD.search(l1 or "") or SETUP_HEAD.search(l2 or "") or SETUP_HEAD.search(l1 or "")):
                    freq_err.append(f"数据集 [{n}] 出现在「{l2 or l1}」（仅限 Introduction / Experimental Setup）")
        for n in roles.get("baseline", []):
            locs = occ.get(n, [])
            rw = sum(1 for l1, _ in locs if RW_HEAD.search(l1 or ""))
            me = sum(1 for l1, l2 in locs if METHOD_HEAD.search(l1 or "") or METHOD_HEAD.search(l2 or ""))
            if len(locs) > 2 or rw > 1 or me > 1:
                freq_err.append(f"基线 [{n}] 共 {len(locs)} 次（RW {rw} / Method {me}；上限 2 = 1+1）")
    else:
        over = [f"[{n}]×{len(l)}" for n, l in occ.items() if len(l) > 2]
        if over:
            freq_err.append("未提供 --roles；以下文献 >2 次须人工按功能复核：" + ", ".join(over))
    gate.add("G3-3 跨章节按功能控频", not freq_err, "; ".join(freq_err[:20]))

    gate.add("G3-4 引文格式（标点外置 / 升序合并）", not fmt_err, "; ".join(fmt_err[:12]))

    dist = ["| 编号 | 次数 | 章节分布 |", "|---|---|---|"]
    for n in sorted(occ):
        where = "; ".join(OrderedDict.fromkeys((l2 or l1 or "?") for l1, l2 in occ[n]))
        dist.append(f"| [{n}] | {len(occ[n])} | {where} |")
    return n_ref, "\n".join(dist)


def g2_render(docx, out_dir, dpi, gate):
    try:
        import win32com.client  # noqa
    except ImportError as e:
        gate.add("G2 渲染核查", False, f"缺少依赖：{e}")
        return
    fitz = None
    try:
        import pymupdf as fitz  # noqa
    except ImportError:
        try:
            import fitz  # noqa
        except ImportError:
            fitz = None
    pdftoppm = shutil.which("pdftoppm")
    pdftotext = shutil.which("pdftotext")
    if fitz is None and not pdftoppm:
        gate.add("G2 渲染核查", False, "缺少依赖：未安装 PyMuPDF (fitz) 且未在 PATH 找到 pdftoppm")
        return

    out = Path(out_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for old in list(out.glob("page_*.png")) + list(out.glob("page-*.png")):
        old.unlink()
    pdf = out / (Path(docx).stem + ".pdf")
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    try:
        doc = word.Documents.Open(str(Path(docx).resolve()), ReadOnly=True)
        doc.ExportAsFixedFormat(str(pdf), 17)  # wdExportFormatPDF
        doc.Close(False)
    finally:
        word.Quit()

    probs = []
    if fitz is not None:
        with fitz.open(pdf) as d:
            for i, page in enumerate(d):
                pix = page.get_pixmap(dpi=dpi)
                png = out / f"page_{i + 1:02d}.png"
                pix.save(png)
                txt = page.get_text()
                if re.search("[\u25A1\uFFFD\u00BF]", txt):
                    probs.append(f"第 {i + 1} 页含缺字方框/公式转换乱码（□//¿）")
                # 页末留白：最低非空白文本块位置
                blocks = [b for b in page.get_text("blocks") if b[4].strip()]
                if blocks and i < len(d) - 1:
                    bottom = max(b[3] for b in blocks) / page.rect.height
                    if bottom < 0.80:
                        probs.append(f"第 {i + 1} 页内容止于 {bottom:.0%} 高度，疑似页末异常留白")
            n = len(d)
        engine = "PyMuPDF"
    else:
        subprocess.run([pdftoppm, "-png", "-r", str(dpi), str(pdf), str(out / "page")], check=True)
        n = len(list(out.glob("page-*.png")))
        if pdftotext:
            txt = subprocess.check_output([pdftotext, str(pdf), "-"]).decode("utf-8", errors="replace")
            if re.search("[\u25A1\uFFFD\u00BF]", txt):
                probs.append("PDF 文本含缺字方框/公式转换乱码（□//¿）")
        engine = "pdftoppm+pdftotext"
    gate.add("G2 渲染自动项（缺字 / 页末留白）", not probs,
             f"已通过 {engine} 导出 {pdf.name} 与 {n} 页 PNG 至 {out}; " + "; ".join(probs)
             + "；公式截断、算子正体、行内公式字距与页末留白须逐页读图确认")


def _strip_tex_comment(line):
    m = TEX_UNESCAPED_PCT.search(line)
    return line[:m.end() - 1] if m else line


def _extract_tex_braced(text, macro):
    m = re.search(rf"\\{macro}(?:\[[^\]]*\])?\s*\{{", text)
    if not m:
        return ""
    i, depth = m.end(), 1
    out = []
    while i < len(text) and depth > 0:
        ch = text[i]
        if ch == "\\" and i + 1 < len(text):
            out.append(text[i:i + 2])
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                break
        out.append(ch)
        i += 1
    return "".join(out)


def g1_tex_static(tex_path, gate):
    raw = Path(tex_path).read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()
    m_doc = re.search(r"\\begin\{document\}", raw)
    doc_start_line = raw[:m_doc.start()].count("\n") + 1 if m_doc else 1
    m_end = re.search(r"\\end\{document\}", raw)
    doc_end_line = raw[:m_end.start()].count("\n") + 1 if m_end else len(lines)

    in_verbatim = False
    tab_depth = 0
    bare_pct_hits = []
    backtick_hits = []
    clean_body_lines = []

    for lineno, line in enumerate(lines, 1):
        if lineno < doc_start_line or lineno > doc_end_line:
            continue
        if TEX_VERBATIM_BEGIN.search(line):
            in_verbatim = True
            continue
        if in_verbatim:
            if TEX_VERBATIM_END.search(line):
                in_verbatim = False
            continue

        stripped = line.lstrip()
        if TEX_TABULAR_BEGIN.search(line) and not stripped.startswith("%"):
            tab_depth += 1

        if tab_depth > 0 and stripped and not stripped.startswith("%"):
            m_pct = TEX_UNESCAPED_PCT.search(line)
            if m_pct and not TEX_TABLE_STRUCT.match(stripped):
                pct_pos = m_pct.end() - 1
                before = line[:pct_pos]
                after = line[pct_pos + 1:]
                after_rowbreak = bool(re.search(r"\\\\\s*(?:\[[^\]]*\])?\s*$", before))
                if not after_rowbreak:
                    suspicious = (
                        bool(re.search(r"[0-9(]\s*$", before))
                        or bool(re.search(r"[&\]\)]|\\\\|\\pm", after))
                        or ("&" in before and after.strip() != "")
                    )
                    if suspicious:
                        s = max(0, pct_pos - 20)
                        bare_pct_hits.append(f"L{lineno}: `{line[s:pct_pos + 25].strip()}`")

        if TEX_TABULAR_END.search(line) and not stripped.startswith("%"):
            tab_depth = max(0, tab_depth - 1)

        code_part = _strip_tex_comment(line)
        clean_body_lines.append((lineno, code_part))
        if not TEX_CHARCODE_CMD.search(code_part):
            seen_pos = set()
            for pat in MD_BACKTICK_PATTERNS:
                for m_bt in re.finditer(pat, code_part):
                    end_pos = m_bt.end()
                    if end_pos in seen_pos:
                        continue
                    seen_pos.add(end_pos)
                    s = max(0, m_bt.start() - 15)
                    backtick_hits.append(f"L{lineno}: `{code_part[s:end_pos + 15].strip()}`")
                    if len(backtick_hits) >= 10:
                        break
                if len(backtick_hits) >= 10:
                    break

    gate.add("G1-tex-a 表格行内无裸 %（未转义百分号）", not bare_pct_hits, "; ".join(bare_pct_hits[:10]))
    gate.add("G1-tex-b 正文无 Markdown 反引号（`）泄漏", not backtick_hits, "; ".join(backtick_hits[:10]))

    body_texts = [t for _, t in clean_body_lines if t.strip()]
    r_tpl = hits(body_texts, TEMPLATE_PATTERNS)
    gate.add("G1-tex-c LaTeX 正文无模板残留", not r_tpl, "; ".join(r_tpl))

    total_chars = sum(len(t) for t in body_texts) or 1
    cjk_chars = sum(len(re.findall(r"[\u4e00-\u9fff]", t)) for t in body_texts)
    if cjk_chars / total_chars < 0.02:
        r_cjk = hits(body_texts, [r"[\u4e00-\u9fff]+"], flags=0)
        gate.add("G1-tex-d 英文稿零中文字符混入", not r_cjk, "; ".join(r_cjk))

    # 标题与摘要无数学符号与引文检查
    doc_clean = "\n".join(body_texts)
    title_raw = _extract_tex_braced(raw, "title")
    m_abs = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", doc_clean, re.S)
    abs_raw = m_abs.group(1) if m_abs else ""
    ta_probs = []
    for tag, seg in [("Title", title_raw), ("Abstract", abs_raw)]:
        if not seg:
            continue
        seg_no_cmt = "\n".join(_strip_tex_comment(ln) for ln in seg.splitlines())
        if re.search(r"\$[^$\n]+\$|\\\(|\\\[|\\begin\{(?:equation|align)\*?\}", seg_no_cmt):
            ta_probs.append(f"{tag} 含数学公式")
        if re.search(r"\\cite[a-zA-Z\*]*\s*(?:\[[^\]]*\])*\s*\{", seg_no_cmt) or re.search(CITE_GROUP, seg_no_cmt):
            ta_probs.append(f"{tag} 含引文标注")
    if not abs_raw:
        ta_probs.append("未识别到 \\begin{abstract}...\\end{abstract}")
    gate.add("G1-tex-e 标题/摘要无数学公式与引文", not ta_probs, "; ".join(ta_probs))


def main():
    ap = argparse.ArgumentParser(description="IEEE / Author-Year Word & LaTeX 论文交付硬门禁")
    ap.add_argument("input", help="待校验的 .docx 或 .tex 论文文件路径")
    ap.add_argument("--tex", help="当主输入为 .docx 时，附加联动静态扫描的 .tex 源码路径")
    ap.add_argument("--cite-style", choices=["ieee", "author-year"], default="ieee",
                    help="引文体例：ieee（默认顺序编号）或 author-year（Elsevier 等作者年份制）")
    ap.add_argument("--roles", help="文献功能分类 JSON：survey / dataset / baseline（仅 ieee 模式）")
    ap.add_argument("--render", help="导出 PDF 与逐页 PNG 的目录（需 Word + PyMuPDF）")
    ap.add_argument("--skip-visual", action="store_true",
                    help="仅在用户明确免除逐页视觉检查时跳过 G2 渲染")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--zotero-count", type=int, help="Zotero 目标文件夹条目数")
    ap.add_argument("--zero-cite-pattern", default=ZERO_CITE_DEFAULT,
                    help="零引用章节标题正则（默认 Results / Conclusion）")
    ap.add_argument("--report", help="将报告写入 Markdown 文件")
    a = ap.parse_args()

    inp = Path(a.input)
    gate = Gate()
    dist = ""

    if inp.suffix.lower() == ".tex":
        g1_tex_static(inp, gate)
    else:
        roles = json.loads(Path(a.roles).read_text(encoding="utf-8")) if a.roles else None
        paras, hf, meta = load_docx(inp)
        body, refs = segment(paras)
        g1_static(paras, hf, body, meta, a.cite_style, gate)
        if a.tex:
            g1_tex_static(a.tex, gate)
        if a.cite_style == "author-year":
            n_ref, dist = g3_author_year(body, refs, a.zero_cite_pattern, gate)
        else:
            n_ref, dist = g3_citations(body, refs, roles, a.zero_cite_pattern, gate)
        if a.zotero_count is not None:
            gate.add("G4 Zotero 目标文件夹 1:1", a.zotero_count == n_ref,
                     f"Zotero {a.zotero_count} 条 / REFERENCES {n_ref} 条")
        if a.skip_visual:
            gate.add("G2 渲染视觉核查", True, "用户显式免除逐页视觉检查，已按全量程序化门禁放行")
        elif a.render:
            g2_render(inp, a.render, a.dpi, gate)

    dist_sec = f"\n\n## 引文章节分布\n\n{dist}" if dist else ""
    report = (f"# Final Gate 报告：{inp.name}\n\n" + gate.markdown()
              + dist_sec + "\n\n**结论：" + ("全部通过" if gate.passed() else "未通过，禁止交付") + "**\n")
    if a.report:
        Path(a.report).write_text(report, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(report)
    sys.exit(0 if gate.passed() else 1)


if __name__ == "__main__":
    main()
