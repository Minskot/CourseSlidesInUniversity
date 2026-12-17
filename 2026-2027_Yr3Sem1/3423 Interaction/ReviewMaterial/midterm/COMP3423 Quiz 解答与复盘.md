# COMP3423 HCI Quiz — 解答与复盘

**考试**：2026-10-31 in-class quiz　**时长**：45 分钟　**卷面**：Part A 15 题 + Part B 5 题 + Part C 3 题

| 部分 | 题型 | 题量 | 分值 | 合计 |
|---|---|---|---|---|
| Part A | Multiple Choice（每题 1 分） | A1–A15 | 15 | 15 |
| Part B | True or False（每题 2 分） | B1–B5 | 10 | 10 |
| Part C | Case Studies and Drawing | C1–C3 | 3 + 4 + 4 | 11 |
| | | | | **36**（P.1 未拍到；若封面另有总分以封面为准） |

> **说明**
> - 照片覆盖 Part A 全部、Part B 全部、Part C 全部（C3 在第 6 张照片里，草稿压在状态名上但题干可读，已完整解答）。
> - 卷面上有手写字母与 ✓/✗。若那是你的作答，那么**选择题 15 题全对、判断题 5 个判断也全对**；
> - 每题给：**标准答案 → 为什么 → 干扰项为什么不对 → 对应材料位置**（`讲义` = `COMP3423 自学讲义.md`；`Tut` = `COMP3423 Tutorial 概念复习.md`）。

---

## 0. 卷面作答核对（据照片上的手写痕迹）

> 卷子今天刚考完、还没批改，纸上的字母与 ✓/✗ 应是你自己写的答案（选择题顺手写在页边，判断题用 ✓ 表示 T、✗ 表示 F）。

### Part A：15 题全对 ✅

| 题 | 你的作答 | 标准答案 | 结果 |
|---|---|---|---|
| A1 | B | B | ✅ |
| A2 | A | A | ✅ |
| A3 | D | D | ✅ |
| A4 | C | C | ✅ |
| A5 | B | B | ✅ |
| A6 | A | A | ✅ |
| A7 | C | C | ✅ |
| A8 | D | D | ✅ |
| A9 | B | B | ✅ |
| A10 | C | C | ✅ |
| A11 | A | A | ✅ |
| A12 | D | D | ✅ |
| A13 | C | C | ✅ |
| A14 | A | A | ✅ |
| A15 | B | B | ✅ |

### Part B：判断全对，但 **B2 没写** ⚠️

| 题 | 卷面标记 | 你的判断 | 正确答案 | 结果 |
|---|---|---|---|---|
| B1 | ✓ | T | **True** | ✅ |
| B2 | **（无标记）** | — | **False** | ❌ **漏答**（最多丢 2 分） |
| B3 | ✗ | F | **False** | ✅ 判断对 |
| B4 | ✓ | T | **True** | ✅ |
| B5 | ✗ | F | **False** | ✅ 判断对 |

**两个提醒**

1. **B2 是空的**：题面上只在 "Colour printing mixes red, green and blue light" 下面划了线，没有写 T/F。若答题本里也没写，这题 **2 分全失**。
2. **B3、B5 你选了 F，按规则必须各写一句"哪里错了"**。只圈 F 不写原因，通常只给判断分（各 1 分）；写满才拿满 2 分。

### 结论：前 25 分里唯一的失分风险

- **Part A：一处没错。**
- **Part B：判断没有错，但 B2 漏答、B3/B5 缺一句纠正。**

---

## 1. Part A　选择题（15 × 1 = 15 分）

### 1.1 答案速查

| 题 | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 标准答案 | **B** | **A** | **D** | **C** | **B** | **A** | **C** | **D** | **B** | **C** | **A** | **D** | **C** | **A** | **B** |
| 卷面手写 | B | A | D | C | B | A | C | D | B | C | A | D | C | A | B |

### 1.2 逐题解析

**A1 → B　Usability（可用性）**
题干给的信息是**功能齐全**（every feature customers need），但**错误多、结账耗时长**——这正是可用性的两个核心度量：**错误率**与**任务完成时间/效率**。
- A Learnability 错：易学性只解释"第一次会不会用"，不解释"用了还会出错且慢"。
- C Security、D Portability 与题干无关（不是安全漏洞，也不是跨平台移植）。
- 回看：`讲义` 1.2 / 第 7 章「可用性」；`Tut` W5（usability 作为 non-functional requirement 的四项指标）。

**A2 → A　Cognitive psychology（认知心理学）**
HCI 从认知心理学获得关于**感知、记忆、问题解决、注意**的知识——课件明确把"人的信息加工"标为 H 类知识来源。
- B/C/D（网络、数据库、编译原理）都是**技术**学科，不提供"人怎么想"的知识。
- 回看：`讲义` 1.6（多学科）+ 2.1（人是信息处理机）。

**A3 → D　Chunking, based on Miller's law**
`3-3-4` 分组的本质是**把 10 个数字变成 3 个组块（chunk）**，把记忆单位压到 **7±2** 以内。
- A Fitts' law 管**指向动作的时间**，与记忆无关。
- B Response-time limits 管**等待**（如 0.1 s / 1 s / 10 s 三档），与分组无关。
- C Colour constancy 是**颜色恒常性**（知觉），与记忆无关。
- 回看：`讲义` 2.1 补充（记忆三层 + chunking）；`Tut` W6（Miller 与设计）。

**A4 → C　把按钮做大、放得离拇指更近**
Fitts：`MT = a + b·log₂(2A/W)` → **W 变大、A 变小 → ID 降低 → 时间缩短**。
- A 把按钮变小并放到远角，是**反向操作**（ID 最大）。
- B 加长标签文字会把目标变窄或更拥挤，没有帮助。
- D 只改颜色，改变的是**可发现性/识别**，不是运动时间。
- 回看：`讲义` 2.4.2–2.4.5；`Tut` W7-1（Fitts 在界面上的用法）。

**A5 → B　用户心智模型与系统行为不一致**
「关窗 = 自动保存」是用户的**心智模型**；系统实际丢弃修改，两者**不匹配**（mental model mismatch）。
- A 低帧率是性能问题；C lexical error 指按键/字符层面的错；D 色盲是感知通道问题——都与"以为保存了其实没保存"无关。
- 回看：`讲义` 3.5.5（心智模型冲突）；`Tut` W9（false affordance 的同类错误）。

**A6 → A　注意力漂移，用户可能直接离开**
10 秒无响应且**没有任何进度指示**，最大的风险是用户不知道系统在干什么 → 注意力转移、放弃任务。这正是「**系统状态可见（Visibility of system status）**」的反面教材。
- B 短时记忆过载：10 秒的等待主要消耗的是**耐心/注意**，不是要求用户记住中间结果。
- C 视锥疲劳：长时间聚焦才会发生，10 秒不成立。
- D 与题干相反（用户根本注意不到任何响应）。
- 回看：`讲义` 1.2（TMI 的"提供反馈"药方）+ 4.2.2；`Tut` W7-1（feedback 的作用）。

**A7 → C　视杆细胞比视锥更敏感，所以暗光下颜色知觉变弱**
暗光（scotopic）条件下是 **rods 主导**；rods 对光更敏感但**不分辨颜色**，所以颜色变淡。
- A 说反了（cones 需要更强的光）。
- B「两种细胞都停止工作」显然错。
- D rods 不检测颜色（这是最常见的错误说法）。
- 回看：`讲义` 3.1.1（rods/cones）+ 3.1.4（颜色维度的物理基础）。

**A8 → D　RGB（additive，加色）**
屏幕**发光**，把红绿蓝光叠加 → **加色法**。
- A CMYK 是**印刷**的**减色法**（油墨吸收光）。
- B Pantone 是专色油墨体系；C 灰度与"混光"无关。
- 回看：`讲义` 3.1.4；`Tut` W8/B2 的对照点（这道题与判断题 B2 是同一考点）。

**A9 → B　Multimodal output（多模态输出）**
同一结果用**语音 + 屏幕**两个通道给出 → 多模态输出（对听障/嘈杂环境/需要确认的场景都更稳）。
- A 批处理是"成组、无交互"的老式计算模式；C 命令行是**输入方式**；D「单通道反馈」与"语音+屏幕"直接矛盾。
- 回看：`讲义` 4.7.5（多模态理由）；`Tut` W9（notifications 作为 affordance）。

**A10 → C　需求是 stakeholder 的需要；规格是分析后描述系统特性与行为的技术文档**
- A 把两者**说反了**（最典型的干扰项）。
- B「同义」错；D「需求在代码写完之后才写」与生命周期相反（需求在最前）。
- 回看：`Tut` W5 第 1.1 节（requirement vs specification 对照表）。

**A11 → A　"New users must be trained for less than 2 hours"**
这是**可用性**类的非功能需求（可度量：< 2 小时）。
- B 让医生写病历、C 允许电子处方、D 与科室 PC 同步——都是「系统必须做的动作」，属**功能需求**。
- 快速判断法：**句子里是"允许/创建/同步/查看"这类动词 → 功能；是"多长时间/多快/多安全/多易用"这类程度 → 非功能。**
- 回看：`Tut` W5 第 1.2 节。

**A12 → D　"The average response time must be less than 5 seconds on the local network"**
**可度量** = 有指标 + 有阈值 + 有条件（平均响应时间 < 5 s，且限定在局域网）。
- A「fast」、B「user-friendly」、C「feel happy」都**无法验收**——没有数字、没有场景。
- 回看：`Tut` W5（"both need to be clear, specific, and defined in a measurable way"）。

**A13 → C　Syntactic（句法层：输入输出的顺序）**
问题在**顺序**：付款被放在"选商品"之前。用户点来点去是顺序不合理，不是按钮长得怪（lexical），也不是数据被改错（semantic）。
- A lexical 指形状/按键；B semantic 指对数据的实际影响；D「physical」不是对话层次，是个伪选项。
- 回看：`讲义` 4.2.2；`Tut` W7-2 第 4.1 节（图书馆自助机的同型例子）。

**A14 → A　圆圈是状态，箭头是用户动作/事件**
STN：`○ 状态`、`→ 转移（标注触发事件）`，可自环、可回到上层。
- B 把两者说反；C「圆圈只是屏幕」不对（状态也可以是"处理中"这类内部状态）；D 完全无关。
- 回看：`讲义` 4.4.1；`Tut` W7-1 第 3.3 节。

**A15 → B　Part-of-speech tagging（词性标注）**
给每个词贴名词/动词/形容词标签，就是 **POS tagging**。
- A 指代消解管 `it` 指谁；C 分词管"怎么切词"；D 语义搜索是应用，不是这个任务。
- 回看：`讲义` 4.5.3（NLP 流水线表）。

---

## 2. Part B　判断题（5 × 2 = 10 分）

### 2.0 评分规则（先看清楚，这是最容易丢分的地方）

> **T**：只需圈 T，**不需要解释**。
> **F**：圈 F 之后，**必须用一句话说明"哪里错了"**。只圈 F 不写原因，通常拿不到那 2 分（最多给 1 分判断分）。

### 2.1 答案与一句话纠正

| 题 | 判断 | 一句话纠正 / 依据 |
|---|---|---|
| **B1** | **True** | Miller：短时记忆约 **7±2 个组块**；菜单项过长时应**分组（chunking）**。陈述正确，无需解释。 |
| **B2** | **False** | **印刷是 CMYK 的减色法（油墨吸收光）；RGB 加色法是屏幕发光**。原句把"印刷"和"加色 RGB"混在一起。 |
| **B3** | **False** | 这句话描述的是 **specification（规格）**；**requirement 是 stakeholder 的需要**。 |
| **B4** | **True** | 非功能需求确实包含 **usability（如培训时长）**，且同样要**精确、可度量**。 |
| **B5** | **False** | **escape（如 Cancel）恰恰只画一条共享弧**，表示"在子对话内任意位置都可用"；在每个状态各画一条会变成意大利面式的重复。 |

### 2.2 逐题说明

**B1　True**
- 判据：Miller 的 7±2 是**组块**容量；"长列表要分组"是它的标准设计推论。
- 注意别被"2 marks"骗到——T 题不写解释也给满分，但写了也不算错（只要不写出错误理由）。

**B2　False**（本题与 A8 是一对）
- 错在两点：① **印刷不是 RGB**；② **加色/减色搞反了**。
- 推荐写法（一句话）：*"Colour printing uses CMYK ink, which is subtractive; RGB additive mixing applies to screens that emit light."*
- 加分点：能同时说出 **subtractive（减色）** 与 **additive（加色）** 两个词。

**B3　False**
- 这是把 A10 的定义**反着写**。判断题最爱用"把 specification 的定义安到 requirement 头上"。
- 推荐写法：*"This describes a specification; a requirement is a stakeholder need."*

**B4　True**
- 依据：Week 5 的 non-functional 分类里，**usability** 就是"对谁易用、需要多少培训、错误率、可访问性"；并且课件强调两类需求都要**可度量**。

**B5　False**
- 依据：STN 里 escape 弧的设计目的就是**避免在每个状态重复画同一条转移**（否则图会变成"spaghetti of identical behaviours"）。
- 推荐写法：*"An escape is drawn once as a shared arc active everywhere inside the sub-dialog."*

---

## 3. Part C　案例题（C1 3 + C2 4 + C3 4 = 11 分）

### C1（3 分）图书馆自助借书 App

> 馆长原话：「Students must be able to renew books. The app must be fast and easy to use for first-year students.」

**(a) 1 分：哪部分是功能需求，哪部分是非功能需求**

| 部分 | 类型 | 理由 |
|---|---|---|
| Students must be able to **renew books** | **Functional** | 这是系统必须**做**的动作（动词短语） |
| The app must be **fast** | **Non-functional（performance）** | 质量/程度，不是动作 |
| **easy to use for first-year students** | **Non-functional（usability）** | 对特定人群的易用程度 |

> 只写"renew books 是功能，fast/easy 是非功能"即可得 1 分；能标出 performance / usability 更稳。

**(b) 2 分：把 "fast" 和 "easy to use" 改写成可度量的非功能需求**

- **fast →** *"On the campus Wi-Fi, 95% of search and renewal actions must return a result **within 2 seconds**."*
  （可度量三要素：**指标**（响应时间）+ **阈值**（2 s）+ **条件**（校园 Wi-Fi、95% 请求））
- **easy to use →** *"A first-year student with no training must complete a book renewal in **no more than 3 steps and 60 seconds**, with **≥ 90% success** among 10 first-year testers."*
  （把"易用"落到**步数 + 时间 + 成功率 + 测试人群**）

> **评分点**：每句 1 分 = 0.5 分"有数字/阈值" + 0.5 分"说清了条件或人群"。写成"要更快一点""更友好"不得分。

**易错**：
- 把"fast"改成"必须很快（as fast as possible）"——仍不可度量；
- 只给数字不给条件（"响应时间 2 秒"——在什么网络、什么设备下？）。

---

### C2（4 分）手机银行 App 的 12 个图标

> 情况：顶部一行 12 个**同样大小的小图标**，主功能「Transfer」是其中之一，位于**屏幕顶角**。用户反馈"难找、难按"；另有用户以为点 Transfer 就立刻转账，实际 App 还要**二次确认**。

**(a) 2 分：解释"Transfer 难按"的定律 + 一条设计上的原因**

- **定律**：**Fitts' law**。`MT = a + b·log₂(2A/W)`（Shannon 式：`ID = log₂(A/W + 1)`）。
- **设计原因（任一条）**：
  - 图标**太小**（W 小）→ ID 大 → 移动时间与出错率都上升；
  - 位于**屏幕顶角**，离握持时的**拇指**最远（A 大）→ ID 更大；
  - 12 个**同尺寸、无标签**的图标互相干扰，**目标之间距离近**，容易误触邻近图标。
- 一句话答法：*"Fitts' law: ID grows with distance A and shrinks with target width W. Transfer is a small target in the top corner — far from the thumb and smaller than a comfortable touch target — so its ID, and therefore movement time and error rate, are high."*

**评分**：点名 **Fitts** 1 分；把"小 / 远 / 挤"之一与 ID 或时间联系起来 1 分。

**(b) 1 分：用 Miller's law 改这 12 个图标**

- **把 12 个图标分组**（如 3 组 × 4 个，或按"转账 / 查询 / 设置"分组），每组不超过 **7±2** 个；
- 或**减少同屏数量**：只放 4–5 个高频功能，其余收进 "More"；
- 或把 **Transfer 提升为主操作**（大按钮 + 文字标签），其余降级。

> 关键：**Miller 管的是"一次要处理/记住多少个组块"，不是"屏幕上最多放几个按钮"**。写"分组后每组 ≤ 7"最稳。

**(c) 1 分：用户以为"点了就转账"、实际还要二次确认——这个不一致叫什么**

- 标准答案：**（用户）心智模型与系统行为不一致 / mental model mismatch**；
- 可接受的等价说法：**Gulf of Evaluation**（用户无法从界面判断系统处于什么状态、下一步会怎样）或 **mental model clash**。
- 不要答"lexical error"（那是按键/字符层）或"false affordance"（那是"看起来能点其实不能"）。

---

### C3（4 分）音乐 App 的 STN

> **题干（从第 6 张照片辨认；草稿主要压在三个状态名上，文字本身可读）**
> A music app has three states: **Home**, **Playing** and **Paused**. From Home, tapping a song opens Playing. In Playing, tapping **Pause** gives Paused; in Paused, tapping **Play** returns to Playing. Pressing **Back**, in either Playing or Paused, returns to Home.
> **(a)** Draw the State Transition Network. Show the start state, and label every state and every arc. **(3)**
> **(b)** Why can Back be drawn as one shared escape arc rather than on every state? **(1)**

#### (a) 3 分：作图

**状态集（3 个）**：`Home`、`Playing`、`Paused`。**起始状态 = Home**（用实心点或一条"无来源"的入箭头标出）。

**转移表（先列表再画，最不容易漏标签）**

| 当前状态 | 事件 | 下一状态 |
|---|---|---|
| **Home**（start ●） | tap song | Playing |
| Playing | tap Pause | Paused |
| Paused | tap Play | Playing |
| Playing | **Back** | Home |
| Paused | **Back** | Home |

**画法一（常规，两条 Back 弧，最稳）**

按上面的转移表逐行画：三个圈 `Home / Playing / Paused`，画四条"前进/切换"弧（`tap song`、`tap Pause`、`tap Play`），再从 Playing 和 Paused 各画一条 `Back` 指回 Home。

**画法二（把 Back 收成一条共享 escape 弧，正好呼应 (b)）**

```
                      tap song
        ● ─────────────────────► ( Home )
                                    ▲
                                    │  Back (escape)
                                    │
                   ┌──────────────────┴─────────────────┐
                   │ player sub-dialog                  │
                   │ ( Playing )  <=>  ( Paused )       │
                   │ tap Pause  <->  tap Play           │
                   └────────────────────────────────────┘
```

两种画法都给满分；**画法二更好地表达"Back 在子对话内处处可用"**，也直接为 (b) 做了铺垫。

**同一张图的 Mermaid 版**（支持 Mermaid 的编辑器里会自动渲染成状态图；不支持时上面的代码仍然可读）：

```mermaid
stateDiagram-v2
    [*] --> Home
    Home --> Playing : tap song
    Playing --> Paused : tap Pause
    Paused --> Playing : tap Play
    Playing --> Home : Back
    Paused --> Home : Back
```

**评分（3 分）**

| 要点 | 分 |
|---|---|
| 三个状态齐全、命名正确 | 1 |
| **起始状态标出**（Home 上的实心点/入箭头） | 1 |
| **每条弧都有标签**：`tap song`、`tap Pause`、`tap Play`、`Back`（两条或一条 escape 均可） | 1 |

**常见错误**

- 只画三个圈、箭头没标签 → 直接丢 1 分（题目原文 *label every state and every arc* 是在提醒这一点）；
- 把 `Paused → Playing` 标成 `tap Play` 却把 `Home → Playing` 也标成 `Play`（应区分 **tap a song** 与 **tap Play**）；
- 从 **Home** 也画一条 Back（题干只说 *in either Playing or Paused*）；
- 忘了起始标记（STN 没有初始态就不完整，和期末卷的判分口径一致）。

#### (b) 1 分：为什么 Back 可以只画一条共享 escape 弧

**标准答案要点（任说对一句即可）**

1. Back 在**子对话内部处处可用、效果相同**（都回 Home），因此它是**同一个转移**，画一次就足以表达语义；
2. 若在每个状态上各画一条，会得到**大量重复的弧**（spaghetti of identical behaviours），图变乱、变难读，却**没有增加任何信息**；
3. 这正是 STN 处理 **escape / help** 的标准做法：**escape 画在子对话的"边界"上、在元层（meta level）统一处理**，而不是逐状态复制。

> 参考表述：*"Back is available from every state inside the player sub-dialog with the same effect, so one escape arc drawn at the sub-dialog boundary expresses it completely; repeating it on each state only adds identical arcs and makes the diagram unreadable."*

**⚠️ 这题与 Part B 的 B5 是同一个知识点（互为镜像）**：B5 说"escape 必须画在每个状态上、不允许共享"→ **False**；C3(b) 让你说**为什么共享是对的**。同一份卷子考了两次，说明这个点命题人很在意——期末也会以同样方式出现。

- 回看：`讲义` 4.4.1（符号）、4.4.7（escape 与 help 的元层处理）；`Tut` W7-1 第 3.3 节、W7-2 第 4.2 节。

#### 关于你卷面的草稿

照片上能看到 `H`、`Pl`、`Pa` 三个圈、一条起始箭头，以及 "STN""Back""arc""not…" 的标注——**状态集和起始态是对的，思路没错**；从草稿看，缺的主要是**每条弧上的事件标签**（尤其是 `tap song` 与 `tap Pause/Play` 的区分），以及 Back 到底画一条还是两条的取舍（两种都行，但要与 (b) 的说法一致）。

---

## 4. 复盘：这张卷子到底考了什么

| 题 | 考点 | 材料位置 |
|---|---|---|
| A1 | 可用性的两个度量（错误率、任务时间） | `Tut` W5 · `讲义` 1.2 |
| A2 | HCI 的多学科来源（认知心理学） | `讲义` 1.6 |
| A3 | Miller 7±2 与 chunking | `讲义` 2.1 · `Tut` W6 |
| A4 | Fitts：W↑、A↓ → ID↓ | `讲义` 2.4 |
| A5 | 心智模型不匹配 | `讲义` 3.5.5 · `Tut` W9 |
| A6 | 反馈 / 系统状态可见 | `讲义` 1.2、4.2.2 · `Tut` W7-1 |
| A7 | rods vs cones（暗光视觉） | `讲义` 3.1.1、3.1.4 |
| A8 | RGB 加色 vs CMYK 减色 | `讲义` 3.1.4 |
| A9 | 多模态输出 | `讲义` 4.7.5 |
| A10–A12 | requirement vs specification；功能/非功能；可度量 | `Tut` W5（**整份 tutorial 的核心**） |
| A13 | 对话三层：syntactic | `讲义` 4.2.2 · `Tut` W7-2 |
| A14 | STN 符号 | `讲义` 4.4.1 · `Tut` W7-1 |
| A15 | NLP：POS tagging | `讲义` 4.5.3 |
| B1 | Miller 的设计推论 | 同上 |
| B2 | 加色/减色（与 A8 成对） | `讲义` 3.1.4 |
| B3 | specification 的定义（与 A10 成对） | `Tut` W5 |
| B4 | 非功能需求的分类与可度量 | `Tut` W5 |
| B5 | STN 的 escape 弧 | `Tut` W7-1、W7-2 |
| C1 | 功能/非功能 + 改写为可度量 | `Tut` W5 |
| C2 | Fitts + Miller + 心智模型（**三个概念一题串起来**） | `讲义` 2.4、2.1、3.5.5 |
| C3 | STN 作图（三状态 + 起始态 + 每条弧的标签）与 escape 弧 | `讲义` 4.4 · `Tut` W7-1 |

**观察到的命题偏好**（对期末也有用）：
1. **不考名词解释**，全部放进**情境**里考（"哪个质量弱""哪个定律支持"）；
2. **喜欢成对出现**：A8↔B2（加色/减色）、A10↔B3（需求/规格）、A3↔B1（Miller）、A11↔C1（可度量）、**B5↔C3(b)（escape 是否可共享——同一知识点正反两面各考一次）**；
3. **Week 5（需求与规格）权重很高**：A10、A11、A12、B3、B4、C1 一共 **10/36 分**——一次 tutorial 占了三分之一；
4. 每道案例题都要求**点名术语 + 落到题干细节**，泛泛而谈拿不到分（与期末卷同一套路）。
5. **作图题的给分点非常机械**：状态齐不齐、起始态有没有标、**每条弧有没有标签**。这张卷子 3 分里就有 1 分只看标签，漏标等于白画。

---

## 5. 如果只能补三件事

1. **把"可度量"练成条件反射**：给一个形容词（fast / easy / secure / reliable），10 秒内说出"指标 + 阈值 + 条件"。C1(b) 就是原题。
2. **记住两对定义**：requirement vs specification（Tut W5）、functional vs non-functional（动词 vs 程度）。A10–A12、B3、B4 全靠这两对。
3. **Fitts 要会"指认"**：给一个界面，先说"这是 Fitts 问题"，再说 A 和 W 各是什么、往哪个方向改。C2(a) 是模板。
