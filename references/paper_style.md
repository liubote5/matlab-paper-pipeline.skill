# 工程实证论文写作、学术改稿与质量审查规范（`/matlab-paper`）

本规范用于 `matlab-paper-pipeline` 流水线的第 7 阶段（`paper`），适用于 IEEE、Elsevier、ACM 及中文核心期刊在交通、运筹、控制、能源、智能优化与数据科学领域的实证论文起草、结构重构、改稿润色、去 AI 腔与投稿前终审。

---

## 1. 核心工作流、创新聚焦与证据闭环

### 1.1 工作流：逻辑骨架与实证边界确认 $\to$ 中文逻辑定稿 $\to$ 确认后 1:1 转英文成稿
0. **阶段零（动笔与大改前 `/grill-me` 门禁，禁倒推凑逻辑）**：先自查代码、数据与文献事实，再通过 `/grill-me` 决策树逐轮对齐未决项并输出两份确认材料（若本阶段改动与 `design` / `code` / `visualize` 已确认决定冲突，必须立即启动跨阶段冲突 `/grill-me` 裁决）：
   - **章节逻辑骨架**：各章节与子节标题、引言漏斗主线、每段一句话核心论点、每个论点对应的图表/公式/文献槽位（`Related Work` 按第 7.2 节先定维度与槽位再匹配文献）。
   - **实证结论边界清单**：逐条列出拟写结论、支撑数据（表图编号与数值）、优势成立条件、客观边界与弱项（如某场景下无显著差异、计算时间更长）；同时确认符号表/参数表版式、中英交付形态及是否需要 G2 逐页视觉读图。结论只能从实测数据得出，严禁脱离数据拔高；结论段须同时写清优势条件与弱项，不得照抄摘要。
1. **阶段一（中文逻辑稿）**：按英文学术论文论证结构先行产出完整中文稿，敲定章节骨架、公式衔接与定量结论。
2. **阶段二（英文成稿）**：待用户确认中文稿逻辑与数据准确后，按 1:1 段落与句群对应关系输出地道英文稿，保留目标载体原始排版结构（LaTeX 宏/标签/公式或 Word 样式）。
3. **跨语种写作三项基石**：
   - **主题句前置**：每段首句直接给出核心判断或证据结论，随后 2–4 句展开机理、对比或推导，删去“随着社会经济快速发展……”/ `With the rapid development of ...` 等空泛铺垫。
   - **具体主语配客观动词，短长句自然交替**：以具体算法名、物理变量、模块或图表作主语，配合客观定量动词（`reduces`, `bounds`, `converges`, `stabilizes`, `exceeds`；中文“降低”“约束”“收敛至”“稳定在”“超过”）；拆解多层“的”字长定语链，同时以简短直接的定位句与承载机制对比的复合句自然交替，打破均质句长。
   - **事实与数据立论**：禁用“突破性”“完美解决”“显著卓越”等主观营销修饰，一切主张均落脚于实测数据、数学推导与公平对照。

### 1.2 核心创新聚焦：严禁把底层工程实现细节拔高为科学贡献
1. **学术贡献与工程保障严格分层**：
   - **摘要、引言研究痛点、本文贡献清单（Contributions）与结论**必须且只能围绕**核心方法/机理设计**与**关键科学/实证发现**展开。
   - 仿真器常规参数配置、底层数据清洗或全量统计口径、多核并行加速、缓存一致性校验、常规可行性断言等底层工程实现细节，即便在代码阶段至关重要，进入论文后也**不得反复强调，更严禁包装或拔高为核心学术贡献**。若某项统计口径或仿真设置确属复现实验所必需，仅在实验设置节用一句平实客观的话交代即可。
2. **实验表述去流水账**：
   - **不罗列具体随机种子编号范围或单点种子号**：正文中严禁出现 `Seeds 101–110`、`seed = 42`、`Seed 104` 等内部编号流水账。
   - **禁用啰嗦或口语化算例措辞**：不使用“示例”“测试例子”“$N$ 份独立扰动文件”“$N$ 粒配对测试种子”等表述。
   - **统一规范表述**：多次随机重复实验在中文稿中统一表述为 **“在 $N$ 组随机种子下评估”**，英文稿统一表述为 **`evaluated across $N$ random seeds`** 或 **`averaged over $N$ random seeds`**；单次动态演化曲线或空间方案图统一表述为“代表性运行下的演化轨迹 / 控制方案”（`trajectories under a representative run`）。

### 1.3 事实保真与证据-符号严格闭环
1. **严格事实保真与因果边界**：仅使用实测或经核验的数据、公式与文献；凡引用正式发表的期刊论文，其定量结论、统计口径与数值必须核对**正式出版版原文或官方摘要**，严禁沿用早期预印本/工作论文口径或二手转述；观察、推断与工程含义严格分层，不将相关性、共现性或模型拟合直接升格为物理因果；重大科学主张强弱调整须经作者确认，且绝不向读者泄露工作区内部排查、旧版筛选或代码调试历史。
2. **杜绝孤立符号与删表联动清理铁律（统计显著性检验非必做，做与不做须前后一致）**：
   - **统计显著性检验非必做实验**：常规实验汇报均值、标准差与 `Gap (%)` 即可，不强制要求做显著性检验；**但必须“做则给数据，不做则不写声明”**。
   - 若文中写入了显著性检验方法声明、数学变量或检验指标（例如多重比较校正显著性水平 $p_{\mathrm{adj}}$、秩统计量、效应量），**必须在正文或图表中有直接对应的数据支撑**。
   - **删表/不做检验联动清理**：若未开展或改稿删去了统计显著性检验表、消融子表或辅助实验，必须立即检索全稿，将**评价节的检验方法声明（如“采用 Wilcoxon + Holm-Bonferroni 检验”）、正文中残留的孤立符号（如 $p_{\mathrm{adj}}$）、结果节“无统计显著差异”等悬空描述，以及仅为该检验或模块引入的参考文献一并彻底清理**，严禁留存无数据落点的检验声明或悬空引文。
3. **图、表、公式、正文符号防冲突与无歧义口径统一**：
   - 同一对象在图内标签、表头、公式与正文中必须使用完全一致的算法名（含大小写与连字符）、状态维度名称、指标名与物理单位（如统一 `veh/TLS` 而非时而 `veh` 时而 `veh/intersection`）、聚合公式（均值/加权/最大值）与参数更新方向（如目标网络软更新 $\theta^{-} \leftarrow \tau\theta + (1-\tau)\theta^{-}$ 在公式、超参数表与正文中方向一致）。
   - **全局符号防冲突与无歧义边界**：不确定性/模糊数体系全篇锁定单一记号（例如采用三角模糊数 $(L, M, U)$ 时，线性化大常数强制避让 $M$ 改用 $B$）；表达悲观约束或目标边界时统一使用“悲观 / 乐观 / 最可能”或直接带下标/上标 $L/M/U$，**严禁混用“悲观上界 / 悲观下界”等易生歧义的叠加称谓**；正文、算法伪代码与原理示意图一律直接引用公式编号，严禁残留代码内部约束标签（如 `C1–C9`）。终审时以符号表为基准逐项检索核对。
   - **统计显著性检验前置决策**：是否在实验与论文中执行显著性检验，须在 `design` 阶段经 `/grill-me` 预先敲定，避免成稿后跨正文、表格、`.bib` 与 Zotero 返工。

---

## 2. 标题极简化、章节职责、参数表化与体例零混杂

### 2.1 论文题目与各章节职责规范

| 章节 | 核心科学职责 | 写作与改稿硬性要求 |
| :--- | :--- | :--- |
| **Title** | 锁定核心对象、场景与方法 | **简明直接，删去空洞套壳**（如“……的研究”“A Novel Study on ...”）；控制在**中文 `12–28` 字、英文 `≤ 20` 词** |
| **Abstract** | 最小科学模型压缩 | 4–6 句紧凑闭环“核心瓶颈 $\to$ 方法机制 $\to$ 关键定量结果 $\to$ 核心结论与真实边界”；只聚焦核心方法与实证发现，不写入仿真器常规配置或清洗细节，结尾不加空泛“重要意义”套话；IEEE 英文题目与摘要不含数学符号、公式与引文编号（如 $k$、$\alpha$、`[1]` 一律改为文字表述） |
| **Introduction & Related Work** | 导引真实动机与流派辨析 | 按主题归纳现有方法共性机理局限，忌逐篇罗列流水账；**引言与相关工作严禁重复同一套“研究空白”**：引言聚焦现实瓶颈、核心挑战与本文贡献，相关工作按“应用场景演进 / 核心算法演进”等维度分子节聚焦机制演进与差异对比（见第 7.2 节），末尾以 2–3 句过渡句衔接方法论 |
| **Methodology** | 建立纯符号可检验依赖链 | 按“问题形式化与约束 $\to$ 核心模型与方法 $\to$ 对比基线与复杂度/评价准则”组织；**严格去参数化**，仅使用通用数学符号，严禁混入具体样本数、超参数取值或硬件环境 |
| **Experiments & Results** | 结构化呈现可追溯证据 | **参数表化**：超参数与仿真设置统一收纳为紧凑结构化表格，严禁在正文堆砌纯文字参数墙；随机实验统一写“在 $N$ 组随机种子下评估”；结果按证据逻辑（主结论、消融对照、分布与退化诊断、开销）组织，客观保留中性与负面结果 |
| **Discussion** | 机制归因与同条件对照 | 聚焦跨图表机制辨析、同口径文献对照与适用边界，仅引用 1–2 个关键支撑数值，严禁逐行复述整张结果表 |
| **Conclusion** | 紧扣研究问题收束与落地展望 | 按**四要点收束**：概括研究对象、核心问题、成因要点及对策方向，**避免重复正文具体数值/表号细节**，严禁引入正文未出现的新指标或把底层工程实现拔高为贡献；局限说明客观指出样本、观察范围、假设等真实边界条件；展望紧贴实际研究案例，提出具体可操作的后续方向；整体语言平实有分寸，与摘要和正文观点一致 |

- **论文题目精炼对照示例**：
  - ❌ 空洞套壳超长（24 词）：`A Novel Study on a Decentralized Deep Reinforcement Learning Control Framework Based on Dual-Side Feasible Phase Masking and Stratified Experience Replay for Urban Traffic`
  - ✅ 直接锁定对象、场景与方法（8–14 词均可）：`Traffic Signal Control at Multiple Intersections in Urban Heterogeneous Road Networks via Independent D3QN-PER`（14 词）或 `Feasible-Phase Reinforcement Learning for Arterial Traffic Signal Control`（8 词）

### 2.2 方法与实验解耦、符号表与参数表硬规范及全稿透明三线表铁律
1. **`Methodology` 仅留通用数学符号**：如状态维数 $d$、预测时域 $H$、节点集合 $\mathcal{I}$、批大小 $B$、权重系数 $\alpha$；绝不出现 `lr = 1e-3`、`60` 回合或具体路网规模。
2. **符号表（`Notation`）单符号独立占行规则**：
   - 每个数学符号必须独立占据一个单元格并紧跟其物理含义与单位（`Symbol | Physical definition | Unit`），禁止将多个无直接对称关系的符号挤在同一单元格内。
   - 仅允许高度对称的同类方向符号合并在同一行（例如 UAV 爬升/巡航/下降速度 $v_{\mathrm{up}}^u, v_{\mathrm{cr}}^u, v_{\mathrm{dn}}^u$、弧段垂直爬升/下降高度 $h_{ij}^{\mathrm{up}}, h_{ij}^{\mathrm{dn}}$）。
3. **`Experimental Setup` 参数表化与 8 列双栏紧凑模板**：
   - 算法超参数、物理模型常数与实验协议设置**默认整理为结构化三线表**，**严禁纯文字参数墙**；正文仅保留 3–4 句交代平台环境、核心公平性协议与随机种子数，其余引导查表。
   - 当参数条目较多时，优先采用 **8 列左右双栏纵向合并分组结构**（`Group | Parameter | Symbol | Value | Group | Parameter | Symbol | Value`），首列与第 5 列按平台/算法纵向合并单元格，将 2–3 页细长单栏参数表压缩为 1 页紧凑表，每个符号独立占格并紧跟取值。
4. **全稿透明底色 + 纯黑三线表铁律（LaTeX 与 Word 通用）**：
   - 全稿所有表格（含符号表、概念映射表、参数表、实验主表、消融表及算法框）一律采用**透明底色**（严禁添加任何浅灰、浅蓝单元格底纹填充，`SHD_COUNT = 0`）与**纯黑三线表**（表顶线 `1.5 pt`、表头下线 `0.75 pt`、表底线 `1.5 pt`，分组分隔线采用纯黑 `0.5 pt` 细线，无任何竖线、无网格线、无灰线）。
   - 在 Word 导出中，若首列或第 5 列存在纵向合并单元格（`\multirow`）跨越至表格末行，必须显式为末行合并单元格保留 `1.5 pt` 纯黑底边框，确保表底线贯穿全部列不断裂。

### 2.3 目标期刊体例速查矩阵与体例零混杂铁律
全篇必须从下表锁定**唯一目标体例**，实现引文格式、章节编号、图表前缀、子图标号与中英标点 **100% 零混杂**：

| 格式维度 | IEEE Transactions（TCST / TITS / TEVC） | Elsevier 期刊（TR-C / EJOR / COR） | ACM / ML 顶会（KDD / ICML / NeurIPS） | 中文核心期刊 / 学位与课程论文 |
| :--- | :--- | :--- | :--- | :--- |
| **版面栏数** | 双栏 | 单栏 | KDD/ICML 双栏；NeurIPS 单栏 | 单栏或按刊双栏 |
| **引文体例** | 方括号顺序编号 `[1], [2]` | `(Author, Year)` 或按刊方括号编号 | KDD/NeurIPS `[1]`；ICML `(Author, Year)` | 方括号顺序编号 `[1]` |
| **摘要后要件** | `Index Terms` | `Keywords`（4–6 词） | `KEYWORDS` | 中文关键词（4–6 词） |
| **图题与表题前缀** | `Fig. 1.`（图下）；`TABLE I`（表上） | `Fig. 1.`（图下）；`Table 1`（表上） | `Figure 1:`（图下）；`Table 1:`（表上/按会） | `图 1`（图下）；`表 1`（表上） |
| **章节标题层级** | `I. INTRODUCTION` $\to$ `A. Module` $\to$ `1) Detail:` | `1. Introduction` $\to$ `1.1. Module` $\to$ `1.1.1. Detail` | `1 Introduction` $\to$ `1.1 Module` $\to$ `1.1.1 Detail.` | `1 引言` $\to$ `1.1 子模块` $\to$ `1）细项：` |

- **图文语种 100% 一致**：插图内嵌文字（坐标轴、图例、框架节点标签）必须与成稿正文语种严格一致，严禁中文正文配全英文插图或英文正文配中文插图。
- **LaTeX 编译与宏包配对红线**：英文 IEEE 双栏稿优先使用原生 `pdflatex` 编译以嵌入标准 Type 1 Times 字体（避免 `xelatex` 触发 `TU/ptm` 字体回退警告），并默认加载 `flushend` 平衡末页双栏；`IEEEtran.bst` 配 `cite` 宏包，中文国标 `gbt7714-numerical.bst` 必须配 `natbib`（`[numbers,sort&compress]`）或 `gbt7714` 宏包（严禁混配 `cite`，否则会把 `\bibitem` 可选作者串直接打印进正文并撑爆表格）；含长 DOI 的参考文献列表须加载 `xurl` 实现自动断行。

### 2.4 章节各级标题极简命名准则
- **一级标题（L1）**：英文 `1–3` 词、中文 `2–6` 字的标准功能名词（如 `Introduction`, `Problem Formulation`, `Methodology`, `Experiments`, `Conclusion`），严禁塞入具体路网名或算法缩写串。
- **二级标题（L2）**：英文 `2–5` 词、中文 `4–10` 字的模块名词短语（如 `Experimental Setup`, `Overall Performance`, `Ablation Analysis`, `Computational Overhead`）。
- **三级标题（L3）**：紧凑名词短语，删去冗余冠词与介词套壳（用 `Overall Performance` 替代 `The Performance Comparison of Proposed Methods and Baselines`）。
- **零括号与零营销词**：各级章节标题一律采用客观名词短语，不写完整动词句，不加主观修饰词，不附加说明性括号。

---

## 3. 全文括号严格克制规范

正文括号泛滥是破坏学术阅读节奏与暴露生成式痕迹的首要诱因。全文执行严格的**括号白名单制度**。

### 3.1 括号白名单（全文仅允许以下规范括号）
1. **公式编号与公式引用**：如 `(1)`、`Eq. (1)`、`式 (1)`；
2. **首次出现的标准缩写定义**：如 `model predictive control (MPC)`、`模型预测控制（MPC）`（首次定义后全文直接使用缩写，严禁重复括注或定义后文从不使用的缩写）；
3. **表头、坐标轴标签及图题/表题中的物理单位**：如表头 `Average Delay (s)`、`平均延误 (s)`、坐标轴 `Travel Distance (km)`、图题 `Average queue length (veh/TLS)`；
4. **多子图编号**：图内、图题及正文引用中的 `(a)`–`(d)`，如 `Fig. 3(a)`、`图 3(a)`；
5. **结果分析中的定量数据说明括号**：在实验结果对比段落中，允许用简洁括号标注增减百分比（如 `from 10.30 s to 6.97 s (-32.4%)`）、具体对比数值（如 `(13.48 s vs. 12.07 s)`）或各指标标准差/统计检验值（如 `(p = 0.004)`），以辅助结果解读；
6. **期刊强制引文格式**：仅当目标期刊强制采用 Author–Year 体例时允许文献引用圆括号 `(Author, Year)`；IEEE 与中文顺序编码制一律采用方括号 `[1]`。

### 3.2 严禁冗长旁白括号与标题说明括号
除上述白名单外，**严禁在引言、相关工作、方法与讨论中使用冗长解释性旁白括号、防卫性免责括号或章节标题括号**，此类文字性解释应直接融入主句或删除：

| 违规括号类型 | ❌ 违规写法 | ✅ 规范写法 |
| :--- | :--- | :--- |
| **冗长旁白/免责夹注** | 该模块仅使用局部观测（需要注意的是，这里不依赖跨路口通信并不是为了简化实现，而是为了隔离分布漂移）。 | 该模块仅依赖局部观测以隔离跨路口分布漂移。 |
| **场景条件长夹注** | 在高峰需求场景（此时输入流量设为 `3600 veh/h`，控制步长设为 `5 s`）下开展对比。 | 实验在输入流量 `3600 veh/h`、控制步长 `5 s` 的高峰需求场景下开展对比。 |
| **定义后未使用的废缩写** | 引入到达加权流强 $\eta_l$（ETA）刻画车队冲击。（后文再未出现 `ETA`） | 引入到达加权流强 $\eta_l$ 刻画车队冲击。 |
| **章节或图表标题附加说明括号** | `D. Baseline Scenario (S0) Comparison` / `TABLE III. Comparison (10 Seeds, Bold Best)` | `D. Baseline Scenario Performance Comparison` / `TABLE III. Performance Comparison Under Baseline Scenario S0` |

---

## 4. 图题、表题极简化与 IEEE 多子图规范

### 4.1 图题与表题极简化（长度上限 + 零说明性括号）
1. **一眼看懂核心内容与长度上限**：正文图题（`\caption`）与表题的主标题长度控制在**中文 `≤ 18` 字、英文 `≤ 15` 词**（多子图的 `(a) ...; (b) ...` 列举不计入），直陈核心比较对象或物理量；MATLAB 图内标题按 `SKILL.md` 第 6.1 节另行限定（英文 `2–5` 词）。
   - **括号仅限两类**：子图编号括号 `(a)/(b)` 与物理单位括号（如 `Average queue length (veh/TLS)`、`Gap (%)`）；其余任何说明性括号一律禁止。
2. **说明性口径移出标题（常规 `均值 ± 标准差` 与粗体最优免补冗余表注）**：随机种子组数、滑动平均窗口宽度、粗体最优说明、对比方法发表年份或出处等**一律移出图题与表题**。若实验正文已交代随机种子组数，对于常规 `均值 ± 标准差` 与粗体标最优结果表，**无需强制附加说明统计口径与粗体含义的表注**；仅当表中含有非常规符号、多种显著性星号或特殊上下界定义时，才添加一行极简表注。
   - ❌ 违规表题：`TABLE II: Performance Comparison Across Benchmark Networks (10 Random Seeds, Mean ± Std, Bold Indicates Best)`
   - ✅ 规范表题：`TABLE II: Performance Comparison Under Baseline Scenario S0` / `表 2 基准场景控制性能对比`（正文交代 `Table II reports means, standard deviations, and relative gaps across 10 random seeds` 即可，免加冗余表注）
   - ❌ 违规单图图题：`Fig. 3. Training reward curves on the grid network (20-episode moving average, compared with KDD 2024 baseline).`
   - ✅ 规范单图图题：`Fig. 3. Training convergence curves of all methods on the grid network.` / `图 3 网格路网训练收敛曲线`（滑动窗口在正文引用处自然说明：`Fig. 3 plots the training reward trajectories smoothed with a 20-episode moving window.` / `图 3 给出了经 20 回合滑动平均平滑后的训练奖励轨迹。`）

### 4.2 多子图 IEEE 体例规范（标号与图内完全一致）
1. **紧跟极简主标题列出子图**：多子图图题严格按 IEEE 体例，在极简主标题后紧接列出 `(a) ...; (b) ...` 子图核心内容，不附加冗余括号解释，不在图题中提前下实验结论。
2. **标号格式 100% 对齐**：图题中的子图标号 `(a)`, `(b)`, `(c)`, `(d)` 必须与 MATLAB 图内绘制的子图角标以及正文中的子图引用（如 `Fig. 4(a)`、`图 4(a)`）在括号样式与字母大小写上完全一致，严禁出现图内标 `(a)` 而图题写 `Panel A` 或 `面板 a` 的体例混杂。
   - ✅ 英文标准多子图图题：`Fig. 4. Traffic state evolution of all methods under peak demand: (a) average queue length (veh/TLS); (b) intersection throughput (veh/h); (c) phase switching rate.`
   - ✅ 中文标准多子图图题：`图 4 高峰需求下的交通状态演化对比：(a) 平均排队长度；(b) 交叉口通行量；(c) 相位切换频率。`

### 4.3 表注与图题禁令
- 图题与极简表注仅作客观指代与符号说明，**严禁在图题或表注中复述正文实验发现、使用“显著优于”等评判性措辞，或塞入防卫性免责声明**。

---

## 5. 去 AI 腔、去冗余与自然学术表达

改稿遵循 **“章节职责去重 $\to$ 段落逻辑推进 $\to$ 证据推断衔接 $\to$ 句式自然度打磨”** 四步顺序，严禁保留僵化模板仅做同义词替换。

### 5.1 自然学术句式六项硬准则（兼顾地道学术感与低 AI 率）
1. **短长句自然交替，打破均质句长**：避免全段每句均为 20–25 词的等长复合句；用简短有力的事实句或转折句（英文 8–14 词、中文 12–22 字）切入或收束，与承载多维对比或机制推导的复合句交替排布。
2. **禁用破折号长插入语**：严禁在句中使用 `— ... —` 或 `——……——` 嵌入长夹注（高显著度生成式指纹），一律拆为独立分句或改写为常规主从句。
3. **禁用高频现在分词伴随尾句**：严禁在句末习惯性拖带 `, confirming...`、`, reflecting...`、`, demonstrating...`、`, highlighting...`、`, underscoring...`、`, indicating...`（及中文“，从而印证了……”“，这反映了……”“，凸显了……”）。若需表达因果或机制印证，直接另起短句或使用明确谓语动词证明。
4. **禁用机械枚举套路**：除严格按序执行的算法步骤外，严禁在原因分析、结果对比或讨论段连续套用 `First, ... Second, ... Third, ...`（或中文“首先……其次……再次……最后……”）以及通篇 `\textbf{小标题：}` 式的报告体项目列表，改用因果链、对比转折或具体对象主语自然衔接。
5. **禁用空泛营销连接词与高 AI 率词汇**：

| 严禁使用的空泛连接词 / 高 AI 率词 | 推荐的平实学术替代 |
| :--- | :--- |
| `Consequently` / `Remarkably` / `Notably` / `Crucially` / `Importantly` | 无须句首感叹副词则直接删去，或按严格逻辑关系改用 `Therefore` / `In contrast` / `Specifically` |
| `Delve into` / `Explore deeply`（深入探讨） | `Analyze` / `Examine` / `Evaluate`（分析 / 考察 / 评估） |
| `Underscore` / `Highlight` / `Showcase`（凸显 / 彰显） | `Show` / `Indicate` / `Reveal` / 直接陈述定量差值 |
| `Pave the way for` / `Shed light on`（铺平道路 / 提供深刻启示） | 直接指明具体扩展条件或可验证推论，或直接删除空泛拔高尾句 |
| `Harness` / `Leverage`（泛化滥用“赋能 / 充分利用”） | `Use` / `Adopt` / `Incorporate` / `Integrate`（采用 / 引入 / 融合） |
| `With the rapid development of` / `In recent years, ... has attracted increasing attention`（随着……的快速发展） | 删去铺垫，首句直接给出实测瓶颈或核心观点 |
| `Play a pivotal / crucial / vital role`（发挥关键作用） | 写明具体作用对象与机制，如 `bounds the queue length` / `determines the phase sequence` |
| `Seamlessly` / `Groundbreaking` / `Revolutionary` / `Unprecedented`（无缝 / 突破性 / 前所未有） | 直接删去，以定量对比代替评价性修饰 |
| 中文“值得注意的是 / 令人瞩目的是 / 至关重要 / 完美契合” | 直接删去修饰外壳，用主语加实测数值开口直陈 |
| 中文“闭环 / 五步闭环 / 原生闭环” | 改用“流程 / 机制 / 框架 / 协同步骤”（`workflow / mechanism / framework`） |
| 冗余基线定语（“相对两类近两年顶刊强化学习文献基线”） | 首次交代基线定位后，全文（含摘要、引言、实验、结论）一律直呼算法简称（如 `DRL-ALNS 与 Jaya-DQN`） |

6. **具体主语驱动**：少用空洞形式主语（`It is worth noting that...` / `There is a phenomenon that...`），直接以算法、模块、方程、物理指标或图表作主语。
7. **文本级去 AI 腔静态自查**：终审前逐项扫描全文源码，确认**零禁用词表命中**、**零破折号长插入语**（`—...—` / `---` / `——……——`）、**零句末伴随分词尾句**（`, confirming/reflecting/demonstrating/highlighting/underscoring/indicating`）、**零机械 `First/Second/Third` 枚举**及**零非目标学科黑话**。

### 5.2 结构去重与防卫废话清理
1. **引言与相关工作零重复空白**：写作或改稿时对照核查 `Introduction` 与 `Related Work`；引言只点出驱动本研究的核心瓶颈与问题切口，相关工作按维度子节展开具体技术机制对比，**绝不在两节重复叙述同一套“现有研究缺乏 X、忽视了 Y”**。严禁在 `Related Work` 末尾整段复述引言已列出的“三项研究空白”，改用 2–3 句紧凑过渡句衔接方法论（示例：`The above methods either ignore ... or require .... Section III addresses both issues by ....` / `上述方法或忽略……，或依赖……。第 3 节据此构建……。`）。
2. **直接删除无价值预先反驳句（Prebuttal）**：不为常规合理设定做心虚辩护，直接删除“需要指出的是，本文并非旨在……”“尽管本文未考虑……，但这并不影响……”“本着审慎客观的原则……”等无信息增量的防卫废话。
3. **真实局限遵循“一次边界”原则**：
   - 将真实的实验或模型适用范围直接写进命题限定语中，例如：“在 10 组随机种子评估下，`MPC-RL` 将干道平均延误降低 14.6%。”命题一旦有界，立即停止追加免责尾句。
   - 每一项真实的独立局限全篇**仅在其归属层级（方法假设处或局限性小节）完整陈述一次**，严禁在各小节末尾、摘要与表注中反复复读同一免责声明。
   - 改稿处置既有防卫句遵循五分法：保留必要负载边界（`KEEP`）、压紧为句内简洁限定词（`TIGHTEN`）、迁回方法或局限归属节（`RELOCATE`）、直接删除重复制动句与空洞预先反驳（`CUT`）、涉及科学立场变动时交作者确认（`QUERY`）。

### 5.3 合法学术表达保护（防止过度删改损伤逻辑）
删减冗余前必须核查两项依赖：**段落内角色承接**（前提、证据、推断或转折未被截断）与**全稿唯一消费点**（唯一缩写定义、唯一图表/公式正文入口、唯一文献引用未被误删）。保护以下地道学术表达：准确校准证据强度的模态词（`may`, `suggests` / `可能`、`提示`）、有充分证据支撑的直接判断（`demonstrates`, `establishes` / `表明`、`证实`）、聚焦受事对象的功能性被动语态，以及维护概念严谨的**必要核心术语重复**（严禁为追求词藻变换而用近义词替换核心专业术语）。

---

## 6. 学科标准术语规范与自研算法原生范式

### 6.1 严禁用跨领域/系统调度/咨询黑话替代目标学科标准术语
全文从标题、正文、符号表到**矢量插图内嵌文字与图表标签**，一律采用目标学科常规期刊（如交通控制 *TR-C / IEEE TITS / IEEE TCST*、运筹优化 *EJOR / COR*、控制理论 *Automatica / IEEE TAC*、进化计算 *IEEE TEVC*、管理学 *AMR / AMJ / OS / JMS*）的标准学术术语，严禁混入计算机系统、任务调度、信息安全工程或商业咨询俚语：

| 严禁混入的计算机/调度/软件工程黑话 | 目标学科常规期刊标准学术术语（中 / 英） |
| :--- | :--- |
| 防饥饿 / 反饥饿（`starvation prevention`） | 最大红灯时间约束 / 最大等待时间约束（`maximum red time / waiting time constraint`） |
| 死锁（`deadlock`，用于描述交通状态） | 路网拥堵停滞 / 排队溢出锁死（`gridlock / spillback-induced gridlock`） |
| 前置门禁 / 冻结门禁（`pre-flight gate`） | 实验前一致性校验 / 数值验证（`pre-experiment validation / numerical verification`） |
| 零兜底 / Fail-Fast / 验死（`fail-fast`） | 严格硬约束核验 / 可行性校验（`strict constraint checking / feasibility verification`） |
| 缓存指纹 / 防脏读（`cache fingerprint`） | 参数与权重一致性签名（`parameter and weight consistency signature`） |
| 墙钟时间（`wall-clock time`） | 计算时间 / 运行时间（`computation time / runtime`） |
| 烘焙数据（`baked .mat`） | 预处理算例归档（`preprocessed dataset archive`） |
| 展平并行 / 冷启动 / 热态 | 单层任务级多核并行 / 初始化开销 / 稳态运行时间（`task-level parallel execution / initialization overhead / steady-state runtime`） |
| 死维 / 空转 / 偷跑 | 零方差常数特征 / 无改进邻域移动 / 超额函数评价（`zero-variance feature / non-improving move / excess function evaluations`） |
| 程序吞吐（易与交通流指标混淆） | 计算效率 / 仿真加速比（`computational efficiency / simulation speedup`）；交通领域 `throughput` 专指车辆通行量 |
| 槽位 / 填充槽（`padding slot`） | 固定维度相位补零对齐表征（`zero-padded phase representation`） |
| 无幸存者偏差口径（生搬统计俚语） | 计入未完成行程车辆的全量统计口径（`full-vehicle accounting including unfinished trips`） |
| 堆砌系统修饰词（“去中心化异构独立双流架构”） | 分散式独立强化学习架构配各节点独立竞争网络（`decentralized RL with independent dueling networks`） |

针对管理学、组织研究与交叉社科论文，同步禁绝以下 AI 工程、信息安全与商业咨询黑话（排查须覆盖正文与全部插图）：

| 严禁混入的 AI 工程/安全/商业咨询黑话 | 目标学科常规期刊标准学术术语（中 / 英） |
| :--- | :--- |
| 战略护栏 / 风险护栏（`guardrails`） | 边界控制系统 / 制度边界（`boundary control systems / institutional boundaries`） |
| 企业沙盒 / 沙盒试错（`sandbox`） | 受控实验场域 / 隔离试错空间（`protected experimental / trial spaces`） |
| 红队测试（`red-teaming`） | 对抗性风险评估 / 偏见压力测试（`adversarial risk auditing / bias stress-testing`） |
| 工具先行 / 唯技术采购论（`tool-first`） | 技术主导型导入策略（`technology-led adoption`） |
| 泛化“赋能”（动员赋能 / 文化赋能者） | 心理或结构赋权（`empowerment`）/ 能力开发（`capability building`） |
| 错用跨学科或生造权责词（如“重申主权”“直接署权”） | 能动性重申（`reassertion of agency`）/ 直接操作控制权（`direct operational control`） |

### 6.2 自研新算法原生设计范式保护与全文一义一词锁定
1. **自研算法保留原创概念体系**：当论文提出新型启发式、元启发式或智能优化算法时，算法章节、伪代码与机理解析图必须完整保留其原创概念术语，并在首次引入时通过“原生概念 — 数学符号 — 优化定义”对照表给出严格数学形式化定义，严禁将其改写为无辨识度的普通运筹通用算子名；与此同时，应用问题物理建模、对比基线与评价指标严格采用目标应用学科标准术语。
2. **平实直观优先与一义一词锁定**：非纯数理推导场景下，优先用直观工程表述替代生涩统计黑话（如用“跨时段 / `across time periods`”替代“跨期 / `intertemporal`”，用“常态偏低且高峰突出”替代生硬堆砌“右偏异方差”）；全篇锁定唯一中英术语映射对，严禁混用近义词。

---

## 7. 参考文献顺序重排、去重、复引频次控制与学术合规底线

严禁在任何阶段虚构、臆测或编造不存在的文献。参考文献管理与专项核查必须同时满足以下五项规范：

### 7.1 全局按首次出现顺序严格重排编号（IEEE 与顺序编码制）
1. **严格连续递增编号与表格禁抢跑**：从正文 `I. INTRODUCTION`（或中文 `1 引言`）第一处引文开始，按每篇文献在正文中**首次出现的先后顺序**重新编号为 `[1], [2], [3], ...`，确保严格连续递增、无跳号、无倒序。**图表禁抢跑首次引用编号**：综述对比表或框架汇总表仅可引用前文已出场文献，严禁在表格内提前引入后文正文才讨论的新文献导致正文阅读跳号；全语料/全文献编码归属表应置于全部正文引文之后（或附录），确保正文首现顺序严格递增。
2. **正文与 `REFERENCES` 100% 一一对应**：同步重排文末 `REFERENCES` 列表的序号与条目顺序，彻底清除所有未在正文中被引用的悬空条目，以及删减统计检验表/消融段后失去正文锚点的孤立文献（注：仅当目标期刊强制采用 Author–Year 体例时，文末列表按作者姓氏字母排序，同样须清除全部悬空条目）。
3. **IEEE 标准引文书写格式**：英文稿引文方括号前留一空格并紧贴句末标点前（如 `... bottleneck [1].`）；同一处引用多篇文献时严格按升序排列，两篇写为 `[1], [2]`，三篇及以上连续编号写为 `[1]–[3]`，非连续编号写为 `[1], [3], [5]`（IEEE 体例独立加方括号，不写 `[1, 2]`；中文期刊按国标写为 `[1-3]` 或 `[1, 3]`，全篇体例 100% 统一零混排）。

### 7.2 `Related Work` 维度化分节、子节互斥与缺口实查补齐
1. **先定维度与论点槽位，再匹配文献**：`Related Work` 按清晰维度分子节（典型为“应用场景演进”与“核心算法演进”，必要时增设“约束处理/泛化评估”等与核心假设直接相关的维度），每个子节先列出要论证的论点槽位（演进节点、代表机制、共性局限），再为槽位匹配文献。**禁止按手头库存文献拼凑子节结构**。
2. **引言与相关研究分工互斥、子节零重复评述**：`Introduction` 与 `Related Work` 各子节须明确分工、尽量零重叠（不在 `Related Work` 中大面积复述引言已展开的文献）；在 `Related Work` 内部，每篇文献**仅保留在其技术路线最贴合的唯一一个子节**中展开评述，子节间引文交集必须为空（由 `scripts/paper_gate.py` 的 G3-2 自动核查）。
3. **缺口实查补齐（严禁凑数或虚构）**：若某槽位无合适文献或去重后子节单薄，必须通过 OpenAlex / Crossref（可用 `literature-search-openalex` 技能）优先按目标领域顶刊池与近 5 年高被引标准检索真实同行评审文献，核验标题、作者、年份、刊名与 DOI 并确认其内容确实支撑该槽位后引入，同步入库 Zotero（`SKILL.md` 第 1.2 节）；修订说明中列出新增文献及其槽位。**严禁拿旧文献跨子节凑数，更严禁凭空编造文献**；检索无果时如实报告缺口并建议收缩该槽位论点。

### 7.3 跨章节按文献功能控制引用频次（杜绝过度复引）
按文献承担的学术功能严格限制全篇总引用次数，清除无实质信息增量的习惯性重复挂号：

| 文献功能类别 | 允许引用的章节位置 | 全篇引用次数上限 | 明确禁令 |
| :--- | :--- | :--- | :--- |
| **综述类文献** | `Introduction` 或 `Related Work` 开篇处 | **1 次** | 严禁在方法、实验、结果或结论中重复引用同一综述 |
| **数据集 / 基准文献** | 正式介绍数据集出处处（或 `Introduction` 与 `Experimental Setup` 各 1 次） | **1–2 次** | 删去方法节、结果分析与结论中的冗余数据集挂号 |
| **对比基线与沿用方法文献** | `Related Work` 综述脉络时 1 次；`Methodology / Compared Baselines` 交代实现或公式来源时 1 次 | **≤ 2 次** | **`Results`、`Discussion` 与 `Conclusion` 中直接写算法名，不再重复加引用编号** |

- **`Results` 与 `Conclusion` 零引用编号，且单句禁堆砌整表引文**：`Results` 与 `Conclusion` 不出现任何引文编号；`Discussion` 与管理/实践启示段直述构念或方法名，不无谓重复挂号；严禁在引导对比表的单句中将表内数十篇文献一次性重复堆砌挂号。
- **自动化核查**：将文献功能分类写入 `roles.json`（`{"survey": [...], "dataset": [...], "baseline": [...]}`），由 `scripts/paper_gate.py --roles roles.json` 的 G3-3 项核查。

### 7.4 参考文献专项核查与修订的标准交付流程
当对稿件执行参考文献专项核查与修订时，严格按先后两步输出：
1. **先输出《引用核查与重排对照表》**：完整列明（a）`旧编号 → 新编号` 映射（标注已清除的未引悬空条目）；（b）每篇文献全篇出现的章节分布与总次数；（c）本次删去的重复或超频引用位置；（d）`Related Work` 中经检索实查补齐的新文献及其槽位（或检索无果的缺口说明）；（e）Zotero 目标文件夹的新增/移除清单与条目数。
2. **再输出修订后的完整正文引文与重排后的 `REFERENCES` 列表**：确保正文编号与文末列表 100% 匹配，零跳号、零倒序、零虚构。

### 7.5 Zotero 对齐、BibTeX 元数据清洗与学术合规红线（IEEE PSPB / COPE）
- **Zotero 1:1 同步**：正文最终保留的文献与项目 Zotero 目标文件夹保持 1:1 同步（新增入库、冗余清除与条目数终核流程见 `SKILL.md` 第 1.2 节第 3 条）。
- **BibTeX 元数据清洗与刊名归一化门禁**：终审前必须核验 `.bib` 全部条目——统一同一期刊刊名写法（如清除多余定冠词 `The`、统一大小写，防止统计漏算）、修复标题全大写/乱码空格/连字符空格、补齐起止页码并规范电子文章号，避免出版列表出现格式残缺。
- **学术合规底线**：每条引文均须核实被引正式出版原文确有对应观点且条件可比，严禁无引号逐字照搬他人原文语句，借鉴观点必须彻底改写句法并规范标引。

---

## 8. 逐节双语句式模板库（零冗长旁白括号 · 低 AI 率示范）

以下双语骨架严格遵循“零冗长旁白括号、短长句交替、具体主语、统一随机种子表述、参数表化”规范：

### 8.1 Abstract（4–5 句聚焦核心方法与实证发现）
- **英文**：`Coordinating [control object] under [physical bottleneck] remains challenging for [domain]. Existing [paradigm] approaches rely on [idealized assumption] and degrade when [realistic condition] occurs. This paper proposes [Method], which integrates [Core Mechanism 1] with [Core Mechanism 2] to enforce [hard constraint] directly within decision making. Evaluated across [N] random seeds on [Benchmark], [Method] reduces [Primary Metric] by [X]% compared with [Strongest Baseline] while maintaining [Secondary Metric / Boundary].`
- **中文**：`在[物理瓶颈]下协同优化[控制对象]是[领域]的核心难题。现有[主流范式]方法多依赖[理想假设]，在[真实复杂条件]下易出现[具体性能退化]。本文提出[方法名]，通过融合[核心机制 1]与[核心机制 2]在决策环节直接满足[关键硬约束]。在[基准场景]上基于 [N] 组随机种子的评估表明，[方法名]较最优基线[基线名]将[主指标]降低 [X]%，同时保持[次要指标或边界特征]稳定。`

### 8.2 Introduction（瓶颈切入 $\to$ 流派机理局限 $\to$ 核心贡献）
- **瓶颈切入**：`Empirical studies indicate that [X–Y]% of [system loss] stems from [physical bottleneck] [1]. Optimizing [decision variable] under [hard constraints] therefore offers a direct lever to reduce [target metric].` / `实测研究表明，[X–Y]% 的[系统损耗]源于[具体物理瓶颈] [1]。在[硬约束]下优化[决策变量]能够直接降低[目标指标]。`
- **流派共性局限（不与 Related Work 重复堆砌）**：`Mainstream [Family A] controllers [2], [3] regulate [object] through [mechanism]. These formulations perform reliably under stationary demand, yet two structural issues limit their field applicability. Their objective functions omit [Factor 1], and their post-hoc truncation violates [Constraint 2] during peak surges.` / `主流[范式 A]方法 [2], [3] 通过[机制]调节[对象]。这类方法在平稳需求下表现可靠，但在高峰冲击下受制于两项结构局限：目标函数忽略了[因素 1]，且事后截断操作易违背[约束 2]。`
- **贡献收束（只列核心方法与关键实证发现）**：`To address these limitations, this study makes three contributions: 1) formulating [Model/Problem] to capture [mechanism]; 2) designing [Algorithm/Module] with guaranteed [theoretical/feasibility property]; and 3) demonstrating consistent gains across [Benchmark] under [N] random seeds.` / `针对上述局限，本文的主要贡献如下：1）构建计及[机理]的[数学模型]；2）设计具备[可行性或收敛性质]的[核心算法/模块]；3）在[基准集]上通过 [N] 组随机种子评估验证了方法的有效性并厘清了其适用边界。`

### 8.3 Methodology（纯通用符号依赖链）
- **形式化建模**：`We model the [domain task] as a constrained [MDP / optimization problem]. Table I lists the primary notation.` / `本文将[领域任务]建模为带约束的[数学框架]。表 1 汇总了核心数学符号与物理量纲。`
- **子模块三句式（缺陷 $\to$ 公式 $\to$ 机理作用）**：`Standard [representation] captures [A] but ignores [B]. We introduce [Module] in Eq. (3) to couple [variable 1] with [variable 2]. This coupling bounds [error/violation] within the feasible set defined by Eq. (4).` / `常规[表征]刻画了[A]，但未计入[B]。为此，式 (3) 引入[模块]将[变量 1]与[变量 2]耦合。该机制将决策动作严格约束在式 (4) 定义的可行域内。`

### 8.4 Experiments & Results（参数表化 $\to$ 定量主表 $\to$ 退化机理与开销）
- **实验环境、参数表指引与统一预算**：`All simulations run on [Simulator vX] with an [CPU/GPU model] processor. Model hyperparameters and network parameters are summarized in Table II. Every method shares an identical budget of [MaxFEs / episodes] and is evaluated across [N] random seeds.` / `全部仿真基于 [仿真器及版本] 在 [CPU/GPU 型号] 平台上运行。模型超参数与场景参数汇总于表 2。所有对比方法共享一致的[评价预算/训练轮数]，并统一在 [N] 组随机种子下评估。`
- **主表定量解读**：`Table III compares the control performance across all benchmark networks. [Method A] achieves the lowest average delay of [24.6 ± 1.2 s], outperforming [Method B] by [15.4]% with Wilcoxon signed-rank $p = 0.002$. Differences between [Method A] and [Method C] on [Secondary Metric] remain statistically indistinguishable with $p = 0.34$.` / `表 3 对比了各方法在基准路网上的控制性能。[方法 A] 取得了最低的 [24.6 ± 1.2 s] 平均延误，较 [方法 B] 降低 [15.4]%，配对 Wilcoxon 符号秩检验满足 $p = 0.002$。[方法 A] 与 [方法 C] 在[次要指标]上的差异则无统计显著性，$p$ 值为 $0.34$。`
- **动态轨迹与异常诊断**：`Fig. 4(a) plots the queue trajectories smoothed over a [W]-step moving window under a representative run. [Baseline] diverges after [t = 1800 s] at upstream intersections because its greedy phase retention blocks cross-street discharge.` / `图 4(a) 给出了代表性运行下经 [W] 步滑动平均平滑的排队演化轨迹。[基线] 在 [1800 s] 后于上游交叉口出现排队发散，原因在于其贪婪延绿策略阻塞了相交进口道的排空。`
- **在线计算开销**：`Table IV reports the online computation time. [Method] requires [1.8 ms] per decision step, consuming less than [0.04]% of the [5 s] control interval.` / `表 4 给出了在线计算时间统计。[方法] 单步决策耗时为 [1.8 ms]，不足 [5 s] 控制周期的 [0.04]%。`

---

## 9. 双轴审查、跨节一致性与交付前 10 项终审核查清单

### 9.1 双轴终审流程（对标相关领域高质量与顶刊审稿标准）
实质性改稿或全稿终审依次执行四步核查：
1. **证据完整性与正式版原文核查**：确认所有定量主张、统计符号、对比条件与文献出处均具备实测数据或**正式发表版原文**依据，不沿用早期工作论文口径，不靠修辞掩盖证据缺口。
2. **方法与统计透明核查（参考相关领域、相似写作思路的高质量期刊标准全面审查并修复）**：审查研究设计与样本/语料构建的透明可复核性——披露检索式、截止时间与反引文滞后分年度归一化筛选规则；纯方法论指南文献与实质研究语料分离计数；逐项验算全部样本/期刊/分组加总严丝合缝；非穷尽或精选小样本分布严禁外推推断全学科零产出。
3. **科学忠实度与理论重构轴（对标相关领域顶刊审稿标准重构）**：核对对象名称、数值精度、物理量纲、因果与模态力度及正负结果平衡；审查理论与论证内核——确立单一核心元理论或方法论主轴防止概念拼贴与本体论冲突，确保研究范围承诺与核心框架/命题兑现前后一致，核心命题或假设须具备可证伪的权变或边界条件，彻底清除规范性同义反复与循环论证。
4. **论证与体裁轴（Argument & Genre）**：核对标题极简度、章节去重、参数表化、括号白名单、图文语种一致、短长句节奏、无黑话（含插图内嵌文字）与一次边界收敛度。

### 9.2 交付前 10 项终审核查清单（LaTeX / Word / PDF 通用）
1. **编译零告警与体例零混杂**：`0 Error / 0 Warning / 0 Overfull \hbox`（Word 交付以第 10 节 Final Gate 全部 PASS 为准）；全篇锁定单一期刊体例，标题层级编号、引文格式、图表前缀、图文语种与中英标点零混排；英文 IEEE 稿优先原生 `pdflatex` + `flushend` 平衡末页双栏，中文国标 `gbt7714-numerical.bst` 正确配对 `natbib`/`gbt7714` 并加载 `xurl`。
2. **论文题目精炼达标**：题目简明直接、无空洞套壳，字数落在**中文 `12–28` 字、英文 `≤ 20` 词**区间。
3. **图题与表题极简 + 图文一致**：图题/表题主标题为**中文 `≤ 18` 字、英文 `≤ 15` 词**，括号仅限 `(a)/(b)` 与物理单位（种子数、滑动窗口、方法年份均已移出标题；常规 `均值 ± 标准差` 与粗体最优无需冗余表注）；多子图按 IEEE 体例在主标题后紧跟 `(a) ...; (b) ...`，标号与图内角标 100% 一致；图、表、公式、正文的算法名、状态维度名、指标单位、聚合公式与软更新方向完全一致（第 1.3 节第 3 条），图面无裁切或遮挡；单栏或审稿稿件须在 `REFERENCES` 前插入 `\clearpage` 或 `\FloatBarrier`，严禁末尾图表浮动越过参考文献页。
4. **全文括号合乎白名单**：括号仅用于公式编号 `(1)`、首次且后文实际使用的缩写定义、物理单位、子图标号 `(a)`–`(d)`、结果分析中的定量数据说明（增减幅度、对比数值、标准差/检验值）及 Author–Year 引文；无冗长旁白括号、防卫免责括号或章节/图表标题说明括号。
5. **核心创新聚焦、实证边界与实验去流水账**：正文结构与结论与已确认的《章节逻辑骨架 + 实证结论边界清单》一致，结论同时写清优势条件与弱项；摘要、引言痛点、创新点与结论仅围绕核心方法设计与关键科学/实证发现展开，未将仿真器常规配置或数据清洗口径拔高为贡献；随机实验统一表述为“在 $N$ 组随机种子下评估”，零具体种子编号范围与啰嗦算例措辞。
6. **证据、符号与引文严格闭环**：正文中每个统计量或检验指标（如 $p_{\mathrm{adj}}$）均有明确定义与对应图表数据支撑；已删检验表对应的孤立符号、悬空结论及专属参考文献已联动清理干净。
7. **参数表化与方法解耦**：方法节仅含通用数学符号，零具体实验参数；算法超参数与实验设置已整理为分组三线表，正文仅 3–4 句平台与公平性说明；主表仅含支撑核心假设的指标且每项配齐 `Gap (%)`。
8. **去 AI 腔与自然句式节奏**：引言与相关工作未重复同一套“研究空白”，`Related Work` 末尾为 2–3 句过渡句；每段首句亮出核心观点；全文无破折号长插入语（`—...—` / `——……——`）、无高频现在分词伴随尾句（`, confirming...` / `, reflecting...`）、无机械 `First/Second/Third` 套路、无第 5.1 节禁用词表所列空泛连接词与营销词（含 `With the rapid development of` / `play a pivotal role` / `seamlessly` / `groundbreaking`），短长句自然交替。
9. **去防卫废话与一次边界**：无实质论证价值的防御性预先反驳句已直接删除；每项真实局限仅在归属层级陈述一次，且正文零“当前版本 / CSV 复算 / 脚本调试”等过程残留。
10. **学科标准术语、引用与实证归属准确**：全文（含矢量插图内嵌文字）采用目标学科常规期刊标准术语，零计算机系统、任务调度、信息安全或商业咨询黑话（第 6.1 节）；引文顺序（无表格抢跑）、引言与相关研究去重叠、按功能控频、BibTeX 刊名归一化清洗与 Zotero 1:1 全部通过（第 7 节与第 10 节 G3/G4），`Related Work` 缺口均已实查补齐、零虚构；所引文献数据已核对正式发表版原文，软硬件环境与计算时间归属准确。

---

## 10. 交付硬门禁（Final Gate：IEEE / Elsevier Author–Year / Word 通用）

交付 `.docx` / `.pdf` 前必须全部通过以下四项门禁；任一 FAIL 即禁止交付，修复后全量重跑。统一入口：

```powershell
python -B scripts/paper_gate.py paper.docx --cite-style ieee --roles roles.json --render gate_render --dpi 200 --zotero-count <N> --report docs/final_gate_report.md
# Elsevier Author-Year 稿件（或用户显式声明免逐页视觉检查时附加 --skip-visual）：
python -B scripts/paper_gate.py paper.docx --cite-style author-year --skip-visual --zotero-count <N> --report docs/final_gate_report.md
```

| 门禁 | 自动化程度 | 通过标准 |
|---|---|---|
| **G1 静态扫描** | 脚本全自动 | 零模板残留（占位提示语、`XX` 占位、空白作者栏、默认页眉页脚）；零原始 LaTeX 文本泄漏（`$k$`、`\alpha`、`x_{t}`）；**全文档零反斜杠泄漏**（拦截 `.bbl` 未解包 `\bibinfo`、`tabular` 嵌套 `@{}` 列声明残留、`vs.\ ` 等）；**表格透明无底纹校验（`SHD_COUNT = 0`）**；英文稿零中文字符混入与零未转换原始 `--`；IEEE 体例零方括号前漏空格（`word[1]`）；英文题目与摘要无数学符号、OMML 公式与引文编号 |
| **G2 渲染视觉核查** | 脚本导出 + 逐页读图（可按用户明示放行） | 默认**必须以本地 Microsoft Word 导出的 PDF 为准**（严禁用 LibreOffice 或网页 `.docx` 预览判定），转逐页 PNG（≥ 200 DPI）检测缺字方框 `□`/乱码与页末异常留白，并**逐页查看 PNG** 确认公式截断、正体算子、字距与跨栏排版；仅当用户显式指令“不用过视觉检查”时方可启用 `--skip-visual` 放行渲染核查，此时仍强制通过 G1/G3/G4 与 `.docx` ZIP/OMML 完整性检查 |
| **G3 引文与参考文献核查** | 脚本全自动（双体例适配） | **`--cite-style ieee`**：① 首现连续递增并与 `REFERENCES` 1:1；② `Related Work` 子节引文互斥；③ 按功能控频（综述 1 次、数据集 ≤ 2 次、基线 ≤ 2 次、`Results/Conclusion` 零引用编号）；④ 标点在方括号外、升序独立方括号与 `[1]–[3]` 合并。<br>**`--cite-style author-year`**：① 识别 `(Author, Year)` / `Author (Year)` 引文并与 `References` 字母序条目核对覆盖完整性（零悬空、零未引）；② 零引用章节（`Conclusion` 等）无引文；③ 综述对比表所涉文献须先经原文核对对象数量、不确定性类型与作者自述算法名 |
| **G4 Zotero 1:1** | 脚本比对条目数 | 按 `SKILL.md` 第 1.2 节第 3 条完成增删同步后，以 `get_collection_items` 实测条目数传入 `--zotero-count`，须与 `REFERENCES` 条目数严格相等 |

- **LaTeX → Word 无 Pandoc 原生转换防错要点**：通过 `python-docx + latex2mathml + MML2OMML.XSL` 构建原生 Word 时，必须采用**括号深度平衡解析器**解包 `.bbl`（`\bibinfo{field}{val}`、`\DOIprefix\doi{...}`）与 `tabular` 列声明（含 `@{}`、`>{...}p{...}`），并在合并 `\multirow` 跨至末行时显式保留粗底边框；章节标题须同步执行连字符（`--` → `–`）与宏清洗。
- **脚本识别边界**：章节按 Word 标题样式、IEEE 编号（`I.` / `A.`）、Elsevier 编号（`1.` / `1.1.`）或中文编号（`1` / `1.1`）识别；图表内引文按文档流位置计入；章节命名不含 `Results / Conclusion` 时用 `--zero-cite-pattern` 指定。
- **报告归档**：`docs/final_gate_report.md` 保留脚本输出、引文章节分布表与 G2 核查记录（或用户明示放行记录），作为可交付标记。

---

## 11. 交付后复盘与规范持续迭代闭环

每次完成论文撰写、实质性改稿或审稿回复交付后，执行以下复盘沉淀闭环，推动规范文档持续演进：

1. **输出分点复盘明细表**：汇总本次任务暴露出的共性或新发问题，按以下四列结构化呈现：
   - **出现的问题**：具体缺陷类型、定位及触发原因（如体例混杂、表格抢跑引文、黑话渗入插图、口径偏差等）；
   - **用户的要求**：用户在本轮交互中明确提出的质量标准、取舍偏好或边界约束；
   - **应该的改法**：经实测验证有效的标准修订方案、工具/宏包配对或核查手段；
   - **拟沉淀条款与落位**：提炼为可复用的通用规则，并标明拟写入 `SKILL.md` 与 `references/paper_style.md` 的具体章节位置。
2. **确认后持续更新文档**：将复盘明细表与拟增量更新清单提交用户审阅；**仅在用户明确同意并圈定保留项后**，再对 `SKILL.md` 与 `references/paper_style.md` 执行外科手术式增量更新，严禁未经确认擅自改动既有规范或引入未授权条目。
