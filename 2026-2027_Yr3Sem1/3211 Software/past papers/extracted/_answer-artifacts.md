# 关键答案构件（三卷真题的可复用结论）

> 这里放的是**推理出来的、不易重算的结论**：分支编号表、等价类集合、图形填空映射、配对表。
> 做新答案、出模拟题、批改时可直接引用，不必重新推。

---

## 1. 2025 Q26(3) `calculateDiscount` —— 分支覆盖等价类（8 类）

**代码（卷面行号，方法签名不占行号）**

```java
double calculateDiscount(boolean isPremium, boolean isStudent, double purchaseAmount) {
1    if (purchaseAmount < 0)  throw ...
3    double discount = 0.0;
4    if (isPremium) {
5        if (purchaseAmount > 100.0)  discount = 0.15;  else discount = 0.10;
8    } else if (isStudent)  discount = 0.05;
10   if (purchaseAmount > 500.0)  discount = Math.max(discount, 0.20);
12   return discount;
}
```

**分支列**：C1 = 第 1 行、C4 = 第 4 行、C5 = 第 5 行、C8 = 第 8 行、C10 = 第 10 行。

| # | isPremium | isStudent | purchaseAmount | Expected | C1 | C4 | C5 | C8 | C10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | true | true | -10 | Exception | T | – | – | – | – |
| 2 | true | false | 600 | 0.20 | F | T | T | – | T |
| 3 | true | false | 200 | 0.15 | F | T | T | – | F |
| 4 | true | false | 50 | 0.10 | F | T | F | – | F |
| 5 | false | true | 600 | 0.20 | F | F | – | T | T |
| 6 | false | true | 200 | 0.05 | F | F | – | T | F |
| 7 | false | false | 600 | 0.20 | F | F | – | F | T |
| 8 | false | false | 200 | 0.0 | F | F | – | F | F |

**为什么是 8 而不是 16**

1. C4 为真时 `else if (isStudent)` 整个不被求值 → **C8 不存在**于 premium 的四类中；所以 `(true,true,x)` 与 `(true,false,x)` 同覆盖，卷面示例行正是 `true,true,-10`。
2. `C4=T, C5=F, C10=T` **不可达**（amount ≤ 100 不可能 > 500）。
3. 因此 premium 4 类 + 非 premium 4 类 = 8 类。

**边界值补充**（不扣分、可加分）：`0`（C1 边界）、`100` / `100.0`（C5 边界）、`500`（C10 边界）、`500.01`。

---

## 2. 2024 Q25(2) `nextDate` —— 分支覆盖等价类（14 类）

**代码（卷面行号）**

```java
1  String nextDate(int day, int month, int year){
2      if(year<=0||month<1||month>12) return null;
4      if(month==1||3||5||7||8||10||12) daysInMonth = 31;
6      else if(month==4||6||9||11)      daysInMonth = 30;
8      else // month == 2
9          if(leap) daysInMonth = 29;  else daysInMonth = 28;
11     if(day < 1 || day > daysInMonth) return null;
12     if(day == 31 && month == 12) return "1/1/" + (year+1);
13     if(day == daysInMonth)       return "1/" + (month+1) + "/" + year;
14     return (day+1) + "/" + month + "/" + year;
15 }
```

**分支列**：C2 / C4 / C6 / C9 / C11 / C12 / C13（对应第 2、4、6、9、11、12、13 行）

| # | day | month | year | Expected | C2 | C4 | C6 | C9 | C11 | C12 | C13 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | -1 | null | T | – | – | – | – | – | – |
| 2 | 32 | 1 | 2024 | null | F | T | – | – | T | – | – |
| 3 | 31 | 12 | 2024 | 1/1/2025 | F | T | – | – | F | T | – |
| 4 | 31 | 1 | 2024 | 1/2/2024 | F | T | – | – | F | F | T |
| 5 | 15 | 3 | 2024 | 16/3/2024 | F | T | – | – | F | F | F |
| 6 | 31 | 4 | 2024 | null | F | F | T | – | T | – | – |
| 7 | 30 | 4 | 2024 | 1/5/2024 | F | F | T | – | F | F | T |
| 8 | 15 | 4 | 2024 | 16/4/2024 | F | F | T | – | F | F | F |
| 9 | 30 | 2 | 2024 | null | F | F | F | T | T | – | – |
| 10 | 29 | 2 | 2024 | 1/3/2024 | F | F | F | T | F | F | T |
| 11 | 15 | 2 | 2024 | 16/2/2024 | F | F | F | T | F | F | F |
| 12 | 29 | 2 | 2023 | null | F | F | F | F | T | – | – |
| 13 | 28 | 2 | 2023 | 1/3/2023 | F | F | F | F | F | F | T |
| 14 | 15 | 2 | 2023 | 16/2/2023 | F | F | F | F | F | F | F |

**分层枚举法（可复用的推理模板）**

```
C2 真 → 1 类
C2 假 ┬ C4 真（31 天月）→ C6 不求值 → C11{T,F} × C12{T,F} × C13{T,F}，排除 C12 真后 C13 不求值 → 4 类
      ├ C4 假, C6 真（30 天月）→ C9 不求值 → C11 真 1 类；C11 假 → C12 恒假 → C13 2 类 = 3 类
      └ C4 假, C6 假（2 月）→ C9{T,F} 各 3 类 = 6 类
合计 1 + 4 + 3 + 6 = 14
```

**易错点**
- 第 3 行（31 Dec）**C13 不求值**，必须记 `–`，不是 `F`。
- 30 天月里 `day==31` 时 C11 为真直接 return，C12/C13 都不求值。
- `year<=0` 与 `month<1`、`month>12` 合并在 C2 一个 if 里，属于同一分支，不拆。
- 旧版解析把列标成 C13/C14 是**错的**（整体错位一列）。

---

## 3. 2023 Q23(1) MVC 十二空 —— 映射表

**原图来源：L06 p12**（The Organization of The Model-View-Controller）

| 位置 | 标签 | 原文 | 位置类型 |
|---|---|---|---|
| 1 | **(H)** | Maps user actions to model updates | Controller 框内（能力） |
| 2 | **(A)** | Selects view | Controller 框内（能力） |
| 3 | **(C)** | Renders model | View 框内（能力） |
| 4 | **(E)** | Requests model updates | View 框内（能力） |
| 5 | **(B)** | Sends user events to controller | View 框内（能力） |
| 6 | **(G)** | Encapsulates application state | Model 框内（能力） |
| 7 | **(D)** | Notifies view of state change | Model 框内（能力） |
| 8 | **(F)** | View selection | Controller → View 箭头 |
| 9 | **(J)** | User events | View → Controller 箭头 |
| 10 | **(K)** | State change | Controller → Model 箭头 |
| 11 | **(L)** | Change notification | Model → View 箭头 |
| 12 | **(I)** | State query | View → Model 箭头 |

**判别口诀**：**框内是"组件会做什么"（动词第三人称，Maps/Renders/Selects…），箭头上是"流动的是什么"（名词短语，View selection / User events / State change / Change notification / State query）。**
A 与 F 是同一个概念的两个面（能力 vs 消息），6/7 与 11/12 同理——这是最容易错的地方。

---

## 4. 2024 Q26(1) 变更管理 A–F —— 映射表

**原图来源：L10 p4**（Change Management and Implementation）

| 位置 | 活动 | 判定依据 |
|---|---|---|
| **A** | **(d) Register CR** | 在 Customer support 的 "Valid" 分支之后 |
| **B** | **(a) Implementation analysis** | Development 链首，接 Register CR 的向下实线 |
| **C** | **(e) Cost/impact analysis** | 紧随 B；其左向实线指向 CCB 的 F |
| **D** | **(h) Modify software** | CCB 选定后进入修改；"Fail" 回边回到它 |
| **E** | **(c) Test software** | D 之后、Pass/Fail 判定之前 |

**未使用（干扰项）**：**(b) Modify test**、**(g) Test analysis**

**推理链（记不住图时用）**
1. Register CR 只能紧跟 "Valid"（无效的 CR 直接 Close）。
2. CCB 里 F 在 "Select CRs" **之上** → F 是 **Assess CRs**（先评估再挑选）。
3. 有一条实线从 Development 的**第二个框**指向 Assess CRs → 评估的输入是成本/影响 → 第二个框是 Cost/impact analysis，第一个框是 Implementation analysis。
4. 修改与测试的先后由 Pass/Fail 菱形的位置决定：D 在菱形之前、E 在菱形之前紧邻 → D=Modify software、E=Test software。

---

## 5. 2023 Q26(3) 复用需求流程 A–D —— 映射表

**注意：此图不在本课课件中**（L02 p17–18 只有文字），按逻辑推：

| 位置 | 活动 | 依据 |
|---|---|---|
| **A** | **(b) Requirements specification** | 循环的起点与回边终点（D → 回到 A） |
| **B** | **(d) Software discovery** | 有需求后先去"找"有哪些现成软件 |
| **C** | **(c) Software evaluation** | 找到后"评"它是否合用（B/C 上下顺序不影响得分） |
| **D** | **(a) Requirements refinement** | 依据可得的软件"改"需求，再回到规约 |

**循环语义**：规约 → 发现 → 评估 → 精化 → 再规约。这是 reuse-oriented RE 与常规 RE 的本质差别：**需求不是一次写死的，而是被"市场上有什么"反复塑形**。

---

## 6. 配对类答案（可直接背）

### 6.1 XP 实践 → 敏捷原则（2024 Q21(2)，源：L03 p20）

| XP 实践 | 原则 |
|---|---|
| A) pair programming | **c) people not process** |
| B) test-first development | **d) embrace change** |
| C) on-site customer | **a) customer involvement** |
| D) collective ownership | **c) people not process** |
| E) simple design | **e) maintain simplicity** |

课件原句："People, not process, are supported through **pair programming, collective ownership, and sustainable pace**"；"Change is embraced through **small releases, test-first development, refactoring, and continuous integration**"。

### 6.2 需求活动 → 三类通用活动（2025 Q22(2)，源：L04 p15/p20/p36）

| 活动 | 归类 |
|---|---|
| i) system requirements modelling | b) specification |
| ii) business requirements specification | b) specification |
| iii) feasibility study | a) elicitation |
| iv) review | c) validation |
| v) system requirements elicitation | a) elicitation |
| vi) prototyping | a) elicitation（**亦可作 validation**，见 L04 p36） |

### 6.3 需求获取四阶段顺序（2025 Q22(3)，源：L04 p40）

`c) discovery and understanding → a) classification and organization → b) prioritization and negotiation → d) documentation`

### 6.4 分层四层顺序（2024 Q23(1)）

`b) Presentation → d) Application → a) Domain → c) Persistence`
判据：**Application 编排 use case，调用 Domain 对象，Domain 通过 Persistence 落库**。

### 6.5 CMMI 三级递增（2023 Q21(3)）

`Managed (2) → Defined (3) → Quantitatively Managed (4)`

### 6.6 架构模式 ↔ 关键特征（2025 Q23(5)）

| 特征 | 模式 | 课件依据 |
|---|---|---|
| 远程访问 | **Client-Server** | L06 p19–20 |
| 动态负载 | **Client-Server**（server 可复制） | L06 p20 when-used |
| 多级安全 | **Layered**（关键资产放内层） | L06 p5, p15 |
| 接口管理与演化 | **Layered**（保接口即可换层） | L06 p14–15 |

结论：**Client-Server + Layered**。选 MVC 或 Repository 拿不到这四条分。

---

## 7. 高频"反直觉"结论（易被写错，单独记）

1. **两种 "successful test" 相反**：validation testing 的成功 = 系统按预期工作；defect testing 的成功 = 让系统出错（L09 p4）。
2. **100% 覆盖 ≠ 0 缺陷**（coverage fallacy，L09 p8）。
3. **repository 被动 / blackboard 主动**——差别在控制权，不在"有没有数据库"（L06 p18 末两行）。
4. **分层里 Application 在 Domain 之上**，不是相反。
5. **CMMI V2.0 已把 continuous 改称 targeted**；答"staged vs continuous"时最好双写。
6. **增量交付同时支持 anticipation 与 tolerance**，原型只支持 anticipation（L02 p21）。
7. **产品 backlog 可变、sprint backlog 的 scope 不可变**（任务粒度可调）。
8. **组件自带副本、服务引用外部**——这是 2023 Q26(1)(iii) 的核心差别（L11 p28）。
9. **alpha 在开发者现场、beta 在用户环境**；β 不可替代是因为**环境无法在实验室复现**（L09 p28–29）。
10. **遗留系统"贵"的三条是 code decay / knowledge gap / data impact**，不是"技术老"。
