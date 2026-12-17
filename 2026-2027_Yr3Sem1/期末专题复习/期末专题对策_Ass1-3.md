# AMA1131 Calculus · 期末专题对策

> **基于 Assignment 1–3 的十个高难题专题 + 完整解析**
> 学期：S1 2026–27　｜　教师：Dr Hao Li　｜　整理：白川悠羽

---

## 0. 这份文件怎么用

老师说"期末会考很多类似 assignment 的题"，这句话的信息量其实很大：**不是原题重现，而是同一套"动作"换个数**。所以这份文件不按题号排，而按**解题动作**排——你只要在考场上认出"这是第几类题"，就能直接调出对应模板。

| 段落 | 内容 | 建议用时 |
|---|---|---|
| 第 1 节 | 考情速览：期末卷结构与作业的对应关系 | 5 分钟读一遍 |
| 专题 1–10 | 考点定位 → 套路模板 → 原题精解 → 判分点 → 变式 | 主力，每个专题 25–40 分钟 |
| 第 11 节 | 专题与作业题号对照索引 | 查漏时用 |
| 第 12 节 | 考场时间分配与答题顺序 | 3 分钟读一遍 |
| 附录 A | 一页纸公式/结论卡（考前 30 分钟只看这个） | 考前 |
| 附录 B | 20 条高频失分点自查表 | 考前 |
| 附录 C | 变式题答案 | 自测后核对 |

**难度标记**：★★ 与作业中档题相当｜★★★ 与作业压轴部分相当｜★★★★ 作业中最容易整题丢分的部分

**标记约定**：`[A1-Q5(d)]` 表示 Assignment 1 第 5 题 (d) 小问。所有解析里的"官方答案"都与 `Assignment_k_Solutions.pdf` 核对过，个别步骤我补了"为什么这一步必须写"的说明——那是判分点。

---

## 1. 考情速览：期末到底考什么

### 1.1 试卷结构（以 2025/26 期末卷为基准）

| 项目 | 内容 |
|---|---|
| 时长 | 2 小时 |
| 题量 | 9 题，满分 100 |
| 形式 | 闭卷，卷末附三角/求导/积分公式表，允许科学计算器 |
| 硬性要求 | **Show all steps clearly and express answers in exact value**（要精确值，不许写小数） |

2025/26 期末卷的分值分布：

| 题号 | 分值 | 内容 | 对应本文件专题 |
|---|---|---|---|
| Q1 | 8 | 定义域、值域、单射、反函数 | 专题 1 |
| Q2 | 12 | 三个极限（含 0/0、洛必达、根式差） | 专题 3、8 |
| Q3 | 8 | 链式法则 + 隐函数求导 | 专题 6 |
| Q4 | 12 | 单调区间、临界点、极值 | 专题 7 |
| Q5 | 10 | 分段函数连续性求 $a,b$ | 专题 4 |
| Q6 | 20 | 五个不定积分 | 专题 9 |
| Q7 | 8 | 部分分式 + 积分 | 专题 9 |
| Q8 | 10 | 归约公式 | 专题 9 |
| Q9 | 12 | 面积 + 旋转体体积 | 专题 10 |

**结论一：积分的权重最高。** Q6+Q7+Q8+Q9 = 50 分，占一半。而积分恰恰是"会就是会、不会就写不出第一步"的题型，必须靠熟练度。

**结论二：极限/连续/可导是第二大块。** Q2+Q5 = 22 分，加上 Q4 的 12 分（本质是导数应用），共 34 分。

**结论三：作业与试卷是同一套模板。** 对照 2025 期中卷：

| 期中卷题目 | 作业原型 | 说明 |
|---|---|---|
| Q1 求 $f\circ g$ 的定义域与值域 | A1-Q1(c) | 只是多问了值域 |
| Q2 可导求 $a,b$，**必须用第一原理** | A2-Q2 | 完全同型 |
| Q3 五个极限 | A1-Q5 | 完全同型 |
| Q5 隐函数求切线 | A2-Q5(a) | 只要一阶 |
| Q6 证反函数存在 + 求 $(f^{-1})'(0)$ | A2-Q4 | 完全同型 |
| Q7 单调区间 + 极值 | A2-Q7(a)(b) | 完全同型 |

所以：**把 A1–A3 的题真正吃透（不是看懂答案，是能默写步骤），期末 70 分以上是稳的。**

### 1.2 我从三份作业里挑出的 24 道"有挑战性"的题

筛选标准有三条：① 需要"想到某个动作"才能启动（不是套公式）；② 有明确的陷阱，写错一步整题崩；③ 在历年卷中出现过同型题。

| 编号 | 原题 | 难度 | 一句话难点 |
|---|---|---|---|
| 1 | A1-Q1(c) | ★★★ | 复合函数的定义域要解不等式 $(x+2)^2\ge 1$ |
| 2 | A1-Q2 | ★★★ | 单射要"设 $f(u)=f(v)$ 推 $u=v$"，还要顺带定值域 |
| 3 | A1-Q3(b) | ★★★ | 反三角套二倍角，必须先定 $\theta$ 的范围 |
| 4 | A1-Q4(b) | ★★★★ | 换底 + 绝对值 + 分类讨论，两个解都要验 |
| 5 | A1-Q5(b)(c)(d)(e) | ★★★ | 小角换元、$x\to-\infty$ 符号、根式差、夹逼 |
| 6 | A1-Q6 | ★★★ | 左右极限一个 4 一个 5，答案是"不存在" |
| 7 | A1-Q7 | ★★★ | 两个接点联立，且 $f(1)$ 由第三段给 |
| 8 | A1-Q8 | ★★★ | 要"试"出 $[3,4]$ 这个区间 |
| 9 | A2-Q1 | ★★★★ | 第一原理，不许用任何求导法则 |
| 10 | A2-Q2 | ★★★★ | 可导 $\Rightarrow$ 连续 + 左右差商，两套方程 |
| 11 | A2-Q3(b) | ★★★★ | $\arcsin(\sin x)$ 在 $(\pi/2,3\pi/2)$ 上等于 $\pi-x$ |
| 12 | A2-Q3(d) | ★★★ | 定义域是两段，且端点 $\pm2$ 处不可导 |
| 13 | A2-Q4 | ★★★★ | MVT 证单射 + IVT 证值域为 $\mathbb R$ + 反函数导数 |
| 14 | A2-Q5(b) | ★★★ | 隐函数二阶导，代一阶之前不能化简错 |
| 15 | A2-Q6 | ★★★★ | Leibniz 只留 $x^7$ 那一项，系数含 $\binom n2$ |
| 16 | A2-Q7 | ★★★★ | 开区间端点 → 最大值不存在 |
| 17 | A2-Q8 | ★★★ | 三类不定式：$0/0$、$\infty\cdot0$、$1^\infty$ |
| 18 | A2-Q9(b)(c) | ★★★ | 整体换元 $u=\sqrt{1+x^2}$；先约分再换元 |
| 19 | A3-Q2(b) | ★★★ | 三角换元要论证 $\sqrt{4-x^2}=2\cos\theta$ |
| 20 | A3-Q2(c) | ★★★ | FTC + 链式，$F(x^2)$ 的导数 |
| 21 | A3-Q3(b) | ★★★ | 先多项式除法，再处理不可约二次 |
| 22 | A3-Q4 | ★★★★ | 归约公式的边界项为什么是 0 |
| 23 | A3-Q6 | ★★★ | 黎曼和识别 + 有向面积 ≠ 几何面积 |
| 24 | A3-Q8 | ★★★ | washer 与 shell 的半径/高度不能混 |

下面按专题展开。

---

## 专题 1　定义域 · 复合 · 反函数 · 值域

### 1.1 考点定位

这是**每张卷子的第一题**，也是最容易被"我会做"三个字骗过去的题。真正的难点不在计算，而在**定义域的三层嵌套**：

$$\text{外层要合法} \;\wedge\; \text{内层要有定义} \;\wedge\; \text{内层的输出要落在外层的定义域里}$$

很多同学只写第三层，漏掉第二层。

### 1.2 套路模板

**求 $f\circ g$ 的定义域**，按顺序写三行（这三行本身就是分）：

1. $x\in D_g$（$g$ 本身要有定义）；
2. $g(x)\in D_f$（解这个不等式）；
3. 取交集，写成区间。

**求值域**：不要靠"看图猜"。两种可靠办法——① 从定义域出发做不等式放缩链；② 求出反函数，反函数的定义域就是原函数的值域。

**证单射**：设 $f(u)=f(v)$，化简到 $u=v$。**不能**写"显然单调所以单射"，除非题目允许用导数。

### 1.3 精选题 1：复合函数的定义域 [A1-Q1(c)]　★★★

> $f(x)=\sqrt{4-x^2}$，$g(x)=\dfrac{2}{x+2}$。求 $f\circ g$ 与 $g\circ f$ 的显式表达式及其定义域。

**解析。**

先写两个基本定义域（这一步白送分，别省）：
$$D_f=[-2,2]\quad(\text{由 }4-x^2\ge0),\qquad D_g=\mathbb R\setminus\{-2\}.$$

**(i) $f\circ g$。** 表达式为
$$(f\circ g)(x)=\sqrt{4-\left(\frac{2}{x+2}\right)^2}.$$

三层条件：

- 第一层：$x\ne-2$；
- 第二层：$4-\dfrac{4}{(x+2)^2}\ge0$。

解第二层：
$$\frac{4}{(x+2)^2}\le 4 \iff \frac{1}{(x+2)^2}\le 1 \iff (x+2)^2\ge 1 \iff |x+2|\ge 1 .$$
即 $x\le -3$ 或 $x\ge -1$。

取交集（$x\ne-2$ 已被这个集合自动排除，因为 $-2\in(-3,-1)$）：
$$\boxed{D_{f\circ g}=(-\infty,-3]\cup[-1,\infty)}$$

> **为什么容易错**：直觉上会写 $D_g=\mathbb R\setminus\{-2\}$，因为"$g$ 能算"。但 $g$ 的值域是 $\mathbb R\setminus\{0\}$，而 $D_f=[-2,2]$——$g$ 吐出的值必须落在 $[-2,2]$ 里，这就逼出了 $(x+2)^2\ge1$。**"内层能算"和"内层输出合法"是两件事。**

**(ii) $g\circ f$。** 表达式为
$$(g\circ f)(x)=\frac{2}{\sqrt{4-x^2}+2}.$$

- 第一层：$x\in[-2,2]$；
- 第二层：$\sqrt{4-x^2}+2\ne0$，而 $\sqrt{\cdot}\ge0$ 所以左边 $\ge2>0$，恒成立。

$$\boxed{D_{g\circ f}=[-2,2]}$$

### 1.4 精选题 2：单射、反函数与值域 [A1-Q2]　★★★

> $f(x)=\dfrac{2x-3}{x+1}$，判断其在自然定义域上是否单射；若是，求 $f^{-1}(y)$。

**解析。**

$D_f=\mathbb R\setminus\{-1\}$。设 $u,v\ne-1$ 且 $f(u)=f(v)$：
$$\frac{2u-3}{u+1}=\frac{2v-3}{v+1}$$
交叉相乘：
$$(2u-3)(v+1)=(2v-3)(u+1)$$
$$2uv+2u-3v-3=2uv+2v-3u-3$$
$$2u-3v=2v-3u \;\Longrightarrow\; 5u=5v \;\Longrightarrow\; u=v .$$

故 $f$ 在自然定义域上单射。

求反函数：令 $y=\dfrac{2x-3}{x+1}$，
$$y(x+1)=2x-3 \;\Longrightarrow\; yx+y=2x-3 \;\Longrightarrow\; x(y-2)=-y-3$$
$$\boxed{f^{-1}(y)=\frac{y+3}{2-y},\qquad y\ne2}$$

**顺手把值域也定下来**（这一步经常单独给分）：由 $f(x)=\dfrac{2x-3}{x+1}=2-\dfrac{5}{x+1}$，而 $\dfrac{5}{x+1}\ne0$，故 $f(x)\ne2$；反之对任意 $y\ne2$，取 $x=\dfrac{y+3}{2-y}$ 有 $x+1=\dfrac{5}{2-y}\ne0$ 且 $f(x)=y$。所以
$$\operatorname{Range}(f)=\mathbb R\setminus\{2\}.$$

> **判分点**：单射证明必须"设 $f(u)=f(v)$ 推出 $u=v$"。不能只写"$f$ 严格递增所以单射"——虽然这里 $f'(x)=\dfrac{5}{(x+1)^2}>0$ 确实递增，但那要先求导、再引用 MVT，反而比直接验证定义多绕两步；而"看起来单调"不是证明。

### 1.5 变式自测

**1-A**（2025 期末 Q1 同型）设 $f(x)=\sqrt{1-e^{x}}$。求自然定义域与值域；判断是否单射，若是求 $f^{-1}$ 及其定义域。

**1-B** 设 $f(x)=\sqrt{x}$，$g(x)=5-4x-x^2$。写出 $f\circ g$ 的表达式，并求其最大定义域与值域。（2025 期中 Q1）

---

## 专题 2　三角与指对：精确值与方程

### 2.1 考点定位

两条主线：**① 不用计算器求精确值（答案必须是根式/$\pi$ 的形式）**；**② 指数、对数方程**。后者的杀伤力被严重低估——它同时考换底、绝对值、定义域、分类讨论。

### 2.2 套路模板

**求 $\sin(2\arccos a)$ 这类"反三角套三角"**：

1. 设 $\theta=\arccos a$，**先写 $\theta$ 的范围**（这决定了后面开根号取正还是取负）；
2. 用勾股关系求 $\sin\theta$（注意符号）；
3. 套二倍角/和差角。

**解对数方程的四步**：

1. **先定定义域**（真数 $>0$），写下来；
2. **统一底数**（$\log_9 u=\frac12\log_3 u$）；
3. 化简时留意 $\log_3\big((x-2)^2\big)=2\log_3|x-2|$，**是绝对值**；
4. 解出的每个根都要回到定义域验。

### 2.3 精选题 3：反三角套二倍角 [A1-Q3(b)]　★★★

> 不用计算器，求 $\sin\!\left(2\cos^{-1}\dfrac25\right)$ 的精确值。

**解析。**

设 $\theta=\arccos\dfrac25$。由 $\arccos$ 的主值区间 $[0,\pi]$ 及 $\frac25>0$ 得 $\theta\in\left(0,\dfrac{\pi}{2}\right)$。于是 $\sin\theta>0$：
$$\sin\theta=\sqrt{1-\cos^2\theta}=\sqrt{1-\frac{4}{25}}=\frac{\sqrt{21}}{5}.$$

$$\sin(2\theta)=2\sin\theta\cos\theta=2\cdot\frac{\sqrt{21}}{5}\cdot\frac25=\boxed{\frac{4\sqrt{21}}{25}}$$

> **为什么必须先写范围**：如果 $\theta$ 落在 $(\pi/2,\pi)$，则 $\sin\theta<0$，答案要变号。写出"$\theta\in(0,\pi/2)$ 故 $\sin\theta>0$"是这题的核心得分点，不是废话。

### 2.4 精选题 4：对数方程的分类讨论 [A1-Q4(b)]　★★★★

> 解方程 $\log_3(x^2-5x+6)-\log_9(x^2-4x+4)=2$。

**解析。**

**第一步：定义域。**
$$x^2-5x+6=(x-2)(x-3)>0 \;\Longrightarrow\; x<2 \text{ 或 } x>3;$$
$$x^2-4x+4=(x-2)^2>0 \;\Longrightarrow\; x\ne2 .$$
合并：$x<2$ 或 $x>3$。

**第二步：统一底数。**
$$\log_9(x-2)^2=\frac{\log_3 (x-2)^2}{\log_3 9}=\frac{2\log_3|x-2|}{2}=\log_3|x-2| .$$
（这里 $\log_3(x-2)^2=2\log_3|x-2|$，**不是** $2\log_3(x-2)$——$x<2$ 时 $x-2<0$，写错就丢掉一半的解。）

方程化为
$$\log_3\frac{(x-2)(x-3)}{|x-2|}=2 \;\Longrightarrow\; \frac{(x-2)(x-3)}{|x-2|}=9 .$$

**第三步：按 $x$ 所在区间拆绝对值。**

- 若 $x>3$：$|x-2|=x-2$，得 $x-3=9$，即 $x=12$。检验 $12>3$ ✓。
- 若 $x<2$：$|x-2|=2-x$，得 $\dfrac{(x-2)(x-3)}{2-x}=-(x-3)=3-x=9$，即 $x=-6$。检验 $-6<2$ ✓。

$$\boxed{x=-6 \;\text{ 或 }\; x=12}$$

> **判分点**：① 定义域先写；② 绝对值那一步写出 $\log_3|x-2|$；③ 两个根都回代验证。三处各占分，漏一处就掉档。

### 2.5 变式自测

**2-A** 不用计算器求 $\cos\dfrac{\pi}{12}$ 与 $\tan\dfrac{\pi}{8}$ 的精确值。

**2-B** 解方程 $\log_2(x^2-3x+2)-\log_4(x-1)^2=1$。

---

## 专题 3　极限：禁用洛必达的五种型

### 3.1 考点定位

题目明写 **"Do not use L'Hôpital's rule"** 时，用洛必达直接 0 分。这类题考的是**识别型 + 选对代数动作**。历年卷里极限题稳定占 12–30 分。

### 3.2 型与方法对照表（背下来）

| 看到的形式 | 首选动作 | 关键提醒 |
|---|---|---|
| $\dfrac00$ 且是多项式 | 因式分解、约去零因子 | 立方差 $a^3-b^3=(a-b)(a^2+ab+b^2)$ |
| $\dfrac00$ 且含 $\sin,\tan$ | 换元 $u\to0$，凑 $\dfrac{\sin u}{u}\to1$、$\dfrac{\tan u}{u}\to1$ | **弧度制**下才成立 |
| $\dfrac00$ 且含根式 | 分子/分母有理化 | 乘共轭式 |
| $\dfrac{\infty}{\infty}$ 多项式 | 分子分母同除最高次幂 | $x\to-\infty$ 时注意符号 |
| $\infty-\infty$ 含根式 | 有理化（乘共轭） | $\sqrt{x^4}=x^2$，$\sqrt{x^2}=\lvert x\rvert$ |
| 有界 × 无穷小 | 夹逼原理 | 写出 $-\lvert g\rvert\le g\sin(\cdot)\le\lvert g\rvert$ |

### 3.3 精选题 5：五个小题逐个拆 [A1-Q5]　★★★

**(a)** $\displaystyle\lim_{x\to3}\frac{x^3-27}{2x^2-18}$

立方差 + 平方差：
$$\frac{(x-3)(x^2+3x+9)}{2(x-3)(x+3)}=\frac{x^2+3x+9}{2(x+3)}\to\frac{9+9+9}{2\cdot6}=\boxed{\frac94}$$

**(b)** $\displaystyle\lim_{x\to-1}\frac{\sin(4x+4)}{\tan(3x+3)}$

令 $u=x+1\to0$，则 $4x+4=4u$，$3x+3=3u$：
$$\frac{\sin 4u}{\tan 3u}=\frac{\sin4u}{4u}\cdot\frac{3u}{\tan3u}\cdot\frac{4}{3}\to 1\cdot1\cdot\frac43=\boxed{\frac43}$$
（也可写成 $\dfrac{\sin4u\cos3u}{\sin3u}$，把 $\cos3u\to1$ 单独拎出来。）

**(c)** $\displaystyle\lim_{x\to-\infty}\frac{5x^3-2x^2+x-6}{3-4x+6x^2-2x^3}$

分子分母同除 $x^3$：
$$\frac{5-\frac2x+\frac1{x^2}-\frac6{x^3}}{\frac3{x^3}-\frac4{x^2}+\frac6x-2}\longrightarrow\frac{5}{-2}=\boxed{-\frac52}$$

> **陷阱**：$x\to-\infty$ 时 $\frac1x\to0^-$，但极限值只由系数比决定，符号来自分母首项 $-2x^3$。不要因为"$x$ 是负的"就乱加负号。

**(d)** $\displaystyle\lim_{x\to\infty}\left(\sqrt{x^4+6x^2}-\sqrt{x^4-2x^2}\right)$

有理化：
$$\frac{(x^4+6x^2)-(x^4-2x^2)}{\sqrt{x^4+6x^2}+\sqrt{x^4-2x^2}}=\frac{8x^2}{\sqrt{x^4+6x^2}+\sqrt{x^4-2x^2}} .$$
分子分母同除 $x^2$（$x>0$，故 $\sqrt{x^4}=x^2$）：
$$=\frac{8}{\sqrt{1+\frac6{x^2}}+\sqrt{1-\frac2{x^2}}}\to\frac{8}{1+1}=\boxed{4}$$

> **陷阱**：$\sqrt{x^4}=x^2$ 对一切实数都成立（因 $x^2\ge0$），但 $\sqrt{x^2}=|x|$ 只在 $x\ge0$ 时才等于 $x$。本题 $x\to+\infty$ 所以无碍；若题目改成 $x\to-\infty$，则 $\sqrt{x^2}=-x$，符号必须跟着翻。两个根式不要混。

**(e)** $\displaystyle\lim_{x\to3}(x^2-9)\sin\frac1{x-3}$

夹逼。对 $x\ne3$：
$$-\left|x^2-9\right|\le (x^2-9)\sin\frac1{x-3}\le\left|x^2-9\right|$$
两端都 $\to0$，故极限为 $\boxed{0}$。

> **模板句式**："因为 $\left|\sin\frac1{x-3}\right|\le1$ 有界，而 $x^2-9\to0$ 是无穷小，有界量乘无穷小为无穷小。" 这句话本身就是分。

### 3.4 变式自测

**3-A** $\displaystyle\lim_{x\to2}\frac{x^3-8}{3x^2-12}$　　**3-B** $\displaystyle\lim_{x\to\infty}\left(\sqrt{x^2+5x}-x\right)$

**3-C** $\displaystyle\lim_{x\to0}\frac{1-\cos3x}{x^2}$　　**3-D** $\displaystyle\lim_{x\to\infty}\frac{4x^2-6x+3}{\sqrt{9x^4+7x^3-5x^2}}$

---

## 专题 4　分段函数三连：单侧极限 → 连续 → 可导

### 4.1 考点定位

**这是全课程最稳定的必考题型**，2024 期末 Q6、2025 期中 Q2、2025 期末 Q5 都考了，且都附加了"必须用第一原理"的限制。作业里 A1-Q6、A1-Q7、A2-Q2 三道题正好覆盖三个层次。

### 4.2 三层判定流程（按顺序做，不要跳）

```
第 1 层：算函数值 f(c)          ← 看清 c 落在哪一段（含等号的那段）
第 2 层：算左极限、右极限        ← 相等 ⇒ 极限存在 ⇒ 再和 f(c) 比
第 3 层：算左差商、右差商        ← 只在"已连续"的前提下谈可导
         lim_{h→0±} [f(c+h)-f(c)]/h
```

**关键逻辑**：可导 $\Rightarrow$ 连续，但连续 $\nRightarrow$ 可导。所以求 $a,b$ 时，**连续性给出第一个方程，可导性给出第二个方程**。

### 4.3 精选题 6：极限不存在的情形 [A1-Q6]　★★★

> $f(x)=\begin{cases}\dfrac{x-3}{\sqrt{x+1}-2}, & -1\le x<3,\\[2mm] \sqrt{x^2+16}, & x\ge3.\end{cases}$　问 $\lim\limits_{x\to3}f(x)$ 是否存在？

**解析。**

**左极限**（$-1\le x<3$）：有理化
$$\frac{x-3}{\sqrt{x+1}-2}=\frac{(x-3)\left(\sqrt{x+1}+2\right)}{(x+1)-4}=\frac{(x-3)\left(\sqrt{x+1}+2\right)}{x-3}=\sqrt{x+1}+2 .$$
故 $\lim\limits_{x\to3^-}f(x)=\sqrt4+2=4$。

**右极限**（$x>3$）：$\lim\limits_{x\to3^+}f(x)=\sqrt{9+16}=5$。

$4\ne5$，所以
$$\boxed{\lim_{x\to3}f(x)\ \text{不存在}}$$

**必须补一句**：$f(3)=5$ 这个值与极限是否存在无关——极限只看去心邻域。写上这句话，能挡住"因为 $f(3)=5$ 所以极限是 5"这种典型错误。

### 4.4 精选题 7：连续性定两个参数 [A1-Q7]　★★★

> 若 $f(x)=\begin{cases}\dfrac{12}{x+1}, & x>3,\\[1mm] ax^2+bx, & 1<x\le3,\\[1mm] \sqrt{12-3x}, & x\le1\end{cases}$ 在 $\mathbb R$ 上连续，求 $a,b$。

**解析。**

各段在自身区间内都是初等函数且分母/根号合法（$x>3$ 时 $x+1>0$；$x\le1$ 时 $12-3x\ge9>0$），所以只需检查两个接点 $x=1$ 和 $x=3$。

**接点 $x=1$**：$f(1)$ 由第三段给出，$f(1)=\sqrt{12-3}=3$；右极限 $\lim\limits_{x\to1^+}(ax^2+bx)=a+b$。故
$$a+b=3. \tag{1}$$

**接点 $x=3$**：$f(3)$ 由第二段给出，$f(3)=9a+3b$；右极限 $\lim\limits_{x\to3^+}\dfrac{12}{x+1}=3$。故
$$9a+3b=3 \iff 3a+b=1. \tag{2}$$

$(2)-(1)$：$2a=-2\Rightarrow a=-1$；代回 $(1)$：$b=4$。

$$\boxed{a=-1,\quad b=4}$$

**验证**：中段为 $-x^2+4x$，在 $x=1$ 处取值 $3$，在 $x=3$ 处取值 $3$，与两侧吻合。三个条件（左极限、右极限、函数值）在每个接点都一致，故连续。

> **陷阱**：$f(1)$ 到底用哪一段？$x\le1$ 含等号，所以用第三段，**不是**第二段。这类"等号归属"每年都有人错。

### 4.5 补充：第一原理的两个标准动作 [A2-Q1]　★★★★

> 用第一原理求导（不得使用任何求导法则）：(a) $f(x)=\sin4x$；(b) $g(x)=\dfrac{1}{(x+1)^2}$。

**为什么单独讲**：2024 期末 Q6、2025 期中 Q2 都写了"all one-sided derivatives have to be evaluated by the first principle"，用求导公式直接算 = 0 分。第一原理只有两个动作：**写差商 → 用代数/三角恒等变形把 $h$ 约掉**。

**(a) $\sin4x$。** 差商
$$\frac{\sin(4x+4h)-\sin(4x)}{h}.$$
用和差化积 $\sin A-\sin B=2\cos\dfrac{A+B}{2}\sin\dfrac{A-B}{2}$：
$$\sin(4x+4h)-\sin(4x)=2\cos(4x+2h)\sin(2h).$$
于是
$$f'(x)=\lim_{h\to0}\frac{2\cos(4x+2h)\sin2h}{h}=4\lim_{h\to0}\cos(4x+2h)\cdot\frac{\sin2h}{2h}=4\cos4x .$$
（用了标准极限 $\lim_{u\to0}\frac{\sin u}{u}=1$，这不算"求导法则"。）

$$\boxed{f'(x)=4\cos4x}$$

**(b) $\dfrac{1}{(x+1)^2}$。** 固定 $x\ne-1$，对充分小的 $h\ne0$ 有 $x+h+1\ne0$：
$$g'(x)=\lim_{h\to0}\frac{\dfrac{1}{(x+h+1)^2}-\dfrac{1}{(x+1)^2}}{h}=\lim_{h\to0}\frac{(x+1)^2-(x+h+1)^2}{h(x+h+1)^2(x+1)^2}.$$
分子用平方差：
$$(x+1)^2-(x+h+1)^2=\left[(x+1)-(x+h+1)\right]\left[(x+1)+(x+h+1)\right]=(-h)(2x+h+2).$$
故
$$g'(x)=\lim_{h\to0}\frac{-h(2x+h+2)}{h(x+h+1)^2(x+1)^2}=\lim_{h\to0}\frac{-(2x+h+2)}{(x+h+1)^2(x+1)^2}=\frac{-2(x+1)}{(x+1)^4}=-\frac{2}{(x+1)^3}.$$

$$\boxed{g'(x)=-\frac{2}{(x+1)^3}}$$

> **判分点**：① 必须写出 $\lim\limits_{h\to0}\dfrac{f(x+h)-f(x)}{h}$ 这个定义式；② (a) 必须用和差化积（或和角公式展开），不能直接说"$\sin$ 的导数是 $\cos$"；③ (b) 必须把分子因式分解出 $h$ 再约掉，否则是 $\frac00$。

### 4.6 精选题 8：可导性必须用定义 [A2-Q2]　★★★★

> 设 $f(x)=\begin{cases}\sqrt x+1, & x\ge4,\\ ax^2+bx, & x<4\end{cases}$ 在 $x=4$ 处可导，求 $a,b$。**必须用可导的定义。**

> **先看清根号的范围**：$\sqrt x+1$ 是"根号只盖住 $x$，$+1$ 在根号外"，所以 $f(4)=\sqrt4+1=3$（不是 $\sqrt5$）。这个细节决定后面所有数字，考场上务必确认根号的上划线覆盖到哪里。

**解析。**

**第一步：可导 $\Rightarrow$ 连续。** $f(4)=3$，左极限 $\lim\limits_{x\to4^-}(ax^2+bx)=16a+4b$，故
$$16a+4b=3. \tag{1}$$

**第二步：右差商（$h>0$）。**
$$\frac{f(4+h)-f(4)}{h}=\frac{\left(\sqrt{4+h}+1\right)-3}{h}=\frac{\sqrt{4+h}-2}{h}=\frac{1}{\sqrt{4+h}+2}\longrightarrow\frac14 .$$

**第三步：左差商（$h<0$）。** 用 (1) 把常数项消掉（这是关键，否则是 $\frac00$ 形式）：
$$\frac{a(4+h)^2+b(4+h)-3}{h}=\frac{(16a+4b-3)+(8a+b)h+ah^2}{h}=8a+b+ah\longrightarrow 8a+b .$$

**第四步：两侧差商极限相等。**
$$8a+b=\frac14. \tag{2}$$

由 (1) 得 $4a+b=\dfrac34$。与 (2) 相减：
$$4a=\frac14-\frac34=-\frac12 \;\Longrightarrow\; a=-\frac18,$$
$$b=\frac34-4a=\frac34+\frac12=\frac54 .$$

$$\boxed{a=-\frac18,\quad b=\frac54}$$

**验证**：$x<4$ 时 $f(x)=-\dfrac{x^2}{8}+\dfrac{5x}{4}$，$f(4)=-\dfrac{16}{8}+5=3$ ✓；其导数 $-\dfrac x4+\dfrac54$ 在 $x=4$ 处为 $-\dfrac44+\dfrac54=\dfrac14$ ✓，与右侧差商一致。

> **判分点**：① 必须先写"可导 $\Rightarrow$ 连续"得到第一个方程；② 左差商里必须显式用 $(16a+4b-3)=0$ 才能约掉 $\frac{0}{h}$，这一步不写等于没做；③ 最后要写"两侧差商极限相等"作为第二个方程。用求导公式直接算左导数 = 0 分。

### 4.7 变式自测

**4-A**（2025 期末 Q5）$f(x)=\begin{cases}x^2-ax, & x<4\\ b, & x=4\\ a\sqrt x-2, & x>4\end{cases}$，若 $f$ 在 $x=4$ 连续，求 $a,b$。

**4-B**（2025 期中 Q2）$f(x)=\begin{cases}\dfrac{a}{x-1}+7, & x<2\\[1mm] ax^2+bx, & x\ge2\end{cases}$ 在 $x=2$ 可导，用第一原理求 $a,b$。

---

## 专题 5　存在性证明：IVT / MVT / 反函数可导

### 5.1 考点定位

证明题是"会的人 5 分钟，不会的人 0 分"的分水岭。作业里三道题正好对应三种模板：**IVT 证有根**、**MVT 证单射**、**反函数求导公式**。

### 5.2 三个模板（照抄句式即可）

**模板 A（IVT 证方程有解）**

1. 令 $F(x)=$ 左式 $-$ 右式；
2. 说明 $F$ 在 $[a,b]$ 上连续（"初等函数在其定义域上连续"）；
3. 找 $a,b$ 使 $F(a)F(b)<0$（**这一步靠试算，从整数开始试**）；
4. 引用 IVT：存在 $c\in(a,b)$ 使 $F(c)=0$。

**模板 B（MVT 证单射/严格单调）**

1. 算 $f'(x)$，证明 $f'(x)>0$（或 $<0$）对**所有** $x$ 成立；
2. 任取 $a<b$，由 MVT 存在 $c\in(a,b)$ 使 $f(b)-f(a)=f'(c)(b-a)$；
3. 因 $f'(c)>0$、$b-a>0$，故 $f(b)>f(a)$，即严格递增，从而单射。

**模板 C（反函数导数）**

$$(f^{-1})'(b)=\frac{1}{f'(x_0)},\qquad \text{其中 } f(x_0)=b .$$
先"猜"出 $x_0$（通常 $0,\pm1$ 之类），再验证 $f'(x_0)\ne0$。

### 5.3 精选题 9：IVT 证有解 [A1-Q8]　★★★

> 用介值定理证明 $3^x-5x^2+2x=7$ 至少有一个实根。

**解析。**

令 $F(x)=3^x-5x^2+2x-7$。指数函数与多项式均连续，故 $F$ 在 $\mathbb R$ 上连续，特别在 $[3,4]$ 上连续。

试算端点：
$$F(3)=27-45+6-7=-19<0,$$
$$F(4)=81-80+8-7=2>0 .$$

$0$ 介于 $F(3)$ 与 $F(4)$ 之间，由 IVT 存在 $c\in(3,4)$ 使 $F(c)=0$，即
$$3^c-5c^2+2c=7 .$$

故方程至少有一个实根。$\blacksquare$

> **怎么想到试 $[3,4]$**：看 $3^x$ 与 $5x^2$ 谁增长快。$x=2$ 时 $9-20+4-7=-14$；$x=3$ 时 $27-45+6-7=-19$；$x=4$ 时 $81-80+8-7=2$ 转正。**从 $x=0,1,2,3,4$ 顺序试，找到变号就停**，这是标准操作，不用"灵感"。

### 5.4 精选题 10：MVT + IVT + 反函数导数 [A2-Q4]　★★★★

> $f(x)=4x+\sin3x+e^{2x}+1$，$x\in\mathbb R$。
> (a) 用 MVT 证明 $f$ 单射；用 IVT 与极限说明值域为 $\mathbb R$。
> (b) 求 $(f^{-1})'(2)$，不许求出 $f^{-1}$ 的表达式。

**解析 (a)。**

先算导数：
$$f'(x)=4+3\cos3x+2e^{2x}.$$
因为 $3\cos3x\ge-3$ 且 $2e^{2x}>0$，所以
$$f'(x)\ge 4-3+0=1>0\quad\text{对一切 }x\in\mathbb R .$$

**（单射）** 任取 $a<b$。$f$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导，由 MVT 存在 $c\in(a,b)$ 使
$$f(b)-f(a)=f'(c)(b-a)>0 .$$
故 $f(b)>f(a)$，$f$ 严格递增，从而单射。

**（值域）** 由 $\sin3x$ 有界、$e^{2x}\to0\ (x\to-\infty)$：
$$\lim_{x\to-\infty}f(x)=-\infty,\qquad \lim_{x\to+\infty}f(x)=+\infty .$$
任取 $t\in\mathbb R$。由上述极限，存在 $a<b$ 使 $f(a)<t<f(b)$。$f$ 在 $[a,b]$ 上连续，由 IVT 存在 $x\in(a,b)$ 使 $f(x)=t$。故值域为 $\mathbb R$。

**解析 (b)。**

先找 $x_0$ 使 $f(x_0)=2$。试 $x=0$：
$$f(0)=0+0+1+1=2\ \checkmark$$
由 (a) 的单射性，这个 $x_0=0$ 唯一。

再算 $f'(0)=4+3\cdot1+2\cdot1=9\ne0$。由反函数求导公式
$$\boxed{(f^{-1})'(2)=\frac{1}{f'(0)}=\frac19}$$

> **判分点**：① 用 $\ge1>0$ 这种"一致下界"而不是"$f'>0$ 看起来成立"；② 单射必须引用 MVT 的等式，不能只说"递增"；③ 值域必须"极限 + IVT"两步，只说 $\lim=\pm\infty$ 不给分；④ (b) 里"$f(0)=2$"要写出来，这是找 $x_0$ 的全部工作。

### 5.5 变式自测

**5-A** 证明 $x^5+x-1=0$ 恰有一个实根。

**5-B** 设 $f(x)=x^3+2x$，求 $(f^{-1})'(3)$。

---

## 专题 6　求导技术：对数求导 · 反三角 · 隐函数二阶 · Leibniz

### 6.1 考点定位

这一块是"技术活"，四种工具各有识别信号：

| 信号 | 工具 |
|---|---|
| 底数和指数都含 $x$（$u^v$ 型） | 对数求导 |
| $\arcsin(\sin x)$、$\arccos(\cos x)$ 这类复合反三角 | 先用主值区间化简，**再**求导 |
| 含 $\sqrt{\ }$ 且定义域是两段 | 先定定义域，再谈"导数公式在哪成立" |
| 方程 $F(x,y)=0$ 给曲线 | 隐函数求导；二阶导要"先代一阶再求二阶" |
| 求 $f^{(n)}$ 中某一项的系数 | Leibniz 公式，只保留目标次幂 |

### 6.2 精选题 11：对数求导 [A2-Q3(a)]　★★

> $f(x)=(2+x^2)^{\sin x}$，用对数求导法求 $f'$。

**解析。** 因 $2+x^2>0$，$f$ 在 $\mathbb R$ 上为正。取对数：
$$\ln f=\sin x\cdot\ln(2+x^2)$$
两边对 $x$ 求导：
$$\frac{f'}{f}=\cos x\ln(2+x^2)+\sin x\cdot\frac{2x}{2+x^2}$$
$$\boxed{f'(x)=(2+x^2)^{\sin x}\left[\cos x\ln(2+x^2)+\frac{2x\sin x}{2+x^2}\right]}$$

> **判分点**：开头必须写"因 $2+x^2>0$，可取对数"。若底数可能为负（如 $x^{\sin x}$ 在 $x<0$ 时），要先限定 $x>0$。

### 6.3 精选题 12：$\arcsin(\sin x)$ 的化简 [A2-Q3(b)]　★★★★

> $f(x)=\arcsin(\sin x)$，$\dfrac{\pi}{2}<x<\dfrac{3\pi}{2}$，化简后求导。

**解析。**

$\arcsin$ 的值域（主值区间）是 $\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]$。当 $\dfrac{\pi}{2}<x<\dfrac{3\pi}{2}$ 时，
$$-\frac{\pi}{2}<\pi-x<\frac{\pi}{2},\qquad \sin(\pi-x)=\sin x .$$
而 $\pi-x$ 落在主值区间内，故
$$f(x)=\pi-x,\qquad \boxed{f'(x)=-1}$$

**用链式法则交叉验证**：
$$f'(x)=\frac{\cos x}{\sqrt{1-\sin^2x}}=\frac{\cos x}{|\cos x|} .$$
在 $\left(\dfrac{\pi}{2},\dfrac{3\pi}{2}\right)$ 上 $\cos x<0$，故 $|\cos x|=-\cos x$，得 $f'=-1$。

> **陷阱（本题唯一失分点）**：直接写 $\dfrac{\cos x}{\sqrt{1-\sin^2x}}=\dfrac{\cos x}{\cos x}=1$，**符号错了**。$\sqrt{1-\sin^2x}=\sqrt{\cos^2x}=|\cos x|$，绝对值不能丢。这是老师在复习课件第 33 页专门强调的"$\sqrt{w^2}=|w|$，先判 $w$ 的符号"。

### 6.4 精选题 13：定义域与可导点 [A2-Q3(d)]　★★★

> $f(x)=\sqrt{\dfrac{x^2-4}{x^2+4}}$，求最大实定义域，并指出导数公式成立的区间。

**解析。**

$x^2+4>0$ 恒成立，只需 $\dfrac{x^2-4}{x^2+4}\ge0$，即 $x^2-4\ge0$：
$$D_f=(-\infty,-2]\cup[2,\infty).$$

设 $u=\dfrac{x^2-4}{x^2+4}$，商法则：
$$u'=\frac{2x(x^2+4)-(x^2-4)\cdot2x}{(x^2+4)^2}=\frac{2x\left[(x^2+4)-(x^2-4)\right]}{(x^2+4)^2}=\frac{16x}{(x^2+4)^2} .$$
当 $|x|>2$ 时 $u>0$，链式法则给出
$$f'(x)=\frac{u'}{2\sqrt u}=\frac{16x}{2(x^2+4)^2}\cdot\sqrt{\frac{x^2+4}{x^2-4}}=\boxed{\frac{8x}{(x^2+4)^{3/2}\sqrt{x^2-4}}}$$

**导数公式成立的范围：$|x|>2$，即 $(-\infty,-2)\cup(2,\infty)$。**

在 $x=\pm2$ 处，$f$ 连续但导数不存在（图像有竖直切线）：以 $x=2$ 为例，令 $x=2+t$（$t>0$ 小量），
$$f(2+t)=\sqrt{\frac{(2+t)^2-4}{(2+t)^2+4}}=\sqrt{\frac{4t+t^2}{8+4t+t^2}}\approx\sqrt{\frac{t}{2}}\to0,$$
而差商 $\dfrac{f(2+t)-0}{t}\approx\dfrac{1}{\sqrt{2t}}\to+\infty$，故不可导。

> **判分点**：题目问"where your derivative formula applies"，必须答"$|x|>2$"而**不是**"$x\in D_f$"。端点 $\pm2$ 属于定义域但不属于可导域，这个区分就是这 4 分。

### 6.5 精选题 14：隐函数二阶导 [A2-Q5]　★★★

> 曲线 $x^2+xy^2=2$ 过点 $(1,1)$ 的一个二阶可导分支 $y=y(x)$。
> (a) 求 $y'(1)$ 与切线；(b) 再求导得 $y''(1)$。

**解析 (a)。**

点 $(1,1)$ 在曲线上（$1+1=2$）。两边对 $x$ 求导，注意 $(xy^2)'=y^2+x\cdot2yy'$：
$$2x+y^2+2xyy'=0 .$$
代入 $(1,1)$：$2+1+2y'(1)=0$，得
$$y'(1)=-\frac32,\qquad \text{切线：} y-1=-\frac32(x-1).$$

**解析 (b)。**

对 $2x+y^2+2xyy'=0$ 再求导（$y$ 与 $y'$ 都依赖 $x$），逐项拆：$2x\to2$；$y^2\to2yy'$；$2xyy'\to2\left[yy'+x(y')^2+xyy''\right]$。合并：
$$2+2yy'+2yy'+2x(y')^2+2xyy''=0$$
$$2+4yy'+2x(y')^2+2xyy''=0 .$$
代入 $x=y=1,\ y'=-\frac32$：
$$2-6+2\cdot\frac94+2y''=0\;\Longrightarrow\;2-6+\frac92+2y''=0\;\Longrightarrow\;\frac12+2y''=0$$
$$\boxed{y''(1)=-\frac14}$$

> **模板**："先求 $y'$ 的表达式 → 再对**这个等式**求导 → 最后才代点。" 顺序错了（先代点再求导）必错。

### 6.6 精选题 15：Leibniz 公式的单项系数 [A2-Q6]　★★★★

> $f(x)=x^9e^{-2x}$。用 Leibniz 法则求 $f^{(n)}(x)$ 中 $x^7e^{-2x}$ 的系数（对一切 $n\ge2$），并求 $n=7$ 时的值。

**解析。**

Leibniz 公式：
$$f^{(n)}(x)=\sum_{k=0}^{n}\binom nk \left(x^9\right)^{(k)}\left(e^{-2x}\right)^{(n-k)} .$$
其中
$$\left(x^9\right)^{(k)}=\frac{9!}{(9-k)!}x^{9-k}\ (k\le9),\qquad \left(e^{-2x}\right)^{(m)}=(-2)^me^{-2x} .$$

要出现 $x^7$，必须 $9-k=7$，即 $k=2$。故**只有 $k=2$ 这一项贡献**，其系数为
$$\binom n2\cdot\frac{9!}{7!}\cdot(-2)^{n-2}=\binom n2\cdot72\cdot(-2)^{n-2}=36\,n(n-1)(-2)^{n-2} .$$

$$\boxed{\text{系数}=36n(n-1)(-2)^{n-2}\quad(n\ge2)}$$

$n=7$ 时：
$$36\cdot7\cdot6\cdot(-2)^5=36\cdot42\cdot(-32)=-48\,384 .$$
$$\boxed{-48\,384}$$

> **陷阱**：① 不要把 $\sum$ 里所有 $k$ 都算一遍——只有 $k=2$ 那一项含 $x^7$；② $(-2)^{n-2}$ 的指数是 $n-k$，不是 $n$；③ $\dfrac{9!}{7!}=9\cdot8=72$，即 $(x^9)''=72x^7$，写成 $\binom n2\cdot72$ 之后记得把 $\binom n2=\dfrac{n(n-1)}{2}$ 与 $72$ 合成 $36n(n-1)$。

### 6.7 变式自测

**6-A** 用对数求导求 $y=x^{x}$（$x>0$）的导数。

**6-B** $f(x)=\arcsin(\cos x)$，$0<x<\pi$，化简并求导。

**6-C** 曲线 $x^4+y^4=\dfrac{17}{20}x^2+\dfrac{17}{20}y^2$ 在 $\left(1,\dfrac12\right)$ 处的切线。（2025 期中 Q5）

---

## 专题 7　单调性 · 极值 · 全局最值（含"最大值不存在"）

### 7.1 考点定位

这类题表面是"求导、找零点、列表"，但真正的考点是**三个细节**：

1. **孤立零点不打断单调性**（$f'$ 在某点等于 0 但两侧同号）；
2. **驻点 ≠ 极值点**；
3. **半开/开区间上最值可能不存在**——这是压轴一问，也是 2025 期末 Q4 的 12 分。

### 7.2 套路模板

```
① 定义域
② f'(x) 通分、因式分解（一定要写成乘积形式，符号才看得清）
③ 找 f'=0 的点 + f' 不存在的点 → 分区间
④ 每个区间取一个测试点定 f' 的符号 → 单调性表
⑤ 极值：只看 f' 变号的点（左正右负=极大，左负右正=极小）
⑥ 闭区间最值：比较端点值 + 所有极值
   开/半开区间最值：看端点极限，若 sup 在端点取到但端点不在区间内 → 最大值不存在
```

### 7.3 精选题 16：三问连环 [A2-Q7]　★★★★

> $f(x)=\dfrac{x^3}{12+x^4}$，$x\in\mathbb R$。
> (a) 求严格单调区间；(b) 求全部极值点并分类，说明 $x=0$ 是否为极值点；(c) 求 $f$ 在 $\left[-3,\sqrt6\right)$ 上的全局最小与最大（不存在则说明理由）。

**解析 (a)。**

分母 $12+x^4>0$，故 $f$ 在 $\mathbb R$ 上可导。商法则：
$$f'(x)=\frac{3x^2(12+x^4)-x^3\cdot4x^3}{(12+x^4)^2}=\frac{36x^2+3x^6-4x^6}{(12+x^4)^2}=\frac{x^2(36-x^4)}{(12+x^4)^2} .$$

因式分解到底：
$$36-x^4=(6-x^2)(6+x^2)=(\sqrt6-x)(\sqrt6+x)(6+x^2).$$
分母恒正、$6+x^2>0$、$x^2\ge0$，故 **$f'$ 的符号完全由 $(\sqrt6-x)(\sqrt6+x)$ 决定**：

| 区间 | $(-\infty,-\sqrt6)$ | $(-\sqrt6,\sqrt6)$ | $(\sqrt6,\infty)$ |
|---|---|---|---|
| $f'$ 符号 | $-$ | $+$ | $-$ |
| $f$ | 严格递减 | 严格递增 | 严格递减 |

$$\boxed{\text{递减：}(-\infty,-\sqrt6)\ \text{与}\ (\sqrt6,\infty);\qquad \text{递增：}(-\sqrt6,\sqrt6)}$$

> **关键一句**：$f'(0)=0$，但 $0$ 两侧 $f'$ 都为正，所以 $0$ **不打断**严格递增。因此递增区间写成一整段 $(-\sqrt6,\sqrt6)$，**不要**拆成 $(-\sqrt6,0)\cup(0,\sqrt6)$。这是本题第一处扣分点。

**解析 (b)。**

$f'$ 变号的点只有两个：
$$f(\pm\sqrt6)=\frac{\pm6\sqrt6}{12+36}=\pm\frac{6\sqrt6}{48}=\pm\frac{\sqrt6}{8} .$$
- $x=-\sqrt6$：$f'$ 由 $-$ 变 $+$，是**极小值点**，极小值 $-\dfrac{\sqrt6}{8}$；
- $x=\sqrt6$：$f'$ 由 $+$ 变 $-$，是**极大值点**，极大值 $\dfrac{\sqrt6}{8}$；
- $x=0$：$f'(0)=0$ 但两侧同号，是**驻点但不是极值点**。

$$\boxed{(-\sqrt6,-\tfrac{\sqrt6}{8})\text{ 极小};\quad (\sqrt6,\tfrac{\sqrt6}{8})\text{ 极大};\quad x=0\text{ 非极值}}$$

**解析 (c)。**

区间 $\left[-3,\sqrt6\right)$ 里，$-3<-\sqrt6\approx-2.449<\sqrt6$。

- 在 $[-3,-\sqrt6]$ 上 $f$ 严格递减，最小值在 $x=-\sqrt6$ 取到：$f(-\sqrt6)=-\dfrac{\sqrt6}{8}$；
- 在 $[-\sqrt6,\sqrt6)$ 上 $f$ 严格递增，右端点 $\sqrt6$ **不在区间内**，故 $\sup=\dfrac{\sqrt6}{8}$ 取不到；
- 端点 $x=-3$：$f(-3)=\dfrac{-27}{12+81}=-\dfrac{27}{93}=-\dfrac{9}{31}\approx-0.290$，而 $-\dfrac{\sqrt6}{8}\approx-0.306$，故 $-3$ 处不是最小。

$$\boxed{\text{全局最小值}=-\frac{\sqrt6}{8}\ (\text{在 }x=-\sqrt6);\qquad \text{全局最大值不存在}}$$

**理由**：对任意 $x\in[0,\sqrt6)$，总存在 $x'$ 满足 $x<x'<\sqrt6$，由严格递增得 $f(x')>f(x)$，故没有最大值；上确界 $\dfrac{\sqrt6}{8}$ 只在 $x=\sqrt6$ 处达到，而该点被区间排除。

> **判分点**：① 单调区间不拆开；② 明确指出 $0$ 是驻点非极值点；③ 最大值"不存在"必须给出**两条**理由（每个值都能被超越 + 上确界取不到）。只说"因为 $\sqrt6$ 是开端点"不够——那只是说上确界取不到，还要说没有更大的值。

### 7.4 变式自测

**7-A**（2025 期末 Q4）$f(x)=x^4-4x^2-5$。求单调区间、临界点、全部极大极小值。

**7-B**（2025 期中 Q7）$f(x)=x^4e^{x}$，$x\in\mathbb R$。求单调区间与极值。

---

## 专题 8　洛必达与幂指型极限

### 8.1 考点定位

洛必达本身不难，难在**用之前必须把式子变成 $\dfrac00$ 或 $\dfrac{\infty}{\infty}$**。题目要求 "showing any transformation needed before applying L'Hôpital's rule"，这句话就是在给"变形"单独记分。

### 8.2 三类变形模板

| 原式型 | 变形 | 之后 |
|---|---|---|
| $\dfrac00$ 或 $\dfrac{\infty}{\infty}$ | 无需变形 | 直接求导（每步都要验证仍是未定式） |
| $0\cdot\infty$ | 把其中一个写成倒数移到分母 | 化成 $\dfrac00$ 或 $\dfrac{\infty}{\infty}$ |
| $1^\infty,\ 0^0,\ \infty^0$ | 设 $y=(\ )^{(\ )}$，取 $\ln y$ | 先求 $\lim\ln y=L$，答案 $e^L$ |

### 8.3 精选题 17：三个小题 [A2-Q8]　★★★

**(a)** $\displaystyle\lim_{x\to0}\frac{\ln(1+2x)-2x}{1-\cos3x}$

$x\to0$ 时分子 $\to0$、分母 $\to0$，是 $\dfrac00$。第一次洛必达：
$$\lim_{x\to0}\frac{\dfrac{2}{1+2x}-2}{3\sin3x}$$
仍是 $\dfrac00$（分子 $\to0$，分母 $\to0$），再用一次：
$$\lim_{x\to0}\frac{-\dfrac{4}{(1+2x)^2}}{9\cos3x}=\frac{-4}{9}=\boxed{-\frac49}$$

**(b)** $\displaystyle\lim_{x\to\infty}x\ln\left(1+\frac1x\right)$

这是 $\infty\cdot0$。把 $x$ 写成 $\dfrac{1}{1/x}$：
$$\lim_{x\to\infty}\frac{\ln\left(1+\frac1x\right)}{\frac1x}$$
现在分子分母都 $\to0$。洛必达：
$$\lim_{x\to\infty}\frac{\dfrac{1}{1+\frac1x}\cdot\left(-\dfrac1{x^2}\right)}{-\dfrac1{x^2}}=\lim_{x\to\infty}\frac{1}{1+\frac1x}=\boxed{1}$$

**(c)** $\displaystyle\lim_{x\to0}\left(\cos2x\right)^{1/x^2}$

这是 $1^\infty$。先说明底数为正：当 $|x|$ 充分小时 $\cos2x>0$，故可设 $y=(\cos2x)^{1/x^2}>0$，取对数
$$\ln y=\frac{\ln\cos2x}{x^2}\quad\left(\frac00\right).$$
洛必达：
$$\lim_{x\to0}\frac{\dfrac{-2\sin2x}{\cos2x}}{2x}=\lim_{x\to0}\frac{-\tan2x}{x}=-2\lim_{x\to0}\frac{\tan2x}{2x}=-2 .$$
由指数函数连续性，
$$\lim_{x\to0}y=e^{-2}.\qquad\boxed{e^{-2}}$$

> **判分点**：① (b) 必须写出"把 $x$ 移到分母"这一步；② (c) 必须写"$\cos2x>0$ 故可取对数"，以及"由 $e^t$ 连续，$\lim y=e^{\lim\ln y}$"。直接写 $e^{-2}$ 不给满分。
>
> **常见错**：把 $1^\infty$ 直接当成 $1$。$1^\infty$ 是未定式。

### 8.4 变式自测

**8-A** $\displaystyle\lim_{x\to0}\frac{e^x-x-\cos x}{5x^2}$（2025 期末 Q2(b)）

**8-B** $\displaystyle\lim_{x\to0^+}\left(1+\sin5x\right)^{\csc x}$（2024 期末 Q3(d)）

---

## 专题 9　积分六大技术（含归约公式）

### 9.1 考点定位

积分占期末 50 分，是绝对主战场。它的特点是：**方法选择比计算更重要**。选错方法，写十行也没分；选对方法，三行结束。

### 9.2 方法选择表（考场第一眼就要判断）

| 被积函数长什么样 | 首选 | 备注 |
|---|---|---|
| 多项式、根式、可拆的假分式 | **代数化简**：展开、拆项、多项式除法 | 分母单项就逐项除 |
| 含 $g(x)$ 与 $g'(x)$ | **换元** $u=g(x)$ | 定积分要同步换上下限 |
| $\sqrt{k^2-x^2}$ | **三角换元** $x=k\sin\theta$ | 必须论证 $\sqrt{k^2-x^2}=k\cos\theta$（正号） |
| 多项式 × 指数/三角/对数 | **分部积分** | $u$ 选"求导会变简单"的那个 |
| 有理函数（分母可分解） | **部分分式** | 先除到真分式 |
| 被积函数含整数参数 $n$ | **归约公式** | 用分部积分把 $n$ 降下来 |
| $\sin^m\cos^n$ 且 $m$ 为奇数 | 拆一个出来，其余用 $\cos^2=1-\sin^2$ | 见 A2-Q9(c) |

### 9.3 精选题 18：整体换元 [A2-Q9(b)]　★★★

> 求 $\displaystyle\int\frac{x}{\sqrt{1+x^2}\left(2+\sqrt{1+x^2}\right)}\,\mathrm dx$。

**解析。**

注意到 $\dfrac{x}{\sqrt{1+x^2}}\mathrm dx=\mathrm d\left(\sqrt{1+x^2}\right)$。令
$$u=\sqrt{1+x^2},\qquad \mathrm du=\frac{x}{\sqrt{1+x^2}}\mathrm dx .$$
则
$$\int\frac{\mathrm du}{2+u}=\ln|2+u|+C=\boxed{\ln\left(2+\sqrt{1+x^2}\right)+C}$$

因 $2+\sqrt{1+x^2}\ge2>0$，绝对值可去掉。

> **关键**：不要试图"把根号有理化"。$u=\sqrt{1+x^2}$ 是**整体**换元，$\mathrm du$ 正好是分子那一坨。识别信号：分母有 $\sqrt{1+x^2}$、分子有 $x$。

### 9.4 精选题 19：先约分再换元 [A2-Q9(c)]　★★★

> 求 $\displaystyle\int\frac{\sin^3 3x}{1+\cos3x}\,\mathrm dx$（在任意使被积函数有定义的区间上）。

**解析。**

分子用 $\sin^2=1-\cos^2$ 拆：
$$\frac{\sin^3 3x}{1+\cos3x}=\frac{\sin3x\left(1-\cos^2 3x\right)}{1+\cos3x}=\frac{\sin3x(1-\cos3x)(1+\cos3x)}{1+\cos3x}=\sin3x\left(1-\cos3x\right).$$

> 这一步是本题的核心：**先因式分解约掉 $1+\cos3x$**，否则直接换元会卡住。约分合法，因为被积函数的定义域已排除 $1+\cos3x=0$ 的点。

令 $u=\cos3x$，$\mathrm du=-3\sin3x\,\mathrm dx$：
$$\int\sin3x(1-\cos3x)\mathrm dx=-\frac13\int(1-u)\,\mathrm du=-\frac13\left(u-\frac{u^2}{2}\right)+C$$
$$\boxed{-\frac{\cos3x}{3}+\frac{\cos^2 3x}{6}+C}$$

**定义域说明**：$1+\cos3x=0 \iff x=\dfrac{(2k+1)\pi}{3}$，$k\in\mathbb Z$。在这些点被积函数无定义，各区间上的常数 $C$ 可独立选取。

### 9.5 精选题 20：三角换元与 $\sqrt{4-x^2}=2\cos\theta$ 的论证 [A3-Q2(b)]　★★★

> 用 $x=2\sin\theta$ 计算 $\displaystyle\int_0^1\sqrt{4-x^2}\,\mathrm dx$，说明变换后的上下限，并解释为何 $\sqrt{4-x^2}=2\cos\theta$。

**解析。**

**换元与上下限**：令 $x=2\sin\theta$，$\theta=\arcsin\dfrac x2$。
- $x=0\Rightarrow\theta=0$；$x=1\Rightarrow\theta=\arcsin\dfrac12=\dfrac{\pi}{6}$。
- $\mathrm dx=2\cos\theta\,\mathrm d\theta$。

**为什么 $\sqrt{4-x^2}=2\cos\theta$（而不是 $2|\cos\theta|$）**：
$$\sqrt{4-x^2}=\sqrt{4-4\sin^2\theta}=2\sqrt{\cos^2\theta}=2|\cos\theta| .$$
当 $\theta\in\left[0,\dfrac{\pi}{6}\right]$ 时 $\cos\theta>0$，故 $|\cos\theta|=\cos\theta$，即 $\sqrt{4-x^2}=2\cos\theta$。

**计算**：
$$\int_0^1\sqrt{4-x^2}\,\mathrm dx=\int_0^{\pi/6}2\cos\theta\cdot2\cos\theta\,\mathrm d\theta=4\int_0^{\pi/6}\cos^2\theta\,\mathrm d\theta .$$
用 $\cos^2\theta=\dfrac{1+\cos2\theta}{2}$：
$$=4\left[\frac\theta2+\frac{\sin2\theta}{4}\right]_0^{\pi/6}=4\left(\frac{\pi}{12}+\frac{1}{4}\cdot\frac{\sqrt3}{2}\right)=\boxed{\frac{\pi}{3}+\frac{\sqrt3}{2}}$$

> **判分点**：题目专门问"explain why"，所以**必须写出 $\sqrt{\cos^2\theta}=|\cos\theta|$ 并说明 $\cos\theta>0$**。直接写 $2\cos\theta$ 会丢 1–2 分。

### 9.6 精选题 21：部分分式（先除法，再不可约二次）[A3-Q3(b)]　★★★

> 求 $\displaystyle\int\frac{x^3+x^2+x+2}{x(x^2+1)}\,\mathrm dx$，写出分解式与被排除的实数值。

**解析。**

**定义域**：$x\ne0$（因 $x^2+1>0$ 恒成立），唯一排除值是 $x=0$。

**第一步：假分式 → 多项式 + 真分式。** 分子分母同为 3 次，做除法：
$$\frac{x^3+x^2+x+2}{x(x^2+1)}=\frac{x^3+x^2+x+2}{x^3+x}=1+\frac{x^2+2}{x^3+x} .$$

**第二步：分解真分式。** $x^2+1$ 在 $\mathbb R$ 上不可约，故其分子设为一次式：
$$\frac{x^2+2}{x(x^2+1)}=\frac Ax+\frac{Bx+D}{x^2+1} .$$
去分母：
$$x^2+2=A(x^2+1)+(Bx+D)x=(A+B)x^2+Dx+A .$$
比较系数：$A+B=1$，$D=0$，$A=2$，故 $B=-1$。

**第三步：积分。**
$$\int\left(1+\frac2x-\frac{x}{x^2+1}\right)\mathrm dx=x+2\ln|x|-\frac12\ln(x^2+1)+C$$

$$\boxed{x+2\ln|x|-\frac12\ln(x^2+1)+C}$$

> **判分点**：① 必须写出"分子分母同次，先做除法"；② 不可约二次的分子写成 $Bx+D$（一次式），**不能只写常数**；③ 说明 $x\ne0$；④ $-\dfrac{x}{x^2+1}$ 的积分是 $-\dfrac12\ln(x^2+1)$，别漏 $\dfrac12$。

### 9.7 精选题 22：归约公式 [A3-Q4]　★★★★

> 设 $I_n=\displaystyle\int_0^{\pi/2}\sin^n x\,\mathrm dx$，$n\ge0$。
> (a) 对 $n\ge2$，取 $u=\sin^{n-1}x$、$\mathrm dv=\sin x\,\mathrm dx$，证明 $I_n=\dfrac{n-1}{n}I_{n-2}$；
> (b) 求 $I_0,I_1$，并用公式算 $I_3$。

**解析 (a)。**

取 $u=\sin^{n-1}x$，$\mathrm dv=\sin x\,\mathrm dx$，则
$$\mathrm du=(n-1)\sin^{n-2}x\cos x\,\mathrm dx,\qquad v=-\cos x .$$
分部积分：
$$I_n=\left[-\sin^{n-1}x\cos x\right]_0^{\pi/2}+(n-1)\int_0^{\pi/2}\sin^{n-2}x\cos^2x\,\mathrm dx .$$

**边界项为 0 的理由（必须写）**：在 $x=\dfrac{\pi}{2}$ 处 $\cos\dfrac{\pi}{2}=0$；在 $x=0$ 处 $\sin^{n-1}0=0$（因 $n\ge2$，指数 $\ge1$）。故边界项 $=0$。

用 $\cos^2x=1-\sin^2x$：
$$I_n=(n-1)\int_0^{\pi/2}\left(\sin^{n-2}x-\sin^n x\right)\mathrm dx=(n-1)\left(I_{n-2}-I_n\right).$$
移项：
$$I_n+(n-1)I_n=(n-1)I_{n-2}\;\Longrightarrow\;nI_n=(n-1)I_{n-2}\;\Longrightarrow\;\boxed{I_n=\frac{n-1}{n}I_{n-2}}$$

**解析 (b)。**
$$I_0=\int_0^{\pi/2}1\,\mathrm dx=\frac{\pi}{2},\qquad I_1=\left[-\cos x\right]_0^{\pi/2}=0-(-1)=1 .$$
$$I_3=\frac{2}{3}I_1=\frac23\cdot1=\boxed{\frac23}$$

> **规律**：偶数下标一路降到 $I_0=\dfrac{\pi}{2}$（答案带 $\pi$）；奇数下标降到 $I_1=1$（答案是有理数）。
> **判分点**：边界项"为什么是 0"要给出 $\cos\frac\pi2=0$ 与 $\sin^{n-1}0=0$ 两个理由，只说"代进去是 0"不够。

### 9.8 变式自测

**9-A** $\displaystyle\int x^2\ln x\,\mathrm dx$（2024 期末 Q7(b)）

**9-B** $\displaystyle\int\frac{1}{\sqrt{e^x+1}}\,\mathrm dx$（2025 期末 Q6(e)，提示：令 $u=\sqrt{e^x+1}$）

**9-C** $\displaystyle\int\frac{x^2+1}{(x-1)(x^2+3)}\,\mathrm dx$（2024 期末 Q7(d)）

**9-D** 设 $J_n=\displaystyle\int_0^1\frac{\mathrm dx}{(x^2+1)^n}$，证明 $J_n=\dfrac{1}{2^n(n-1)}+\dfrac{2n-3}{2n-2}J_{n-1}$（$n\ge2$），并求 $J_3$。

---

## 专题 10　定积分应用：黎曼和 · 面积 · 弧长 · 体积

### 10.1 考点定位

应用题的分数全在"**设式子**"上：式子对了，积分通常很简单；式子错了，后面全废。四类问题的核心动作如下。

| 问题 | 核心动作 | 公式 |
|---|---|---|
| 黎曼和 → 定积分 | 提出 $\frac1n$，把剩下的写成 $f(i/n)$ | $\lim\sum f(x_i)\Delta x=\int_a^bf$ |
| 面积 | 求交点、定上下、必要时分段 | $\int(\text{上}-\text{下})\,\mathrm dx$ |
| 有向面积 vs 几何面积 | 几何面积要加绝对值并分段 | $\int\lvert f\rvert$ |
| 弧长 | 先算 $y'$，化简根号内 | $L=\int_a^b\sqrt{1+(y')^2}\,\mathrm dx$ |
| 绕 $x$ 轴（washer） | 外半径、内半径 | $V=\pi\int(r_o^2-r_i^2)\,\mathrm dx$ |
| 绕 $y$ 轴（shell） | 半径 $x$、高 $y_{\text{上}}-y_{\text{下}}$ | $V=2\pi\int x\,h\,\mathrm dx$ |

### 10.2 精选题 23：黎曼和与有向面积 [A3-Q6]　★★★

> (a) 把 $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{1}{n+i}$ 写成定积分并求值，说明区间、$\Delta x$、样本点。
> (b) $f(x)=x-1$ 在 $[0,2]$ 上，求 $\displaystyle\int_0^2f$ 与几何面积，并解释差异。

**解析 (a)。**

把通项拆成"函数值 × 宽度"：
$$\frac{1}{n+i}=\frac{1}{1+\frac in}\cdot\frac1n .$$
于是 $\Delta x=\dfrac1n$，样本点 $x_i=\dfrac in$（右端点），区间 $[0,1]$，$f(x)=\dfrac{1}{1+x}$。$f$ 在 $[0,1]$ 上连续，黎曼和收敛于定积分：
$$\lim_{n\to\infty}\sum_{i=1}^n\frac{1}{n+i}=\int_0^1\frac{\mathrm dx}{1+x}=\left[\ln(1+x)\right]_0^1=\boxed{\ln2}$$

**解析 (b)。**

$f(x)=x-1$ 在 $[0,1)$ 上为负、在 $(1,2]$ 上为正。
$$\int_0^2(x-1)\,\mathrm dx=\left[\frac{x^2}{2}-x\right]_0^2=(2-2)-0=0 .$$

几何面积要加绝对值，并在变号点 $x=1$ 处分段：
$$A=\int_0^2|x-1|\,\mathrm dx=\int_0^1(1-x)\,\mathrm dx+\int_1^2(x-1)\,\mathrm dx=\frac12+\frac12=\boxed{1}$$

**为什么不同**：定积分是**有向**面积，$x$ 轴下方的部分记为负，两块正好抵消得 0；几何面积把每块都取正，故为 1。

> **判分点**：① (a) 必须写出 $f$、$\Delta x$、$x_i$、区间四样东西；② (b) 必须"分段"并说明"有向"与"几何"的区别。

### 10.3 精选题 24：washer 与 shell 的对照 [A3-Q8]　★★★

> $R=\{(x,y):0\le x\le1,\ 1\le y\le1+x\}$。求 $R$ 绕 (a) $x$ 轴（用 washer）；(b) $y$ 轴（用 shell）旋转一周的体积。

**解析 (a)：绕 $x$ 轴，washer。**

竖直窄条（位置 $x$、宽 $\mathrm dx$）垂直于 $x$ 轴，旋转后得到**垫圈**：
- 外半径 $=$ 上边界到 $x$ 轴的距离 $=1+x$；
- 内半径 $=$ 下边界到 $x$ 轴的距离 $=1$。

$$V_x=\pi\int_0^1\left[(1+x)^2-1^2\right]\mathrm dx=\pi\int_0^1\left(2x+x^2\right)\mathrm dx=\pi\left[x^2+\frac{x^3}{3}\right]_0^1=\boxed{\frac{4\pi}{3}}$$

**解析 (b)：绕 $y$ 轴，shell。**

同一根竖直窄条**平行**于 $y$ 轴，旋转后得到**圆柱壳**：
- 半径 $=x$；
- 高 $=(1+x)-1=x$；
- 厚 $=\mathrm dx$。

$$V_y=2\pi\int_0^1 x\cdot x\,\mathrm dx=2\pi\left[\frac{x^3}{3}\right]_0^1=\boxed{\frac{2\pi}{3}}$$

> **一句话判据**：**窄条垂直于旋转轴 → washer；窄条平行于旋转轴 → shell。** 本题同一区域、同一根窄条，绕 $x$ 轴是 washer（外 $1+x$、内 $1$），绕 $y$ 轴是 shell（半径 $x$、高 $x$）。高度不是 $1+x$——别忘了减去下边界 $y=1$。

### 10.4 补充：弧长 [A3-Q7]　★★★

> 求 $y=\dfrac23x^{3/2}$，$0\le x\le1$ 的弧长。

$$y'=x^{1/2}=\sqrt x\;\Longrightarrow\;\sqrt{1+(y')^2}=\sqrt{1+x}$$
$$L=\int_0^1\sqrt{1+x}\,\mathrm dx=\left[\frac23(1+x)^{3/2}\right]_0^1=\boxed{\frac23\left(2\sqrt2-1\right)}$$

> **技巧**：弧长题 90% 的设计是让 $1+(y')^2$ 变成完全平方。若算出 $\sqrt{1+4x^2}$ 之类，通常要接三角换元。

### 10.5 变式自测

**10-A** 求 $y=x^2$、$y=0$、$x=1$、$x=2$ 围成的区域绕 $x$ 轴旋转一周的体积。

**10-B** 求 $y=\sin x$ 与 $y=\cos x$ 在 $[0,\pi]$ 之间围成的面积。

**10-C** 用黎曼和证明 $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{n}{n^2+i^2}=\frac{\pi}{4}$。

---

## 11. 十个专题与作业题号的对照索引

| 专题 | 对应作业题 | 历年卷对应 |
|---|---|---|
| 1 定义域/复合/反函数 | A1-Q1, A1-Q2 | 2025 期末 Q1；2025 期中 Q1 |
| 2 三角与指对 | A1-Q3, A1-Q4 | 2025 期末 Q2 部分 |
| 3 极限五型 | A1-Q5 | 2025 期末 Q2；2025 期中 Q3 |
| 4 分段三连 | A1-Q6, A1-Q7, A2-Q2 | 2025 期末 Q5；2025 期中 Q2；2024 期末 Q6 |
| 5 IVT/MVT/反函数 | A1-Q8, A2-Q4 | 2025 期中 Q6 |
| 6 求导技术 | A2-Q3, A2-Q5, A2-Q6 | 2025 期末 Q3；2025 期中 Q5 |
| 7 单调性与最值 | A2-Q7 | 2025 期末 Q4；2025 期中 Q7 |
| 8 洛必达 | A2-Q8 | 2025 期末 Q2(b)(c)；2024 期末 Q3(d) |
| 9 积分技术 | A2-Q9, A3-Q1–Q4 | 2025 期末 Q6–Q8；2024 期末 Q7–Q8 |
| 10 定积分应用 | A3-Q5–Q8 | 2025 期末 Q9；2024 期末 Q9–Q10 |

---

## 12. 考场执行方案（2 小时 / 100 分 / 9 题）

### 12.1 时间分配

| 时段 | 动作 |
|---|---|
| 0–5 分钟 | 通卷，用铅笔在题号旁标 A（会）/B（有思路）/C（没思路） |
| 5–50 分钟 | 先扫 A 类题，拿满基础分（目标 55–60 分） |
| 50–100 分钟 | 攻 B 类题，每题先写"设式子"再算 |
| 100–115 分钟 | 回头补 C 类题的第一小问（通常 (a) 最简单） |
| 115–120 分钟 | 检查：定义域写了吗？$+C$ 写了吗？精确值还是小数？ |

### 12.2 五条铁律

1. **先写定义域/条件，再动笔算。** 定义域、$x\ne-1$、$\cos\theta>0$ 这类话，本身是分。
2. **积分必写 $+C$，定积分必写上下限代入。** 每年都有人在这里丢 2 分。
3. **答案写精确值。** $\ln 2$、$\dfrac{\pi}{3}+\dfrac{\sqrt3}{2}$，不要写 $0.693$。
4. **证明题先写"连续/可导"的依据。** "由 IVT"前面必须有"$F$ 在 $[a,b]$ 上连续"。
5. **算不下去就写框架。** "设 $u=\cdots$，则 $\mathrm du=\cdots$，原式 $=\int\cdots$" 这样也能拿 1–2 分。

---

## 附录 A　一页纸公式与结论卡

**定义域三查**：根号内 $\ge0$；分母 $\ne0$；对数真数 $>0$。

**三角**
$$\sin(A\pm B)=\sin A\cos B\pm\cos A\sin B,\qquad \cos(A\pm B)=\cos A\cos B\mp\sin A\sin B$$
$$\sin2A=2\sin A\cos A,\qquad \cos2A=1-2\sin^2A=2\cos^2A-1$$
$$\sin^2A=\frac{1-\cos2A}{2},\qquad \cos^2A=\frac{1+\cos2A}{2}$$
$$\sin A-\sin B=2\cos\frac{A+B}{2}\sin\frac{A-B}{2}\quad(\text{第一原理证}\sin\text{必备})$$

**极限**
$$\lim_{u\to0}\frac{\sin u}{u}=1,\qquad \lim_{u\to0}\frac{\tan u}{u}=1,\qquad \lim_{u\to0}\frac{1-\cos u}{u^2}=\frac12$$
$$\lim_{u\to0}\frac{\ln(1+u)}{u}=1,\qquad \lim_{u\to0}\frac{e^u-1}{u}=1$$

**求导**
$$(\arcsin x)'=\frac{1}{\sqrt{1-x^2}},\quad(\arctan x)'=\frac{1}{1+x^2},\quad(\ln|x|)'=\frac1x$$
$$(f^{-1})'(b)=\frac{1}{f'(x_0)},\quad f(x_0)=b$$
$$(uv)^{(n)}=\sum_{k=0}^n\binom nk u^{(k)}v^{(n-k)}$$

**积分**
$$\int\frac{\mathrm du}{u}=\ln|u|+C,\qquad \int\frac{\mathrm du}{1+u^2}=\arctan u+C$$
$$\int u\,\mathrm dv=uv-\int v\,\mathrm du$$
$$\int_0^{\pi/2}\sin^n x\,\mathrm dx=\frac{n-1}{n}\int_0^{\pi/2}\sin^{n-2}x\,\mathrm dx$$

**应用**
$$L=\int_a^b\sqrt{1+(y')^2}\,\mathrm dx,\qquad V_x=\pi\int_a^b\left(r_o^2-r_i^2\right)\mathrm dx,\qquad V_y=2\pi\int_a^b x\,h\,\mathrm dx$$
$$f_{\text{avg}}=\frac{1}{b-a}\int_a^b f$$

---

## 附录 B　20 条高频失分点自查

| # | 失分点 | 对应专题 |
|---|---|---|
| 1 | 复合函数定义域只查内层，漏查"内层输出是否落在外层定义域" | 1 |
| 2 | 化简后"恢复"了原本被排除的点（如 $\frac{x^2-4}{x-2}$ 在 $x=2$） | 1 |
| 3 | 证单射没写"设 $f(u)=f(v)$"，直接说"单调" | 1、5 |
| 4 | 反三角开根号不判符号（$\sin\theta$ 可能为负） | 2 |
| 5 | $\log_3(x-2)^2$ 写成 $2\log_3(x-2)$，丢掉 $x<2$ 的解 | 2 |
| 6 | 极限题用了洛必达（题目禁止） | 3 |
| 7 | $x\to-\infty$ 时 $\sqrt{x^2}=-x$ 与 $\sqrt{x^4}=x^2$ 混用 | 3 |
| 8 | 夹逼题没写"有界 × 无穷小"这句话 | 3 |
| 9 | 分段函数 $f(c)$ 取错分支（等号归属） | 4 |
| 10 | 可导题只用"左右导数相等"，忘了先保证连续 | 4 |
| 11 | 可导题用求导公式算单侧导数（题目要求第一原理） | 4 |
| 12 | IVT 只写端点异号，没写"连续" | 5 |
| 13 | MVT 证单射没引用 $f(b)-f(a)=f'(c)(b-a)$ | 5 |
| 14 | $\sqrt{\cos^2x}$ 直接写成 $\cos x$，丢绝对值 | 6、9 |
| 15 | 对数求导没说明"底数 $>0$ 才可取对数" | 6 |
| 16 | 隐函数二阶导先代点再求导（顺序反了） | 6 |
| 17 | 单调区间把"孤立驻点"处拆开 | 7 |
| 18 | 开区间最值：只答"不存在"，没给上确界取不到的理由 | 7 |
| 19 | $1^\infty$ 直接当 $1$；取对数前没说明底数为正 | 8 |
| 20 | 积分漏 $+C$；部分分式不可约二次的分子只写常数 | 9 |

---

## 附录 C　变式题答案

**1-A**　定义域 $(-\infty,0]$（需 $1-e^x\ge0$）；值域 $[0,1)$；$f$ 严格递减故单射，$f^{-1}(y)=\ln(1-y^2)$，定义域 $[0,1)$。

**1-B**　$(f\circ g)(x)=\sqrt{5-4x-x^2}$；需 $5-4x-x^2\ge0\iff(x+5)(x-1)\le0$，定义域 $[-5,1]$；值域 $[0,3]$（配方 $5-4x-x^2=9-(x+2)^2$，在 $x=-2$ 取最大值 9）。

**2-A**　$\cos\dfrac{\pi}{12}=\dfrac{\sqrt6+\sqrt2}{4}$；$\tan\dfrac{\pi}{8}=\sqrt2-1$。

**2-B**　定义域 $x<1$ 或 $x>2$；化为 $\log_2\dfrac{(x-1)(x-2)}{|x-1|}=1$，即 $\dfrac{(x-1)(x-2)}{|x-1|}=2$；$x>2$ 得 $x-2=2\Rightarrow x=4$；$x<1$ 得 $2-x=2\Rightarrow x=0$。答案 $x=0$ 或 $x=4$。

**3-A**　$\dfrac{(x-2)(x^2+2x+4)}{3(x-2)(x+2)}\to\dfrac{12}{12}=1$。

**3-B**　有理化：$\dfrac{5x}{\sqrt{x^2+5x}+x}\to\dfrac52$。

**3-C**　$\dfrac{1-\cos3x}{x^2}=\dfrac{1-\cos3x}{(3x)^2}\cdot9\to\dfrac92$。

**3-D**　同除 $x^2$：$\dfrac{4-\frac6x+\frac3{x^2}}{\sqrt{9+\frac7x-\frac5{x^2}}}\to\dfrac43$。

**4-A**　左极限 $16-4a$，右极限 $2a-2$，连续要求相等：$16-4a=2a-2\Rightarrow a=3$，$b=f(4)=16-12=4$。（验证右极限 $3\cdot2-2=4$ ✓）

**4-B**　$f(2)=4a+2b$；左极限 $\dfrac a1+7=a+7$，连续给 $4a+2b=a+7$，即 $3a+2b=7$。右差商 $\to4a+b$；左差商用第一原理：$\dfrac{\frac{a}{1+h}+7-(a+7)}{h}=\dfrac{a\left(\frac{1}{1+h}-1\right)}{h}=\dfrac{-a}{1+h}\to-a$。故 $4a+b=-a$，即 $5a+b=0$。联立得 $a=-1,\ b=5$。

**5-A**　$F(x)=x^5+x-1$ 连续；$F(0)=-1<0<F(1)=1$，IVT 给至少一根。又 $F'(x)=5x^4+1>0$，由 MVT 严格递增，故根唯一。

**5-B**　$f(1)=3$，$f'(x)=3x^2+2$，$f'(1)=5$，故 $(f^{-1})'(3)=\dfrac15$。

**6-A**　$\ln y=x\ln x\Rightarrow\dfrac{y'}{y}=\ln x+1\Rightarrow y'=x^x(\ln x+1)$。

**6-B**　$0<x<\pi$ 时 $\arcsin(\cos x)=\dfrac{\pi}{2}-x$（因 $\cos x=\sin\left(\frac\pi2-x\right)$ 且 $\frac\pi2-x\in\left(-\frac\pi2,\frac\pi2\right)$），故 $f'=-1$。

**6-C**　两边求导：$4x^3+4y^3y'=\dfrac{17}{10}x+\dfrac{17}{10}yy'$。代 $\left(1,\frac12\right)$：$4+\frac12y'=\frac{17}{10}+\frac{17}{20}y'$，即 $\left(\frac12-\frac{17}{20}\right)y'=\frac{17}{10}-4$，$-\frac{7}{20}y'=-\frac{23}{10}$，$y'=\frac{46}{7}$。切线：$y-\frac12=\frac{46}{7}(x-1)$。

**7-A**　$f'=4x^3-8x=4x(x^2-2)$，临界点 $0,\pm\sqrt2$。递减 $(-\infty,-\sqrt2)\cup(0,\sqrt2)$，递增 $(-\sqrt2,0)\cup(\sqrt2,\infty)$。极小 $f(\pm\sqrt2)=-9$（两处），极大 $f(0)=-5$。

**7-B**　$f'=x^3e^x(x+4)$，临界点 $-4,0$。递减 $(-4,0)$，递增 $(-\infty,-4)\cup(0,\infty)$。极大 $f(-4)=\dfrac{256}{e^4}$，极小 $f(0)=0$。

**8-A**　两次洛必达：$\dfrac{e^x-1+\sin x}{10x}\to\dfrac{e^x+\cos x}{10}\to\dfrac15$。

**8-B**　$1^\infty$ 型，$\ln y=\dfrac{\ln(1+\sin5x)}{\sin x}\to\dfrac{5\cos5x/(1+\sin5x)}{\cos x}\to5$，故极限 $e^5$。

**9-A**　$\dfrac{x^3}{3}\ln x-\dfrac{x^3}{9}+C$。

**9-B**　令 $u=\sqrt{e^x+1}$，$e^x=u^2-1$，$\mathrm dx=\dfrac{2u\,\mathrm du}{u^2-1}$，原式 $=2\displaystyle\int\frac{\mathrm du}{u^2-1}=\ln\left|\frac{u-1}{u+1}\right|+C=\ln\dfrac{\sqrt{e^x+1}-1}{\sqrt{e^x+1}+1}+C$。

**9-C**　$\dfrac{x^2+1}{(x-1)(x^2+3)}=\dfrac{A}{x-1}+\dfrac{Bx+D}{x^2+3}$，代 $x=1$ 得 $4A=2$ 即 $A=\dfrac12$；比较系数得 $B=\dfrac12,\ D=\dfrac12$。积分 $=\dfrac12\ln|x-1|+\dfrac14\ln(x^2+3)+\dfrac{1}{2\sqrt3}\arctan\dfrac{x}{\sqrt3}+C$。

**9-D**　提示：$\displaystyle J_n=\int_0^1\frac{(x^2+1)-x^2}{(x^2+1)^n}\mathrm dx=J_{n-1}-\int_0^1\frac{x^2}{(x^2+1)^n}\mathrm dx$，对后者分部（$u=x$，$\mathrm dv=\frac{x}{(x^2+1)^n}\mathrm dx$）即得递推 $J_n=\dfrac{1}{2^n(n-1)}+\dfrac{2n-3}{2n-2}J_{n-1}$。$J_1=\dfrac\pi4$，$J_2=\dfrac14+\dfrac\pi8$，$J_3=\dfrac14+\dfrac{3\pi}{32}$。

**10-A**　$V=\pi\displaystyle\int_1^2 x^4\,\mathrm dx=\dfrac{31\pi}{5}$。

**10-B**　交点 $x=\dfrac\pi4$；$A=\displaystyle\int_0^{\pi/4}(\cos x-\sin x)\mathrm dx+\int_{\pi/4}^{\pi}(\sin x-\cos x)\mathrm dx=2\sqrt2$。

**10-C**　$\displaystyle\sum_{i=1}^n\frac{n}{n^2+i^2}=\frac1n\sum_{i=1}^n\frac{1}{1+(i/n)^2}\to\int_0^1\frac{\mathrm dx}{1+x^2}=\frac\pi4$。

---

*本文档依据 `Assignment_1/2/3.pdf`、对应 `Solutions.pdf`、`Lecture_13_Final_Review.pdf`、`AMA1131_Syllabus.pdf` 及 `1131_Paper/` 下 2024、2025 期末卷与 2025 期中卷整理。*
