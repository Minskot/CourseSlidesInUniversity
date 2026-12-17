# COMP3211 · Assignment 2 复习讲义

> 课程：COMP3211 Software Engineering（Fall 2026, Prof. Max Yu Pei）
> Release 2026-10-31 · **Due 2026-11-12 14:00**（Canvas 提交，必须打字排版成 PDF）
> 本讲义只讲**考点、方法与判据**，不含作业答案。写完作业后可以用它反向自查。
> 用法：先按第 1–4 章把每类题的方法过一遍 → 做每章末尾的"动笔练习"→ 再动笔写作业 → 最后用第 5、6 章收尾。

---

## 0. 作业地图

### 0.1 四道题与课件对应

| 题号 | 内容 | 分值 | 对应课件 | 题型 | 复习章节 | 建议用时 |
|---|---|---:|---|---|---|---|
| 1 | Class Diagram（订单管理系统） | 13 | 05 System Modelling §9–19；08 OOA/D §7–13 | 建模画图 | §1 | 45 min |
| 2 | Architectural Design（迁移到客户-服务器） | 12 | 06 Architectural Design §14–15, §19–20 | 短论述（6 分 ×2，各 <200 words） | §2 | 30 min |
| 3 | Software Testing（分区测试 + 分支覆盖） | 12 | 09 Software Testing §8, §10–11 | 设计测试表 | §3 | 60 min |
| 4 | Software Maintenance（版本管理） | 13 | 10 Software Evolution §17–20, §27 | 概念对比 + 列举（4 分 + 3×3 分） | §4 | 30 min |
| — | 排版、检查、导出 PDF | — | — | — | §6 | 25 min |

合计 50 分。**先写稳的（Q4 → Q2 → Q1 → Q3），把不确定的测试表放最后**，因为它最耗时且最容易返工。

### 0.2 分数是怎么丢的（先记住这个）

| 题 | 最常见的丢分方式 | 代价 |
|---|---|---|
| Q1 | 漏标多重性、把泛化画成关联、把明细行画成关联而非组合 | 每题元素各占分，漏一项就掉 1–2 分 |
| Q1 | 多写了题面没要求的东西（类型、参数、getter/setter、关联名、可导航箭头） | 违反 Note，可能整项不给分 |
| Q2 | 只写"更高效/更灵活"没有机制；两个设计写了同一个优点；超 200 词 | 6 分只拿到 1–2 分 |
| Q3 | 只枚举"看起来不同"的输入，没意识到要覆盖**所有可行的覆盖签名** | 12 分直接掉一半 |
| Q3 | 表格里写了不可能发生的组合（例如某条件只能为 true 却写了 true,false） | 该行判错 |
| Q4 | 只答"集中式有一个服务器"而没有回答"工作区里有什么" | 4 分的题只拿 2 分 |

---

## 1. UML 类图（Q1，13 分）

### 1.1 先读题面的四条 Note——它们决定了你能画什么

作业原话逐条翻译成"操作规范"：

| 题面 Note | 意思 | 后果 |
|---|---|---|
| No need to specify the accessibility of the attributes or operations | 不用写 `+` `-` `#` | 别画可见性符号 |
| Explicitly specify the attributes; do not include attribute types or getter/setter operations | 属性名要写，但**不写类型**，**不写 getter/setter** | `name` ✅，`name: String` ❌，`getName()` ❌ |
| Explicitly specify the operations; do not include operation parameters or return types | 操作名要写，但**不写参数、不写返回类型** | `restock()` ✅，`restock(amount: int): void` ❌ |
| Choose the appropriate types of associations (association, aggregation, composition), specify the association multiplicities, but not the association names or navigability | 关系**类型**和**多重性**必须写；**关联名不写、箭头（可导航性）不画** | 见 §1.3 |

> 判分逻辑：`13 分 ≈ 类的划分 + 属性与操作 + 每条关系的类型与两个端点的多重性`。**多重性是按端点逐个给分的**，一条线两端的数字都要写。

### 1.2 类框的写法

三格矩形：**类名 → 属性 → 操作**（后两格可以为空）。

- 类名：名词单数、首字母大写（`Order`，不是 `Orders` / `order`）。
- 属性：名词或名词短语（`title`、`balance`），不要写成方法（`balance` ✅，`getBalance` ❌）。
- 操作：动词开头（`withdraw`、`restock`、`transfer`），**不加括号里的参数**，但保留空括号更规范（`withdraw()`）。
- 操作从哪里来？只有题面出现"能做什么/会被怎样操作"的句子时才写。**推导出来的能力不写**（例如"金额 = 单价 × 数量"默认是查询结果，不必然要写成操作）。

### 1.3 五种关系：符号、语义、判据

```
依赖   A ┄┄┄┄> B        虚线 + 开放箭头，指向被依赖者
关联   A ────── B        实线（题面要求不画箭头 → 只用实线）
聚合   A ◇───── B        实线 + 空心菱形，菱形画在"整体"端
组合   A ◆───── B        实线 + 实心菱形，菱形画在"整体"端
泛化   A ──────▷ B       实线 + 空心三角，三角指向父类（A 继承 B）
```

| 关系 | 语义 | 一句话判据 | 生命周期 | 能否共享 |
|---|---|---|---|---|
| 依赖 Dependency | A 用一下 B（参数、局部变量、临时调用） | "A 的代码里提到了 B，但 A 不长期持有 B" | 无关 | 无关 |
| 关联 Association | A 长期持有/知道 B（属性引用） | "A 需要记住是哪个 B" | 各自独立 | 可被多个 A 引用 |
| 聚合 Aggregation | A 由 B 组成（part-of，弱） | "B 是 A 的一部分，但 B 可以属于别的整体，也可以脱离 A 活着" | 各自独立 | **可以**被多个整体共享 |
| 组合 Composition | A 由 B 组成（part-of，强） | "B 只属于这一个 A，A 没了 B 就没意义；通常由 A 负责创建 B" | **绑定** | **不可以**共享 |
| 泛化 Generalization | B is-a A（继承） | "B 是 A 的一种" | 继承 | — |

### 1.4 聚合 vs 组合：三问法（这里最容易丢分）

对"整体 A — 部件 B"这条候选关系，依次问三个问题：

| # | 问 | 若答"是" | 若答"否" |
|---|---|---|---|
| 1 | 同一个 B 实例能不能同时属于两个不同的 A？ | 偏向**聚合** | 偏向组合 |
| 2 | A 被删除时，B 是否也必然消失、再也无意义？ | 偏向**组合** | 偏向聚合/关联 |
| 3 | 题面是否暗示"创建 B 时必须指定 A / 由 A 自动接收 B"？ | 偏向**组合**（创建权在整体手里） | 看 1、2 |

| 例子 | 判定 | 理由 |
|---|---|---|
| 课程表（Curriculum）— 课程（Course） | 聚合 | 同一门课可出现在多个培养方案里 |
| 教学楼（Building）— 房间（Room） | 聚合（06 讲画的是聚合） | 讲义的写法是"楼包含房间"，房间可被重新分配；若题面说"房间随楼建随楼拆"则改为组合 |
| 订单（Order）— 订单明细（OrderItem） | **组合** | 明细只属于这一张单，删单则明细无意义，且明细由单创建 |
| 借阅单（Loan）— 会员（Member） | 关联 | 会员独立存在，与借阅单是"谁借了"的关系 |
| 处方（Prescription）— 处方明细（PrescriptionItem） | **组合** | 同上 |

> 口诀：**"整体—部件 + 生命周期绑定 + 不可共享" → 组合**；"整体—部件 + 可共享/可独立" → 聚合；"只是互相知道" → 关联。

### 1.5 多重性：从两个方向各问一次

一条关系有两个端点，**每个端点上的数字回答"对面的一个实例，对应本端几个实例"**。务必两个方向都问：

1. 一个 A，对应几个 B？（写在与 B 相邻的端点上）
2. 一个 B，对应几个 A？（写在与 A 相邻的端点上）

| 写法 | 含义 | 典型场景 |
|---|---|---|
| `1` | 恰好一个 | 明细必须属于唯一一张单 |
| `0..1` | 零或一个（可选） | 一个国家最多一个首都 |
| `1..*` | 至少一个 | 一张单至少有一条明细 |
| `*` 或 `0..*` | 零个或多个 | 一个客户可以有零到多张订单 |
| `2`、`3..5` | 精确数量/范围 | 一栋楼 2 部电梯 |

**取值怎么定？**

- 题面有明确数量词（"each order has one or more items"）→ 照抄。
- 题面只有"可以有很多"→ 用 `0..*`（允许零，因为对象刚创建时集合是空的，这是最稳的默认）。
- 题面说"必须"→ 用 `1` 或 `1..*`。
- 两个方向都要有。**整体端写 `1`、部件端写 `*` / `1..*` 是最常见的形态**；把两者写反（例如整体端写 `*`、部件端写 `1`）是高频错误。

### 1.6 从一段需求文字到类图的五步法

| 步 | 动作 | 产出 |
|---|---|---|
| 1 | **名词挖掘**：把描述里的名词/名词短语全列出来 | 候选类清单（含"系统""记录"这类要丢掉的词） |
| 2 | **分类**：这个词是"独立存在的东西"（→ 类）还是"某个东西的数据"（→ 属性）？ | 类清单 + 每个类的属性 |
| 3 | **找动作**：句子里的动词短语 → 操作，落到"最该负责的那个类"上 | 操作清单 |
| 4 | **连线**：对每一对相关类问 is-a / part-of / knows-about | 关系类型 |
| 5 | **定多重性 + 自检**：两个方向各问一次；对照 Note 检查格式 | 完整类图 |

**第 2 步的取舍原则**（08 讲 §11 的原话：a noun is earned, not invented）：

- 只保留题面要求记录的东西。题面没提的"库存流水""支付方式""折扣"一律不加。
- 能"从别的数据算出来"的，不要建成类（例：总额、找零、罚金）。
- 同一种东西的不同种类 → **泛化**，不是几个互不相关的类。
- 多个子类共有的属性/操作 → **上移到父类**，不要在子类里重复写。

### 1.7 完整演练：医院处方系统（演示方法，不是作业答案）

> 需求（压缩版）：系统管理人、药品和处方。人有姓名和电话；人分病人和医生，病人另有病历号，医生另有工号和专科。每个科室有名称和楼层，医生在科室出诊（一名医生可在多个科室出诊，离开科室后仍存在）。医生给病人开处方，处方有编号和开方日期。一张处方包含若干处方明细，明细记录药品、数量和开方时的单价、用法用量；创建明细时必须指定它所属的处方，明细由处方自动加入，且明细一旦加入就不能删除。药品有名称、单价和库存量，单价和库存量都可能更新。

**第 1–2 步：名词 → 类/属性**

| 名词 | 判断 | 结果 |
|---|---|---|
| 人、病人、医生 | 三个概念，后两个是前一个的种类 | 类 `Person` + 子类 `Patient`、`Doctor` |
| 姓名、电话 | 所有的人都有的数据 | `Person` 的属性 |
| 病历号 / 工号、专科 | 只有子类才有 | 分别放子类 |
| 科室、名称、楼层 | 独立存在 | 类 `Department` |
| 药品、名称、单价、库存量 | 独立存在 | 类 `Medicine` |
| 处方、编号、日期 | 独立存在 | 类 `Prescription` |
| 处方明细、数量、单价快照、用法用量 | "明细"是处方的组成部分，但它自己带数据 → **是类** | 类 `PrescriptionItem` |
| 系统、记录 | 软件实体，不是领域概念 | 丢弃 |

**第 3 步：动作 → 操作**

| 句子 | 操作 | 放在哪个类 | 理由 |
|---|---|---|---|
| "医生开处方" | `prescribe()` | `Doctor` | 动作的发起者 |
| "明细由处方自动加入" | `addItem()` | `Prescription` | 自动加入 = 整体自己负责，调用者不直接操作明细 |
| "单价和库存量可能更新" | `updatePrice()`、`updateStock()` | `Medicine` | 被更新的数据在哪个类，操作就放哪个类 |
| （推导）处方总金额 | `totalAmount()` | `Prescription` | 汇总自己部件的数据 |

**第 4–5 步：关系与多重性**

| 关系 | 类型 | 多重性 | 判据 |
|---|---|---|---|
| `Person` — `Patient`/`Doctor` | 泛化 | — | is-a |
| `Department` — `Doctor` | 聚合 | `0..*` : `1..*` | 医生**可在多个科室**出诊、离开科室仍存在 → 部件可共享 |
| `Patient` — `Prescription` | 关联 | `1` : `0..*` | 处方必须属于一个病人；病人可以暂时没有处方 |
| `Doctor` — `Prescription` | 关联 | `1` : `0..*` | 处方必须有一个开方医生 |
| `Prescription` — `PrescriptionItem` | **组合** | `1` : `1..*` | 明细只属于这一张处方、不可删除、由处方创建 |
| `PrescriptionItem` — `Medicine` | 关联 | `*` : `1` | 药品独立存在、可被无数明细引用 → 绝不能画成组合 |

```mermaid
classDiagram
    class Person{
        name
        phoneNumber
    }
    class Patient{
        patientId
    }
    class Doctor{
        employeeId
        speciality
        prescribe()
    }
    class Department{
        name
        floor
    }
    class Medicine{
        name
        unitPrice
        stockQty
        updatePrice()
        updateStock()
    }
    class Prescription{
        prescriptionId
        date
        addItem()
        totalAmount()
    }
    class PrescriptionItem{
        quantity
        unitPriceAtIssue
        dosage
    }
    Person <|-- Patient
    Person <|-- Doctor
    Department "0..*" o-- "1..*" Doctor
    Patient "1" -- "0..*" Prescription
    Doctor "1" -- "0..*" Prescription
    Prescription "1" *-- "1..*" PrescriptionItem
    PrescriptionItem "*" -- "1" Medicine
```

> 若渲染不出来，按上表手绘即可：**组合的实心菱形画在 `Prescription` 端，聚合的空心菱形画在 `Department` 端**。

**这个演练里值得记住的三个判断点**

1. **"明细"值得单独建类**，因为题面给了它自己的数据（数量、价格快照、用法）。如果明细只有一个"数量"，仍建议建类（多重性要挂在关系上）。多重性这里按"一张处方由若干明细构成"取 `1..*`；若题面只说"可以包含明细"，用 `0..*` 更稳（这一端写成 `0..*` 不影响它是组合）。
2. **"开方时的单价"是快照**：它和 `Medicine.unitPrice` 是两个不同的数据——后者会变，前者必须冻结。所以它属于明细，不属于药品。
3. **"必须指定所属处方 + 自动加入 + 不可删除"** 这三句话合起来就是组合的证据链。

### 1.8 作业 Q1 的"题眼"逐句拆解（只给判断动作，不给结论）

作业描述里每一句都在传递建模信息。读的时候逐句问右列的问题：

| 题面句子（要点） | 你要做的判断 |
|---|---|
| "tracks in-stock products and orders" | 候选顶层类有哪几个？ |
| "For each product, its name, price, and quantity in stock are recorded" | 这是属性还是类？属性挂在谁身上？ |
| "Both the price and quantity of a product may be updated" | 这是**属性**还是**操作**？操作该叫什么名字（注意不能叫 setXxx）？ |
| "The system has two types of customers, namely companies and people" | 两个类还是"一个类 + 一个判别属性"？用哪种关系表达"两种"？ |
| "for each customer, the system records their phone number and address" | 这两个属性应写在父类还是子类？ |
| "the names of people and the government registration numbers of companies are recorded" | 子类特有属性写在哪一层？会不会在父类里重复？ |
| "All customers can place orders" | 动作 → 谁的操作？同时暗示了哪条关系？ |
| "The information associated with an order includes the customer, date, and order items" | 三项里哪一项是**属性**、哪一项是**关联**、哪一项是**整体-部分**？ |
| "An order item is for a specific product" | 明细与产品之间是组合还是关联？为什么不能是组合？ |
| "specifies the quantity and price when the item was created" | 这个 price 与产品的 price 是同一个数据吗？该放在哪个类？ |
| "When creating an order item, the order to which the new item belongs must be specified, and the item will be added automatically" | 谁负责创建明细？→ 这是聚合还是组合的决定性证据？ |
| "Items in an order may not be removed" | 这个约束指向哪种关系？要不要为它单独画一个操作？ |

### 1.9 动笔练习（Q1 专用工作纸）

先把下面这张表填满，再画图。**填不满就说明还没读懂题，不要开始画图。**

| 题面证据（原句片段） | 类 / 属性 / 操作 / 关系 | 具体决定 |
|---|---|---|
|  |  |  |
|  |  |  |
|  |  |  |

画完图后逐项打勾：

- [ ] 每个类名是单数、首字母大写
- [ ] 没有写属性类型、没有写参数/返回类型、没有写可见性符号
- [ ] 没有任何 getter/setter
- [ ] 没有写关联名，没有画导航箭头
- [ ] 每一条关联线**两端**都标了多重性
- [ ] 泛化的空心三角指向父类
- [ ] 组合的实心菱形在"整体"端、聚合的空心菱形在"整体"端
- [ ] 共用属性只出现在父类
- [ ] 图里没有题面没提到的类（比如 Payment、Discount、Address 单独成类）

---

## 2. 架构设计（Q2，12 分）

### 2.1 先把图 1 的三层说清楚

作业给的桌面应用是**分层架构（layered architecture）**，06 讲 §14–15 的定义：

- 系统功能按层切分，**每一层只依赖紧邻下一层提供的服务**（单向依赖）。
- 好处：只要接口不变，可以替换整层；不同层可以增量开发、由不同团队负责；层内可做冗余（例如每层都做一次鉴权）来提高可靠性；支持多层安全（关键资产放在内层）。
- 代价：现实中"干净的层分离"常常很勉强（高层可能不得不直接调用更低的层）；每个请求要穿过 N 层解释，**有性能开销**。

作业对三层职责的界定（这三句是你论证时的词汇表）：

| 层 | 职责（作业原文的意思） | 关键资源 |
|---|---|---|
| Presentation | 向用户呈现信息 + 管理全部用户交互 | 屏幕状态、输入、客户端硬件 |
| Application Processing | 实现应用逻辑、给端用户提供功能 | CPU 计算、业务规则 |
| Database | 存数据 + 提供事务管理与查询服务 | 数据、一致性、并发、备份 |

### 2.2 再复习客户-服务器架构（06 讲 §19–20）

- 定义：功能被组织成由服务器提供的**服务**，客户端是这些服务的使用者，通过网络访问。
- 典型优点：服务可以被分布到网络上；通用服务（打印、数据管理）**一份实现供所有客户端使用**；服务器可复制以应对负载变化。
- 典型缺点：每个服务都是**单点故障**（也会成为 DoS 攻击目标）；性能取决于网络而不确定；服务器归属不同组织时管理困难。

**关键认识**：图 2 的两种设计**都是** client-server。区别不在"是不是 C/S"，而在**"切在哪一刀"**——即进程/网络边界画在分层结构中哪两个层之间。

### 2.3 两种设计的本质：耦合点放在哪里

| | Design 1 | Design 2 |
|---|---|---|
| 客户端运行 | Presentation + Application Processing | 只有 Presentation |
| 服务端运行 | 只有 Database | Application Processing + Database |
| 网络边界的位置 | 在"业务逻辑"与"数据"之间 | 在"界面"与"业务逻辑"之间 |
| 俗称 | 胖客户端 / fat client（两层结构） | 瘦客户端 / thin client |
| 每次业务动作的跨网通信 | 次数多、粒度细（每条 SQL / 每次查询都要往返） | 次数少、粒度粗（一次业务请求一次往返） |

一旦你把"边界画在哪"想清楚，两种设计各自的优点就从**同一条因果链**里长出来：

```
边界画在 X 与 Y 之间
   → 跨网络传递的是 <什么数据、多少次、多大>
   → 因此 <哪个资源被消耗/节省>，<哪个质量属性> 变好
   → 在 <什么条件下> 这个收益最大
```

### 2.4 "一个优点"怎么写才拿得到 6 分

评分几乎一定是按**因果链的完整度**给分，而不是按"术语出现次数"。推荐四段式（约 90–130 词，硬上限 200 词）：

| 段 | 写什么 | 示例句式 |
|---|---|---|
| ① 主张 | 一句话说清是哪方面的好处 | "The main advantage of Design 1 is its low network dependency in steady-state operation." |
| ② 机制 | 因为**什么被放在哪一侧**，所以通信/资源发生了什么变化 | "Because the application logic sits next to the presentation layer, a user's … no longer crosses the network." |
| ③ 收益 | 落到一个**质量属性**上（performance / scalability / deployability / security / availability / maintainability） | "…which cuts response time and removes the server from the critical path of every keystroke." |
| ④ 条件（可选） | 这个收益在什么场景最明显 / 代价是什么 | "This matters most when clients … ; the trade-off is that …" |

**不得分的四种写法**（对照检查自己有没有犯）：

| 反例 | 为什么错 |
|---|---|
| "It is more efficient and more flexible." | 只有形容词，没有机制，无法判分 |
| "Data is stored centrally on the server, so it is consistent." | **两个设计都成立**，不能区分 Design 1，属于跑题 |
| "It is cheaper to maintain." | 没说清"便宜在哪个环节"（改代码？发布？部署？） |
| 把缺点当优点写（"it reduces server load" 却说成 Design 2 的优点） | 方向反了，0 分 |

> 判断"这个优点是不是这个设计独有"的一个硬办法：**把这句话套到另一种设计上，如果照样成立，就换一条。**

### 2.5 动笔前的思考维度清单（自己填，不要抄）

对每个设计，沿这 8 个维度各问一句，挑**最能区分两者**的 1–2 个维度下笔：

| 维度 | Design 1 | Design 2 | 你能用的术语 |
|---|---|---|---|
| 每轮交互的跨网往返次数 |  |  | round trips, chattiness |
| 跨网传输的数据量 |  |  | data volume, payload |
| 客户端硬件（CPU/内存/磁盘）能否被利用 |  |  | client-side computation |
| 业务逻辑改动后的发布成本 |  |  | redeployment, rollout |
| 客户端环境的可信度 |  |  | trust boundary, thick/thin client |
| 离线/断网可用性 |  |  | offline operation |
| 服务器成本与横向扩展 |  |  | server load, scalability |
| 多客户端类型（桌面/移动/Web）的支持 |  |  | heterogeneous clients |

### 2.6 动笔练习

1. 用四段式模板，为**任意一个**设计写 100 词，然后数词数、划掉所有形容词，看还剩不剩机制。
2. 自问：如果把"数据库层"也放到客户端（每台机器一个本地库），会最先坏掉哪个质量属性？为什么？（这题能帮你理解"为什么两种设计都没把数据库放客户端"。）
3. 自问：把"表示层"也放到服务端（远程桌面/浏览器渲染）算哪种设计？它牺牲了什么？

---

## 3. 软件测试（Q3，12 分）

### 3.1 先把四个概念分清

| 概念 | 定义（09 讲） | 在本题里的角色 |
|---|---|---|
| 分区测试 Partition testing | 把输入/输出划成若干"行为等价"的类，从每个类里取代表做测试 | 题面要求用的方法名 |
| 等价分区 Equivalence partition | 一组"程序对其行为相同"的输入 | 本题的"分区"不是按输入值划，而是按**分支覆盖行为**划 |
| 结构性（白盒）测试 | 依据代码内部结构设计测试 | 本题的判据依据（分支语句） |
| 分支/判定覆盖 Branch coverage | 每个 if/循环条件是否都被求值成过 true 和 false | 本题的"覆盖签名"就是逐条件的取值集合 |

题面还专门定义了"两个测试有相同的 branch coverage"，把它翻译成可操作的判据：

> 测试 t 与 t' 同覆盖 ⟺
> **(1)** 两者走到的分支语句集合**完全相同**（没走到的记 `--`）；
> **(2)** 对每个都走到的分支语句，其条件在 t 与 t' 中产生的**取值集合相等**（{true} / {false} / {true, false} 三种之一）。

### 3.2 题目的真正要求：不是"最少用例"，而是"签名完备"

题面原话：*for every possible unit test t, there is a test t' in T with the same branch coverage*。

这句是一个**完备性**要求，等价于：

> T 必须为**每一个"可能的覆盖签名"**都至少提供一个代表。

所以解题的核心动作是：**枚举出所有可能的覆盖签名，然后每个签名造一个最短输入**。数量不是猜的，是被签名个数决定的（4 个分支语句、每格 4 种可能，理论上界 4⁴ = 256 种，但绝大多数不可行）。

### 3.3 四步法

| 步 | 动作 | 要点 |
|---|---|---|
| 1 | **数分支语句** | while/for 的**条件**、if 的条件都算；方法体普通语句不算。注意 `for(int j=a; j<b; j++)` 的条件是 `j<b`，它在进入循环时求值一次、退出时再求值一次 |
| 2 | **逐语句列出可能的取值集合** | 未执行 `--`、`{true}`、`{false}`、`{true,false}` 四种可能 |
| 3 | **剪枝（关键一步）** | 用控制流/数据流论证哪些组合不可能：前置条件不成立则该语句根本不会执行；`break`/`return` 会截断后续求值；循环"如何退出"决定了条件最后取到的值 |
| 4 | **为每个可行组合造输入 + 手算期望返回** | 输入尽量短（长度 1–4 通常够）、字母表只用 2 个字母；每个输入都**手动走一遍**代码，不要凭感觉写返回值 |

第 3 步的论证素材（这些是分支覆盖题的全部"推理弹药"）：

| 现象 | 结论 |
|---|---|
| 语句 S 只在条件 C 为 true 的块里 | C 从未 true 时，S 永远是 `--` |
| 循环靠条件为假退出（没有 break/return 提前跳走） | 只要循环体执行过，该条件必然出现过 true 和 false |
| 循环由 `break` 退出 | 该循环条件可能**只出现过 true** |
| `if` 体内有 `break`/`return` | 该 `if` 为 true 之后，后面的语句可能不再被执行 |
| 某语句在循环体内 | 它的取值集合可以同时含 true 和 false（不同的迭代） |
| 两个集合"耦合"（例：只有 A 为 true 才可能 B 为 true） | 形如 (A=false, B=true) 的组合必须剪掉 |

### 3.4 完整演练：一个结构相近的示例方法

> 这是**示范方法**用的自拟方法，不是作业里的方法。语义：**删除所有"在右侧出现至少两次"的前导字母**。

```java
 1  public static String removeRepeatedLD(String str){
 2      int i = 0;
 3      while (i < str.length()){                        // B1
 4          char curCh = str.charAt(i);
 5          int count = 0;
 6          for (int j = i + 1; j < str.length(); j++){   // B2
 7              if (curCh == str.charAt(j))               // B3
 8                  count++;
 9          }
10          if (count >= 2) i = i + 1;                    // B4
11          else break;
12      }
13      return str.substring(i);
14  }
```

**步 1：分支语句** 有四个 — B1（第 3 行 while）、B2（第 6 行 for）、B3（第 7 行 if）、B4（第 10 行 if）。

**步 2–3：逐语句分析 + 剪枝**

| 语句 | 可能的集合 | 论证 |
|---|---|---|
| B1 | `{false}` 或 `{true}` | 循环只有两种出口：B4 为 false 时 `break`（此时 B1 只见过 true），或空串直接判 false。**B1 永远取不到 `{true,false}`**，因为 i 只有在 count≥2 时才自增，而 i 走到最后一个字符时内层循环不执行、count 必然为 0 → 一定从 B4 退出 |
| B2 | `{false}` 或 `{true,false}` | 若 i 已是最后一个字符，内层循环一次都不执行 → `{false}`；否则进入时必真、退出时必假 → `{true,false}`。**取不到 `{true}`** |
| B3 | `{false}`、`{true}`、`{true,false}` | 三种都可能：全部不匹配 / 全部匹配 / 有匹配有不匹配。注意 B3 只在 B2 为 true 时才会出现 |
| B4 | `{false}` 或 `{true,false}` | 循环必然以 B4=false 结束（同 B1 的论证）→ **取不到 `{true}`** |

**可行组合的枚举**（把上面的约束交叉起来）：

| # | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| 1 | false | -- | -- | -- |
| 2 | true | false | -- | false |
| 3 | true | true,false | false | false |
| 4 | true | true,false | true | false |
| 5 | true | true,false | true | true,false |
| 6 | true | true,false | true,false | false |
| 7 | true | true,false | true,false | true,false |

> 共 7 个可行签名 → **T 至少 7 个测试，且 7 个就够**。这一步做完，题目已经解决 80%。

**步 4：造输入 + 手算期望返回**

| ID | 输入 | 期望返回 | B1 | B2 | B3 | B4 |
|---|---|---|---|---|---|---|
| T1 | `""` | `""` | false | -- | -- | -- |
| T2 | `"a"` | `"a"` | true | false | -- | false |
| T3 | `"ab"` | `"ab"` | true | true,false | false | false |
| T4 | `"aa"` | `"aa"` | true | true,false | true | false |
| T5 | `"aaa"` | `"aa"` | true | true,false | true | true,false |
| T6 | `"aab"` | `"aab"` | true | true,false | true,false | false |
| T7 | `"aaab"` | `"aab"` | true | true,false | true,false | true,false |

逐行手算（写作业时也要这样验证，别跳）：

- T3 `"ab"`：i=0，cur='a'；j=1 取到 'b' ≠ 'a' → B3 false，count=0；j=2 退出 → B2 先真后假；count<2 → B4 false → break。返回 `str.substring(0)` = `"ab"`。
- T5 `"aaa"`：i=0，cur='a'，j=1、2 都匹配 → count=2 → B4 true → i=1；i=1 时 j=2 匹配 count=1 → B4 false → break。返回 `substring(1)` = `"aa"`。
- T7 `"aaab"`：i=0 时匹配 2 次（j=1,2），count=2 → i=1；i=1 时 cur='a'，j=2 匹配 1 次 → count=1 → break。返回 `substring(1)` = `"aab"`。

### 3.5 回到作业 Q3：读题与坑

作业方法的四个分支语句是表格给定的四列 **C3 / C6 / C8 / C13**。先确认它们分别对应哪一行代码，再逐个套用上面四步法。

| 列名 | 对应代码 | 提示：先问自己 |
|---|---|---|
| C3 | `while (i < str.length())` | 这个循环靠什么退出？有没有可能条件"只出现 true"？ |
| C6 | `for (int j = i+1; j<str.length(); j++)` | 内层循环有没有可能**一次都不执行**？什么情况下？ |
| C8 | `if (curCh == ch)` | 这个 if 什么时候才被求值？它为 true 之后立刻发生了什么？ |
| C13 | `if (isLD)` | 它的 true 分支是继续还是终止？这会不会让某一列永远只有一个值？ |

**必须避开的五个坑**：

1. **把 C6 和 C8 的对应搞反**。列号顺序（C3、C6、C8、C13）**不是执行顺序**：C6 那行是 `for`、C8 那行是里面的 `if`，所以执行时先出现 C6 的值，再（当 C6 为 true 时）出现 C8 的值。
2. **忘记 for 的条件也会被求值**：即使循环体一次都不执行，`j<str.length()` 仍然求值了一次，所以那一格不是 `--` 而是 `false`（只要执行到了 for 那一行）。
3. **写出不可行的组合**：例如让某个一定以固定值出现的条件写成 `true,false`，或者让 `--` 和某值同时出现。
4. **只写"看起来不同"的输入**，例如 `"aa"`、`"aaa"`、`"aaaa"` 三个都写了——它们很可能签名相同，属于重复劳动却没有补上缺失的签名。**每一行都必须能说出"我这一行补的是哪个签名"**。
5. **期望返回算错**：返回值用 `substring(i)`，i 是"被删掉的前导字母个数"。手算时逐字符模拟，并检查"删除的字符确实是那些在其右侧还出现的字符"。

**表格填写规范**（题面已给示例）：

- 未执行的语句 → `--`（两个连字符，居中）
- 只出现一个值 → `true` 或 `false`
- 两个值都出现 → 写成 `true, false`（顺序无关，题面说 separated with a comma）
- 行数自己加，删掉多余空行；示例行 `""` 可以保留在原位（它就是空串的分区）

### 3.6 动笔练习

1. 用自己的话回答：为什么"穷举所有输入"和"覆盖所有可行签名"是**等价的**但后者可做？（提示：可行签名有限、输入无限）
2. 对下面这个小方法用四步法做一遍，检验你掌握了没有：

```java
public static int firstRepeatIndex(String str){
    int i = 0;
    while (i < str.length()){                      // A
        for (int j = i + 1; j < str.length(); j++){ // B
            if (str.charAt(i) == str.charAt(j))     // C
                return i;
        }
        i = i + 1;
    }
    return -1;
}
```

（提示：这里 `return` 会让 C 为 true 之后彻底终止，所以 A 的集合可以是 `{true,false}`——与 §3.4 的示例不同。这就是"控制流决定可行签名"的直观例子。）

---

## 4. 软件维护与版本管理（Q4，13 分）

### 4.1 先复习版本管理的两个核心概念（10 讲 §17–18）

| 概念 | 含义 |
|---|---|
| 版本管理 Version management | 跟踪软件组件及其所服务系统的不同版本 |
| 代码线 Codeline | 一个源码版本序列（V1.0 → V1.1 → V1.2） |
| 基线 Baseline | 一次发布所用组件、库、配置文件的**精确快照** |
| 仓库 Repository | 保存所有组件"主版本"的地方，用于生成基线 |
| 私有工作区 Private workspace | 开发者改动代码而不影响他人的地方 |
| Check-out / Check-in | 从仓库取出组件 / 把改好的组件放回仓库（每次 check-in 自动生成一个新的唯一版本号） |
| 分支 Branching | 产生一条独立的版本序列（功能开发、修 bug、试验、环境隔离） |
| 合并 Merging | 把分叉的代码线重新合成一个包含双方改动的版本 |

版本管理的**两个基本目标**（10 讲原话）：管理代码线与基线；保证不同开发者的改动互不干扰。

### 4.2 集中式 vs 分布式：题面指定的两个维度

题面要求"按**仓库数量**和**开发者工作区的内容**这两个维度"区分，所以答案必须**同时落到这两个维度**，不要写成优缺点罗列。

| 维度 | 集中式 Centralized（SVN / CVS） | 分布式 Distributed（Git / Mercurial） |
|---|---|---|
| **仓库数量** | **一个**主（master/central）仓库，是唯一权威；开发者本地**不是**仓库 | **每个开发者一份完整仓库**（clone），即 N 个开发者就有 N 份本地仓库（另有约定的共享/upstream 仓库），且每份都含**完整历史** |
| **工作区内容** | 只有从仓库 **check-out 出来的组件**（通常是某个版本的文件），**不含历史**；提交必须联网到中心 | 工作区所在的本地仓库是**整个项目的完整克隆**，含**全部历史与分支**；可离线提交、离线查看历史、离线建分支 |
| 顺带的推论（可用于补足字数） | 学起来简单、初始下载小；但离线不能提交、分支昂贵（物理复制目录）、中心是单点故障 | 每个克隆都是备份、离线可用、分支廉价（只是一个指针）、合并的三方祖先更精确（历史是 DAG） |

写作提醒：

- 4 分题、≤150 词 → 两个维度**各一句对比**（每句 20–30 词）＋一句收束，约 70–100 词最稳。
- 用 `single central repository` / `complete local clone including the full history` 这类**准确术语**，比"很多服务器/很少服务器"得分高。
- 别把"分布式更先进"当答案；题面要的是**事实性区分**。

### 4.3 版本控制系统提供的三大关键特性（3 分 × 3）

10 讲 §27 列了 5 项，题面要你**挑 3 个并简述**（≤150 词）。挑你最说得清的 3 个，每个 1–2 句：**是什么 + 支撑开发流程的哪个需求**。

| 特性 | 一句话定义 | 支撑什么 | 简述素材 |
|---|---|---|---|
| **Version and release identification** | 每次 check-in/commit 自动分配唯一版本号，并可把某次发布固定成 baseline | 可重现的发布、回滚到已知良好版本 | "each check-in is given a unique identifier, so any release can be reconstructed from a recorded baseline" |
| **Change history recording** | 记录谁在何时改了什么、为什么改 | 追溯缺陷来源、审计、责任归属 | "records who changed what and when, together with the change reason, enabling tracing and auditing" |
| **Support for independent development** | 通过分支/合并让多人并行改动互不干扰 | 并行开发、功能隔离、实验性改动 | "branching lets developers work in isolation and merging recombines their changes" |
| **Project support** | 管理由多个文件、库、配置文件组成的整个项目（而不只是单个文件） | 构建可重现、依赖与配置一起版本化 | "versions whole projects — many files, libraries and configuration — not just individual files" |
| **Storage management** | 高效存储与检索大量版本（delta 链或压缩快照） | 节省空间、加快取回 | "stores many versions efficiently (deltas or compressed snapshots) and retrieves them quickly" |

> 答题技巧：**每个特性写"名称 + 定义 + 它解决了开发中的什么问题"** 三件套，一句话一个特性，3 分稳拿。别只写名称（那只能拿一半）。

### 4.4 易错点

| 易错 | 纠正 |
|---|---|
| 说"分布式没有中心仓库" | 分布式**没有强制中心**，但实践中仍有 shared/upstream 仓库；关键区别是**每个开发者都有完整仓库** |
| 说"集中式不能分支" | 能，只是**开销大**（物理复制目录、易产生 branch-phobia） |
| 把"备份"当集中式的优点 | 备份恰恰是分布式的强项（每个 clone 都是完整备份） |
| 特性只写名词 | 必须"名词 + 一句解释 + 一个开发场景" |
| 忽略字数上限 | 4.1 是 ≤150 词，4.2 整体 ≤150 词，两问分别计数 |

### 4.5 动笔练习

1. 用 ≤150 词，只按"仓库数量 + 工作区内容"两个维度写 4.1，写完后数词、圈出所有术语。
2. 从 5 个特性里挑 3 个，每个写 35–40 词，检查是否都包含"是什么 + 支撑什么"。

---

## 5. 自测（答案见附录 A）

1. 组合关系里，部件能不能同时属于两个整体？为什么？
2. 关联线 `Customer "1" -- "0..*" Order` 里，`0..*` 写在哪一端、表示什么？
3. 一个测试在表格某列写 `true`，和写 `true, false`，语义差别是什么？
4. 为什么 T 里不需要"覆盖所有输入"，只需要"覆盖所有可行签名"？
5. 循环条件有可能只取到 `{true}` 吗？举一个小例子。
6. 集中式与分布式，各自的"开发者工作区里有什么"？
7. 写"一个优点"时，怎么快速检验自己是不是写了一条**两种设计都成立**的话？

---

## 6. 交卷前 10 分钟检查清单

- [ ] Q1：四条 Note 全部遵守（无类型/参数/可见性/关联名/箭头），每条线**两端**都有多重性
- [ ] Q1：泛化三角指向父类；菱形画在整体端（组合实心、聚合空心）
- [ ] Q1：图能看清（导出 PDF 后放大 100% 检查文字没有糊）
- [ ] Q2：两个设计各一段，**每段都 ≤200 words**（数一下），且两段的论点**不重复**
- [ ] Q2：每段都有"机制 → 收益"的因果链，不是形容词堆砌
- [ ] Q3：四列都填了，`--` 与 `true, false` 用法符合示例；每一行都能说清"补的是哪个签名"
- [ ] Q3：每个期望返回都手算过；没有两行签名完全相同
- [ ] Q4：4.1 两个维度都答到；4.2 恰好 3 个特性且每个都有解释；两问字数分别 ≤150
- [ ] 全文：**打字排版**（不是手写照片），导出成单个 PDF，命名含姓名与学号
- [ ] Canvas 上传成功后再离开（14:00 截止，建议 13:30 前上传）

---

## 附录 A 自测答案

1. **不能**。组合的判据就是"部件只属于唯一整体、生命周期随整体"，能被多个整体共享就退化成聚合。
2. 写在 `Order` 那一端（靠近 `Order`），表示**一个 Customer 对应零个或多个 Order**；另一端的 `1` 表示一个 Order 恰好属于一个 Customer。
3. `true` 表示该条件在整次执行中**只**求值成 true（典型原因：之后被 `break`/`return` 截断，或循环在条件为真的状态下被跳出）；`true, false` 表示两种值都出现过。
4. 因为"同覆盖"只取决于签名，而可行签名是**有限**的（远小于输入的无限多），所以只要能对每个可行签名给出一个代表，任意测试 t 都能在 T 里找到签名相同的 t'。
5. **可以**。例如 `while (i < n) { ... if (cond) break; ... }`，若第一次迭代就 `break`，则条件只被求值成 true 一次。§3.4 里的 B1 就是这样（非空串全部是 `{true}`）。
6. 集中式：只有**从仓库 check-out 出来的组件**，没有历史，提交需要联网。分布式：所在目录本身就是一个**完整克隆的仓库**，含全部历史与分支，可离线提交。
7. 把这句话**原封不动套到另一种设计上**，如果照样成立，就说明它不能区分两者，必须换一条（例如"数据集中存放在服务器"对两者都成立）。
