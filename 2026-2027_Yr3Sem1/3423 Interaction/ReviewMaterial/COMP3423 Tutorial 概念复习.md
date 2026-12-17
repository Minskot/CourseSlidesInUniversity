# COMP3423 Tutorial 概念复习（Week 2–9）

> 用途：quiz 不考 Figma 的**操作**，但考 tutorial 里讲过的**概念**。这份文件把 9 份 tutorial 里"能出题"的东西全部抽出来，Figam 的点击步骤全部略去。
>
> **优先级**：⭐ = Week 5–7 的内容，最可能进 quiz；◻ = Week 8–9（公告说范围到 Week 7，但你既然上过，一起看更保险）；○ = 藏在 Figma/Maze 教程里的概念，只需认得。
>
> 记号：**必背** = 定义/清单要一字不差；**理解** = 能举例；**应用** = 给新情境能判断。

---

## 0. 一页地图：九个 tutorial 各自的可考点

| Week | 主题 | 能考的概念 | 优先级 |
|---|---|---|---|
| 2 | Figma 入门 | 栅格系统（column / gutter / margin）、用字号字重做视觉层级 | ○ |
| 3 | Figma 转场 | 转场要**保持连续性**（让用户知道新内容从哪来）、缓动与时长 | ○ |
| 4 | Maze 原型测试 | **Direct / Indirect Success、Give-up-Bounce**、远程无主持测试、热图、卡片分类、树测试 | ○ |
| **5** | **需求与规格** | **requirement vs specification**、**functional vs non-functional**、需求收集方法、**PACT**、UI spec 四要素 | ⭐ |
| **6** | **设计思维与设计类型** | **五阶段**、persona / problem statement、wicked problem、UI vs UX、好/坏设计判据、**Joyner 15 条原则** | ⭐⭐ |
| **7-1** | **设计原则与对话** | **feedback / constraints** 的定义与辨析、**FSM / STN** 符号、escape 弧 | ⭐⭐ |
| **7-2** | **语言实践** | **对话三层判定**、STN 作图、**coreference / parse tree / tokenisation** | ⭐ |
| ◻ 8 | Usability by Examples (I) | Krug《Don't Make Me Think》：self-evident、扫读、satisficing、惯例、**视觉层级三特征** | ◻ |
| ◻ 9 | Usability by Examples (II) + User Journey | **affordance 五类**、hidden/false/negative affordance、**journey vs flow**、五要素、七步 | ◻ |

---

## 1. Week 5 ⭐ 需求（Requirement）与规格（Specification）

### 1.1 两个词的区别（**必背**）

| | **Requirement 需求** | **Specification 规格** |
|---|---|---|
| 是什么 | **stakeholder 的需要**，软件应当满足的东西 | 对需求做**分析之后**写成的**技术文档** |
| 回答什么 | 「用户要什么」 | 「系统做成什么样、怎么行为」 |
| 形式 | 一条条需求陈述 | UI spec / 技术规格：页面分区、显示规则、消息、链接 |

> 课件原话：**Absence of well-defined requirements → Software project failure!**

### 1.2 两类需求（**必背，且最容易在选择题里互换**）

| | **Functional 功能性需求** | **Non-functional 非功能性需求** |
|---|---|---|
| 定义 | 界面**必须做什么**（系统功能、系统必须执行的动作，用**动词**） | 开发必须遵守的**约束/质量**（形容词、副词） |
| 例子 | 允许医生查看病历、开处方、把信息共享给同事 | 安全、可靠、快、易用、符合数据保护法规 |
| 注意 | **不是质量**（"fast" 不是功能需求）；要精确无歧义 | 同样要精确、**可度量** |

非功能需求的五类（课件分类，可考"下列哪项属于哪一类"）：

| 类别 | 内容 |
|---|---|
| **Look and feel** | 产品外观的"精气神"、美学、时尚/企业感；**做用户预期的事**；但**不是详细设计** |
| **Usability** | 对谁易用、需要什么技能或培训；**易学**；用户接受度；产能提升；错误率；非英语使用者；可访问性 |
| **Performance** | 速度、安全（safety）、吞吐、准确、可靠、可用性（availability） |
| **Operational** | 技术环境、物理环境 |
| **Security** | 机密性、应急恢复、安全存储 |

> ⚠️ 陷阱：**"安全（safety）"属于 performance，"安全（security）"单独一类**；课件把 usability 明确定位为「HCI 设计的首要关注点」。

### 1.3 为什么要先收需求（与 Lecture 1 的呼应，**论述题常用**）

- 用户若**理解自己的需求**，项目就能避免超支；
- 避免程序员**过早跳进详细设计**；前期多投资源，才能保证**对话流程合适、界面易用**。

系统开发生命周期六步：**Requirements → Analysis → Design → Code → Test → Implement/deploy**；其中 **1、2、3、5 与 HCI 相关**。

### 1.4 需求收集方法（**能默写 8 个以上就够**）

Ethnography（民族志）、Interviews（访谈）、Focus groups（焦点小组）、User logging（用户日志）、Questionnaires（问卷）、Technology tour（技术参观）、Task analysis（任务分析）、End-user profiling（终端用户画像）、**PACT analysis**、Cultural probes（文化探针）、Artefact collection（实物收集）、Activity theory（活动理论）。

### 1.5 PACT（**必背缩写**）

> **PACT = People（人）、Activity（活动）、Context（情境）、Technology（技术）**
> 四个维度一起看，才能回答「谁、在哪、做什么、用什么」。

### 1.6 UI Specification 的四个要素（**必背清单**）

1. **Visual overview of the screen**：把屏幕**分成区块**，每个区块在文档里对应一节；
2. **Display rules**：每个区块的显示规则（如搜索结果如何排序、显示哪些字段、字段缺失时怎么办）；
3. **Messaging**：特定条件下显示什么消息；
4. **Links**：每个链接指向哪里是否显而易见，不显然就写明。

> 一句话：**UI spec 不替代 UI 设计，但它逼着团队把「用户实际会怎么经历这些信息」想清楚。**
> 它与 Lecture 2 的联动：**良构问题 = 提供的数据、动作、策略、目标状态被完整规定**——"spec 写全了，设计问题才是良构的"。

---

## 2. Week 6 ⭐⭐ 设计思维（Design Thinking）与设计类型

### 2.1 定义与五阶段（**必背，顺序不能错**）

> Design thinking：一种**非线性、迭代**的过程，用来理解用户、挑战假设、重新定义问题、创造创新方案并做原型与测试；最适合处理**ill-defined / unknown** 的问题（又叫 **wicked problems**）。

**五阶段**（d.school, Hasso Plattner Institute）：

| # | 阶段 | 做什么 | 产出 |
|---|---|---|---|
| 1 | **Empathize** | 通过用户研究获得**共情式理解**；放下自己的假设 | 用户洞察 |
| 2 | **Define** | 汇总、分析、综合观察，定义核心问题 | **problem statement**、**persona** |
| 3 | **Ideate** | 挑战假设、发散想法；**brainstorming** | 候选方案 |
| 4 | **Prototype** | 做**便宜的、缩小的**版本（哪怕是纸原型） | 原型 |
| 5 | **Test** | 严格测试；用结果**重新定义问题**，回到前面阶段迭代 | 改进后的方案 |

> ⚠️ 三个高频陷阱：
> ① 五阶段**不是严格线性**的（可并行、可乱序、可重复）；
> ② **persona 属于 Define 阶段**，不是 Empathize；
> ③ **Prototype 的目的是"为每个问题找到最好的解"，不是"把产品做出来"**。

### 2.2 UI 设计 vs UX 设计（**易混，一句话区分**）

| | **UI design** | **UX design** |
|---|---|---|
| 关注 | 产品**视觉的、可交互的元素**，做出美观的界面 | 通过理解用户需求、做研究、设计直观界面，创造**顺畅且有意义的体验** |
| 问句 | 「看起来怎样、怎么点」 | 「用起来感觉怎样、是否解决了问题」 |

### 2.3 好设计与坏设计的判据（**必背六 + 三**）

- **Good design**：**innovative, simple, usable, learnable, understandable, 有 wow factor**。
- **Poor design**：难用（difficult to use）、**功能不易理解**、**交互不足以让用户知道当前状态**（not interactive enough to understand its current state）。

课件举的反例（都能当"挑错题"素材）：两个开关与两个插座的对应关系混乱；指示牌既可从上到下读也可从左到右读（113 房间往哪走？）；造型怪异的椅子不知怎么坐；喝水会戳到眼睛的杯子；**"删除消息"却通知收件人**（删了等于没删）；微波炉十几个按钮；注册页面能选"还没出生"的出生年份。

### 2.4 David Joyner 汇总的 **15 条设计原则**（⭐⭐ **本 tutorial 最可能被考的一张图**）

> 来源：由 **Nielsen、Norman、Lockwood、Constantine** 与 **Universal Design** 运动汇总而成。
> **记忆法**：三行各五个——「发现/反馈/约束/映射/一致」「可供性/结构/简单/容错/公平」「灵活/可感知/易用/舒适/文档」。

| # | 英文 | 中文 | 一句话 |
|---|---|---|---|
| 1 | **Discoverability** | 可发现性 | 用户能不能发现某项功能**存在** |
| 2 | **Feedback** | 反馈 | 系统是否告诉用户**发生了什么** |
| 3 | **Constraints** | 约束 | 用限制**防止**用户做错 |
| 4 | **Mapping** | 映射 | 控件与效果之间的**对应关系**是否自然 |
| 5 | **Consistency** | 一致性 | 同类事物用同样的方式表现 |
| 6 | **Affordances** | 可供性 | 外观暗示了**可以怎么用** |
| 7 | **Structure** | 结构 | 信息与界面的组织是否有层次 |
| 8 | **Simplicity** | 简洁 | 去掉与任务无关的东西 |
| 9 | **Tolerance** | 容错 | 允许出错、容易恢复 |
| 10 | **Equity** | 公平/无差别 | 不同能力的人都能用（无障碍） |
| 11 | **Flexibility** | 灵活 | 支持不同水平、不同方式的用户 |
| 12 | **Perceptibility** | 可感知性 | 信息在被使用的情境下能被感知到 |
| 13 | **Ease** | 易用 | 完成任务的费力程度低 |
| 14 | **Comfort** | 舒适 | 身体与感官上的舒适（工效学） |
| 15 | **Documentation** | 文档/帮助 | 需要时有说明可查 |

> 与 Lecture 1 的 TMI 四药方对照：**Feedback / Constraints（错误预防）/ Structure（降低记忆负担）/ Tolerance + Equity（内部控制感、无障碍）** —— 同一批原则的不同叫法。

---

## 3. Week 7-1 ⭐⭐ Feedback、Constraints 与 FSM/STN

### 3.1 Feedback（**必背定义 + 四条作用**）

> **Feedback**：产品界面**显示出某种反应或响应**；是**系统 → 用户**的沟通。
> 作用：① 让用户知道**当前正在发生什么**；② 给出**下一步该做什么**的方向；③ 指导、告知、影响后续发展；④ 维持用户与产品之间的**透明性**。

- 反面：用户会不断自问「**这东西动了吗？我按下去了吗？表单提交了吗？**」——这就是没有反馈。
- 课件用 Blackboard 交作业举例（按了提交却不知道成没成）。
- 与 Lecture 4/5 的联动：这就是 Nielsen 第 1 条 **Visibility of system status**。

### 3.2 Constraints（**必背定义 + 例子**）

> **Constraints**：一种**限制/约束**；好的约束能**防止用户犯错**（输错数据、按错按钮、选错选项）。

课件例子（判断"这是 feedback 还是 constraint"）：

| 例子 | 是 feedback 还是 constraint？ |
|---|---|
| 删除文件时弹确认框 | **Constraint**（防止误删） |
| 手机连上电脑时响提示音 + 屏幕提示 | **Feedback** |
| 只提供「不传输 / 传文件 / 传照片」三个选项 | **Constraint** |
| 风扇只能调到 4 档，圆圈显示档位 | **两者都有**：档位显示是 feedback，上限是 constraint |
| 充电到 100% 就不能再充，电池图标作提示 | **两者都有** |
| 定位权限只有「仅这次 / 使用期间 / 拒绝」 | **Constraint**（三选一，防止过度授权） |
| 红绿灯的三种状态与规则 | **Constraint + Feedback** |

> 判断题口诀：**"告诉你怎么了" = feedback；"不让你这么干" = constraint。**

### 3.3 FSM 与 STN（**必背符号**）

- **FSM（Finite State Machine）**：在任意时刻**只能处于有限个状态之一**的抽象机器。
  - **States**：用**圆圈**表示；
  - **Transitions**：用**箭头**表示（**有方向**，可以**回到自己**＝自环），箭头上写**触发它的动作/事件**。
- **STN（State Transition Network）= 一个有限状态机**，用来描述界面/对话。
- **Escape（如 Cancel）**：**只画一条**"从子对话任意位置都可走"的弧，而不是在每个状态上各画一条——否则会出现"意大利面"式的重复。

> 与 Lecture 4 完全同一套符号：`○ 状态 → 转移（标事件） ● 初始 ◎ 终止`。Quiz 若画图，仍按讲义 4.4 的四步法。

---

## 4. Week 7-2 ⭐ 语言实践：三层判定 + STN + NLP

### 4.1 对话三层判定（**给例子要能分类并说明理由**）

| 层次 | 判断依据 | 图书馆自助机的三个观察 |
|---|---|---|
| **Lexical** | 形状、颜色、按键、字符等**外观/输入形式** | (a) 「确认」键是**圆形绿色**，「取消」键是**方形灰色** → **Lexical** |
| **Syntactic** | 输入输出的**顺序/结构** | (b) 机器**先要求付款**才让选要续借哪些书，用户不停点返回 → **Syntactic** |
| **Semantic** | 动作对**数据/状态**的影响 | (c) 按「全部续借」，悄悄续借了**被别人预约**的三本书：点击没问题、**效果错了** → **Semantic** |

> 三句话记法：**Lexical 管「长什么样/按了什么」，Syntactic 管「先后顺序」，Semantic 管「发生了什么」。**

### 4.2 STN 练习（课件原题，可当模板）

> 欢迎页 → 选「Log in」→ 登录表单 → Submit；密码有效 → 结束于「Logged in」；无效 → 显示错误并**回到登录表单**；**Cancel 从登录对话内任意处回到欢迎页**。

要点：
- 状态：`Welcome`、`Login form`、`Logged in`（终止）；
- 无效密码 **回到 Login form**（不是回 Welcome）；
- **Cancel 只画一条 escape 弧**（从子对话边界出发），并在图上注明「active everywhere inside the login dialog」。

**为什么 escape 只画一条？** 因为在每个状态上重复画同一条转移会产生大量重复弧（spaghetti），一条 escape 弧既表达"处处可用"，又保持图可读——这就是**层级/元层（meta level）**处理取消与帮助的方式。

### 4.3 NLP 三个复习点（课件原题）

- **指代消解（coreference resolution）**：`"There is a power reduction in section L-94. Explain **it**."` → `it` = `power reduction`。
- **parse tree**：parser 分析"成组的 token 构成更大结构"后产出的**层级结构**，名字就叫 **parse tree**（语法树）。
- **分词不易的语言**：中文（**无空格，需词分割**）、土耳其语（**词内后缀层层叠加，需词内切分**）。

---

## 5. ◻ Week 8　Krug《Don't Make Me Think》

### 5.1 核心命题（**必背一句**）

> **好界面是 self-evident（自明的）**：不需要思考就知道**这是什么、从哪开始、能做什么**。
> 每个"问号"都在**增加认知负荷**、分散注意力、累积成挫败感，并**侵蚀用户对产品的信任**。

### 5.2 「让你思考的六件事」（**必背**）

Cute or clever names（卖萌/抖机灵的名字）· Marketing-induced names（营销造词）· Company-specific names（公司内部叫法）· **Unfamiliar technical terms（生僻术语）** · **Too much information（信息过载）** · **Not clear links（链接含义不清）**

### 5.3 用户实际怎么用网站（三条观察，**常考"为什么"**）

| 观察 | 原因 |
|---|---|
| **不读，只扫（we scan）** | 我们在**执行任务**、想快；只需页面一小部分；而且我们很擅长扫 |
| **不做最优选择（satisficing）** | 通常很急；**选错的代价很小**；仔细比较未必更好；猜更快也更好玩 |
| **不搞懂原理，凑合着用（muddle through）** | 懂不懂不重要，能用就行；**一旦找到能用的方式就沿用**，哪怕很糟 |

### 5.4 让人少思考的六招（**必背清单**）

① **利用惯例（conventions）**；② 建立**有效的视觉层级**；③ 把页面**切成界限清楚的区块**；④ **让可点击的东西看起来可点击**；⑤ **消除干扰**；⑥ **按"扫读"来排版**。

**惯例的三个层面**：位置（logo 左上、主导航在顶部或左侧）· 工作方式（购物车隐喻、点按钮进入新信息）· 外观（标准化的图标与外观）。

### 5.5 视觉层级（**必背三特征**）

1. **越重要的东西越显眼**（prominence ∝ importance）；
2. **逻辑上相关的东西，视觉上也相关**；
3. **用嵌套显示"谁属于谁"**。

> 好的视觉层级 = **替用户预加工**，让人几乎瞬间抓住内容与优先级。
> **flawed VH**：标题跨到了不属于它的内容上——"像读一个结构混乱的句子"。

### 5.6 按扫读排版（**可直接写进设计题**）

用**足够的标题**（且标题与它引导的内容靠紧，别"飘"）· **段落短** · **用项目符号** · **突出关键词**。

---

## 6. ◻ Week 9　Affordance 与 User Journey

### 6.1 Affordance（**必背定义 + 五类**）

> **Affordance（可供性）**：元素的一种**视觉或交互属性**，**暗示它应该怎么被使用**，把用户引向直觉操作。
> Norman：*"when affordances are taken advantage of, the user knows what to do just by looking: no picture, label, or instruction needed."*

**五类**：① **Physical**（物理：门把手、椅子）② **Functional**（功能：开关能按）③ **Graphic**（图形：按钮的立体/颜色）④ **Social**（社会：点赞、分享的社交含义）⑤ **Disaffordances / Dysaffordances**（负向：故意让你用不了，如灰掉的按钮）。

**三种"错的" affordance（**极易混，必背**）**：

| 名称 | 定义 | 例子 |
|---|---|---|
| **Hidden affordance** | 其实可点，但**看起来不可点** | 做成纯文字、没有边框/底色的按钮 |
| **False affordance** | 看起来可点，**其实不可点** | 只是装饰的色块、带下划线却不是链接的文字 |
| **Negative affordance** | 用动效/反馈告诉你**现在不能做** | 按钮抖动、闪烁、手机震动表示"还不能下一步" |

### 6.2 做好 affordance 的五条（**能列举即可**）

**遵循惯例**（放大镜=搜索，左上 logo 可点回家）· **遵循设计原则**（如 Laws of UX）· **用有效的文案**（颜色/预算受限时用文字兜底，语言平实直接）· **熟悉 Material Design**（跨平台的设计语言）· **理解你的用户**（有些预期是特定人群才有的）。

### 6.3 User Journey vs User Flow（**必背区别**）

| | **User flow** | **User journey（journey map）** |
|---|---|---|
| 范围 | **一个任务**的屏幕/步骤 | **一个 persona 朝一个目标**的**整段体验** |
| 含什么 | 界面路径 | 行为 + 想法 + **情绪** + 屏幕之外的时刻 |
| 用途 | 走通流程 | 找出**体验在哪里断掉** |

### 6.4 Journey map 的五个要素（NN/g，**必背**）

① **Actor**（哪个 persona）② **Scenario & expectations**（什么情境、想达成什么）③ **Journey phases**（**4–6 个**高层阶段）④ **Actions, mindsets and emotions**（每阶段做了什么、想什么、感觉如何）⑤ **Opportunities**（哪里可以改进）。

### 6.5 七步做法（**顺序要能复述**）

1. 选**一个 persona + 一个 scenario**，一句话写清「谁、要做什么」；
2. 定 **4–6 个阶段**，从**触发**到**结束**，用**用户阶段**命名（Decide / Browse / Pay / Receive），**不要用屏幕名**；
3. 填**动作与触点**（用了哪个屏/设备/渠道），用截图作证据；
4. 加**想法与情绪**：每阶段一句用户原话 + **1（挫败）–5（愉悦）** 评分，连成**情绪曲线**；
5. 标**痛点**：圈出曲线最低点，写出可用性问题并**点名它违反的 HCI 原则**；
6. 把痛点转成**机会**：每个主要痛点对应一个要重做的功能；
7. **检查**：每个痛点都要有证据（截图/引语/观察），Maze 测试后若结果不符就更新地图。

### 6.6 四个常见错误（**判断题素材**）

① 一张图塞多个 persona；② 阶段写成**屏幕名**而不是用户阶段；③ 情绪**没有理由**；④ 痛点没有落到**具体功能**。

---

## 7. ○ Week 2–4（Figma 教程里"非 Figma"的概念）

- **栅格系统**：移动端用**列网格**（示例 3 列、**gutter 16 px**、**margin 16 px**），目的是让间距与布局成为**有意识的决定**，而不是随手拖。
- **视觉层级**：靠**字号 + 字重**制造对比（示例：说明文字 16 px Bold，日期 12 px Regular）——与 Week 8 的 VH 三特征一致。
- **转场要连续**：换 tab / 换页时，用**方向一致的位移（Push）**让用户明白"新内容是从哪来的"；匹配的图层会被平滑过渡（Smart Animate），不匹配则退化为淡入——所以**同名图层**是有意的设计。
- **Maze 远程无主持测试的三类结果**（**这个最像考点**）：

| 结果 | 定义 |
|---|---|
| **Direct Success** | 用户按**预期路径**完成任务 |
| **Indirect Success** | 走了**非预期路径**，但仍到达终点（说明界面能走通，但引导不够） |
| **Give-up / Bounce** | 放弃或离开，任务未完成 |

> 配套概念：**heatmap**（路径/用户/屏幕三级）、**card sort**（分类共识）、**tree test**（信息架构共识）。

---

## 8. 速查：中英对照

| 英文 | 中文 | 出处 |
|---|---|---|
| requirement / specification | 需求 / 规格 | W5 |
| functional / non-functional requirement | 功能性 / 非功能性需求 | W5 |
| look and feel · usability · performance · operational · security | 外观 · 可用性 · 性能 · 运行 · 安全 | W5 |
| ethnography · focus group · user logging · task analysis · end-user profiling · cultural probe · artefact collection · activity theory | 民族志 · 焦点小组 · 用户日志 · 任务分析 · 用户画像 · 文化探针 · 实物收集 · 活动理论 | W5 |
| PACT（People, Activity, Context, Technology） | 人、活动、情境、技术 | W5 |
| UI specification | 界面规格 | W5 |
| design thinking（Empathize, Define, Ideate, Prototype, Test） | 设计思维五阶段 | W6 |
| wicked problem | 棘手问题（不良构） | W6 |
| persona · problem statement | 人物角色 · 问题陈述 | W6 |
| affordance · discoverability · mapping · tolerance · equity · perceptibility | 可供性 · 可发现 · 映射 · 容错 · 公平 · 可感知 | W6/W9 |
| feedback · constraint | 反馈 · 约束 | W7-1 |
| finite state machine · state transition network · escape | 有限状态机 · 状态迁移网络 · 逃离弧 | W7-1 |
| coreference · parse tree · tokenisation | 指代消解 · 语法树 · 分词 | W7-2 |
| self-evident · satisficing · conventions · visual hierarchy | 自明 · 满足（够用即可）· 惯例 · 视觉层级 | W8 |
| hidden / false / negative affordance | 隐藏 / 虚假 / 负向可供性 | W9 |
| user journey / journey map · user flow · touchpoint · emotion curve · pain point | 用户旅程 · 用户流程 · 触点 · 情绪曲线 · 痛点 | W9 |
| direct / indirect success · give-up/bounce | 直接成功 / 间接成功 / 放弃 | W4 |

---

## 9. 练习题（18 题）

> 先做题再看第 10 节答案。建议 20 分钟。

### A. 选择题（12 × 1 分）

**1.** 关于 requirement 与 specification，正确的是：
A. 两者同义
B. requirement 是 stakeholder 的需要，specification 是分析后描述系统特性与行为的技术文档
C. specification 先于 requirement 产生
D. requirement 只包含非功能需求

**2.** 下列哪一项**属于**功能需求（functional requirement）？
A. 界面必须"快"
B. 培训时间不得超过 2 小时
C. 系统必须允许医生查看病历并开处方
D. 系统必须符合数据保护法规

**3.** 「PDA 必须能用手写识别让医生快速记录」属于哪类非功能需求？
A. look and feel　B. performance　C. security　D. usability

**4.** PACT 分析中的四个字母指：
A. People, Activity, Context, Technology
B. Persona, Action, Channel, Task
C. Product, Audience, Content, Tone
D. Prototype, Analytics, Cost, Time

**5.** 设计思维的正确五阶段顺序是：
A. Define → Empathize → Test → Ideate → Prototype
B. Empathize → Ideate → Define → Prototype → Test
C. Empathize → Define → Ideate → Prototype → Test
D. Research → Design → Build → Test → Launch

**6.** persona（人物角色）通常在哪一阶段产出？
A. Define　B. Empathize　C. Ideate　D. Prototype

**7.** 「删除文件时弹出确认对话框」属于：
A. feedback　B. constraint　C. mapping　D. affordance

**8.** 在 FSM / STN 中，圆圈与箭头分别表示：
A. 事件与状态　B. 输入与输出　C. 过程与判断　D. 状态与转移

**9.** 「先要求付款、才让用户选要续借的书，用户不停点返回」——这属于哪一层的问题？
A. syntactic　B. lexical　C. semantic　D. pragmatic

**10.** Krug 认为「让人思考」的原因**不**包括：
A. 生僻的专业术语
B. 信息太多
C. 链接含义不清
D. 用了 12 号而不是 14 号字

**11.** 以下哪项**不是**用户真实使用界面的方式（按 Krug）？
A. 只扫读，不逐字读
B. 凑合着用，找到能用的就沿用
C. 做最优选择，逐一比较所有选项
D. 因为赶时间而快速判断

**12.** 一个按钮看起来可以点、其实点了没反应，这属于：
A. hidden affordance　B. false affordance　C. negative affordance　D. social affordance

### B. 简答题（14 分）

**13.（3 分）** 区分 functional 与 non-functional requirement，各举一例；并说明为什么两者都必须"可度量"。

**14.（3 分）** 写出 David Joyner 汇总的 15 条设计原则中的**任意五条**（英文即可），并各用一句话解释。

**15.（2 分）** 说出 user journey 与 user flow 的区别，并列出 journey map 的五个要素。

**16.（2 分）** 某 App 的「立即购买」按钮是浅灰色文字、没有边框和底色，用户点了半天才发现可以点。这属于哪种 affordance 问题？给出两条改进建议。

**17.（2 分）** 用 Week 5 的口径说明：为什么"把界面做得漂亮"不等于"写好 UI specification"。

**18.（2 分）** Maze 结果里 Direct Success / Indirect Success / Give-up 分别说明什么？若 Indirect Success 占比很高，你会怎么改？

---

## 10. 答案与解析

### 选择题

| 题 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 答 | **B** | **C** | **D** | **A** | **C** | **A** | **B** | **D** | **A** | **D** | **C** | **B** |

**1. B**　requirement = stakeholder 的需要；specification = 分析需求后的技术文档（描述特性与行为）。

**2. C**　功能需求是"系统必须做的动作"（动词）；A 是质量（"快"不可度量）、B 是可度量的可用性指标、D 是合规约束——A/B/D 都是非功能需求。

**3. D**　手写识别属于"对谁易用、是否易学、能否提升效率"→ usability。（如果考"响应时间 < 5 秒"那是 performance。）

**4. A**　PACT = People, Activity, Context, Technology。

**5. C**　Empathize → Define → Ideate → Prototype → Test；注意它不是严格线性、可迭代回退。

**6. A**　Define 阶段用 problem statement 与 persona 把研究结果收敛成"人的问题"。

**7. B**　确认框是**限制**（不让你一按就删），不是反馈。

**8. D**　圆圈 = 状态，箭头 = 转移（有方向，可自环，标注触发事件）。

**9. A**　问题出在**顺序**（付款在选书之前），不是外观也不是数据被改错 → syntactic。

**10. D**　字号不在 Krug 的"六件让人思考的事"里；术语、信息过多、链接不清都在清单上。

**11. C**　Krug 明确说用户**不做最优选择**（satisficing）：赶时间、选错代价小、比较未必有用、猜更快。

**12. B**　看起来可点、实际不可点是 **false affordance**；看起来不可点、其实可点是 hidden affordance。

### 简答题参考

**13.**（1 分定义对比 + 1 分例子 + 1 分"可度量"的理由）
- 功能需求：系统**必须做什么**（动词），例：允许医生共享病历以支持交接班。
- 非功能需求：开发必须遵守的**约束/质量**（形容词副词），例：新用户培训时间 < 2 小时。
- 必须可度量的理由：**"快""易用"这类词无法验收**——需求要能被测试，才能界定"做完没有"；这也正是"需求不清 → 项目超支"的根源（Lecture 1 的四条原因）。

**14.**（每条 0.6 分，答满 5 条即 3 分）任选：
Discoverability（能否发现功能存在）· Feedback（系统是否告知发生了什么）· Constraints（用限制防止出错）· Mapping（控件与效果的自然对应）· Consistency（同类事物同样表现）· Affordances（外观暗示用法）· Structure（组织有层次）· Simplicity（去掉无关元素）· Tolerance（容错、易恢复）· Equity（不同能力者都能用）· Flexibility（适配不同用户与方式）· Perceptibility（在情境中可被感知）· Ease（省力）· Comfort（身体舒适）· Documentation（需要时有帮助文档）。

**15.**
- 区别（1 分）：**flow 是"完成一个任务"的屏幕/步骤**；**journey 是"一个 persona 朝一个目标"的整段体验**，含想法、情绪与屏幕之外的事。
- 五要素（1 分）：Actor · Scenario & expectations · Journey phases（4–6）· Actions/mindsets/emotions · Opportunities。

**16.**
- 类型（1 分）：**hidden affordance**（可点但看起来不可点）。
- 建议（1 分，两条各半）：① 用**惯例**的按钮样式（填充色/边框/圆角）；② 加**文字标签与 hover/按下反馈**（含状态变化），必要时再配一条**就地说明**；避免只靠颜色区分。

**17.**（2 分）
- 漂亮是**视觉结果**；UI spec 是**技术文档**，要写清：屏幕分区、每个分区的**显示规则**（排序、字段、缺失值）、**消息**（什么条件下显示什么）、**链接指向**（1.5 分）。
- 它不替代设计，但强迫团队想清"用户会怎么经历这些信息"；只做漂亮界面而不写这些，等于没有验收标准（0.5 分）。

**18.**（2 分）
- Direct Success = 按预期路径完成；Indirect Success = 走了非预期路径但仍到达终点；Give-up/Bounce = 放弃或离开（1 分）。
- Indirect 高说明**流程能走通但引导不足**：检查是否缺少可见入口/提示、术语是否符合用户心智、可否用更直接的路径或更好的分组（1 分）。

---

## 11. 考前十分钟：只背这五行

1. **需求**：requirement（要什么）vs specification（做成什么）；**functional 用动词，non-functional 用形容词/副词且可度量**；**PACT = 人/活动/情境/技术**。
2. **设计思维**：**Empathize → Define（persona、problem statement）→ Ideate → Prototype → Test**，非线性、迭代，专治 **wicked problem**。
3. **15 原则**：发现、反馈、约束、映射、一致 / 可供性、结构、简单、容错、公平 / 灵活、可感知、易用、舒适、文档。
4. **feedback 告诉你"发生了什么"，constraint 不让你"这么干"**；**STN：○ 状态、→ 事件、escape 只画一条**；对话三层 = **外观 / 顺序 / 效果**。
5. **Krug**：界面要**自明**，用户**扫读、够用就好、凑合着用**；靠**惯例 + 视觉层级（重要更显眼、相关更相近、嵌套表从属）+ 让可点的看起来可点**。**Journey ≠ flow**；affordance 三种坑：hidden / false / negative。
