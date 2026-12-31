# 工程实证与算法类论文写作、结构骨架与表达规范（`/matlab-paper`）

本规范用于 `matlab-paper-pipeline` 第 7 阶段（`paper`）的**起草、结构重构、润色改稿、去 AI 腔与中英互译**，适用于 IEEE、Elsevier、ACM 及中文核心期刊。参考文献审计、双轴终审、10 项清单与交付终审校验（Final Verification）见 [paper_gate.md](./paper_gate.md)。

---

## 1. 核心工作流、创新聚焦与证据一致性

### 1.1 三阶段工作流：骨架与边界确认 $\to$ 中文逻辑定稿 $\to$ 1:1 英文成稿
0. **阶段零（动笔与大改前 `/grill-me` 确认，禁倒推凑逻辑）**：先自查代码、数据与文献事实，再通过 `/grill-me` 逐轮对齐未决项并输出两份确认材料（若本阶段改动与 `design` / `code` / `visualize` 已确认决定冲突，必须立即启动跨阶段冲突 `/grill-me` 裁决）：
   - **标杆范文对齐与逐段风格校准（必选，用户提供或 AI 检索确认）**：动笔或大改前，必须由用户提供或由 AI 经真实学术数据库检索推荐 1–2 篇近 5 年同领域、同目标期刊标杆范文（列明标题、刊物、年份、DOI 与结构特点），经用户确认后作为章节节奏、图表风格与术语体例的参照；须先做正负样本筛查（显式剔除即便是顶刊/顶会但充斥宣称式 AI 腔的反面样本），完成“如何下判断 / 使用限定词 / 一句话交代前提与例外 / 长句保留与双判断拆分 / 术语统一”五维原句剖析并锁定全文唯一专业术语词典。执行样本校准写作时遵循以下协议：**参考用户或同领域样本，观察其如何下判断、使用限定词、在一句话里交代前提和例外；保留适合学术的长句，一句话有两层独立判断时就拆开；少写排比、避免同义反复，全文统一使用已有专业术语，样本仅用于校准表达习惯；按小节逐段投喂，一段一段生成，贴近样本与用户的写作风格**（严禁复制范文原句或混入范文无关内容）。
   - **章节逻辑骨架**：各章节与子节标题、递进式引言主线、每段一句话核心论点、每个论点对应的图表/公式/文献支撑（`Related Work` 按 [paper_gate.md](./paper_gate.md) §1.2 先定维度与论点单元再匹配文献）。
   - **实证结论边界清单**：逐条列出拟写结论、支撑数据（表图编号与数值）、优势成立条件、客观边界与弱项（如某场景无显著差异、计算时间更长）；同时确认符号表/参数表版式、中英交付形态及是否需要 G2 逐页视觉读图。未确认前不写正文，结论只能从实测数据得出，严禁脱离数据拔高。
1. **阶段一（中文逻辑稿）**：按第 2 节英文学术论文骨架先行产出完整中文稿，敲定逻辑推进、公式衔接与定量结论。
2. **阶段二（英文成稿）**：待用户确认中文稿逻辑与数据准确后，按 1:1 段落与句群对应关系输出地道英文稿，保留目标载体原始排版结构（LaTeX 宏/标签/公式或 Word 样式）。
3. **跨语种写作三项基石**：
   - **主题句前置**：每段首句直接给出核心判断或实验发现，随后 2–4 句展开机理、对比或推导，删去“随着社会经济快速发展……” / `With the rapid development of ...` 等空泛铺垫。
   - **具体主语配客观动词，短长句自然交替**：以具体算法名、物理变量、模块或图表作主语，配合客观定量动词（`reduces`, `bounds`, `converges`, `stabilizes`, `exceeds`；中文“降低”“约束”“收敛至”“稳定在”“超过”）；拆解多层“的”字长定语链，简短定位句与机制对比复合句自然交替。
   - **事实与数据立论**：禁用“突破性”“完美解决”“显著卓越”等主观营销修饰，一切主张均落脚于实测数据、数学推导与公平对照。

### 1.2 核心创新聚焦与实验规范化表述
1. **学术贡献与工程保障严格分层**：
   - **摘要、引言痛点、贡献清单与结论**只围绕**核心方法/机理设计**与**关键科学/实证发现**展开。
   - 仿真器常规参数配置、底层数据清洗或全量统计口径、多核并行加速、缓存一致性校验、常规可行性断言等工程保障细节，进入论文后**不得反复强调，更严禁包装为核心学术贡献**；若属复现必需，仅在实验设置节用一句平实陈述交代。
2. **实验表述规范化表述与基线直呼简称**：
   - 严禁出现 `Seeds 101–110`、`seed = 42`、`Seed 104` 等内部种子编号；禁用“示例”“测试例子”“$N$ 份独立扰动文件”等啰嗦措辞。
   - 多次随机重复实验统一表述为**“在 $N$ 组随机种子下评估”**（`evaluated across $N$ random seeds` / `averaged over $N$ random seeds`）；单次动态曲线统一表述为“代表性运行下的演化轨迹”（`trajectories under a representative run`）。
   - 对比基线首次交代定位后，全文一律直呼简称（如 `DRL-ALNS`、`CoSLight`），严禁反复堆砌“相对近两年顶刊强化学习文献基线”等冗余定语；同硬件等时长对照统一称“相同计算时间”（`equal computation time`）。

### 1.3 事实保真与证据与符号一致性
1. **严格事实保真与因果边界**：仅使用实测或经核验的数据、公式与文献；凡引用正式发表期刊论文，其定量结论、统计口径与数值必须核对**正式出版版原文或官方摘要**，严禁沿用早期预印本/工作论文口径或二手转述；观察、推断与工程含义严格分层，绝不向读者泄露工作区排查或调试历史。
2. **统计显著性检验非必做，但须声明与数据一致**：
   - 常规对比汇报均值、标准差与 `Gap (%)` 即可，不强制做统计显著性检验（是否在实验与论文中执行须在 `design` 阶段经 `/grill-me` 前置锁定）；**但必须“做则给数据，不做则不写声明”**。
   - 若文中写入了显著性检验方法声明或统计符号（如 $p_{\mathrm{adj}}$、秩统计量），必须在正文或图表中有直接对应的数据支撑；若未开展或删去了检验表，须联动清理方法节检验声明、正文残留符号、结果节悬空结论及专属参考文献。
3. **图、表、公式、正文符号防冲突与无歧义口径统一**：
   - 同一对象在图内标签、表头、公式与正文中必须使用完全一致的算法名（含大小写与连字符）、状态维度名、指标名与物理单位（如统一 `veh/TLS`）、聚合公式与参数更新方向（如目标网络软更新 $\theta^{-} \leftarrow \tau\theta + (1-\tau)\theta^{-}$）。
   - **全局符号防冲突**：不确定性/模糊数体系全篇锁定单一记号（如采用三角模糊数 $(L, M, U)$ 时，线性化大常数强制避让 $M$ 改用 $B$）；表达悲观边界统一用“悲观 / 乐观 / 最可能”或直接带 $L/M/U$，严禁混用“悲观上界 / 悲观下界”等歧义称谓；正文、伪代码与原理图一律直接引用公式编号，严禁残留代码内部约束标签（如 `C1–C9`）。

---

## 2. 工程实证与算法类论文 9 章节标准逻辑骨架与写法

### 2.0 论文题目（Title）
- **要求**：简明直接锁定核心对象、场景与方法，删去冗余修饰外壳（如“……的研究”“A Novel Study on ...”）；控制在**中文 `12–28` 字、英文 `≤ 20` 词**。
- **示例**：✅ `Traffic Signal Control at Multiple Intersections in Urban Heterogeneous Road Networks via Independent D3QN-PER`（14 词） / `Feasible-Phase Reinforcement Learning for Arterial Traffic Signal Control`（8 词）。

---

### 2.1 Abstract（摘要）
- **骨架**：`Setting → Gap → Method → Result → (Boundary/Implication)`
- **写法（4–6 句，150–250 词）**：
  1. **Setting（1 句）**：直接点明研究对象与核心物理/计算瓶颈，不铺垫宏观背景。
  2. **Gap（1 句）**：指出主流范式的结构性假设及其在真实场景下的退化表现。
  3. **Method（1–2 句）**：给出所提方法名称与 2–3 个核心机制，说明其如何直接针对上述缺口。
  4. **Result（1–2 句）**：交代测试基准、对比范围、随机种子/协议与最具代表性的定量结果（主指标 + 稳定性/泛化表现）。
  5. **Boundary（可选，半句）**：在结果句中自然交代成立条件（如“在 1.3× 过饱和下取得最低延误”）。
- **禁令**：IEEE 英文题目与摘要不放数学符号、公式与引文编号（如 $k$、$\alpha$、`[1]` 一律改文字表述）；不写仿真器配置、数据清洗等工程细节；不堆砌自研算法隐喻步骤串；结尾不加空泛拔高句。
- **双语示范**：
  - *EN*: `Coordinating [control object] under [physical bottleneck] remains challenging for [domain]. Existing [paradigm] approaches rely on [idealized assumption] and degrade when [realistic condition] occurs. This paper proposes [Method], which integrates [Mechanism 1] with [Mechanism 2] to enforce [hard constraint] directly within decision making. Evaluated across [N] random seeds on [Benchmark], [Method] reduces [Primary Metric] by [X]% compared with [Strongest Baseline] while maintaining [Secondary Metric / Boundary].`
  - *ZH*: `在[物理瓶颈]下协同优化[控制对象]是[领域]的核心难题。现有[主流范式]方法多依赖[理想假设]，在[真实复杂条件]下易出现[性能退化]。本文提出[方法名]，融合[机制 1]与[机制 2]在决策环节直接满足[硬约束]。在[基准场景]上基于 [N] 组随机种子的评估表明，[方法名]较[最优基线]将[主指标]降低 [X]%，并在[边界条件]下保持稳定。`

---

### 2.2 Introduction（引言）
采用 CARS（Create a Research Space）模型的工程实证变体。
- **骨架**：`Hook/Setting → Current Landscape → Specific Gaps → Proposed Solution → Contributions → (Roadmap)`
- **逐段写法（4–6 段）**：
  1. **Hook / Setting（第 1 段）**：用实测数据或物理事实切入问题的重要性与直接优化切入点（如“交叉口延误占城市通勤时间的 12%–55% [1]”）。
  2. **Current Landscape（第 2 段）**：按演进脉络用 3–5 句高度概括现有主流范式（如规则 $\to$ 模型优化 $\to$ 学习方法），点出各范式的宏观短板，引出本文所属技术路线。
  3. **Specific Gaps（第 3 段）**：提炼 2–3 个具体、可验证的研究缺口（如“对称网格假设”“对比协议不统一”“分布外鲁棒性未验证”）。每个缺口必须对应后文方法或实验中的具体设计。
  4. **Proposed Solution & Contributions（第 4–5 段）**：一句话总述本文在什么基准上提出什么方法，随后用 3 条编号列表收束贡献（通常对应：**模型/架构设计 + 公平对照协议/机理分析 + 关键实证发现**）。
  5. **Roadmap（末段，可选）**：2–3 句交代后续章节安排（IEEE 长文常保留，顶会短文可省略）。
- **禁令**：不在引言逐篇罗列文献（留给 Related Work）；不把工程实现（并行、缓存、清洗）拔高为学术贡献。
- **双语示范**：
  - *Hook*: `Empirical studies indicate that [X–Y]% of [system loss] stems from [physical bottleneck] [1]. Optimizing [decision variable] under [hard constraints] therefore offers a direct lever to reduce [target metric].`
  - *Contributions*: `To address these limitations, this study makes three contributions: 1) formulating [Model/Problem] to capture [mechanism]; 2) designing [Algorithm/Module] with guaranteed [property]; and 3) demonstrating consistent gains across [Benchmark] under [N] random seeds.`

---

### 2.3 Related Work（相关研究）
- **骨架**：`Dimension 1 (Sub-topic A → Limitation) → Dimension 2 (Sub-topic B → Limitation) → Positioning Transition`
- **逐段写法**：
  1. **按正交维度分 2–3 个子节**：例如按“应用问题/场景演进”与“核心算法/机理演进”切分；每个子节内部按**演进逻辑或技术路线分类**组织（如“早期单点 $\to$ 耦合优化 $\to$ 异构扩展”），先定论点单元，再填对应代表文献。
  2. **评述句式**：`机制概括 + 适用条件/结构局限`（如“方法 A 通过 X 解决了 Y，但在 Z 条件下受限于 W”），避免“A 做了……，B 做了……”的流水账。
  3. **Positioning Transition（末尾 2–3 句）**：一句话收束现有路线的共性权衡，一句话引出本文切入点并过渡到下一节（如 `The above methods either ignore ... or require .... Section III addresses both issues by ....`）。
  4. **综述对比表入表前强制逐篇核验 PDF 正文**：若 `Related Work` 含文献对比表，每篇拟入表文献在填表前必须逐篇核验**正式发表 PDF 正文**（载具/实体类型、数量、架次/访问模式、异构性、物理/能耗模型、不确定性类型、单/多目标与作者自述算法名）并留存核对回执，严禁仅凭摘要、二手转述或记忆填写表内字段（核查细则见 [paper_gate.md](./paper_gate.md) §1.5）。
- **禁令**：各子节文献**完全互斥**（同一篇不跨子节重复评述），与引言分工尽量零重叠；末尾不整段复述引言已列出的“三项研究空白”；不按手头库存文献硬凑子节，缺口须按 [paper_gate.md](./paper_gate.md) §1.2 实查补齐。

---

### 2.4 Background / Preliminaries（背景 / 预备知识，可选）
仅当问题涉及特定领域物理规则（如交通相位与冲突矩阵、电力潮流、特定 MDP/博弈定义）或后续公式依赖的基础数学工具时单列；简单课题可直接并入 `Problem Formulation` 的第一小节。
- **骨架**：`Domain Mechanism → Standard Mathematical Objects → Conventions`
- **写法**：
  1. **Domain Mechanism**：用客观平实的语言解释物理对象、运行规则与关键术语（常配一张示意图，如标准交叉口相位图）。
  2. **Mathematical Objects**：给出标准符号、集合与既有定理/定义（属于领域公知内容，不混入本文创新）。
  3. **Conventions**：声明全文统一的评价口径或假设约定。
- **禁令**：不在此节做文献综述，也不提前展开本文算法细节。

---

### 2.5 Problem Formulation（问题建模）
- **骨架**：`System Representation → Dynamics/State Transition → Hard Constraints → Objective & Metrics`
- **写法**：
  1. **System Representation**：定义系统拓扑、节点/集合、决策变量及其维度（如 $\mathcal{G}, \mathcal{I}, \Phi_i$），配合第 3.1 节规范的符号表。
  2. **Dynamics**：写出离散/连续状态转移方程与动作执行规则（如切相黄灯规则）。
  3. **Hard Constraints**：以编号公式显式给出所有物理安全与可行域约束（如可行动作集 $\mathcal{A}_{\mathrm{legal}, i}(k)$），明确所有对比方法共享该约束集。
  4. **Objective & Metrics**：定义优化目标函数与评价指标公式（含相对差距 `Gap (%)` 等）。
- **禁令与数学建模规范**：
  - 决策变量、路径/调度结构与实验/算法超参数保持**纯符号化**（不混入 `360 steps`、`MaxFEs`、`lr = 1e-3` 等实验取值）；但**仅在单一物理公式中出现的物理常数或经验系数**，允许在首次出现的公式下方通过 `where ...` 就地写明物理含义与具体物理值及单位，以瘦身全局符号表（跨多条公式使用的集合、索引与核心参数仍纳入符号表）。
  - 严格按数学建模规范逐条核验：每条约束补齐显式全称量词（`\forall`）与定义域；排查全局符号冲突与未定义事件记号（如避让已占用的高程符号 $z$、模糊数中值 $M$，禁用未提前界定的 `Nec{A}` 改写为具体模糊变量不等式）；核对严格/非严格不等式（`<` 与 `\le`）及退化边界与代码严格一致，确保 MTZ/大 $B$ 常数上界紧致无不可行漏洞；所有写入公式的硬约束必须在代码中真实激活；未经用户明确要求不擅自插入形式化 `Proposition` / `Remark` / `Theorem` 环境（见第 4.2 节）。

---

### 2.6 Methodology（方法论）
- **骨架**：`Architecture Overview → Core Modules (Defect → Formula → Role) → Training/Optimization Loop → Compared Baselines`
- **写法**：
  1. **Architecture Overview（第 1 段 + 总框图）**：先给 1 段全局数据流（输入 $\to$ 核心模块 $\to$ 输出 $\to$ 更新流程），配整体架构图。
  2. **Core Modules（分子节，每节遵循“三句式”）**：
     - **Defect（1 句）**：常规做法在此环节的缺陷（如线性归一化在高峰期饱和）；
     - **Formula（核心）**：给出本文模块的数学定义与编号公式；
     - **Role（1–2 句）**：说明该机制带来的结构性质（如无需跨路口补零、保证自举阶段约束一致）。
  3. **Optimization / Algorithm Loop**：给出损失函数、参数更新规则（必要时配伪代码框）与复杂度/收敛性简析。
  4. **自研启发式 / 元启发式算法节写法（“原型故事 $\to$ 数学映射”）**：
     - 开篇设 **Algorithmic Inspiration（原型故事）** 小节（类似遗传算法或蚁群算法的自然/领域启发叙事），先用通俗直观、贴近生活或专业直觉的原型场景讲清算法核心协同与寻优思路，再在后续小节逐项建立到数学优化对象、状态评价与迭代公式的严格映射；
     - **避免重复堆砌词典表**：四端统一概念词典已在 `design` 阶段锁定；若论文正文叙述与框架原理图已清晰建立一一对应关系，**不得再单列冗余的概念映射词典表**重复铺陈；
     - **避免非核心修复流水账**：篇幅聚焦核心搜索与领域算子机理，常规构造解码或非核心可行性修补过程用一句平实陈述概括即可，严禁展开冗长修复流水账。
  5. **Compared Baselines（若不在实验节交代）**：按范式简述各对比基线的核心机制与对齐条件（保证与实验协议一致）。
- **禁令**：同 Problem Formulation，不写具体超参数数值（如 `lr = 1e-3`）和硬件环境；图、公式、正文符号与更新方向严格一致。
- **双语示范（子模块三句式）**：
  - *EN*: `Standard [representation] captures [A] but ignores [B]. We introduce [Module] in (3) to couple [variable 1] with [variable 2]. This coupling bounds [error/violation] within the feasible set defined by (4).`
  - *ZH*: `常规[表征]刻画了[A]，但未计入[B]。为此，式 (3) 引入[模块]将[变量 1]与[变量 2]耦合。该机制将决策动作严格约束在式 (4) 定义的可行域内。`

---

### 2.7 Experiments & Results（实验与结果）
- **骨架**：`Setup (Benchmark + Scenarios + Protocol + Hyperparameter Table) → Convergence/Sanity → Main Results → Generalization / Ablation → Mechanism Diagnosis & Overhead`
- **逐节写法**：
  1. **Experimental Setup**：
     - **Benchmark & Scenarios**：交代真实基准拓扑统计（配图/表）与多场景测试协议（基准 + OOD 扰动）。
     - **Protocol & Hyperparameters**：正文 3–4 句交代软硬件平台、统一预算、统一约束/奖励与随机种子数；全部超参数收进结构化三线表（见第 3.1 节）。
  2. **Main Results（主对比表解读）**：
     - **主题句先行**：每段首句直接给核心排序或对比结论；
     - **分层展开**：先跨范式对比（学习 vs. 非学习），再同范式对比（本文 vs. 强基线），最后指出弱项或无差异项；
     - **数据自然嵌入**：给出核心指标均值、标准差与 `Gap (%)`（若已前置锁定显著性检验，附对应 $p$ 值）。
  3. **Generalization / Ablation / Sensitivity**：按“假设 $\to$ 证据 $\to$ 机理归因”组织；不只报数字，必须解释**为什么某方法在 OOD 下退化而本文稳定**。
  4. **Computational Overhead（可选但推荐）**：给出单步在线决策耗时与控制周期的占比，证明实时可行性。
- **禁令**：`Results` 节不重复挂引文编号（直接写算法名）；不逐行朗读表格所有数字；不隐藏中性/负面结果；不写内部种子号（如 `seed 42`）。
- **双语示范**：
  - *Setup*: `All simulations run on [Simulator vX] with an [CPU/GPU model] processor. Model hyperparameters and scenario settings are summarized in Table II. Every method shares an identical budget of [MaxFEs / episodes] and is evaluated across [N] random seeds.`
  - *Main Results*: `Table III compares the control performance across all benchmark networks. [Method A] achieves the lowest average delay of [24.6 ± 1.2 s], outperforming [Method B] by [15.4]% (or with adjusted $p = ...$ if significance testing is enabled). On [Secondary Metric], [Method A] trails [Method C] by [2.6]%.`
  - *Overhead*: `Table IV reports the online computation time. [Method] requires [1.8 ms] per decision step, consuming less than [0.04]% of the [5 s] control interval.`

---

### 2.8 Discussion（讨论，可单列或融入 Results 末段）
- **骨架**：`Mechanism Attribution → Trade-offs & Boundary Conditions → Cross-Study Context`
- **写法**：
  1. **Mechanism Attribution**：跨多张图表串联因果机理（如将收敛曲线、方差分布与 OOD 退化联系起来解释）。
  2. **Trade-offs & Boundaries**：明确指出方法在哪些指标/场景下占优、在哪些条件下不如显式协同或模型方法，给出工程选型边界。
  3. **Cross-Study Context**：在同口径下与已有文献结论对照，说明一致性或分歧来源。
- **禁令**：不复述结果表全部数字（仅引用 1–2 个关键支撑数）；不做超出实测数据的因果外推；讨论构念/方法时直呼其名，不无谓重复标注引文编号。

---

### 2.9 Conclusion（结论）
- **骨架**：`Recap → Key Findings (2–3 items) → Limitations & Future Work`
- **逐段写法（2–3 段）**：
  1. **Recap（第 1 段，1–2 句）**：概括本文解决的问题、提出的方法及评估范围。
  2. **Key Findings（第 2 段，3–4 句）**：凝练最重要的 2–3 项实证发现（按主场景 $\to$ 泛化/机理排序），用新措辞收束，**不照抄摘要**，不堆砌琐碎数字或表号细节。
  3. **Limitations & Future Work（第 3 段，2–4 句）**：如实点出 1–2 个实质局限（如单种子训练、特定指标仍有差距、路网规模或假设边界），并一一对应给出具体可检验的后续方向。
- **禁令**：`Conclusion` 零引用编号；不引入正文未出现的新数据、新指标或新概念；不把底层工程实现拔高为贡献；不写空洞展望（如“将推动智慧城市高质量发展”）；整体语言平实有分寸，与摘要和正文观点一致。
- *注（非工程实证/管理综述变体）*：若为综述或管理类论文，第 2 段可调整为“研究对象、核心问题、成因要点与对策方向”收束，同样遵守零引用、不复述具体表号细节与真实边界约束。

---

### 2.10 附：跨章节防重复分工对照表

| 易混淆章节对 | 前者职责 | 后者职责 |
| :--- | :--- | :--- |
| **Abstract vs. Conclusion** | 独立成篇的“最小信息压缩”（含背景、缺口、方法、关键定量数字） | 面向已读完全文读者的“核心发现收束 + 真实局限与下一步” |
| **Introduction vs. Related Work** | 宏观痛点 $\to$ 2–3 个驱动本文的**具体缺口** $\to$ 本文贡献 | 按维度拆解各技术流派的**具体机制与局限** $\to$ 2–3 句过渡句 |
| **Background vs. Problem Formulation** | 领域公知物理规则与基础概念 | 本文具体的数学建模、约束集合与评价指标公式 |
| **Methodology vs. Experimental Setup** | 纯通用符号的算法机理与公式 | 具体路网参数、分组超参数表、预算与随机种子协议 |
| **Results vs. Discussion** | 客观呈现“发生了什么”（定量对比、曲线趋势、胜负分布） | 解释“为什么发生”以及“在什么边界下成立/失效” |

---

## 3. 表格、图题、括号白名单与期刊体例零混杂

### 3.1 符号表、参数表与全稿透明纯黑三线表规范
1. **符号表（`Notation`）单符号独立占行与单公式常数就地瘦身**：每个跨公式核心数学符号独立占据一个单元格并紧跟其物理含义与单位（`Symbol | Physical definition | Unit`），禁止将多个无直接对称关系的符号挤在同一单元格内；仅允许高度对称的同类方向符号合并同一行（如爬升/巡航/下降速度 $v_{\mathrm{up}}^u, v_{\mathrm{cr}}^u, v_{\mathrm{dn}}^u$）。仅在单一物理公式中出现的物理常数可在首次出现公式下方就地写明含义与物理值及单位，不必收入全局符号表以防止符号表过度膨胀。
2. **参数表化与 8 列双栏紧凑模板**：算法超参数、物理模型常数与实验设置默认整理为分组三线表，严禁正文堆砌大段纯文字参数罗列。参数较多时采用 **8 列左右双栏纵向合并分组结构**（`Group | Parameter | Symbol | Value | Group | Parameter | Symbol | Value`），首列与第 5 列纵向合并，将 2–3 页细长表压成 1 页紧凑表。
3. **全稿透明底色 + 纯黑三线表（LaTeX 与 Word 通用）**：全稿所有表格（含符号表、概念映射表、参数表、主对比表、消融表及算法框）一律**透明底色**（零单元格底纹填充，`SHD_COUNT = 0`）+ **纯黑三线表**（顶线 `1.5 pt`、表头下线 `0.75 pt`、底线 `1.5 pt`，分组线纯黑 `0.5 pt`，零竖线/网格线/灰线）。Word 导出中若纵向合并单元格（`\multirow`）跨越至末行，必须显式为末行合并格保留 `1.5 pt` 纯黑底边框，防止底线断裂。

### 3.2 图题、表题极简化与 IEEE 多子图规范
1. **长度上限与括号限定**：正文图题（`\caption`）与表题主标题控制在**中文 `≤ 18` 字、英文 `≤ 15` 词**（不含多子图列举）；MATLAB 图内标题另行限定为英文 `2–5` 词。图题与表题中**括号仅限两类**：子图编号 `(a)/(b)` 与物理单位（如 `(veh/TLS)`、`(%)`）；随机种子数、滑动平均窗口、方法出处年份等说明性括号一律移出标题。
2. **常规统计表免补冗余表注**：正文已交代随机种子组数时，常规 `均值 ± 标准差` 与粗体标最优结果表无需强制附加表注；仅当含非常规符号、显著性星号或特殊上下界定义时加一行极简表注。图题与表注严禁复述实验结论或塞入防卫声明。
3. **IEEE 多子图对齐**：在极简主标题后紧跟列出 `: (a) ...; (b) ...`，标号 `(a)`–`(d)` 必须与图内角标及正文引用（如 `Fig. 4(a)`）100% 一致，严禁图内写 `a` 或 `Panel A` 而图题写 `(a)`。

### 3.3 全文括号白名单
- **允许的 6 类括号**：① 公式编号与引用 `(1)`、`Eq. (1)`；② 首次且后文实际使用的标准缩写定义（严禁重复括注或定义未使用缩写）；③ 表头、坐标轴及图题/表题中的物理单位；④ 多子图编号 `(a)`–`(d)`；⑤ **结果分析中的定量数据说明括号**（如 `(-32.4%)`、`(13.48 s vs. 12.07 s)`、标准差明细或 `(p = 0.004)`）；⑥ Author–Year 期刊强制引文括号 `(Author, Year)`。
- **严禁**：引言、相关工作、方法与讨论中的冗长解释性旁白括号、冗余免责括号、定义后未使用的未使用缩写括号，以及各级章节标题括号（如 `D. Baseline Scenario (S0) Comparison` $\to$ `D. Baseline Scenario Performance Comparison`）。

### 3.4 目标期刊体例速查矩阵与章节标题极简命名
全篇锁定唯一目标体例，实现引文格式、章节编号、图表前缀、图文语种与中英标点 **100% 零混杂**：

| 格式维度 | IEEE Transactions（TCST / TITS / TEVC） | Elsevier 期刊（TR-C / EJOR / COR） | ACM / ML 顶会（KDD / ICML / NeurIPS） | 中文核心 / 学位论文 |
| :--- | :--- | :--- | :--- | :--- |
| **版面栏数** | 双栏 | 单栏 | KDD/ICML 双栏；NeurIPS 单栏 | 单栏或按刊双栏 |
| **引文体例** | 方括号顺序编号 `[1], [2]` | `(Author, Year)` 或按刊编号 | KDD/NeurIPS `[1]`；ICML `(Author, Year)` | 方括号顺序编号 `[1]` |
| **摘要后要件** | `Index Terms—` | `Keywords`（4–6 词） | `KEYWORDS` | 中文关键词（4–6 词） |
| **图题与表题前缀** | `Fig. 1.`（图下）；`TABLE I`（表上） | `Fig. 1.`（图下）；`Table 1`（表上） | `Figure 1:`（图下）；`Table 1:`（表上） | `图 1`（图下）；`表 1`（表上） |
| **章节标题层级** | `I. INTRODUCTION` $\to$ `A. Module` $\to$ `1) Detail:` | `1. Introduction` $\to$ `1.1. Module` $\to$ `1.1.1. Detail` | `1 Introduction` $\to$ `1.1 Module` $\to$ `1.1.1 Detail.` | `1 引言` $\to$ `1.1 子模块` $\to$ `1）细项：` |

- **图文语种 100% 一致**：插图内嵌文字（坐标轴、图例、节点标签）须与成稿正文语种一致。
- **LaTeX 编译与宏包配对规范**：英文 IEEE 双栏稿优先原生 `pdflatex` + `flushend`（平衡末页双栏）；`IEEEtran.bst` 配 `cite`，中文国标 `gbt7714-numerical.bst` 必须配 `natbib`（`[numbers,sort&compress]`）或 `gbt7714`（禁混配 `cite`）；含长 DOI 须加载 `xurl`；单栏或审稿稿件在 `REFERENCES` 前插入 `\clearpage` 或 `\FloatBarrier` 防止末尾图表越过参考文献页。
- **各级标题极简命名**：L1 英文 `1–3` 词 / 中文 `2–6` 字；L2 英文 `2–5` 词 / 中文 `4–10` 字；L3 紧凑名词短语；一律零动词句、零营销词、零括号。

---

## 4. 去 AI 腔、去冗余与自然学术表达

改稿遵循 **“章节职责去重 $\to$ 段落逻辑推进 $\to$ 证据推断衔接 $\to$ 句式自然度打磨”** 四步顺序。

### 4.1 自然学术句式六项强制准则与禁用词表
1. **短长句自然交替、单句双判断必拆与去排比/同义反复**：避免全段均为 20–25 词等长复合句；用 8–14 词英文（12–22 字中文）短句切入或收束，与机制对比复合句交替排布。保留适合学术表达的单逻辑链长句（如在一句话内清晰交代前提、主判断与例外），但**一句话包含两层独立判断时必须拆分为两句**；少写排比结构、删除近义词成对堆叠造成的同义反复（如 `effectiveness and efficiency`、`stability and robustness`），全文统一使用已锁定的专业术语。
2. **禁用破折号长插入语**：严禁 `— ... —` / `---` / `——……——` 嵌入长夹注，一律拆为独立分句或常规主从句。
3. **禁用高频现在分词伴随尾句**：严禁句末习惯性拖带 `, confirming...` / `, reflecting...` / `, demonstrating...` / `, highlighting...` / `, underscoring...` / `, indicating...`（及中文“，从而印证了……”“，这反映了……”“，凸显了……”），改用独立短句或明确谓语动词。
4. **禁用机械枚举套路**：除算法执行步骤外，严禁在原因分析、结果对比或讨论段连续套用 `First, ... Second, ... Third, ...`（或“首先……其次……再次……最后……”）及通篇 `\textbf{小标题：}` 报告体列表。
5. **禁用空泛营销连接词与高 AI 率词**：

| 严禁使用的空泛词 / 高 AI 率词 | 推荐的平实学术替代 |
| :--- | :--- |
| `Consequently` / `Remarkably` / `Notably` / `Crucially` / `Importantly` | 删去句首感叹副词，或按严格逻辑改用 `Therefore` / `In contrast` / `Specifically` |
| `Delve into` / `Explore deeply`（深入探讨） | `Analyze` / `Examine` / `Evaluate`（分析 / 考察 / 评估） |
| `Underscore` / `Highlight` / `Showcase`（凸显 / 彰显） | `Show` / `Indicate` / `Reveal` / 直接陈述定量差值 |
| `Pave the way for` / `Shed light on`（铺平道路 / 提供启示） | 指明具体扩展条件或直接删除空泛尾句 |
| `Harness` / `Leverage`（泛化“赋能 / 充分利用”） | `Use` / `Adopt` / `Incorporate` / `Integrate` |
| `With the rapid development of` / `In recent years, ... has attracted increasing attention` | 删去铺垫，首句直接亮出实测瓶颈或核心观点 |
| `Play a pivotal / crucial / vital role`（发挥关键作用） | 写明具体作用对象与机制，如 `bounds the queue length` |
| `Seamlessly` / `Groundbreaking` / `Revolutionary` / `Unprecedented` | 直接删去，以定量对比替代评价修饰 |
| 中文“值得注意的是 / 令人瞩目的是 / 至关重要 / 完美契合” | 删去修饰外壳，用具体主语加实测数值直陈 |
| 中文“闭环 / 五步闭环 / 原生闭环” | 改用“流程 / 机制 / 框架 / 协同步骤”（`workflow / mechanism / framework`） |

6. **具体主语驱动与静态自查**：少用形式主语（`It is worth noting that...`），以算法、模块、方程或指标作主语；终审前扫描源码确认上述禁用词与句式零命中。

### 4.2 冗余防御性表述清理与合法学术表达保护
- **直接删除无价值预先反驳句（Prebuttal）**：删去“需要指出的是，本文并非旨在……”“尽管本文未考虑……，但这并不影响……”等心虚辩护句。
- **真实局限遵循“一次边界”**：将适用范围直接写进命题限定语，每项独立局限全篇仅在其归属层级（方法假设处或结论局限段）完整陈述一次；改稿处置既有防卫句按五分法（`KEEP` / `TIGHTEN` / `RELOCATE` / `CUT` / `QUERY`）。
- **禁止擅自引入形式化定理/命题/注记环境**：除用户明确要求或严格复现原文确含该环境外，严禁在论文正文中擅自插入形式化编号的 `Proposition`（命题）、`Remark`（注记）、`Theorem`（定理）、`Lemma`（引理）或 `Corollary`（推论）环境，亦不得将设计文档中的普通数学说明或预先审稿解释升级包装为独立命题/注记块；必要的符号定义、边界性质或等价说明一律融入常规正文段落平实叙述，并清理旧模板 `.tex` 导言中未使用的 `\newtheorem` 残留宏。
- **合法学术表达保护**：删减前核查段落内逻辑承接与全稿唯一消费点（唯一缩写定义、唯一图表/公式入口、唯一引文）；保留准确校准证据强度的模态词（`may`, `suggests`）、充分证据支撑的直接判断（`demonstrates`, `establishes`）、功能性被动语态及核心专业术语的必要重复（严禁为换词而篡改核心术语）。

---

## 5. 学科标准术语规范与自研算法原生范式

### 5.1 严禁用计算机或系统工程俚语替代目标学科标准术语
全文（含标题、正文、符号表与**矢量插图内嵌文字**）统一采用目标学科常规期刊（*TR-C, IEEE TITS, IEEE TCST, IEEE TEVC, EJOR, COR, Automatica* 等）标准术语：

| 严禁混入的计算机/系统调度/软件工程非学术用语 | 目标学科常规期刊标准学术术语（中 / 英） |
| :--- | :--- |
| 防饥饿 / 反饥饿（`starvation prevention`） | 最大红灯时间约束 / 最大等待时间约束（`maximum red time / waiting time constraint`） |
| 死锁（`deadlock`，用于交通状态） | 路网拥堵停滞 / 排队溢出阻塞（`gridlock / spillback-induced gridlock`） |
| 前置门禁 / 冻结门禁（`pre-flight gate`） | 实验前一致性校验 / 数值验证（`pre-experiment validation / numerical verification`） |
| 零兜底 / Fail-Fast / 验死（`fail-fast`） | 严格硬约束核验 / 可行性校验（`strict constraint checking / feasibility verification`） |
| 缓存指纹 / 防脏读（`cache fingerprint`） | 参数与权重一致性签名（`parameter and weight consistency signature`） |
| 墙钟时间（`wall-clock time`） | 计算时间 / 运行时间（`computation time / runtime`） |
| 烘焙数据（`baked .mat`） | 预处理算例归档（`preprocessed dataset archive`） |
| 展平并行 / 冷启动 / 热态 | 单层任务级多核并行 / 初始化开销 / 稳态运行时间（`task-level parallel execution / initialization overhead / steady-state runtime`） |
| 死维 / 空转 / 偷跑 | 零方差常数特征 / 无改进邻域移动 / 超额函数评价（`zero-variance feature / non-improving move / excess function evaluations`） |
| 程序吞吐（易与交通流混淆） | 计算效率 / 仿真加速比（`computational efficiency / simulation speedup`）；交通领域 `throughput` 专指车辆通行量 |
| 槽位 / 填充槽（`padding slot`） | 固定维度相位补零对齐表征（`zero-padded phase representation`） |
| 无幸存者偏差口径 | 计入未完成行程车辆的全量统计口径（`full-vehicle accounting including unfinished trips`） |

### 5.2 自研新算法原生范式保护与一义一词锁定
- **分层披露 + 四端统一基准**：提出新型启发式/元启发式/智能优化算法时，算法节按“原型故事 $\to$ 数学映射”引入并完整保留原创概念体系，严禁抹平为通用算子名；摘要与引言仅列算法名与核心机制要点，隐喻操作细节留在方法节；`design` 阶段锁定的“原生概念 — 数学符号 — 优化定义”对照表作为正文、伪代码、代码注释与原理图的唯一词典，若论文正文与原理图已清晰建立对应关系则不再堆砌冗余词典表，非核心修复步骤亦不展开流水账。
- **平实直观与一义一词**：非纯数理推导场景下，优先用直观工程表述替代生涩统计俚语（如用“跨时段 / `across time periods`”替代“跨期 / `intertemporal`”）；全篇锁定唯一中英术语对。

<details>
<summary>按需扩展：非工程实证（管理学 / 组织研究 / 交叉社科）非学术用语替换对照表</summary>

仅当稿件面向管理学/组织研究期刊（如 *AMR / AMJ / OS / JMS*）时启用，排查须覆盖正文与全部插图：

| 严禁混入的 AI 工程/信息安全/商业咨询非学术用语 | 管理学/社科期刊标准学术术语（中 / 英） |
| :--- | :--- |
| 战略护栏 / 风险护栏（`guardrails`） | 边界控制系统 / 制度边界（`boundary control systems / institutional boundaries`） |
| 企业沙盒 / 沙盒试错（`sandbox`） | 受控实验场域 / 隔离试错空间（`protected experimental / trial spaces`） |
| 红队测试（`red-teaming`） | 对抗性风险评估 / 偏见压力测试（`adversarial risk auditing / bias stress-testing`） |
| 工具先行 / 唯技术采购论（`tool-first`） | 技术主导型导入策略（`technology-led adoption`） |
| 泛化“赋能”（动员赋能 / 文化赋能者） | 心理或结构赋权（`empowerment`）/ 能力开发（`capability building`） |
| 错用或生造权责词（“重申主权”“直接署权”） | 能动性重申（`reassertion of agency`）/ 直接操作控制权（`direct operational control`） |

</details>
