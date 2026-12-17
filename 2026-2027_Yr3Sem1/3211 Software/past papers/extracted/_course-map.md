# 课件定位表：考点 → 讲次 / 页码

> 用途：复习时按考点直接翻到课件那一页；出题/答题时引用页码（格式 `【L06 p12】` = 第 06 讲第 12 页，PDF 页码含封面）。
> 页码均已在 2026/27 版课件上逐一核实。

## 讲次索引

| 编号 | 文件 | 主题 | 页数 |
|---|---|---|---|
| L00 | `00. Course Introduction.pdf` | 课程介绍 | 5 |
| L01 | `01. Introduction to Software Engineering.pdf` | 软件工程导论 | 23 |
| L02 | `02. Software Processes.pdf` | 软件过程 | 36 |
| L03 | `03. Agile Software Development.pdf` | 敏捷开发 | 31 |
| L04 | `04. Requirements Engineering.pdf` | 需求工程 | 42 |
| L05 | `05. System Modelling.pdf` | 系统建模 | 33 |
| L06 | `06. Architectural Design.pdf` | 架构设计 | 33 |
| L07 | `07. Structured Software Development.pdf` | 结构化开发 | 40+ |
| L08 | `08. Object-Oriented Analysis, Design, and Programming.pdf` | OOAD + GRASP/SOLID | 55 |
| L08b | `08. A Brief Introduction to OOP in Java.pdf` | Java/OOP 补充 | — |
| L09 | `09. Software Testing.pdf` | 软件测试 | 35 |
| L10 | `10. Software Evolution.pdf` | 软件演化 | 30 |
| L11 | `11. Software Reuse.pdf` | 软件复用 | 38 |
| L12 | `12. Distributed Software Engineering.pdf` | 分布式（**不考**） | — |
| L13 | `13. software-engineering_claude-code-download.pdf` | Vibe Coding（**不考**） | — |

> `Final_Exam_Scope.md` 明示：**Lecture 12 与 13 不考**。

---

## 一、按 `Final_Exam_Scope.md` 关键词逐条定位

| 关键词 | 定位 | 备注 |
|---|---|---|
| software dependability, trustworthiness, efficiency | **L01 p6–8, p23** | 三者的定义与关系 |
| classical vs modern view of maintenance | **L10 p6** | 现代观：incremental changes 而非 architectural overhaul |
| plan-driven vs agile process | **L02 p5** | "most practical processes include elements of both" |
| the waterfall model | **L02 p13–14** | p13 五阶段；p14 缺陷 + 三类适用系统 |
| incremental development | **L02 p15–16, p24–25** | p16 benefits/problems；p25 delivery 版 |
| verification vs validation | **L02 p10；L09 p4** | V&V 与 validation/defect testing 的对应 |
| software process performance / capability / maturity | **L02 p27–28** | p27 三维度表；p28 高速公路类比 |
| staged vs targeted improvement (CMMI) | **L02 p31–32** | V2.0 术语：staged / **targeted**（旧称 continuous） |
| agile principles | **L03 p4** | 敏捷宣言 + 五条原则表 |
| test-driven development | **L03 p14–15, p19** | p15 是 TDD 的三大问题 |
| refactoring | **L03 p11–12；L10 p15** | p11 design-for-change vs refactoring |
| pair programming | **L03 p18** | 四条 benefits |
| scrum method | **L03 p23–27** | p25 sprint cycle；p27 术语表（product backlog 等） |
| functional vs non-functional requirements | **L04 p8–13** | p10 NFR 派生 FR；p11 可验证 NFR；p12 度量表 |
| requirements elicitation | **L04 p17–23** | p21 访谈（open/closed）；p22 观察法 |
| requirements validity/consistency/completeness/realism/verifiability | **L04 p35** | 五种 check，一字不差 |
| requirements traceability matrix | **L04 p38** | backward / forward traceability |
| UML: use case | **L05 p22–24** | include vs extend 在 p23 |
| UML: sequence | **L05 p25–28** | p26 loop 框；p27 alt/opt 框 |
| UML: class | **L05 p9–18** | p12 六种关系；p16 聚合 vs 组合；p15 重数 |
| architecture and non-functional requirements | **L06 p5** | ★ performance/security/safety/availability/maintainability → 架构对策，页脚点明"存在冲突" |
| architectural patterns: MVC | **L06 p10, p12** | p10 模式表；**p12 组织图（2023 Q23 原图）** |
| architectural patterns: layered | **L06 p14–15** | p15 表含 when-used（multi-level security） |
| architectural patterns: client-server | **L06 p19–20** | p20 缺点：单点故障 + 性能不可预测 |
| architectural patterns: repository | **L06 p17–18** | **p18 末尾两行给出 repository vs blackboard** |
| architectural patterns: pipe-and-filter | **L06 p21–22** | 适合批处理，不适合交互系统 |
| （补充）event-driven | **L06 p23–24** | 不在考纲关键词内但同属六模式 |
| DFD leveling and balancing | **L07 p14–20** | p14 四个符号 + leveling/balancing |
| cohesion vs coupling | **L07 p29–30** | p30 两个设计对比（高/低内聚耦合） |
| Doing and knowing responsibilities | **L08 p16** | RDD 的两类职责 |
| GRASP and SOLID | **L08 p23–24, p29；p39–42** | p24 九原则一页表 |
| Validation vs. defect testing | **L09 p4** | ★ "successful test" 两种相反定义 |
| Development vs. release vs. user testing | **L09 p5, p7, p21, p28** | p5 三阶段模型图 |
| Partition testing and boundary value analysis | **L09 p10–12** | p11 BVA 的三圈（just outside / on / just inside） |
| Black- vs white-box testing | **L09 p7–8** | p8 coverage fallacy |
| Alpha/Beta testing | **L09 p29** | 三型用户测试（含 acceptance） |
| change management | **L10 p4** | ★ 变更管理流程图（2024 Q26 原图） |
| handover problems | **L10 p5** | agile↔plan-based 双向错配 |
| technical debt | **L10 p7** | 本金/利息/破产 + 四象限 |
| Software reengineering vs. refactoring | **L10 p15** | 预防性 vs 事后改造 |
| Distributed vs. centralized version control | **L10 p20, p22–24** | p20 架构对比；p23 分支成本；p24 合并质量 |
| application framework | **L11 p7–12** | p9–11 Swing；p12 Spring |
| application framework vs software product line | **L11 p18** | 一张对比表 |
| component characteristics | **L11 p21** | composable/deployable/documented/independent/standardized |
| CBSE processes | **L11 p26** | development **for** reuse vs **with** reuse |
| Service-oriented vs component-based SE | **L11 p28** | ★ 三条对比即 2023 Q26(1) 答案 |

---

## 二、必须能背下来的"图页"清单

这四页是图形题的唯一来源，考前务必看原图：

| 页 | 图 | 对应真题 |
|---|---|---|
| **L06 p12** | The Organization of The Model-View-Controller | 2023 Q23(1) 12 空；2024 Q23(2) 可引用 |
| **L10 p4** | 变更管理流程图（Stakeholder / Customer support / CCB / Development 四泳道） | 2024 Q26(1) A–F 六空 |
| **L06 p18** | Repository Architecture 表 + 页末两行 repository/blackboard 定义 | 2025 Q23(4) |
| **L02 p33** | CMMI 五级 × 组织状态 × 过程能力 × 项目绩效 大表 | 2023 Q21(2)(3) |

> **不在课件里的图**：2023 Q26(3) 的 reuse-oriented requirements engineering 流程图。课件 L02 p17–18 只有文字（Integration and configuration / Reuse-oriented SE 的优缺点），图形需按逻辑推（见 `_answer-artifacts.md`）。

---

## 三、按题型反查（做答案时最快的路径）

| 题型 | 先看 | 再看 |
|---|---|---|
| 过程模型（瀑布/增量） | L02 p13–16 | L02 p20–25（应对变更） |
| 敏捷/XP/Scrum | L03 p4（原则）→ p19（实践表）→ p20（映射） | L03 p23–27（Scrum） |
| CMMI | L02 p27（三概念）→ p33（五级） | L02 p31–32（两种改进路径） |
| 需求工程 | L04 p8–13（FR/NFR）→ p15（三类活动） | p35（五种 check）、p38（追溯矩阵） |
| 建模 | L05 p12（关系）→ p15–16（重数/聚合） | p25–27（时序图元素与框） |
| 架构 | L06 p5（NFR→对策）→ p10/15/18/20（四模式表） | p12（MVC 图） |
| 测试 | L09 p4（两种成功）→ p8（覆盖率）→ p11（BVA） | p21–22（release）、p28–29（user） |
| 演化 | L10 p3–4（变更管理）→ p9–14（遗留系统） | p20–24（版本控制） |
| 复用 | L11 p28（组件 vs 服务）→ p24–25（容器） | p18（框架 vs 产品线）、p26（CBSE 过程） |
