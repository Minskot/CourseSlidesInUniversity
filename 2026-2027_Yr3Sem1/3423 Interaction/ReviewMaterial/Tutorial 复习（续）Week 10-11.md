# COMP3423 Tutorial 概念复习（续）：Week 10–11 + Revision Sheet

> 承接《COMP3423 Tutorial 概念复习（Week 2–9）》。这一份只处理 `tut` 目录里剩下的三份：**Week 10 工效学界面设计**、**Week 11 实验设计**、**Tutorial-Revision 综合自测**。
>
> **为什么这三份比前面几份更要紧**：Response session 的样题里，有几道直接标了 **"From the Tutorials!!!"**（例如「Low fidelity prototyping uses → **Wireframing**」、Figma vs Maze.io 的分工）。也就是说，**tutorial 里讲过的具体词，是会原样出现在卷面上的**，不是"上过就行"的背景知识。
>
> 记号沿用上一份：**必背** = 定义/清单要一字不差；**理解** = 能举例；**应用** = 给新情境能判断。
> 优先级：⭐⭐ = 本次重点（工效学 + 实验设计，也是期末 40–50 分那块的入口）；⭐ = 综合自测。

---

## 0. 一页地图：三份 tutorial 各自的可考点

| 文件 | 主题 | 能考的概念 | 优先级 |
|---|---|---|---|
| **Week 10** | 工效学界面设计（Ergonomics） | **ergonomics 定义**、八类工效学危害、**CLI→GUI→NUI** 三词对、**11 条工效学原则**、**affordance 强弱排序**、**no cursor = no hover = no clue**、**拇指区 49/36/15**、**Fitts + prime pixel**、ISO 9241 / WCAG 2 | ⭐⭐ |
| **Week 11** | 实验设计（Testing） | **between / within-subjects**、**IV / DV**、**confounding vs order effect**、**混淆矩阵 2×2**、**Type I / Type II** | ⭐⭐ |
| **Tutorial-Revision** | 综合自测（W5–W10） | 15 道题覆盖前五周；**额外补两个 W8 概念**：visited link 颜色、Mosaic 1993 | ⭐ |

**三份之间的逻辑**：Week 10 把 W7 的 feedback、W9 的 affordance **升级成"工效学原则"的一套体系**；Week 11 把 W6 设计思维里那个"Test"阶段**量化**（怎么设计才叫"测了"）；Revision Sheet 是这两块的**模拟卷**。

---

## 1. Week 10 ⭐⭐ 工效学界面设计

### 1.1 Ergonomics 的定义（**必背，能默写**）

> **Ergonomics（= human factors，人因学/工效学）**：一门**科学学科**，关注**理解人与系统其他要素之间的交互**；同时也是一门**职业**，把**理论、原则、数据与方法**应用到设计中，以**优化人的福祉（human well-being）与系统整体绩效**。

拆成三层记：

1. **理解交互**（人 ↔ 系统其他要素）；
2. **应用知识**（theory / principles / data / methods）；
3. **双目标**（人的福祉 **和** 系统绩效——**两个都要，不是二选一**）。

> ⚠️ 考点陷阱：只说"让人舒服"是**不完整**的。工效学的定义里**同时**有 well-being 和 system performance，这是它和"纯美学"的分界线。

### 1.2 八类工效学危害（**能列举即可**）

课件原话：工作场所里**每天**都有一堆潜在的 ergonomics hazards——

| # | 危害 | 中文 |
|---|---|---|
| 1 | equipment layout and operation | 设备布局与操作 |
| 2 | repetitive actions | 重复动作 |
| 3 | (improper) lifting, pushing, pulling（manual handling） | （不当的）搬、推、拉（人力搬运） |
| 4 | lighting | 照明 |
| 5 | noise | 噪声 |
| 6 | **systems and computer programs** | **系统与计算机程序** |
| 7 | task, job, and workplace design | 任务/岗位/工作场所设计 |
| 8 | workstation design and height | 工位设计与高度 |

> 第 6 条是**本课把它接进 HCI 的接口**：软件本身也是工效学危害源（信息过载、误操作、认知负荷）。

### 1.3 工效学与 HCI 的关系（**一句话 + 三减一增一防**）

> 目标是**优化人与技术的交互**：**减少**身体与心理压力、**增加**舒适与效率、**预防**伤害与错误 → 从而做出**易用、可访问、令人愉悦**的界面。

- **减少** physical & mental stress
- **增加** comfort & efficiency
- **预防** injuries & errors
- 产出：easy to use / accessible / enjoyable

> 与 Lecture 05 的 physical vs cognitive ergonomics 分工完全对得上：**physical** 管压力、姿势、伤害，**cognitive** 管 mental stress、错误。

### 1.4 UI 类型的演化：CLI → GUI → NUI（**必背，三个词对**）

课件那张三个大箭头的图，每代都配了**两个形容词**——这两个词就是考点：

| 代 | 缩写 | 全称 | **特征词（必背）** | 含义 |
|---|---|---|---|---|
| 1 | **CLI** | Command Line Interface | **Codified · Strict** | 命令是**编码化**的（要背语法），**严格**（少一个字符就错） |
| 2 | **GUI** | Graphical User Interface | **Metaphor · Exploratory** | 用**隐喻**（桌面、文件夹、垃圾桶），允许**探索式**试错 |
| 3 | **NUI** | Natural User Interface | **Direct · Intuitive** | **直接**操作对象本身，**直觉**（触摸、语音、手势） |

**要能认的十种 UI 类型**（课件给的清单，判断"这张图属于哪种"）：

Command line · Graphical（GUI）· **Menu-driven**（菜单驱动，如 ATM）· **Form-based**（表单驱动，如报税）· Touch / multi-touch · Mobile · Voice · Natural language · Motion sensing（体感）· 3D immersive touch（VR/AR）

> 记法：**CLI 要"记"，GUI 要"认"，NUI 要"做"**——认知负荷从记忆 → 识别 → 直接操作，一路下降。

### 1.5 十一条工效学设计原则（**本 tutorial 的主干，必须能对上号**）

出处：Bastien & Scapin 的 **ergonomic criteria** 被业界提炼成下面 11 条（课件参考文献是 1995 那篇；正文误写成 2009，答题写 "Bastien & Scapin's ergonomic criteria" 即可）。

| # | 英文 | 中文 | 一句话判据 | 新/旧 |
|---|---|---|---|---|
| 1 | **Human/User-Centered Design** | 以人/用户为中心 | 考虑用户的**身体与认知能力、需求、目标**，为不同用户群解决具体的交互问题 | 🟡 新 |
| 2 | **Affordances** | 可供性 | 用**自然视觉线索**（按钮、图标、标签）**直接示意怎么用**，不需要额外弹窗说明 | 🟡 新 |
| 3 | **Feedback** | 反馈 | 对用户动作给出**清晰且即时**的响应（错误、确认），让人知道方向对不对 | 旧（W7） |
| 4 | **Consistency and Predictability** | 一致性与可预期性 | 跨系统/设备**布局相似、行为相同**；按钮就确认动作、弹窗就通知事件 | 🟡 新 |
| 5 | **Flexibility and Customization** | 灵活与可定制 | 不强制线性路径，走用户**熟悉且直觉**的路径；允许按偏好调整界面 | 旧（W6/W9） |
| 6 | **Minimalism** | 极简 | 逐项审查一屏内的元素，**挪走/隐藏/删除**与优先任务无关的 | 🟡 新 |
| 7 | **Accessibility** | 可访问性 | 残障用户也能用；对照 **WCAG 2**，或自建一套针对窄众的要求 | 🟡 新 |
| 8 | **Usability** | 可用性 | 好导航、好理解；**说明/反馈与动作一一对应**；新用户无需或极少提示即可上手 | 🟡 新 |
| 9 | **Learnability** | 可学习性 | **入门门槛低**，新手不用长时间 onboarding；重复操作耗时递减 | 🟡 新 |
| 10 | **Aesthetics** | 美学 | 有吸引力的视觉：**配色、元素排布、留白、动态细节** | 🟡 新 |
| 11 | **Efficiency** | 效率 | 以**最小的时间与精力成本**完成任务；**不是二值**，只有"够/不够" | 🟡 新 |

> ⚠️ 三个易错点：
> ① **Usability ≠ Learnability**：usability 是"用得顺不顺"，learnability 是"学得快不快"（入门门槛）。
> ② **Efficiency 不能二分**：课件原话——不能说"这个界面高效、那个不高效"，只能说 **"enough" / "not enough"**。
> ③ **Minimalism 不是"越少越好"**：判据是"**是否影响优先目标动作**"，无关的才删。

### 1.6 三个必考的细点（都是课件上的小问，最像选择题）

#### A. Affordance 强弱排序（**课件原题：Rank the affordance of the following buttons**）

四个都是 "Report" 按钮，从**最强到最弱**：

| 排名 | 样式 | 为什么 |
|---|---|---|
| **1（最强）** | **橙色渐变填充 + 投影** | 填充给"面"、渐变给"立体"、投影给"浮起"——三重线索 |
| **2** | **橙色渐变填充，无投影** | 有"面"有"体"，但没浮起 |
| **3** | **白底 + 灰色描边** | 只有**边界**（框），没有填充，像"可点"但弱 |
| **4（最弱）** | **纯文字，无框无底色** | 只剩文字，**和正文无法区分** |

> **排序背后的原理**（这才是得分点）：affordance 的强度 = **视觉线索的数量与区分度**。填充 > 边框 > 阴影/浮雕 > 纯文字；颜色对比、圆角、hover 态都能再加一档。
> 但课件紧接着补了一句关键限定：**"affordances are the last thing you should hide"**，可**也不必个个都抢眼**——只要**明显到用户能注意到"完成任务需要的那几个"**就够了。

#### B. Affordance 从哪来（**课件原题 + 那句 hint**）

两行对比：左边 `Name    John Smil▏`（**没有输入框，只有闪烁光标**），右边同样内容但**外面有矩形输入框**。

> Hint：**No cursor = no hover = no clue.**

结论（**这句要背**）：

- 在**桌面端**，输入框的 affordance 很大程度上来自**光标形状变化（I-beam）与 hover 高亮**——这些是"免费的线索"；
- 在**触屏/移动端**，**没有 cursor、没有 hover**，于是这些线索**全部消失**；
- 所以 **affordance 必须由静态视觉本身承担**：可见的**输入框边界、下划线、填充、标签**。
- 推论：**"hover 才出现"的交互在移动端等于不存在**——这正是课件说的"mobile 的某些特性让 affordance 变得不显眼、甚至不可见"。

#### C. 拇指区：49% / 36% / 15%（Human-Centered 的证据）

课件三张手绘图：不同持机方式下，**拇指能轻松触达的屏幕面积只占 49% / 36% / 15%**；图例是 **绿 = easily reached、橙 = moderately reached、红 = impossible to reach**。

> 这条的用法：**"以用户为中心"不是态度，是尺寸**。设计前先问"主要操作落在拇指区吗"，把高频控件放在绿区，把"设置/删除"这类低频危险操作放到够不到的地方（顺带成了 constraint）。

### 1.7 Efficiency 与 Fitts 定律 + prime pixel（**与讲义 2.4 联动**）

课件把 **Fitts' Law** 放在第 11 条 Efficiency 下举例：

> 把**高频使用的按钮/图标做大**、并**放得离起点更近**，就能**减少到达它们所需的时间与力气** → 体验更好、产能更高。

三个层次要分清（**这是最容易被扣分的地方**）：

| 层次 | 内容 | 出处 |
|---|---|---|
| **定性版**（tutorial 只要求这个） | 目标**越大**、**越近** → 越容易点中 | Week 10 |
| **公式版** | `MT = a + b·log₂(2D/W)`；**ID = log₂(2D/W)**；**IP = ID/MT** | Lecture 02 / 讲义 2.4 |
| **推论** | 手指本身是"宽指针" → **胖手指**；有效宽度 W 与指针宽度有关 | 讲义 2.4.6 |

**Prime pixel（本 tutorial 新词）**：鼠标**当前停留的位置**——它是下一次移动的**最省力起点**。课件那张桌面截图就标了 **"Expected Likely Prime Pixel Area"**（绿色区域）。

> 用法：**主操作要靠近 prime pixel**（表单提交、下一步、确认）。把关键按钮放在屏幕另一头，等于每次强制一次长距离 Fitts 移动。

### 1.8 四道课堂讨论题：怎么答（**给的是参考思路，不是标准答案**）

课件这四问都是"是不是 ergonomic UI"，答法统一为：**先给判断 → 再按 11 条原则点名 2–3 条 → 最后给一条改法**。

**Q1 音乐播放器（深色主题 + 绿色强调，四个界面状态）**

- 判断：**方向对，但不合格**。
- 好在：主操作（播放）居中靠下，落在拇指区；深色在暗环境减少眩光（Aesthetics）。
- 问题：① **对比度不足**——深灰字压近黑底，歌词/歌手名几乎读不出（Aesthetics + Accessibility，WCAG 正文对比度 ≥ 4.5:1）；② **触控目标偏小且密集**（上一首/播放/下一首），Fitts：W 小、间距近 → 误触；③ 层级靠**明暗**而非字号/字重，扫读困难。
- 改法：正文提到 ≥ 4.5:1；主控 ≥ 44–48 px 并加大间距。

**Q2 桌面登录页（标了 prime pixel 区域）**

- 判断：**基本合格**。
- 好在：表单**落在 prime pixel 附近**，指针移动距离短（Fitts）；单列、无干扰（Minimalism）。
- 可挑：输入框与提交按钮**偏小**；页面大片留白使视觉焦点散；若按钮离表单底部远，会拉长移动距离。
- 改法：加大输入框高度与按钮；把"登录"紧贴最后一个输入框。

**Q3 两张卡片设计（左：文本 6 行参差 + 小按钮；右：文本更短更整齐 + 大按钮）**

- 判断：**右边更好**。
- 理由：① 按钮更大 → 触控目标达标（Fitts）；② 文本行更短更整齐 → 行宽可控、扫读快（Aesthetics + Usability）；③ 元素更少（Minimalism）；④ 间距与圆角一致（Consistency）。
- 左边的问题：文本参差造成"锯齿边"，视线每次都要重新找行首；按钮小且靠近文本，易误触。

**Q4 GPT-4o voice 是不是 ergonomic UI？**

- 判断：**是"低负荷的输入通道"，但不是"完整的 ergonomic UI"**。
- 好的一面：**NUI 的典型**（direct / intuitive），**免手免眼**——驾驶、做饭、视障用户场景下确实降低了身体负荷。
- 工效学缺口（**这段最好背，能直接迁移到任何语音界面题**）：
  1. **状态不可见**——它在听？在想？没听清？（违反 Feedback / Visibility of system status）
  2. **没有 affordance**——用户不知道"能说什么"，只能猜（W9 hidden affordance 的翻版）；
  3. **误触发与唤醒词**——环境噪声下 FP/FN 都高（正好接 Week 11 的混淆矩阵）；
  4. **不可扫读、不可预览**——纠错成本高，说错了得重说一遍；
  5. **社会可接受性**——公共场合的隐私与尴尬（这属于 operational / social 层面的工效学）。
- 改法：配**视觉状态指示**（波形、转圈、"正在听"）、**可撤销**、**给出示例问句**（补 affordance）。

### 1.9 三个出处（**认得即可，别混**）

| 名称 | 是什么 | 用在哪 |
|---|---|---|
| **Bastien & Scapin（1995）ergonomic criteria** | 界面工效学**评价准则**的原始清单 | 11 条原则的源头 |
| **WCAG 2**（W3C/WAI） | **Web 内容可访问性**标准（对比度、替代文本等） | Accessibility 的合规依据 |
| **ISO 9241** | 多部分国际标准，覆盖**人-系统交互工效学**与**以人为中心的设计流程**（其中 9241-210 就是 HCD） | "in practice" 那一页 |

> 一句话区分：**WCAG 管"网页够不够可访问"，ISO 9241 管"整个开发流程够不够以人为中心"**，Bastien & Scapin 管"界面本身有哪些工效学准则"。

---

## 2. Week 11 ⭐⭐ 实验设计（Testing）

### 2.1 为什么要学实验设计（**课件原话，论述题可当开头**）

> 学实验设计是为了保证结果**有效（valid）且可靠（reliable）**、能识别**因果关系**、**最小化偏差**、有效**分析数据**——从而提升研究的质量与可信度。

五个词：**valid · reliable · causal · unbiased · analysable**。

### 2.2 Between-subjects vs Within-subjects（**必背，本 tutorial 的主轴**）

**Case 1（外卖 App A vs B）**：

| | **Method 1: Between-subjects** | **Method 2: Within-subjects** |
|---|---|---|
| 做法 | 每人**只测一个** App，只用它点餐 | 每人**两个都测**，各自点一次 |
| 优点 | 无学习迁移、无顺序效应；更接近真实（真人只会装一个 App） | **消除个体差异**（有人天生点得快）、**样本量需求小**、统计功效高 |
| 缺点 | **组间差异变成噪音**——一组经验多一组经验少 → 正是课件说的 **experience factor** | **顺序/学习/疲劳效应**（先用的那个 App 教会了用户"怎么点外卖"） |
| 补救 | **随机分配**（random assignment）、匹配、加大样本 | **counterbalancing**（一半 A→B，一半 B→A）、随机顺序、中间休息 |
| 检验 | **independent-samples t-test** | **paired-samples t-test** |

> **"Which one is better?" 的标准答法**：**没有绝对更好，看你能不能控制住它的主要威胁。**
> 想省样本、想压掉个体差异 → 选 **within**，但**必须 counterbalance**；
> 想贴近真实使用、怕学习迁移 → 选 **between**，但**必须随机分配**并把经验作为协变量控制。
> 只答"within 更好"而不提顺序效应，是**半分答案**。

**Case 2（VR 学 HCI 概念 vs 传统方式）**：

课件给的示范设计 = **within-subjects**：同一批人**两种方式都学**，做**同一批 HCI 任务**，比较 **时间 / 正确率 / 参与度（engagement）**。

> 课件还专门点了一句：**顺序效应在这里很要命**——先 VR 还是先传统，会影响**参与度与学习结果**（先玩 VR 会兴奋，后面传统方式就显得无聊；反之先学传统，VR 就只是"复习"）。

### 2.3 自变量与因变量（**必背定义 + 两个例子**）

| | **Independent variable（IV，自变量）** | **Dependent variable（DV，因变量）** |
|---|---|---|
| 定义 | 由研究者**直接操纵**的变量 | 被**测量**、并**预期随 IV 变化**的变量 |
| 外卖案例 | **App（两个水平：A / B）** | **点餐用时、点餐正确率** |
| VR 案例 | **学习环境（VR / 传统）** | **任务用时、测验分数、参与度** |

> 逻辑一句话：**"IV 变，DV 跟着变 → 说明 IV 导致了 DV"**；**"DV 不变 → 两个 App 谁都不比谁强"**（课件原话）。
> ⚠️ 术语精度：IV 的取值叫 **levels**（A / B 是两个 level）；"操纵"这个动作本身叫 **treatment / manipulation**。

### 2.4 Confounding 与 Order effect（**极易混，必背辨析**）

> **Confounding（混淆）**：那些**本应独立**的变量，因为**外部因素**（如参与者态度、**novelty effect 新鲜感效应**）而一起变了 → **同时影响"因"和"果"**，让因果结论失效。
> 典型来源：**两组经验不等**（一组用得多一组用得少）——**通常发生在 between-subjects 分组不当的时候**（课件直接点名 experience factor）。

> **Order effect（顺序效应）**：**confounding 的一种**，来自**实验任务的执行顺序**。

| | **Confounding（广义）** | **Order effect（其中一种）** |
|---|---|---|
| 触发 | 任何"该独立的变量被一起动了" | **顺序**本身（先做哪个条件） |
| 例子 | 随机分组没做好 → A 组恰好都是老手 | 先 VR 后传统 → 传统条件享受了练习红利 |
| 只出现在 | **between**（分组不当） | **within**（同一人做多个条件） |
| 解法 | 随机分配、匹配、把经验作为协变量 | **counterbalancing**、随机顺序、休息、练习试次 |

> 关系记法：**order effect ⊂ confounding**。答"它们有什么区别"时，先说包含关系，再说触发条件不同（顺序 vs 分组）。

### 2.5 混淆矩阵与两类错误（**必背 2×2 + 四个病例**）

课件用**信号检测（signal detection）**的框架：

- **行 = Observer's Response**（观察者说 "signal" / "noise"）
- **列 = Condition Present in World**（世界上真的有 signal / 只有 noise）

| | **World: signal 存在** | **World: noise 只有噪声** |
|---|---|---|
| **Response: "signal"** | **Hit**（true positive）✅ | **False Alarm**（false positive）= **Type I error** ❌ |
| **Response: "noise"** | **Miss**（false negative）= **Type II error** ❌ | **Correct Rejection**（true negative）✅ |

**四个"验孕"病例**（课件原题，答案在下一页的答案图里）：

| 病例 | 情境 | 判定 |
|---|---|---|
| **Case 1** | 女性被告知「You are Pregnant!」，实际怀孕 | **True Positive（Hit）** ✅ |
| **Case 2** | **男性**被告知「You are Pregnant!」 | **False Positive（False Alarm，Type I）** ❌ |
| **Case 3** | **明显怀孕**却被告知「You are NOT Pregnant!」 | **False Negative（Miss，Type II）** ❌ |
| **Case 4** | 未怀孕，被告知「You are NOT Pregnant!」 | **True Negative（Correct Rejection）** ✅ |

> **判据口诀**：**先看"世界上到底有没有"，再看"系统说了什么"**。有→说无 = **漏报（Type II）**；无→说有 = **误报（Type I）**。
> 验孕这个例子的杀伤力在于：**Type I 的代价是惊吓与后续检查，Type II 的代价是漏掉真孕**——两类错误的**代价不对称**，这正是选阈值时要权衡的东西。

**与 Lecture Testing Part 2 的接口（同一张表的两种画法）**：

| 假设检验的说法 | 混淆矩阵的说法 |
|---|---|
| H₀ 为真，却**拒绝** H₀ | **Type I（false alarm）** |
| H₀ 为假，却**不拒绝** H₀ | **Type II（missed signal）** |
| 置信度设得**太高**（如 p < 0.0001） | **Type II 风险上升** |
| 置信度设得**太低**（如 p > 0.1） | **Type I 风险上升** |

### 2.6 由矩阵派生的指标（**延伸，非课件原文，但被问到"怎么算准确率"时用得上**）

设 N = TP + FP + FN + TN：

| 指标 | 公式 | 回答什么问题 |
|---|---|---|
| **Accuracy 准确率** | (TP + TN) / N | 整体答对的比例 |
| **Error rate 错误率** | (FP + FN) / N | 整体答错的比例（= 1 − accuracy） |
| **Sensitivity / Recall 灵敏度** | TP / (TP + FN) | "真的有时，抓到了几成"（**漏报率 = 1 − 它**） |
| **Specificity 特异度** | TN / (TN + FP) | "真的没有时，正确排除了几成" |
| **Precision 精确率** | TP / (TP + FP) | "它说有，有几成是真的" |

> 记忆：**分母看"行"还是"列"**——sensitivity / specificity 的分母是**列**（世界真实状态），precision 的分母是**行**（系统给出的判断）。这就是"漏报多还是误报多"的量化版。

### 2.7 万能答题模板：给你一个情境，怎么设计实验（**6 步，直接套**）

1. **IV 是什么、有几个 level**（例：界面版本 v1 / v2）；
2. **DV 怎么量化**（任务用时、成功率、错误数、SUS 分数、参与度）；
3. **选 within 还是 between，并说明理由**（样本量 / 个体差异 / 学习迁移，三选一权衡）；
4. **控制威胁**：随机分配（between）或 **counterbalance**（within）、固定任务与设备、休息、统一指导语；
5. **选统计**：paired t-test（within）/ independent t-test（between）/ ANOVA（多水平）；
6. **点名效度威胁**：confounding（经验、novelty effect）、order effect、demand characteristics。

> 这套模板对 2024 B1、2022 Q15(c) 那类"五件套"题是直接命中的（详见讲义 6.D）。

---

## 3. Tutorial-Revision：它多考了什么

Revision Sheet 是 W5–W10 的 15 题综合卷（5 单选 + 5 多选 + 5 判断），**题目与答案见本文第 5、6 节**。这里只处理两件事：**它的出题风格**，和**它补上的两个 W8 概念**。

### 3.1 出题风格（**决定你怎么背**）

| 现象 | 含义 |
|---|---|
| 每题都标了 `(W5)` `(W10)` | 出题人**按周取点**，一周一个"必考句" |
| 判断题**错的一定要写一行理由** | 期末若也这么考，**光写 False 只拿一半分** |
| 多选题**选项可能全对**（第 1 题就是 A,B,C,D） | 别看到"四个都像对的"就怀疑自己 |
| 判断题第 1 题考的是**两个词的互换** | requirement / specification 是**最经典的互换陷阱** |

### 3.2 补丁一：visited link 的颜色（**W8 的一个点，上一份没写**）

- **惯例**：**访问过的链接要变色**（默认紫/深色），这是 Web 二十多年的标准。
- **历史**：**1993 年 Mosaic 浏览器**就把它做进去了（判断题原题：这句话是 **True**）。
- **改成一色会怎样**（多选题答案 **A、D**）：
  - **A. 用户会不自觉地反复回到同一页**（没有"来过"的标记 → 迷路、绕圈）；
  - **D. 用户会误读或忽略相似链接之间的差别**（同色 = 同状态，信息被抹掉）；
  - 而 B「导航更快」、C「更有信心」是**反的**——单色降低的是可区分性，不是干扰。

> 归到原则里：这是 **Krug 的"利用惯例" + 视觉层级**的典型案例——**颜色承载状态信息**，删掉颜色等于删掉状态。

### 3.3 补丁二：Mosaic 与"惯例是有历史的"

判断题第 4 题考的不是知识点，是**态度**：**惯例（conventions）之所以有效，是因为用户已经用了很多年**。所以"我要创新，所以把访问过的链接改成同色"——这不是创新，是**把用户已经学会的东西拆掉**（Krug：innovate when you know you have a better idea，否则**照惯例来**）。

---

## 4. 速查：本份新增的中英对照

| 英文 | 中文 | 出处 |
|---|---|---|
| ergonomics / human factors | 工效学 / 人因学 | W10 |
| human well-being · system performance | 人的福祉 · 系统绩效 | W10 |
| manual handling · repetitive actions | 人力搬运 · 重复动作 | W10 |
| CLI · GUI · NUI | 命令行 · 图形 · 自然用户界面 | W10 |
| codified · strict / metaphor · exploratory / direct · intuitive | 编码化·严格 / 隐喻·探索 / 直接·直觉 | W10 |
| menu-driven · form-based · motion sensing · 3D immersive touch | 菜单驱动 · 表单驱动 · 体感 · 三维沉浸触控 | W10 |
| human/user-centered design | 以人/用户为中心的设计 | W10 |
| consistency and predictability | 一致性与可预期性 | W10 |
| flexibility and customization | 灵活与可定制 | W10 |
| minimalism · accessibility · usability · learnability · aesthetics · efficiency | 极简 · 可访问 · 可用 · 可学习 · 美学 · 效率 | W10 |
| WCAG 2 · ISO 9241 | 网页可访问性标准 · 人-系统交互工效学标准 | W10 |
| prime pixel · thumb zone | 主像素（光标停留处）· 拇指区 | W10 |
| Fitts' Law | 费茨定律 | W10（详见讲义 2.4） |
| between-subjects / within-subjects | 被试间 / 被试内 | W11 |
| independent / dependent variable · level · treatment | 自变量 / 因变量 · 水平 · 处置 | W11 |
| confounding · novelty effect | 混淆 · 新鲜感效应 | W11 |
| order effect · counterbalancing | 顺序效应 · 平衡（拉丁方/ABBA） | W11 |
| confusion matrix | 混淆矩阵 | W11 |
| hit / false alarm / miss / correct rejection | 命中 / 误报 / 漏报 / 正确排除 | W11 |
| Type I error (false positive) / Type II error (false negative) | 第一类错误（误报）/ 第二类错误（漏报） | W11 |
| sensitivity · specificity · precision · accuracy | 灵敏度 · 特异度 · 精确率 · 准确率 | W11 延伸 |
| visited / unvisited link | 已访问 / 未访问链接 | Revision（W8） |

---

## 5. 练习

> **Part A** 是 Revision Sheet 原题（15 题，25 分制），**建议先闭卷做一遍再对答案**。
> **Part B** 是我按 Week 10–11 补的 14 题，专门打这两周的高频点。

### Part A — Revision Sheet 原题

#### Section 1 单选（选**一个**最佳答案）

**A1 (W5).** 项目开始时投入精力收集需求的**主要理由**是：
A. 让程序员直接进入详细设计
B. 免掉后续的测试与用户研究
C. 有助于保证对话流程合适、界面易用，同时避免超支
D. 保证系统功能比竞品多

**A2 (W6).** 设计思维最适合处理：
A. 简单算术问题
B. 事先被完整规定的问题
C. 一成不变重复的例行任务
D. 不良构／未知的问题（wicked problems）

**A3 (W7).** 反馈为什么在界面设计中如此重要？
A. 它消除用户的不确定（"我这一下生效了吗？"），让人安心
B. 它限制用户能做什么
C. 它取代了代码里的错误处理
D. 它让界面更花哨

**A4 (W8).** 按 Krug，最能减少用户脑中"问号"的是：
A. 用卖萌／抖机灵的词给功能命名
B. 把公司信息全堆在首页
C. 利用惯例（logo 在左上、标准链接样式），让用户一眼认出怎么用
D. 把导航藏进神秘按钮以保持页面干净

**A5 (W10).** 最能概括界面设计中工效学目标的是：
A. 每屏塞尽可能多的控件
B. 通过减少身心压力、提升舒适与效率、预防伤害与错误，来优化人与技术的交互
C. 训练用户去适应任何设计
D. 让所有界面长得一样

#### Section 2 多选（**选出全部**正确答案，可能两个、三个或四个）

**A6 (W5).** 下列哪些是 tutorial 点名的**非功能需求类别**？
A. Look and feel　B. Usability　C. Performance　D. Security

**A7 (W6).** 关于设计思维，正确的说法是：
A. 它是非线性、迭代的过程
B. 五个阶段必须严格按顺序执行
C. 它最适合处理不良构／未知（wicked）问题
D. 它能保证第一次就做出完美设计

**A8 (W7).** 关于 FSM / STN，正确的说法是：
A. 任意时刻只能处于一个状态
B. 状态通常画成箭头
C. 转移有方向，且可以回到自己
D. 状态通常画成圆圈

**A9 (W8).** 已访问与未访问链接用同一种颜色时，用户会：
A. 不自觉地反复回到同一页
B. 因为颜色单一而导航更快
C. 更确信哪些页面已经看过
D. 误读或忽略相似链接之间的差别

**A10 (W9).** 下列哪些是 tutorial 列出的主要 affordance 类型？
A. Temporal affordances（时间性）
B. Physical affordances（物理）
C. Functional affordances（功能）
D. Graphic affordances（图形）

#### Section 3 判断（**若为 False，必须写一行理由**）

**A11 (W5).** "specification 是 stakeholder 的需要，而 requirement 是描述如何满足该需求的技术文档。"

**A12 (W6).** "设计思维的五个阶段（Empathize, Define, Ideate, Prototype, Test）必须严格按顺序执行。"

**A13 (W7).** "一台 FSM 可以同时处于多个状态。"

**A14 (W8).** "改变已访问链接的颜色，自 1993 年 Mosaic 出现以来就是网页浏览的一部分。"

**A15 (W10).** "按 Fitts 定律，把高频按钮做大并放得离起点更近，能减少到达它们所需的时间与力气。"

### Part B — Week 10–11 专项（14 题）

#### B-I 单选（8 题）

**B1.** 工效学（ergonomics）定义中的**双目标**是：
A. 美观与低成本
B. 人的福祉与系统整体绩效
C. 学习速度与记忆容量
D. 安全与保密

**B2.** 按课件，"CLI → GUI → NUI" 三代各自的特征词依次是：
A. Strict → Metaphor → Direct
B. Codified/Strict → Metaphor/Exploratory → Direct/Intuitive
C. Exploratory → Codified → Intuitive
D. Intuitive → Metaphor → Codified

**B3.** "换手机或换系统后，用户不必重新学一遍怎么用"——这条最对应哪条工效学原则？
A. Minimalism
B. Consistency and Predictability
C. Efficiency
D. Aesthetics

**B4.** "新手不用长时间 onboarding，重复操作的耗时越来越短"——这条对应：
A. Usability　B. Learnability　C. Accessibility　D. Flexibility

**B5.** 四个 "Report" 按钮：① 橙色渐变+投影 ② 橙色渐变无投影 ③ 白底灰描边 ④ 纯文字。按 affordance **由强到弱**排序：
A. ①②③④　B. ②①③④　C. ③①②④　D. ①③②④

**B6.** 移动端输入框**不画边框、只放文字**，用户不知道可以点。最直接的原因是：
A. 缺少动画
B. 触屏没有 cursor 与 hover，affordance 只能靠静态视觉承担
C. 缺少声音反馈
D. 字体太小

**B7.** 关于 between-subjects 设计，最典型的效度威胁是：
A. 顺序效应
B. 分组不当导致两组经验不等（confounding）
C. 疲劳效应
D. 练习效应

**B8.** 系统对"没有怀孕"的人提示"你怀孕了"。这在混淆矩阵里属于：
A. True Positive
B. False Positive（Type I）
C. False Negative（Type II）
D. True Negative

#### B-II 简答（6 题）

**B9.（3 分）** 写出 ergonomics 的完整定义，并说明它为什么**不能**只以"用户舒服"为目标。

**B10.（3 分）** 外卖 App A/B 对比：分别说明 between 与 within 的做法、各自最大的威胁、以及对应的补救手段；并说明各用哪种 t-test。

**B11.（3 分）** 区分 confounding 与 order effect：给出定义、两者的包含关系、各自最常出现的实验设计类型。

**B12.（3 分）** 画出 2×2 混淆矩阵（行列标签要写全），并各用一句"验孕"情境解释四个格子。

**B13.（4 分）** 某团队做了一个语音助手，用户抱怨"不知道它到底听到没有"。请用 Week 10 的原则指出**至少两个**工效学问题，并各给一条改法。

**B14.（4 分）** 设计一个实验，检验"新版结账页是否比旧版更快"。要求写出 IV（含 level）、DV、within/between 的选择与理由、两条控制手段、以及统计方法。

---

## 6. 答案与解析

### 6.1 Part A（Revision Sheet）

**Section 1（单选）**

| 题 | A1 | A2 | A3 | A4 | A5 |
|---|---|---|---|---|---|
| 答 | **C** | **D** | **A** | **C** | **B** |

**Section 2（多选）**

| 题 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|
| 答 | **A, B, C, D** | **A, C** | **A, C, D** | **A, D** | **B, C, D** |

**Section 3（判断）**

| 题 | 答 | 理由（仅 False 需要） |
|---|---|---|
| A11 | **False** | 说反了：**requirement 是 stakeholder 的需要**，**specification 是描述如何满足它的技术文档**。 |
| A12 | **False** | 设计思维是**非线性、迭代**的：团队常**并行、乱序、反复**地跑这几个阶段。 |
| A13 | **False** | FSM 在任意时刻**只能处于有限个状态中的恰好一个**。 |
| A14 | **True** | — |
| A15 | **True** | — |

> **A6 的陷阱**：四个都对。课件列的五个类别是 look and feel / usability / performance / operational / security，本题只是没给 operational。
> **A10 的陷阱**：**Temporal affordances 是编出来的**——课件五类是 physical / functional / graphic / social / disaffordances（负向）。选项里没放 social 和 disaffordance，所以答案只有 B、C、D。
> **A9 的陷阱**：B、C 是"听起来合理但方向相反"的干扰项。单色**降低**可区分性，不会提高速度或信心。

### 6.2 Part B

**B-I 单选**

| 题 | 答 | 解析 |
|---|---|---|
| B1 | **B** | 定义原文是 "optimize human well-being **and** overall system performance"——两个都要。只答"舒服"是半个定义。 |
| B2 | **B** | CLI = Codified + Strict；GUI = Metaphor + Exploratory；NUI = Direct + Intuitive。 |
| B3 | **B** | 跨设备**布局相似、行为相同**，用户不必重学 = consistency；"按钮就确认、弹窗就通知"= predictability。 |
| B4 | **B** | learnability 的关键词是 **low entry threshold** 与"重复操作耗时递减"；usability 说的是"用得顺、好导航"。 |
| B5 | **A** | 线索数量递减：填充+渐变+投影 > 填充+渐变 > 只有描边 > 只有文字。 |
| B6 | **B** | 课件 hint 原话 **"No cursor = no hover = no clue"**——移动端没有这两条免费线索，必须靠静态边框/下划线。 |
| B7 | **B** | between 的风险在**分组**：一组经验多一组经验少 → experience factor → confounding。顺序/疲劳/练习都是 within 的问题。 |
| B8 | **B** | 世界上**没有**（noise），系统说**有**（signal）→ False Alarm = Type I。 |

**B-II 简答参考**

**B9.**（定义 2 分 + 理由 1 分）
- 定义：ergonomics（human factors）是关注**理解人与系统其他要素之间交互**的科学学科，也是把**理论、原则、数据与方法**应用于设计、以**优化人的福祉与系统整体绩效**的职业。
- 为什么不能只求"舒服"：定义里**福祉与绩效并列**。只求舒服会做出"软绵绵但低效"的界面；工效学要的是**在降低身心负荷的同时不牺牲绩效**（甚至提升），并且要**预防伤害与错误**——这三件事都不是"舒服"能覆盖的。

**B10.**（做法 1 分 + 威胁/补救 1 分 + 检验 1 分）
- **Between**：每人只用一个 App。最大威胁是**组间个体差异/经验不等**（confounding）；补救 = **随机分配**、匹配、加大样本；检验用 **independent-samples t-test**。
- **Within**：每人两个都用。最大威胁是**顺序/学习/疲劳效应**（先用的 App 教会了用户怎么点）；补救 = **counterbalancing**（一半 A→B、一半 B→A）+ 随机顺序 + 中间休息；检验用 **paired-samples t-test**。
- 结论句：**没有绝对更优**——想省样本、压掉个体差异选 within（须 counterbalance）；想贴近真实、怕学习迁移选 between（须随机分配）。

**B11.**（定义 1 分 + 关系 1 分 + 出现场景 1 分）
- **Confounding**：本应独立的变量因外部因素（参与者态度、**novelty effect**、经验）而一起变化，同时影响因与果，使因果结论失效。
- **Order effect**：**confounding 的一种**，源于**任务的执行顺序**。
- 包含关系：**order effect ⊂ confounding**。
- 出现场景：confounding 的典型是 **between**（分组不当 → 经验不等）；order effect 只出现在 **within**（同一人做多个条件）。

**B12.**（2 分画表 + 2 分四格）
- 行 = **Observer's Response**（"signal" / "noise"）；列 = **Condition Present in World**（signal / noise）。
- **Hit（TP）**：真怀孕，说"怀孕了"。
- **False Alarm（FP, Type I）**：没怀孕（甚至是男性），说"怀孕了"。
- **Miss（FN, Type II）**：真怀孕，说"没怀孕"。
- **Correct Rejection（TN）**：没怀孕，说"没怀孕"。

**B13.**（每个问题 1 分 + 改法 1 分，答两组即满分）
- **问题 1：状态不可见（缺 Feedback）**。用户不知道它在听、在想、还是没听清 → 违反"对动作给清晰即时响应"。
  改法：加**持续可见的状态指示**（波形/呼吸灯/"正在听"），并在识别失败时**明确说"没听清，请再说一次"**。
- **问题 2：没有 affordance**。用户不知道"能说什么"，只能猜 → 对应 W9 的 **hidden affordance**（能力存在但看不出来）。
  改法：给**示例问句/建议指令**、开机引导、以及可点选的快捷指令卡片。
- （可选）**问题 3：不可撤销、纠错成本高** → 加"撤销上一步"、允许直接改口重说；**问题 4：误触发**（噪声下 FP 高）→ 加唤醒确认、可调灵敏度。

**B14.**（IV 1 分 + DV 1 分 + 设计 1 分 + 控制/统计 1 分）
- **IV**：结账页版本，两个 **level**（新版 / 旧版）。
- **DV**：**完成任务用时**（主）、**成功率与错误数**（辅）、可选 SUS 分数。
- **设计**：**within-subjects**——同一批人两个版本都走一遍，能**消除个体差异**、样本量小；代价是顺序效应，**必须 counterbalance**（一半人先新后旧，一半相反）。
- **控制**：随机顺序 + 中间休息；固定任务（同一购物车、同一设备、同一网络）；统一指导语；把"是否首次使用"作为筛选条件。
- **统计**：**paired-samples t-test**（同一批人两个条件）。
- **效度威胁**：顺序/学习效应、novelty effect（新版更新鲜）、demand characteristics。

---

## 7. 考前十分钟：这一份只背这五行

1. **工效学 = 理解人-系统交互 + 应用理论/原则/数据/方法 → 优化"人的福祉"和"系统绩效"**（两个都要）；危害清单里别忘了 **systems and computer programs**。
2. **CLI（Codified/Strict）→ GUI（Metaphor/Exploratory）→ NUI（Direct/Intuitive）**；11 条原则里最易混的是 **Usability（用得顺）vs Learnability（学得快）**，以及 **Efficiency 不能二分**。
3. **Affordance 强度 = 视觉线索数量**：填充+渐变+投影 > 填充 > 描边 > 纯文字；**No cursor = no hover = no clue** → 移动端只能靠静态边框；**拇指区只有 49/36/15**。
4. **Within 省样本但要 counterbalance；Between 贴近真实但要随机分配**；**order effect ⊂ confounding**；IV 被操纵、DV 被测量。
5. **2×2：有→说有 = Hit；无→说有 = FP（Type I）；有→说无 = FN（Type II）；无→说无 = TN**。**漏报和误报的代价通常不对称**——先问"哪个更贵"，再定阈值。

---

> 配套：概念细节看《COMP3423 自学讲义》6.B（工效学）、6.C（评估方法）、6.D（实验设计与统计）；本份的 Week 10 对应 Lecture 05，Week 11 对应 Lecture 06。
