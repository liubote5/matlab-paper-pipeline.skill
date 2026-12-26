# 工程实证论文写作、学术改稿与质量审查规范（`/matlab-paper`）

本规范用于 `matlab-paper-pipeline` 流水线的第 7 阶段（`paper`），适用于 IEEE、Elsevier、ACM 及中文核心期刊在交通、运筹、控制、能源、智能优化与数据科学领域的实证论文起草、结构重构、改稿润色、去 AI 腔与投稿前终审。

---

## 1. 核心工作流、创新聚焦与证据闭环

### 1.1 双步工作流：中文逻辑定稿 $\to$ 确认后 1:1 转英文成稿
1. **阶段一（中文逻辑稿）**：按英文学术论文论证结构先行产出完整中文稿，敲定章节骨架、公式衔接与定量结论。
2. **阶段二（英文成稿）**：待用户确认中文稿逻辑与数据准确后，按 1:1 段落与句群对应关系输出地道英文稿，保留目标载体原始排版结构（LaTeX 宏/标签/公式或 Word 样式）。
3. **跨语种写作三项基石**：
   - **主题句前置**：每段首句直接给出核心判断或证据结论，随后 2–4 句展开机理、对比或推导，删去“随着社会经济快速发展……”等空泛铺垫。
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
1. **严格事实保真与因果边界**：仅使用实测或经核验的数据、公式与文献；观察、推断与工程含义严格分层，不将相关性、共现性或模型拟合直接升格为物理因果；重大科学主张强弱调整须经作者确认，且绝不向读者泄露工作区内部排查、旧版筛选或代码调试历史。
2. **杜绝孤立符号与删表联动清理铁律**：
   - 正文中出现的每一个数学变量、统计量或检验指标（例如多重比较校正显著性水平 $p_{\mathrm{adj}}$、秩统计量、效应量、辅助评价指标）**必须在正文或表注中有明确定义，且在正文图表中有直接对应的数据支撑**。
   - **删表联动清理**：在改稿删减某张统计检验表、消融子表或辅助实验后，必须立即检索全稿，将**正文中残留的该指标孤立符号（如已无对应检验表的 $p_{\mathrm{adj}}$）、悬空的显著性描述，以及仅为该已删检验或模块引入的参考文献一并彻底清理**，严禁留存孤立符号或悬空引文。

---

## 2. 标题极简化、章节职责、参数表化与体例零混杂

### 2.1 论文题目与各章节职责规范

| 章节 | 核心科学职责 | 写作与改稿硬性要求 |
| :--- | :--- | :--- |
| **Title** | 极简锁定核心对象与方法 | **简短直接，删去冗余限定词与修饰堆砌**（如删去“面向……场景的”“基于……与……融合的”“A Novel ... Approach Based on ... for ... under ...”）；严格控制在**中文 `12–20` 字、英文 `6–10` 词** |
| **Abstract** | 最小科学模型压缩 | 4–6 句紧凑闭环“核心瓶颈 $\to$ 方法机制 $\to$ 关键定量结果 $\to$ 核心结论与真实边界”；只聚焦核心方法与实证发现，不写入仿真器常规配置或清洗细节，结尾不加空泛“重要意义”套话 |
| **Introduction & Related Work** | 导引真实动机与流派辨析 | 按主题归纳现有方法共性机理局限，忌逐篇罗列流水账；**引言与相关工作严禁重复同一套“研究空白”**：引言聚焦现实瓶颈、核心挑战与本文贡献，相关工作聚焦各技术流派的机制演进与差异对比 |
| **Methodology** | 建立纯符号可检验依赖链 | 按“问题形式化与约束 $\to$ 核心模型与方法 $\to$ 对比基线与复杂度/评价准则”组织；**严格去参数化**，仅使用通用数学符号，严禁混入具体样本数、超参数取值或硬件环境 |
| **Experiments & Results** | 结构化呈现可追溯证据 | **参数表化**：超参数与仿真设置统一收纳为紧凑结构化表格，严禁在正文堆砌纯文字参数墙；随机实验统一写“在 $N$ 组随机种子下评估”；结果按证据逻辑（主结论、消融对照、分布与退化诊断、开销）组织，客观保留中性与负面结果 |
| **Discussion** | 机制归因与同条件对照 | 聚焦跨图表机制辨析、同口径文献对照与适用边界，仅引用 1–2 个关键支撑数值，严禁逐行复述整张结果表 |
| **Conclusion** | 收束核心发现与下一步检验 | 凝练核心方法贡献与关键实证发现（不照抄摘要），严禁引入正文未出现的新指标、新数据或把底层实现拔高为贡献；局限性紧扣真实边界并对应具体后续检验方向 |

- **论文题目极简化对照示例**：
  - ❌ 堆砌冗长（31 字 / 17 词）：`面向城市过饱和干道交通信号控制场景的基于双端可行掩码与分层经验回放的深度强化学习方法研究` / `A Novel Decentralized Deep Reinforcement Learning Framework Based on Feasible Phase Masking and Stratified Replay for Urban Signal Control`
  - ✅ 简短直接（16 字 / 8 词）：`基于可行相位强化学习的城市干道信号控制` / `Feasible-Phase Reinforcement Learning for Arterial Traffic Signal Control`

### 2.2 方法与实验解耦及参数表化规范
1. **`Methodology` 仅留通用数学符号**：如状态维数 $d$、预测时域 $H$、节点集合 $\mathcal{I}$、批大小 $B$、权重系数 $\alpha$；绝不出现 `lr = 1e-3`、`60` 回合或具体路网规模。
2. **`Experimental Setup` 参数强制表化**：
   - 算法超参数、物理模型常数与仿真环境配置**优先整理为紧凑三线表**（列明参数符号、含义、取值及单位）。
   - **严禁纯文字参数墙**：严禁在正文连续罗列“学习率设为 $10^{-3}$，折扣因子设为 $0.99$，批大小设为 $64$，回放池容量设为 $5\times 10^4$，目标网更新系数设为 $0.005$……”。正文仅点明决定对比公平性的 1–2 项核心协议（例如全部方法共享相同的函数评价预算并在 $N$ 组随机种子下评估），其余参数统一以“核心超参数与仿真配置汇总于表 1”（`Hyperparameters and simulation settings are listed in Table I`）引导查表。

### 2.3 目标期刊体例速查矩阵与体例零混杂铁律
全篇必须从下表锁定**唯一目标体例**，实现引文格式、章节编号、图表前缀、子图标号与中英标点 **100% 零混杂**：

| 格式维度 | IEEE Transactions（TCST / TITS / TEVC） | Elsevier 期刊（TR-C / EJOR / COR） | ACM / ML 顶会（KDD / ICML / NeurIPS） | 中文核心期刊 / 学位与课程论文 |
| :--- | :--- | :--- | :--- | :--- |
| **版面栏数** | 双栏 | 单栏 | KDD/ICML 双栏；NeurIPS 单栏 | 单栏或按刊双栏 |
| **引文体例** | 方括号顺序编号 `[1], [2]` | `(Author, Year)` 或按刊方括号编号 | KDD/NeurIPS `[1]`；ICML `(Author, Year)` | 方括号顺序编号 `[1]` |
| **摘要后要件** | `Index Terms` | `Keywords`（4–6 词） | `KEYWORDS` | 中文关键词（4–6 词） |
| **图题与表题前缀** | `Fig. 1.`（图下）；`TABLE I`（表上） | `Fig. 1.`（图下）；`Table 1`（表上） | `Figure 1:`（图下）；`Table 1:`（表上/按会） | `图 1`（图下）；`表 1`（表上） |
| **章节标题层级** | `I. INTRODUCTION` $\to$ `A. Module` $\to$ `1) Detail:` | `1. Introduction` $\to$ `1.1. Module` $\to$ `1.1.1. Detail` | `1 Introduction` $\to$ `1.1 Module` $\to$ `1.1.1 Detail.` | `1 引言` $\to$ `1.1 子模块` $\to$ `1）细项：` |

### 2.4 章节各级标题极简命名准则
- **一级标题（L1）**：英文 `1–3` 词、中文 `2–6` 字的标准功能名词（如 `Introduction`, `Problem Formulation`, `Methodology`, `Experiments`, `Conclusion`），严禁塞入具体路网名或算法缩写串。
- **二级标题（L2）**：英文 `2–5` 词、中文 `4–10` 字的模块名词短语（如 `Experimental Setup`, `Overall Performance`, `Ablation Analysis`, `Computational Overhead`）。
- **三级标题（L3）**：紧凑名词短语，删去冗余冠词与介词套壳（用 `Overall Performance` 替代 `The Performance Comparison of Proposed Methods and Baselines`）。
- **零括号与零营销词**：各级章节标题一律采用客观名词短语，不写完整动词句，不加主观修饰词，不附加说明性括号。

---

## 3. 全文括号严格克制规范

正文括号泛滥是破坏学术阅读节奏与暴露生成式痕迹的首要诱因。全文执行严格的**括号白名单制度**。

### 3.1 括号白名单（全文仅允许以下硬规范括号）
1. **公式编号与公式引用**：如 `(1)`、`Eq. (1)`、`式 (1)`；
2. **首次出现的标准缩写定义**：如 `model predictive control (MPC)`、`模型预测控制（MPC）`（首次定义后全文直接使用缩写，严禁重复括注）；
3. **表头与坐标轴标签中的物理单位**：如表头 `Average Delay (s)`、`平均延误 (s)`、坐标轴 `Travel Distance (km)`；
4. **多子图编号**：图内、图题及正文引用中的 `(a)`–`(d)`，如 `Fig. 3(a)`、`图 3(a)`；
5. **期刊强制引文格式**：仅当目标期刊强制采用 Author–Year 体例时允许文献引用圆括号 `(Author, Year)`；IEEE 与中文顺序编码制一律采用方括号 `[1]`。

### 3.2 严禁正文解释性括号（自然融入主句改写对照）
除上述白名单外，**严禁在正文叙述中使用圆括号塞入对比数值、增减幅度、均值与标准差、显著性检验值、场景参数、图表指代或补充旁白**。上述信息必须作为主语、宾语、同位语或状语自然融入主句叙述：

| 常见违规解释性括号类型 | ❌ 违规写法（括号打断阅读节奏） | ✅ 规范写法（自然融入主句叙述） |
| :--- | :--- | :--- |
| **对比数值与增减幅度** | 所提方法显著降低了路网延误（由 48.2 s 降至 39.5 s，降幅达 18.0%）。 | 所提方法将路网平均延误由 48.2 s 降至 39.5 s，较基线降低 18.0%。 |
| **标准差与统计检验量** | `MPC-RL` 取得了最高通行量（`1842 ± 26 veh/h`, `p < 0.01`）。 | `MPC-RL` 的通行量达到 `1842 ± 26 veh/h`，在显著性水平 $p < 0.01$ 下优于全部对比基线。 |
| **场景参数与实验条件** | 在高峰需求场景（输入流量 `3600 veh/h`，控制步长 `5 s`）下开展对比。 | 实验在输入流量 `3600 veh/h`、控制步长 `5 s` 的高峰需求场景下开展对比。 |
| **图表交叉引用** | 过饱和条件下基线排队长度迅速发散（见图 4(a) 和表 2）。 | 图 4(a) 与表 2 的结果表明，过饱和条件下基线方法的排队长度迅速发散。 |
| **英文定量对比句** | Method A outperforms Method B (`24.3 ± 1.1 s` vs. `29.8 ± 1.6 s`, `-18.5%`, `p = 0.004`). | Method A reduces average delay by 18.5% from `29.8 ± 1.6 s` under Method B to `24.3 ± 1.1 s` with $p = 0.004$. |

---

## 4. 图题、表题极简化与 IEEE 多子图规范

### 4.1 图题与表题极简化（零说明性括号）
1. **一眼看懂核心内容**：正文图题（`\caption`）、表题及图内标题必须简明直陈核心比较对象或物理量，**严禁在图题与表题中添加任何说明性括号**。
2. **说明性口径全部移出标题**：随机种子组数、滑动平均窗口宽度、粗体/下划线最优说明、对比方法发表年份或出处、误差棒定义、统计检验符号等**一律移出图题与表题**，按职责归入实验正文叙述或极简表注（Table Footnote）。
   - ❌ 违规表题：`TABLE II: Performance Comparison Across Benchmark Networks (10 Random Seeds, Mean ± Std, Bold Indicates Best)`
   - ✅ 规范表题：`TABLE II: Performance Comparison Across Benchmark Networks` / `表 2 基准路网控制性能对比`
     - 对应极简表注：`Note: Values represent mean ± standard deviation across 10 random seeds; boldface denotes the best result per column.` / `注：表中数据为 10 组随机种子下的均值 ± 标准差，粗体表示各列最优值。`
   - ❌ 违规单图图题：`Fig. 3. Training reward curves on the grid network (20-episode moving average, compared with KDD 2024 baseline).`
   - ✅ 规范单图图题：`Fig. 3. Training convergence curves on the grid network.` / `图 3 网格路网训练收敛曲线`（滑动窗口在正文引用处自然说明：`Fig. 3 plots the training reward trajectories smoothed with a 20-episode moving window.` / `图 3 给出了经 20 回合滑动平均平滑后的训练奖励轨迹。`）

### 4.2 多子图 IEEE 体例规范（标号与图内完全一致）
1. **紧跟极简主标题列出子图**：多子图图题严格按 IEEE 体例，在极简主标题后紧接列出 `(a) ...; (b) ...` 子图核心内容，不附加冗余括号解释，不在图题中提前下实验结论。
2. **标号格式 100% 对齐**：图题中的子图标号 `(a)`, `(b)`, `(c)`, `(d)` 必须与 MATLAB 图内绘制的子图角标以及正文中的子图引用（如 `Fig. 4(a)`、`图 4(a)`）在括号样式与字母大小写上完全一致，严禁出现图内标 `(a)` 而图题写 `Panel A` 或 `面板 a` 的体例混杂。
   - ✅ 英文标准多子图图题：`Fig. 4. Traffic dynamics under peak demand: (a) average queue length; (b) intersection throughput; (c) phase switching rate.`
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
| 中文“值得注意的是 / 令人瞩目的是 / 至关重要 / 完美契合” | 直接删去修饰外壳，用主语加实测数值开口直陈 |

6. **具体主语驱动**：少用空洞形式主语（`It is worth noting that...` / `There is a phenomenon that...`），直接以算法、模块、方程、物理指标或图表作主语。

### 5.2 结构去重与防卫废话清理
1. **引言与相关工作零重复空白**：写作或改稿时对照核查 `Introduction` 与 `Related Work`；引言只点出驱动本研究的核心瓶颈与问题切口，相关工作按方法流派展开具体技术机制对比，**绝不在两节重复叙述同一套“现有研究缺乏 X、忽视了 Y”**。
2. **直接删除无价值预先反驳句（Prebuttal）**：不为常规合理设定做心虚辩护，直接删除“需要指出的是，本文并非旨在……”“尽管本文未考虑……，但这并不影响……”“本着审慎客观的原则……”等无信息增量的防卫废话。
3. **真实局限遵循“一次边界”原则**：
   - 将真实的实验或模型适用范围直接写进命题限定语中，例如：“在 10 组随机种子评估下，`MPC-RL` 将干道平均延误降低 14.6%。”命题一旦有界，立即停止追加免责尾句。
   - 每一项真实的独立局限全篇**仅在其归属层级（方法假设处或局限性小节）完整陈述一次**，严禁在各小节末尾、摘要与表注中反复复读同一免责声明。
   - 改稿处置既有防卫句遵循五分法：保留必要负载边界（`KEEP`）、压紧为句内简洁限定词（`TIGHTEN`）、迁回方法或局限归属节（`RELOCATE`）、直接删除重复制动句与空洞预先反驳（`CUT`）、涉及科学立场变动时交作者确认（`QUERY`）。

### 5.3 合法学术表达保护（防止过度删改损伤逻辑）
删减冗余前必须核查两项依赖：**段落内角色承接**（前提、证据、推断或转折未被截断）与**全稿唯一消费点**（唯一缩写定义、唯一图表/公式正文入口、唯一文献引用未被误删）。保护以下地道学术表达：准确校准证据强度的模态词（`may`, `suggests` / `可能`、`提示`）、有充分证据支撑的直接判断（`demonstrates`, `establishes` / `表明`、`证实`）、聚焦受事对象的功能性被动语态，以及维护概念严谨的**必要核心术语重复**（严禁为追求词藻变换而用近义词替换核心专业术语）。

---

## 6. 学科标准术语规范与自研算法原生范式

### 6.1 严禁用计算机/系统调度黑话替代目标学科标准术语
全文从标题、正文、符号表到图表标签，一律采用目标学科常规期刊（如交通控制 *TR-C / IEEE TITS / IEEE TCST*、运筹优化 *EJOR / COR*、控制理论 *Automatica / IEEE TAC*、进化计算 *IEEE TEVC*）的标准学术术语，严禁混入计算机系统、操作系统调度或软件工程俚语：

| 严禁混入的计算机/调度/软件工程黑话 | 目标学科常规期刊标准学术术语（中 / 英） |
| :--- | :--- |
| 防饥饿 / 反饥饿（`starvation prevention`） | 最大红灯时间约束 / 最大等待时间约束（`maximum red time / waiting time constraint`） |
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

### 6.2 自研新算法原生设计范式保护与全文一义一词锁定
1. **自研算法保留原创概念体系**：当论文提出新型启发式、元启发式或智能优化算法时，算法章节、伪代码与机理解析图必须完整保留其原创概念术语，并在首次引入时通过“原生概念 — 数学符号 — 优化定义”对照表给出严格数学形式化定义，严禁将其改写为无辨识度的普通运筹通用算子名；与此同时，应用问题物理建模、对比基线与评价指标严格采用目标应用学科标准术语。
2. **平实直观优先与一义一词锁定**：非纯数理推导场景下，优先用直观工程表述替代生涩统计黑话（如用“跨时段 / `across time periods`”替代“跨期 / `intertemporal`”，用“常态偏低且高峰突出”替代生硬堆砌“右偏异方差”）；全篇锁定唯一中英术语映射对，严禁混用近义词。

---

## 7. 参考文献顺序重排、去重、复引频次控制与学术合规底线

严禁在任何阶段虚构、臆测或编造不存在的文献。参考文献管理与专项核查必须同时满足以下五项规范：

### 7.1 全局按首次出现顺序严格重排编号（IEEE 与顺序编码制）
1. **严格连续递增编号**：从正文 `I. INTRODUCTION`（或中文 `1 引言`）第一处引文开始，按每篇文献在正文中**首次出现的先后顺序**重新编号为 `[1], [2], [3], ...`，确保严格连续递增、无跳号、无倒序。**图表内的引文按该图表在正文中首次被引用的位置计入全局顺序**。
2. **正文与 `REFERENCES` 100% 一一对应**：同步重排文末 `REFERENCES` 列表的序号与条目顺序，彻底清除所有未在正文中被引用的悬空条目，以及删减统计检验表/消融段后失去正文锚点的孤立文献（注：仅当目标期刊强制采用 Author–Year 体例时，文末列表按作者姓氏字母排序，同样须清除全部悬空条目）。
3. **IEEE 标准引文书写格式**：英文稿引文方括号前留一空格并紧贴句末标点前（如 `... bottleneck [1].`）；同一处引用多篇文献时严格按升序排列，两篇写为 `[1], [2]`，三篇及以上连续编号写为 `[1]–[3]`，非连续编号写为 `[1], [3], [5]`（IEEE 体例独立加方括号，不写 `[1, 2]`；中文期刊按国标写为 `[1-3]` 或 `[1, 3]`，全篇体例 100% 统一零混排）。

### 7.2 `Related Work` 内部子节去重（一文一子节 + 缺口显式提示）
1. **跨子节零重复评述**：逐一核查 `Related Work` 下设的所有小节，消除同一篇文献在多个子节中反复出现、重复介绍的现象；每篇文献**仅保留在其技术路线最贴合的唯一一个子节**中展开评述。
2. **单薄子节缺口提示（严禁凑数或虚构）**：若某子节在删除跨子节重复引文后文献支撑不足、论述单薄，必须在修订说明或核查表中**明确指出该子节缺少文献的具体位置与建议补充的文献主题方向**，供作者补充真实文献（或经作者授权检索实查学术数据库核验后引入），**严禁拿旧文献跨子节凑数，更严禁凭空编造新文献**。

### 7.3 跨章节按文献功能控制引用频次（杜绝过度复引）
按文献承担的学术功能严格限制全篇总引用次数，清除无实质信息增量的习惯性重复挂号：

| 文献功能类别 | 允许引用的章节位置 | 全篇引用次数上限 | 明确禁令 |
| :--- | :--- | :--- | :--- |
| **综述类文献** | `Introduction` 或 `Related Work` 开篇处 | **1 次** | 严禁在方法、实验、结果或结论中重复引用同一综述 |
| **数据集 / 基准文献** | 正式介绍数据集出处处（或 `Introduction` 与 `Experimental Setup` 各 1 次） | **1–2 次** | 删去方法节、结果分析与结论中的冗余数据集挂号 |
| **对比基线与沿用方法文献** | `Related Work` 综述脉络时 1 次；`Methodology / Compared Baselines` 交代实现或公式来源时 1 次 | **≤ 2 次** | **`Results`、`Discussion` 与 `Conclusion` 中直接写算法名，不再重复加引用编号** |

### 7.4 参考文献专项核查与修订的标准交付流程
当对稿件执行参考文献专项核查与修订时，严格按先后两步输出：
1. **先输出《引用核查与重排对照表》**：完整列明（a）`旧编号 → 新编号` 映射（标注已清除的未引悬空条目）；（b）每篇文献全篇出现的章节分布与总次数；（c）本次删去的重复或超频引用位置；（d）`Related Work` 中因去重而需补充真实新文献的子节位置与主题方向提示。
2. **再输出修订后的完整正文引文与重排后的 `REFERENCES` 列表**：确保正文编号与文末列表 100% 匹配，零跳号、零倒序、零虚构。

### 7.5 Zotero 对齐与学术合规红线（IEEE PSPB / COPE）
- 正文最终保留的文献与项目 Zotero 目标文件夹保持 1:1 同步；每条引文均须核实被引原文确有对应观点且实验条件可比，严禁无引号逐字照搬他人原文语句，借鉴观点必须彻底改写句法并规范标引。

---

## 8. 逐节双语句式模板库（零解释性括号 · 低 AI 率示范）

以下双语骨架严格遵循“零解释性括号、短长句交替、具体主语、统一随机种子表述、参数表化”规范：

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
- **主表定量解读（零解释性括号）**：`Table III compares the control performance across all benchmark networks. [Method A] achieves the lowest average delay of [24.6 ± 1.2 s], outperforming [Method B] by [15.4]% with Wilcoxon signed-rank $p = 0.002$. Differences between [Method A] and [Method C] on [Secondary Metric] remain statistically indistinguishable with $p = 0.34$.` / `表 3 对比了各方法在基准路网上的控制性能。[方法 A] 取得了最低的 [24.6 ± 1.2 s] 平均延误，较 [方法 B] 降低 [15.4]%，配对 Wilcoxon 符号秩检验满足 $p = 0.002$。[方法 A] 与 [方法 C] 在[次要指标]上的差异则无统计显著性，$p$ 值为 $0.34$。`
- **动态轨迹与异常诊断**：`Fig. 4(a) plots the queue trajectories smoothed over a [W]-step moving window under a representative run. [Baseline] diverges after [t = 1800 s] at upstream intersections because its greedy phase retention blocks cross-street discharge.` / `图 4(a) 给出了代表性运行下经 [W] 步滑动平均平滑的排队演化轨迹。[基线] 在 [1800 s] 后于上游交叉口出现排队发散，原因在于其贪婪延绿策略阻塞了相交进口道的排空。`
- **在线计算开销**：`Table IV reports the online computation time. [Method] requires [1.8 ms] per decision step, consuming less than [0.04]% of the [5 s] control interval.` / `表 4 给出了在线计算时间统计。[方法] 单步决策耗时为 [1.8 ms]，不足 [5 s] 控制周期的 [0.04]%。`

---

## 9. 双轴审查、跨节一致性与交付前 10 项终审核查清单

### 9.1 双轴终审流程
实质性改稿或全稿终审依次执行三步核查：
1. **证据完整性核查**：确认所有定量主张、统计符号、对比条件与文献出处均具备实测数据或原文依据，不靠修辞掩盖证据缺口。
2. **科学忠实度轴（Scientific Fidelity）**：核对对象名称、数值精度、物理量纲、因果与模态力度、正负结果平衡是否 100% 忠于原始实验。
3. **论证与体裁轴（Argument & Genre）**：核对标题极简度、章节去重、参数表化、括号白名单执行度、短长句节奏与一次边界收敛度。

### 9.2 交付前 10 项终审核查清单（LaTeX / Word / PDF 通用）
1. **编译零告警与体例零混杂**：`0 Error / 0 Warning / 0 Overfull \hbox`；全篇锁定单一期刊体例，标题层级编号、引文格式、图表前缀与中英标点零混排。
2. **论文题目极简达标**：题目简短直接，已删去冗余限定词与修饰堆砌，字数严格落在**中文 `12–20` 字、英文 `6–10` 词**区间。
3. **图题与表题零说明性括号 + IEEE 多子图一致**：图内标题、正文图题与表题一眼看懂核心内容且**无任何说明性括号**（种子数、滑动窗口、粗体说明、方法年份均已移入正文或极简表注）；多子图按 IEEE 体例在主标题后紧跟 `(a) ...; (b) ...`，标号与图内角标 100% 一致，图面无裁切或遮挡。
4. **全文括号严格合乎白名单**：正文括号仅用于公式编号 `(1)`、首次缩写定义、表头/坐标轴物理单位及子图标号 `(a)`–`(d)`（及 Author–Year 期刊引文）；正文对比数值、增减幅度、标准差、检验值与场景参数已全部自然融入主句叙述。
5. **核心创新聚焦与实验去流水账**：摘要、引言痛点、创新点与结论仅围绕核心方法设计与关键科学/实证发现展开，未将仿真器常规配置或数据清洗口径拔高为贡献；随机实验统一表述为“在 $N$ 组随机种子下评估”，零具体种子编号范围与啰嗦算例措辞。
6. **证据、符号与引文严格闭环**：正文中每个统计量或检验指标（如 $p_{\mathrm{adj}}$）均有明确定义与对应图表数据支撑；已删检验表对应的孤立符号、悬空结论及专属参考文献已联动清理干净。
7. **参数表化与方法解耦**：方法节仅含通用数学符号，零具体实验参数；算法超参数与实验设置已整理为紧凑结构化表格，正文无大段纯文字参数墙。
8. **去 AI 腔与自然句式节奏**：引言与相关工作未重复同一套“研究空白”；全文无破折号长插入语（`—...—` / `——……——`）、无高频现在分词伴随尾句（`, confirming...` / `, reflecting...`）、无机械 `First/Second/Third` 套路、无 `Consequently / Remarkably / Notably / Delve into / Underscore` 等空泛连接词与营销词，短长句自然交替。
9. **去防卫废话与一次边界**：无实质论证价值的防御性预先反驳句已直接删除；每项真实局限仅在归属层级陈述一次，且正文零“当前版本 / CSV 复算 / 脚本调试”等过程残留。
10. **学科标准术语、引用顺序频次与实证归属准确**：全文采用目标学科常规期刊标准术语，零计算机系统或任务调度黑话；引文按正文首次出现顺序严格连续递增 `[1], [2], ...`（无跳号、无倒序、无悬空、零虚构，格式合乎 `[1].` / `[1], [2]` / `[1]–[3]`），`Related Work` 各子节无重复文献，综述（`1` 次）、数据集（`1–2` 次）与基线（`≤ 2` 次，`Results/Conclusion` 不重复挂号）频次全部达标且与 Zotero 目录 1:1 对齐；软硬件环境与计算时间归属准确。
