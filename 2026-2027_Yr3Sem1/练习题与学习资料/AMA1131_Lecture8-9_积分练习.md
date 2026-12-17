# AMA1131 Calculus —— Lecture 8–9（不定积分）练习（附 Lecture 7 · Leibniz 法则）

> **覆盖范围**
> - Lecture 8：原函数与不定积分、积分表、线性性质、**换元积分法**
> - Lecture 9：**分部积分**、三角积分、有理函数与**部分分式**
> - 补充（第三部分）：Lecture 7 Higher derivatives 的 **Leibniz 法则**（题 L1–L9）
>
> **难度标记**：★ 与课件基础例题相当｜★★ 与课件主要例题相当｜★★★ 与课件较难例题（Ex 14、Ex 15、E1–E3）相当
> 每题后标注了对应的课件例题，方便对照复习。
>
> **建议**：先独立做完第一到第六组（约 100 分钟），再对答案；Leibniz 补充 9 题（L1–L9）约 40 分钟。每题做完都**求导验算**一次——这是课件反复强调的习惯。

---

## 使用说明（方法选择表）

| 看到什么 | 首选方法 |
|---|---|
| 幂函数、指数、基本三角 | 直接查积分表 + 线性性质（先通分/拆项/除开） |
| 内层函数的导数（乘在旁） | 换元 $u=\varphi(x)$ |
| 内层导数差一个常数倍 | 换元，提出常数因子 |
| 内层导数"不匹配"、幂次低 | 展开多项式（如 Ex 8） |
| 分母含 $x^2+bx+c$ | 配方 → $\tan^{-1}$ 或 $\ln$ |
| 分母含 $\sqrt{x^2\pm a^2}$、$\sqrt{a^2-x^2}$ | 三角代换（或先整体换元成 $u$） |
| 多项式 × 指数/三角/对数 | 分部积分，"求导变简单"的当 $u$ |
| 原积分重新出现 | 分部两次后解方程（如 Ex 4） |
| 有理函数 | 先看次数：假分式先长除；再部分分式 |

---

# 第一部分　题目

## A 组　基本积分表与恒等变形（1–3）

**1.**（★，对应 Ex 5）求 $\displaystyle\int \frac{x^4+2x^2+1}{x^3}\,\mathrm{d}x$，$x\neq 0$。

**2.**（★★，对应积分表第 12、13 行）求 $\displaystyle\int\left(\frac{1}{x^2+9}+\frac{1}{4-x^2}\right)\mathrm{d}x$。

**3.**（★★，对应 Ex 14）求 $\displaystyle\int \frac{2x+1}{x^2+4x+13}\,\mathrm{d}x$。

## B 组　换元积分法（4–10）

**4.**（★，对应 Ex 7、Ex 9）求 $\displaystyle\int x^2\sqrt{x^3+2}\,\mathrm{d}x$。

**5.**（★★，对应 Ex 11、Ex 13）求 $\displaystyle\int \tan^3 x\,\mathrm{d}x$，在 $\cos x\neq 0$ 的区间上。

**6.**（★，对应积分表第 12 行）求 $\displaystyle\int \frac{\mathrm{d}x}{x^2+2x+5}$。

**7.**（★★★，对应 Ex 15）求 $\displaystyle\int \frac{\mathrm{d}x}{x\sqrt{x^2+4}}$，其中 $x\neq 0$。

**8.**（★★，对应 Ex 8 的反面教材）求 $\displaystyle\int x^3(x^2+1)^3\,\mathrm{d}x$。

**9.**（★★，对应 Ex 10、Ex 11）求 $\displaystyle\int \frac{\sin x}{1+\cos^2 x}\,\mathrm{d}x$。

**10.**（★★，对应 Ex 10）求 $\displaystyle\int \frac{x^2}{1+x^6}\,\mathrm{d}x$。

## C 组　分部积分（11–15）

**11.**（★，对应 Ex 1）求 $\displaystyle\int x\cos 3x\,\mathrm{d}x$。

**12.**（★★，对应 Ex 2 + Ex 3）求 $\displaystyle\int x^2\ln x\,\mathrm{d}x$，$x>0$。

**13.**（★★，对应 E3）求 $\displaystyle\int (\ln x)^2\,\mathrm{d}x$，$x>0$。

**14.**（★★★，对应 Ex 4）求 $\displaystyle\int e^{2x}\sin 3x\,\mathrm{d}x$。

**15.**（★★，对应 Ex 1、E3）求 $\displaystyle\int x\tan^{-1}x\,\mathrm{d}x$。

## D 组　三角积分（16–19）

**16.**（★，对应 Ex 6）求 $\displaystyle\int \cos 5x\cos 2x\,\mathrm{d}x$。

**17.**（★★，对应 Ex 7）求 $\displaystyle\int \sin^4 x\,\mathrm{d}x$。

**18.**（★★，对应 Ex 8）求 $\displaystyle\int \sin^3 x\cos^2 x\,\mathrm{d}x$。

**19.**（★★★，对应 Ex 5）求 $\displaystyle\int \tan^3 x\sec x\,\mathrm{d}x$，在 $\cos x\neq 0$ 的区间上。

## E 组　有理函数与部分分式（20–26）

**20.**（★，对应 Ex 11、Ex 14）求 $\displaystyle\int \frac{5x-1}{(x-2)(x+1)}\,\mathrm{d}x$。

**21.**（★★，对应 Ex 12）求 $\displaystyle\int \frac{5x+2}{x(x+1)^2}\,\mathrm{d}x$。

**22.**（★★，对应 Problem 1、Ex 13）求 $\displaystyle\int \frac{3x^2+1}{(x-1)(x^2+1)}\,\mathrm{d}x$。

**23.**（★★，对应 Ex 16）求 $\displaystyle\int \frac{2x^3+x^2+2x+3}{x^2+1}\,\mathrm{d}x$。

**24.**（★★，对应 Ex 15）求 $\displaystyle\int \frac{x^2+1}{x^2+x+1}\,\mathrm{d}x$。

**25.**（★★★，对应 Ex 16 + Ex 14）求 $\displaystyle\int \frac{x^3-2x^2+4x-1}{x^2-2x+2}\,\mathrm{d}x$。

**26.**（★★，对应 Ex 12）求 $\displaystyle\int \frac{\mathrm{d}x}{x^2(x+1)}$。

## F 组　综合与应用（27–31）

**27.**（★★，对应 Ex 3 的变体）求 $\displaystyle\int x^3e^{x^2}\,\mathrm{d}x$。

**28.**（★★★，对应 Ex 4 的变体）求 $\displaystyle\int \sin(\ln x)\,\mathrm{d}x$，$x>0$。

**29.**（★★，对应 E1）一质点沿直线运动，$t\ge 0$ 时的加速度为
$$a(t)=t\,e^{-t},\qquad v(0)=0,\quad s(0)=0 .$$
求速度 $v(t)$ 与位置 $s(t)$。

**30.**（★★，对应 E2）求 $\displaystyle\int \frac{\mathrm{d}z}{1+e^{z}}$，并与第 8 讲的 sigmoid 函数
$\sigma(z)=\dfrac{1}{1+e^{-z}}$ 联系起来。

**31.**（★★★，对应 E3）一维力为
$$F(x)=-\frac{kx}{(1+x^2)^2},\qquad k>0,$$
势能满足 $U'=-F$、$U(0)=0$。求 $U(x)$，并求 $\displaystyle\lim_{x\to 0}\frac{U(x)}{x^2}$。

---

# 第二部分　答案与解析

## A 组

#### 1. $\displaystyle\int\frac{x^4+2x^2+1}{x^3}\mathrm{d}x=\frac{x^2}{2}+2\ln|x|-\frac{1}{2x^2}+C$

先除开（和 Ex 5 一样，把 $\frac{1}{x^2}$ 写成 $x^{-2}$）：
$$\frac{x^4+2x^2+1}{x^3}=x+\frac{2}{x}+x^{-3}.$$
逐项用幂函数公式：
$$\int\left(x+\frac2x+x^{-3}\right)\mathrm{d}x=\frac{x^2}{2}+2\ln|x|+\frac{x^{-2}}{-2}+C .$$
逐项求导可还原被积函数；答案在 $(-\infty,0)$ 与 $(0,\infty)$ 上分别成立（常数可不同）。

#### 2. $\displaystyle\int\left(\frac{1}{x^2+9}+\frac{1}{4-x^2}\right)\mathrm{d}x=\frac13\tan^{-1}\frac{x}{3}+\frac14\ln\left|\frac{2+x}{2-x}\right|+C$

第一项取 $a=3$（表第 12 行）：$\displaystyle\int\frac{\mathrm{d}x}{x^2+9}=\frac13\tan^{-1}\frac{x}{3}+C_1$。

第二项取 $a=2$（表第 13 行）：$\displaystyle\int\frac{\mathrm{d}x}{4-x^2}=\frac{1}{2\cdot 2}\ln\left|\frac{2+x}{2-x}\right|+C_2$。

合并常数即得。定义域需排除 $x=\pm 2$。

#### 3. $\displaystyle\int\frac{2x+1}{x^2+4x+13}\mathrm{d}x=\ln(x^2+4x+13)-\tan^{-1}\frac{x+2}{3}+C$

配方：$x^2+4x+13=(x+2)^2+9>0$，故对数不必加绝对值。

令 $Q=x^2+4x+13$，则 $Q'=2x+4$，把分子拼成 $Q'$ 的倍数：
$$2x+1=(2x+4)-3 .$$
于是
$$\int\frac{2x+1}{Q}\mathrm{d}x=\int\frac{Q'}{Q}\mathrm{d}x-3\int\frac{\mathrm{d}x}{(x+2)^2+9}
=\ln Q-3\cdot\frac13\tan^{-1}\frac{x+2}{3}+C .$$
> 这一步就是 Ex 14 的核心：**先凑出分母的导数，剩下的常数再用配方转成 $\tan^{-1}$**。

## B 组

#### 4. $\displaystyle\int x^2\sqrt{x^3+2}\,\mathrm{d}x=\frac{2}{9}(x^3+2)^{3/2}+C$

令 $u=x^3+2$，$\mathrm{d}u=3x^2\mathrm{d}x$，即 $x^2\mathrm{d}x=\frac13\mathrm{d}u$（$x^2\mathrm{d}x$ 正好是内层导数的一部分）：
$$\int x^2\sqrt{x^3+2}\,\mathrm{d}x=\frac13\int u^{1/2}\mathrm{d}u=\frac13\cdot\frac23u^{3/2}+C=\frac29(x^3+2)^{3/2}+C .$$

#### 5. $\displaystyle\int\tan^3 x\,\mathrm{d}x=\frac{\tan^2 x}{2}+\ln|\cos x|+C$

用 $\tan^2x=\sec^2x-1$ 拆开（$x$ 的替换思路同 Ex 11、Ex 13）：
$$\tan^3x=\tan x\,(\sec^2x-1)=\tan x\sec^2x-\tan x .$$
第一块令 $u=\tan x$，$\mathrm{d}u=\sec^2x\,\mathrm{d}x$：$\displaystyle\int\tan x\sec^2x\,\mathrm{d}x=\frac{\tan^2x}{2}$。

第二块查表第 6 行：$\displaystyle\int\tan x\,\mathrm{d}x=-\ln|\cos x|$，
所以减去它得 $+\ln|\cos x|$。

合计
$$\int\tan^3x\,\mathrm{d}x=\frac{\tan^2x}{2}+\ln|\cos x|+C
=\frac{\tan^2x}{2}-\ln|\sec x|+C .$$

#### 6. $\displaystyle\int\frac{\mathrm{d}x}{x^2+2x+5}=\frac12\tan^{-1}\frac{x+1}{2}+C$

配方 $x^2+2x+5=(x+1)^2+4$，令 $u=x+1$、$a=2$，用表第 12 行：
$$\int\frac{\mathrm{d}u}{u^2+4}=\frac12\tan^{-1}\frac{u}{2}+C .$$

#### 7. $\displaystyle\int\frac{\mathrm{d}x}{x\sqrt{x^2+4}}=\frac14\ln\left|\frac{\sqrt{x^2+4}-2}{\sqrt{x^2+4}+2}\right|+C$

完全按 Ex 15 的套路：不要直接三角代换，而是令 $u=\sqrt{x^2+4}>2$。则
$$u^2=x^2+4,\qquad 2u\,\mathrm{d}u=2x\,\mathrm{d}x\ \Rightarrow\ \mathrm{d}u=\frac{x}{u}\mathrm{d}x .$$
于是
$$\frac{\mathrm{d}x}{x\,u}=\frac{1}{x^2}\cdot\frac{x\,\mathrm{d}x}{u}=\frac{\mathrm{d}u}{x^2}=\frac{\mathrm{d}u}{u^2-4}.$$
被积函数变成有理函数，部分分式：
$$\frac{1}{u^2-4}=\frac{1}{4}\left(\frac{1}{u-2}-\frac{1}{u+2}\right),$$
$$\int\frac{\mathrm{d}x}{x\sqrt{x^2+4}}=\frac14\ln\left|\frac{u-2}{u+2}\right|+C
=\frac14\ln\left|\frac{\sqrt{x^2+4}-2}{\sqrt{x^2+4}+2}\right|+C .$$
两个因子在 $x\neq0$ 时都为正。（等价写法：$\frac12\ln|x|-\frac12\ln(\sqrt{x^2+4}+2)+C$。）

#### 8. $\displaystyle\int x^3(x^2+1)^3\,\mathrm{d}x=\frac{(x^2+1)^5}{10}-\frac{(x^2+1)^4}{8}+C$

Ex 8 告诉我们"$x^2\mathrm{d}x$ 配不上 $\mathrm{d}(x^2+3)$ 时要展开"。这里恰好相反：$x^3\mathrm{d}x$ 里能留一个 $x^2$ 出来和内层导数配对。

令 $u=x^2+1$，$\mathrm{d}u=2x\,\mathrm{d}x$，且 $x^3\mathrm{d}x=x^2\cdot x\,\mathrm{d}x=\frac{u-1}{2}\mathrm{d}u$：
$$\int x^3(x^2+1)^3\mathrm{d}x=\frac12\int (u-1)u^3\,\mathrm{d}u=\frac12\left(\frac{u^5}{5}-\frac{u^4}{4}\right)+C .$$
回代即得。（也可展开成 $\int(x^9+3x^7+3x^5+x^3)\mathrm{d}x$，结果相差常数，但换元更省力。）

#### 9. $\displaystyle\int\frac{\sin x}{1+\cos^2 x}\,\mathrm{d}x=-\tan^{-1}(\cos x)+C$

令 $u=\cos x$，$\mathrm{d}u=-\sin x\,\mathrm{d}x$，分母正好是 $1+u^2$：
$$\int\frac{\sin x}{1+\cos^2x}\mathrm{d}x=-\int\frac{\mathrm{d}u}{1+u^2}=-\tan^{-1}u+C .$$
> 注意负号：$\mathrm{d}(\cos x)=-\sin x\,\mathrm{d}x$。这是 Ex 11 里最容易错的地方。

#### 10. $\displaystyle\int\frac{x^2}{1+x^6}\,\mathrm{d}x=\frac13\tan^{-1}(x^3)+C$

关键是把 $x^6$ 看成 $(x^3)^2$，且分子 $x^2\mathrm{d}x$ 正是 $\mathrm{d}(x^3)$ 的 $\frac13$。令 $u=x^3$，$\mathrm{d}u=3x^2\mathrm{d}x$：
$$\int\frac{x^2}{1+x^6}\mathrm{d}x=\frac13\int\frac{\mathrm{d}u}{1+u^2}=\frac13\tan^{-1}(x^3)+C .$$

## C 组

#### 11. $\displaystyle\int x\cos 3x\,\mathrm{d}x=\frac{x}{3}\sin 3x+\frac19\cos 3x+C$

取 $u=x$、$\mathrm{d}v=\cos3x\,\mathrm{d}x$，则 $\mathrm{d}u=\mathrm{d}x$、$v=\frac{\sin3x}{3}$：
$$\int x\cos3x\,\mathrm{d}x=\frac{x\sin3x}{3}-\int\frac{\sin3x}{3}\mathrm{d}x
=\frac{x\sin3x}{3}+\frac{\cos3x}{9}+C .$$

#### 12. $\displaystyle\int x^2\ln x\,\mathrm{d}x=\frac{x^3}{3}\ln x-\frac{x^3}{9}+C$

对数求导会变简单，所以取 $u=\ln x$、$\mathrm{d}v=x^2\mathrm{d}x$，$\mathrm{d}u=\frac{\mathrm{d}x}{x}$、$v=\frac{x^3}{3}$：
$$\int x^2\ln x\,\mathrm{d}x=\frac{x^3}{3}\ln x-\frac13\int x^2\mathrm{d}x=\frac{x^3}{3}\ln x-\frac{x^3}{9}+C .$$
（与 Ex 2 同款；$x>0$ 保证 $\ln x$ 有意义。）

#### 13. $\displaystyle\int(\ln x)^2\,\mathrm{d}x=x(\ln x)^2-2x\ln x+2x+C$

第一次分部：$u=(\ln x)^2$、$\mathrm{d}v=\mathrm{d}x$，得 $v=x$、$\mathrm{d}u=\frac{2\ln x}{x}\mathrm{d}x$：
$$\int(\ln x)^2\mathrm{d}x=x(\ln x)^2-2\int\ln x\,\mathrm{d}x .$$
第二次分部（或直接用 $\int\ln x\,\mathrm{d}x=x\ln x-x$）：
$$\int\ln x\,\mathrm{d}x=x\ln x-\int x\cdot\frac1x\mathrm{d}x=x\ln x-x .$$
所以
$$\int(\ln x)^2\mathrm{d}x=x(\ln x)^2-2x\ln x+2x+C .$$
> 对数的高次幂一律"降次"：每分部一次，$\ln$ 的幂就降一。

#### 14. $\displaystyle\int e^{2x}\sin 3x\,\mathrm{d}x=\frac{e^{2x}}{13}\left(2\sin 3x-3\cos 3x\right)+C$

记 $I=\displaystyle\int e^{2x}\sin3x\,\mathrm{d}x$。两次分部都"积分指数、求导三角"（和 Ex 4 一致）。

第一次：$u=\sin3x$、$\mathrm{d}v=e^{2x}\mathrm{d}x$，$\mathrm{d}u=3\cos3x\,\mathrm{d}x$、$v=\frac{e^{2x}}{2}$：
$$I=\frac{e^{2x}\sin3x}{2}-\frac32\int e^{2x}\cos3x\,\mathrm{d}x .$$
第二次（记 $J=\int e^{2x}\cos3x\,\mathrm{d}x$）：$u=\cos3x$、$v=\frac{e^{2x}}{2}$，
$$J=\frac{e^{2x}\cos3x}{2}+\frac32 I .$$
代回：
$$I=\frac{e^{2x}\sin3x}{2}-\frac32\left(\frac{e^{2x}\cos3x}{2}+\frac32I\right)
=\frac{e^{2x}}{2}\left(\sin3x-\frac32\cos3x\right)-\frac94 I .$$
于是 $\frac{13}{4}I=\frac{e^{2x}}{2}\left(\sin3x-\frac32\cos3x\right)$，解出
$$I=\frac{e^{2x}}{13}\left(2\sin3x-3\cos3x\right)+C .$$
（与课件公式 $\displaystyle\int e^{ax}\sin bx\,\mathrm{d}x=\frac{e^{ax}(a\sin bx-b\cos bx)}{a^2+b^2}$ 取 $a=2,b=3$ 一致。）

#### 15. $\displaystyle\int x\tan^{-1}x\,\mathrm{d}x=\frac{x^2+1}{2}\tan^{-1}x-\frac{x}{2}+C$

取 $u=\tan^{-1}x$、$\mathrm{d}v=x\,\mathrm{d}x$，$\mathrm{d}u=\frac{\mathrm{d}x}{1+x^2}$、$v=\frac{x^2}{2}$：
$$\int x\tan^{-1}x\,\mathrm{d}x=\frac{x^2}{2}\tan^{-1}x-\frac12\int\frac{x^2}{1+x^2}\mathrm{d}x .$$
而 $\dfrac{x^2}{1+x^2}=1-\dfrac{1}{1+x^2}$，故
$$\int\frac{x^2}{1+x^2}\mathrm{d}x=x-\tan^{-1}x .$$
合并：
$$\int x\tan^{-1}x\,\mathrm{d}x=\frac{x^2}{2}\tan^{-1}x-\frac{x}{2}+\frac12\tan^{-1}x+C
=\frac{x^2+1}{2}\tan^{-1}x-\frac x2+C .$$
> 和 E3（$\int\ln(1+x^2)\mathrm{d}x$）一样，是"分部 + 有理式除法"两招合用。

## D 组

#### 16. $\displaystyle\int\cos 5x\cos 2x\,\mathrm{d}x=\frac{\sin 3x}{6}+\frac{\sin 7x}{14}+C$

和 Ex 6 一个思路，只是"相加"而不是"相减"：由
$$\cos(5x-2x)=\cos5x\cos2x+\sin5x\sin2x,\qquad
\cos(5x+2x)=\cos5x\cos2x-\sin5x\sin2x$$
两式**相加**得 $2\cos5x\cos2x=\cos3x+\cos7x$。故
$$\int\cos5x\cos2x\,\mathrm{d}x=\frac12\int(\cos3x+\cos7x)\mathrm{d}x
=\frac{\sin3x}{6}+\frac{\sin7x}{14}+C .$$

#### 17. $\displaystyle\int\sin^4x\,\mathrm{d}x=\frac{3x}{8}-\frac{\sin2x}{4}+\frac{\sin4x}{32}+C$

偶次幂先降次（Ex 7 的套路）：
$$\sin^2x=\frac{1-\cos2x}{2}
\ \Rightarrow\ 
\sin^4x=\frac14\left(1-2\cos2x+\cos^22x\right),$$
再用 $\cos^22x=\dfrac{1+\cos4x}{2}$：
$$\sin^4x=\frac14-\frac12\cos2x+\frac18+\frac18\cos4x=\frac38-\frac12\cos2x+\frac18\cos4x .$$
逐项积分：
$$\int\sin^4x\,\mathrm{d}x=\frac{3x}{8}-\frac{\sin2x}{4}+\frac{\sin4x}{32}+C .$$

#### 18. $\displaystyle\int\sin^3x\cos^2x\,\mathrm{d}x=-\frac{\cos^3x}{3}+\frac{\cos^5x}{5}+C$

奇次幂：留一个 $\sin x\,\mathrm{d}x$ 给微分用（和 Ex 8 完全对称）。令 $u=\cos x$，$\mathrm{d}u=-\sin x\,\mathrm{d}x$，并写 $\sin^2x=1-\cos^2x=1-u^2$：
$$\int\sin^3x\cos^2x\,\mathrm{d}x=\int(1-u^2)u^2(-\mathrm{d}u)
=-\int(u^2-u^4)\mathrm{d}u=-\frac{u^3}{3}+\frac{u^5}{5}+C .$$

#### 19. $\displaystyle\int\tan^3x\sec x\,\mathrm{d}x=\frac{\sec^3x}{3}-\sec x+C$

用 $\tan^2x=\sec^2x-1$ 把被积函数写成"$\sec x\tan x$ 的倍数"（Ex 5 的核心技巧）：
$$\tan^3x\sec x=(\sec^2x-1)\tan x\sec x .$$
令 $u=\sec x$，$\mathrm{d}u=\sec x\tan x\,\mathrm{d}x$：
$$\int(u^2-1)\mathrm{d}u=\frac{u^3}{3}-u+C
\ \Rightarrow\ 
\int\tan^3x\sec x\,\mathrm{d}x=\frac{\sec^3x}{3}-\sec x+C .$$
> 检验：$\left(\frac{\sec^3x}{3}-\sec x\right)'=\sec^2x\cdot\sec x\tan x-\sec x\tan x=\sec x\tan x(\sec^2x-1)=\tan^3x\sec x$。

## E 组

#### 20. $\displaystyle\int\frac{5x-1}{(x-2)(x+1)}\mathrm{d}x=3\ln|x-2|+2\ln|x+1|+C$

拆成
$$\frac{5x-1}{(x-2)(x+1)}=\frac{A}{x-2}+\frac{B}{x+1},\qquad 5x-1=A(x+1)+B(x-2).$$
代 $x=2$：$9=3A\Rightarrow A=3$；代 $x=-1$：$-6=-3B\Rightarrow B=2$。积分即得。

#### 21. $\displaystyle\int\frac{5x+2}{x(x+1)^2}\mathrm{d}x=2\ln|x|-2\ln|x+1|-\frac{3}{x+1}+C$

重根要写全（Ex 12 的规则）：
$$\frac{5x+2}{x(x+1)^2}=\frac{A}{x}+\frac{B}{x+1}+\frac{D}{(x+1)^2},$$
$$5x+2=A(x+1)^2+Bx(x+1)+Dx .$$
代 $x=0$：$2=A$；代 $x=-1$：$-3=-D\Rightarrow D=3$；比较 $x^2$ 系数：$A+B=0\Rightarrow B=-2$。

于是
$$\frac{5x+2}{x(x+1)^2}=\frac{2}{x}-\frac{2}{x+1}+\frac{3}{(x+1)^2}.$$
因为 $\displaystyle\int\frac{\mathrm{d}x}{(x+1)^2}=-\frac{1}{x+1}$，故
$$\int\frac{5x+2}{x(x+1)^2}\mathrm{d}x=2\ln|x|-2\ln|x+1|-\frac{3}{x+1}+C .$$
> 末项的符号是常见错点：$\left(-\dfrac{3}{x+1}\right)'=+\dfrac{3}{(x+1)^2}$，与部分分式中的 $+\dfrac{3}{(x+1)^2}$ 对应，所以积分后是 $-\dfrac{3}{x+1}$。

#### 22. $\displaystyle\int\frac{3x^2+1}{(x-1)(x^2+1)}\mathrm{d}x=2\ln|x-1|+\frac12\ln(x^2+1)+\tan^{-1}x+C$

不可约二次因子用线性分子（Problem 1、Ex 13 的规则）：
$$\frac{3x^2+1}{(x-1)(x^2+1)}=\frac{A}{x-1}+\frac{Bx+D}{x^2+1},\qquad
3x^2+1=A(x^2+1)+(Bx+D)(x-1).$$
代 $x=1$：$4=2A\Rightarrow A=2$；比较 $x^2$：$3=A+B\Rightarrow B=1$；比较 $x^1$：$0=-B+D\Rightarrow D=1$（常数项 $A-D=1$ ✓）。
积分：
$$\int\left(\frac{2}{x-1}+\frac{x}{x^2+1}+\frac{1}{x^2+1}\right)\mathrm{d}x
=2\ln|x-1|+\frac12\ln(x^2+1)+\tan^{-1}x+C .$$
其中 $\dfrac{x}{x^2+1}$ 恰好是 $\frac12\cdot\dfrac{(x^2+1)'}{x^2+1}$。

#### 23. $\displaystyle\int\frac{2x^3+x^2+2x+3}{x^2+1}\mathrm{d}x=x^2+x+2\tan^{-1}x+C$

次数 $3>2$，是假分式，先长除（Ex 16 的第一步）：
$$2x^3+x^2+2x+3=2x(x^2+1)+(x^2+3),$$
$$\frac{2x^3+x^2+2x+3}{x^2+1}=2x+1+\frac{2}{x^2+1}.$$
（最后一步用了 $\dfrac{x^2+3}{x^2+1}=1+\dfrac{2}{x^2+1}$。）积分：
$$\int\left(2x+1+\frac{2}{1+x^2}\right)\mathrm{d}x=x^2+x+2\tan^{-1}x+C .$$

#### 24. $\displaystyle\int\frac{x^2+1}{x^2+x+1}\mathrm{d}x=x-\frac12\ln(x^2+x+1)+\frac{1}{\sqrt3}\tan^{-1}\frac{2x+1}{\sqrt3}+C$

分子与分母**同次**，先做除法把常数分离（E3 里也是这招）：
$$\frac{x^2+1}{x^2+x+1}=1-\frac{x}{x^2+x+1}.$$
对余项，$Q=x^2+x+1$，$Q'=2x+1$，写 $x=\frac12(2x+1)-\frac12$：
$$\int\frac{x}{Q}\mathrm{d}x=\frac12\ln Q-\frac12\int\frac{\mathrm{d}x}{Q}.$$
配方 $Q=\left(x+\frac12\right)^2+\frac34$，$a=\frac{\sqrt3}{2}$，用表第 12 行：
$$\int\frac{\mathrm{d}x}{Q}=\frac{1}{a}\tan^{-1}\frac{x+1/2}{a}
=\frac{2}{\sqrt3}\tan^{-1}\frac{2x+1}{\sqrt3}.$$
合起来：
$$\int\frac{x^2+1}{x^2+x+1}\mathrm{d}x=x-\frac12\ln Q+\frac12\cdot\frac{2}{\sqrt3}\tan^{-1}\frac{2x+1}{\sqrt3}+C .$$
（$Q>0$ 对所有 $x$ 成立，故不用绝对值。）

#### 25. $\displaystyle\int\frac{x^3-2x^2+4x-1}{x^2-2x+2}\mathrm{d}x=\frac{x^2}{2}+\ln(x^2-2x+2)+\tan^{-1}(x-1)+C$

假分式，先长除：
$$x^3-2x^2+4x-1=x\,(x^2-2x+2)+(2x-1),$$
$$\frac{x^3-2x^2+4x-1}{x^2-2x+2}=x+\frac{2x-1}{x^2-2x+2}.$$
记 $Q=x^2-2x+2=(x-1)^2+1$，$Q'=2x-2$，则 $2x-1=(2x-2)+1$：
$$\int\frac{2x-1}{Q}\mathrm{d}x=\int\frac{Q'}{Q}\mathrm{d}x+\int\frac{\mathrm{d}x}{(x-1)^2+1}=\ln Q+\tan^{-1}(x-1).$$
合计
$$\int f\,\mathrm{d}x=\frac{x^2}{2}+\ln(x^2-2x+2)+\tan^{-1}(x-1)+C .$$
> 检验（务必做）：$\left(\frac{x^2}{2}+\ln Q+\tan^{-1}(x-1)\right)'=x+\dfrac{2x-2}{Q}+\dfrac{1}{Q}=x+\dfrac{2x-1}{Q}$ ✓。

#### 26. $\displaystyle\int\frac{\mathrm{d}x}{x^2(x+1)}=-\ln|x|-\frac1x+\ln|x+1|+C$

分母有重根 $x^2$，必须写两项（Ex 12 规则）：
$$\frac{1}{x^2(x+1)}=\frac{A}{x}+\frac{B}{x^2}+\frac{D}{x+1},\qquad 1=Ax(x+1)+B(x+1)+Dx^2 .$$
代 $x=0$：$B=1$；代 $x=-1$：$1=D$；比较 $x^2$：$0=A+D\Rightarrow A=-1$。
$$\int\left(-\frac1x+\frac{1}{x^2}+\frac{1}{x+1}\right)\mathrm{d}x=-\ln|x|-\frac1x+\ln|x+1|+C .$$
（$-\dfrac{1}{x}$ 求导为 $+\dfrac{1}{x^2}$ ✓。）

## F 组

#### 27. $\displaystyle\int x^3e^{x^2}\,\mathrm{d}x=\frac{e^{x^2}}{2}(x^2-1)+C$

先换元把 $x^2$ 收成一个字母：令 $u=x^2$，$\mathrm{d}u=2x\,\mathrm{d}x$，且 $x^3\mathrm{d}x=x^2\cdot x\,\mathrm{d}x=\frac{u}{2}\mathrm{d}u$：
$$\int x^3e^{x^2}\mathrm{d}x=\frac12\int u\,e^u\,\mathrm{d}u .$$
再分部（Ex 3 的"降次"）：$\displaystyle\int u e^u\mathrm{d}u=ue^u-e^u$，故
$$\int x^3e^{x^2}\mathrm{d}x=\frac12e^u(u-1)+C=\frac{e^{x^2}}{2}(x^2-1)+C .$$

#### 28. $\displaystyle\int\sin(\ln x)\,\mathrm{d}x=\frac{x}{2}\left[\sin(\ln x)-\cos(\ln x)\right]+C$

先换元去掉 $\ln$：令 $t=\ln x$，$x=e^t$，$\mathrm{d}x=e^t\mathrm{d}t$，于是
$$I=\int e^t\sin t\,\mathrm{d}t .$$
这是 Ex 4 的 $a=b=1$ 情形，两次分部后原积分重现：
$$\int e^t\sin t\,\mathrm{d}t=e^t\sin t-\int e^t\cos t\,\mathrm{d}t
=e^t\sin t-\left(e^t\cos t+\int e^t\sin t\,\mathrm{d}t\right),$$
即 $2I=e^t(\sin t-\cos t)$，故
$$I=\frac{e^t}{2}(\sin t-\cos t)+C=\frac{x}{2}\left[\sin(\ln x)-\cos(\ln x)\right]+C .$$
> 也可直接对 $u=\sin(\ln x)$、$\mathrm{d}v=\mathrm{d}x$ 分部两次，得到同一结果——关键是"原积分重现就解方程"。

#### 29. $v(t)=1-(t+1)e^{-t}$，$\ s(t)=t+(t+2)e^{-t}-2$

**第一步：由 $a$ 求 $v$。** 分部积分（Ex 1 型，$u=t$、$\mathrm{d}v=e^{-t}\mathrm{d}t$、$v=-e^{-t}$）：
$$v(t)=\int t e^{-t}\mathrm{d}t=-te^{-t}+\int e^{-t}\mathrm{d}t=-(t+1)e^{-t}+C_1 .$$
由 $v(0)=-1+C_1=0$ 得 $C_1=1$，故
$$v(t)=1-(t+1)e^{-t}.$$

**第二步：由 $v$ 求 $s$。**
$$s(t)=\int\left[1-(t+1)e^{-t}\right]\mathrm{d}t=t-\int(t+1)e^{-t}\mathrm{d}t .$$
而
$$\int(t+1)e^{-t}\mathrm{d}t=-(t+1)e^{-t}+\int e^{-t}\mathrm{d}t=-(t+1)e^{-t}-e^{-t}=-(t+2)e^{-t},$$
所以 $s(t)=t+(t+2)e^{-t}+C_2$。由 $s(0)=2+C_2=0$ 得 $C_2=-2$：
$$s(t)=t+(t+2)e^{-t}-2 .$$

**验算**：$s'(t)=1+e^{-t}-(t+2)e^{-t}=1-(t+1)e^{-t}=v(t)$ ✓；$v'(t)=-e^{-t}+(t+1)e^{-t}=te^{-t}=a(t)$ ✓。
（注意：本题的 $a(t)\ge0$ 表示加速方向不变；若 $a$ 有正负，$v$ 会先增后减，但积分做法完全相同。）

#### 30. $\displaystyle\int\frac{\mathrm{d}z}{1+e^{z}}=\ln\sigma(z)+C=z-\ln(1+e^{z})+C$

**换元法**：令 $u=1+e^z$，则 $\mathrm{d}u=e^z\mathrm{d}z=(u-1)\mathrm{d}z$，即 $\mathrm{d}z=\dfrac{\mathrm{d}u}{u-1}$：
$$\int\frac{\mathrm{d}z}{1+e^z}=\int\frac{\mathrm{d}u}{u(u-1)}
=\int\left(\frac{1}{u-1}-\frac{1}{u}\right)\mathrm{d}u
=\ln\left|\frac{u-1}{u}\right|+C .$$
因 $u-1=e^z>0$、$u>1$，
$$\int\frac{\mathrm{d}z}{1+e^z}=\ln\frac{e^z}{1+e^z}+C=z-\ln(1+e^z)+C .$$

**与 sigmoid 的联系（对照 E2）**：由 $\sigma(z)=\dfrac{1}{1+e^{-z}}=\dfrac{e^{z}}{1+e^{z}}$ 得 $\ln\sigma(z)=z-\ln(1+e^{z})$，两者**恒等**（不需要额外的常数调整），所以答案也可干净地写成
$$\int\frac{\mathrm{d}z}{1+e^{z}}=\ln\sigma(z)+C .$$
同时 $\dfrac{1}{1+e^z}=1-\sigma(z)$，即被积函数正好是 sigmoid 的补函数，这也解释了为什么结果里出现 $\ln\sigma$ 而不是 $\sigma$。

#### 31. $U(x)=\dfrac{k}{2}\left(1-\dfrac{1}{1+x^2}\right)=\dfrac{kx^2}{2(1+x^2)}$，$\quad\displaystyle\lim_{x\to0}\frac{U(x)}{x^2}=\frac{k}{2}$

由 $U'=-F=\dfrac{kx}{(1+x^2)^2}$。令 $u=1+x^2$，$\mathrm{d}u=2x\,\mathrm{d}x$：
$$U(x)=\frac{k}{2}\int u^{-2}\mathrm{d}u=-\frac{k}{2}\cdot\frac{1}{u}+C=-\frac{k}{2(1+x^2)}+C .$$
由 $U(0)=-\dfrac k2+C=0$ 得 $C=\dfrac k2$，故
$$U(x)=\frac{k}{2}\left(1-\frac{1}{1+x^2}\right)=\frac{kx^2}{2(1+x^2)} .$$

**极限**：
$$\frac{U(x)}{x^2}=\frac{k}{2(1+x^2)}\longrightarrow\frac k2\qquad(x\to0),$$
所以原点附近 $U(x)\approx\dfrac{k}{2}x^2$，是"小幅振荡的简谐势"$\frac12kx^2$——这与 E3 里 $U\approx\frac{k}{2}x^2$ 的结论完全平行，只是力律换成了 $1/(1+x^2)^2$ 型（有界饱和）。

---

# 附：做完对照检查什么

1. **求导验算**：每题把答案求导一次，是否能还原被积函数（把 $C$ 丢掉）。
2. **定义域**：含 $\ln x$、$\ln|x|$、$\sqrt{\ }$、分母零点的地方是否都排除了；例如 7 题需 $x\neq0$，24 题 $Q>0$ 故全局成立，26 题需 $x\neq0,-1$。
3. **绝对值的取舍**：$\int\frac{1}{x}\mathrm{d}x=\ln|x|$、$\ln(x^2+4x+13)$ 这种正定二次式不加绝对值，两者不可混淆。
4. **符号**：$\mathrm{d}(\cos x)=-\sin x\,\mathrm{d}x$、$\mathrm{d}(\sec x)=\sec x\tan x\,\mathrm{d}x$，第 9、18、19 题的符号最容易错。
5. **重根项数**：$(x+1)^2$ 必须给两项 $\dfrac{A}{x+1}+\dfrac{B}{(x+1)^2}$，漏掉就解不出系数（第 21、26 题）。
6. **假分式先长除**：第 23、24、25 题若直接部分分式必失败。
7. **原积分重现**：第 14、28 题分部两次后要"解方程"，别原地打转。

---

*本练习依据 Lecture 8（Ex 1–17、E1–E3）与 Lecture 9（Ex 1–16、E1–E3）的例题水平编写；所有答案均经符号求导验证。*

---

# 第三部分　Lecture 7 补充：Leibniz 法则（高阶导数）

> **对应课件**：Lecture 7 的 Higher derivatives 一节 —— Problem 1（$x^2\sin x$ 的 10 阶导数）、Example 5（$\cos x$ 的 $n$ 阶导数）、Example 6（系数提取）。

**核心公式**

$$(uv)^{(n)}=\sum_{k=0}^{n}\binom{n}{k}u^{(n-k)}\,v^{(k)}
\qquad\text{或}\qquad
(uv)^{(n)}=\sum_{k=0}^{n}\binom{n}{k}u^{(k)}\,v^{(n-k)}$$

**两个使用要点**（下面几乎每题都靠它们）：

1. **多项式因子只有前几阶导数非零**：$(x^m)^{(k)}=0$，只要 $k>m$。所以当 $n=10$、而多项式只是二次时，求和里实际上只有 $k=0,1,2$ 三项。
2. **三角与指数的 $n$ 阶导数有固定规律**：$(\sin x)^{(m)}=\sin\!\left(x+\dfrac{m\pi}{2}\right)$，$(\cos x)^{(m)}=\cos\!\left(x+\dfrac{m\pi}{2}\right)$，$(e^{ax})^{(m)}=a^{m}e^{ax}$。

## 题目（L1–L9）

**L1.**（★，对应 Example 4、Example 5）求 $y=x^2e^{2x}$ 的 $n$ 阶导数 $y^{(n)}$（$n\ge 0$）。

**L2.**（★★，对应 Problem 1）求 $y=x^2\sin x$ 的 $n$ 阶导数 $y^{(n)}$，并写出 $n=10$ 时的具体表达式。

**L3.**（★★，对应 Problem 1 的同类）求 $y=x^3e^{x}$ 的 $n$ 阶导数，并写出 $n=10$ 时的结果。

**L4.**（★★，对应课件对 $(uv)^{(3)}$ 的逐项展开）逐项写出 Leibniz 求和，求 $y=x^3\cos x$ 的 5 阶导数。

**L5.**（★★，对应 Example 6）求 $h(x)=x^6\cos x$ 的 9 阶导数中含有 $x^4\sin x$ 的项的系数。

**L6.**（★★★，对应 Example 6 的"项消失"思想）求 $\left(x^5e^{-x}\right)^{(7)}$ 在 $x=0$ 处的值，并说明为什么求和里**只剩一项**。

**L7.**（★★★）求 $\left(x^2\ln x\right)^{(n)}$（$n\ge 3$，$x>0$），并写出 $n=5$ 时的值。
（提示：$(\ln x)^{(m)}=\dfrac{(-1)^{m-1}(m-1)!}{x^{m}}$。）

**L8.**（★★）求 $\left(x\ln x\right)^{(n)}$（$n\ge 2$，$x>0$）。

**L9.**（★★★）求 $\left(x^2\cos 2x\right)^{(n)}$（注意链式法则带来的 $2^{n-k}$）。

## 答案与解析（L1–L9）

#### L1. $y^{(n)}=2^{n}e^{2x}\left(x^2+nx+\dfrac{n(n-1)}{4}\right)$

取 $u=x^2$、$v=e^{2x}$。因为 $(x^2)^{(k)}=0$（$k\ge 3$），求和只剩 $k=0,1,2$：
$$y^{(n)}=\binom{n}{0}x^2\left(e^{2x}\right)^{(n)}+\binom{n}{1}(2x)\left(e^{2x}\right)^{(n-1)}+\binom{n}{2}(2)\left(e^{2x}\right)^{(n-2)} .$$
用 $\left(e^{2x}\right)^{(m)}=2^{m}e^{2x}$：
$$y^{(n)}=x^2\cdot 2^{n}e^{2x}+n\cdot 2x\cdot 2^{n-1}e^{2x}+\frac{n(n-1)}{2}\cdot 2\cdot 2^{n-2}e^{2x}
=2^{n}e^{2x}\left(x^2+nx+\frac{n(n-1)}{4}\right),$$
其中两处化简是 $2\cdot 2^{n-1}=2^{n}$ 与 $n(n-1)\,2^{n-2}=2^{n}\cdot\dfrac{n(n-1)}{4}$。

**验算** $n=1$：$2e^{2x}(x^2+x)=(x^2e^{2x})'$ ✓。

#### L2. $\left(x^2\sin x\right)^{(n)}=\left[x^2-n(n-1)\right]\sin\!\left(x+\frac{n\pi}{2}\right)-2nx\cos\!\left(x+\frac{n\pi}{2}\right)$

同样只有 $k=0,1,2$，并用 $(\sin x)^{(m)}=\sin\!\left(x+\frac{m\pi}{2}\right)$：
$$\left(x^2\sin x\right)^{(n)}
=x^2\sin\!\left(x+\frac{n\pi}{2}\right)+2nx\sin\!\left(x+\frac{(n-1)\pi}{2}\right)+n(n-1)\sin\!\left(x+\frac{(n-2)\pi}{2}\right).$$
（第三项系数：$\binom{n}{2}\cdot(x^2)''=\frac{n(n-1)}{2}\cdot 2=n(n-1)$。）

令 $\theta=x+\frac{n\pi}{2}$，用 $\sin\!\left(\theta-\frac{\pi}{2}\right)=-\cos\theta$、$\sin(\theta-\pi)=-\sin\theta$：
$$\left(x^2\sin x\right)^{(n)}=x^2\sin\theta-2nx\cos\theta-n(n-1)\sin\theta
=\left[x^2-n(n-1)\right]\sin\theta-2nx\cos\theta .$$

**$n=10$**：$\theta=x+5\pi$，故 $\sin\theta=-\sin x$、$\cos\theta=-\cos x$：
$$\left(x^2\sin x\right)^{(10)}=\left(90-x^2\right)\sin x+20x\cos x .$$
（$n(n-1)=10\cdot 9=90$。这就是 Problem 1 要的答案。）

#### L3. $y^{(n)}=e^{x}\left[x^3+3nx^2+3n(n-1)x+n(n-1)(n-2)\right]$

$(x^3)'=3x^2$，$(x^3)''=6x$，$(x^3)'''=6$，$(x^3)^{(k)}=0$（$k\ge4$）；$(e^x)^{(m)}=e^x$。四项为
$$\binom{n}{0}x^3e^x+\binom{n}{1}3x^2e^x+\binom{n}{2}6x\,e^x+\binom{n}{3}6e^x .$$
其中 $\binom{n}{2}\cdot 6=3n(n-1)$，$\binom{n}{3}\cdot 6=n(n-1)(n-2)$，整理即得。

**$n=10$**：$3n=30$，$3n(n-1)=270$，$n(n-1)(n-2)=720$，故
$$\left(x^3e^x\right)^{(10)}=e^{x}\left(x^3+30x^2+270x+720\right).$$

#### L4. $\left(x^3\cos x\right)^{(5)}=\left(60x-x^3\right)\sin x+\left(15x^2-60\right)\cos x$

这里 $n=5$ 而多项式是三次，所以 $k$ 取 $0,1,2,3$ 共四项（$k=4,5$ 时 $(x^3)^{(k)}=0$）。用到的导数：
$(\cos x)^{(5)}=-\sin x$，$(\cos x)^{(4)}=\cos x$，$(\cos x)^{(3)}=\sin x$，$(\cos x)''=-\cos x$。

| $k$ | $\binom{5}{k}$ | $(x^3)^{(k)}$ | $(\cos x)^{(5-k)}$ | 该项 |
|---|---|---|---|---|
| 0 | 1 | $x^3$ | $-\sin x$ | $-x^3\sin x$ |
| 1 | 5 | $3x^2$ | $\cos x$ | $15x^2\cos x$ |
| 2 | 10 | $6x$ | $\sin x$ | $60x\sin x$ |
| 3 | 10 | $6$ | $-\cos x$ | $-60\cos x$ |

相加并合并同类项即得。**验算** $x=0$：答案给 $-60$；直接在原式取 $x=0$ 时只有 $k=3$ 项存活，$\binom{5}{3}\cdot 6\cdot(-\cos 0)=-60$ ✓。

#### L5. 系数 $=1080$

$x^4\sin x$ 这个幂次只能由 $k=2$ 产生：因为 $(x^6)^{(k)}$ 的次数是 $6-k$，要得到 $x^4$ 必须 $k=2$。
$$\binom{9}{2}=36,\qquad (x^6)''=30x^4,\qquad (\cos x)^{(7)}=\cos\!\left(x+\frac{7\pi}{2}\right)=\sin x .$$
所以系数为
$$36\times 30=1080 .$$
> 与 Example 6 同理：**先锁定幂次 → 反推 $k$ → 再算 $\binom{n}{k}$ 与两个因子**。$k\neq2$ 的项给出 $x^6$、$x^5$、$x^3$、$x^2$、$x$、常数等，不会出现 $x^4\sin x$。

#### L6. $\left(x^5e^{-x}\right)^{(7)}\Big|_{x=0}=2520$

通式（$k$ 从 $0$ 到 $5$）：
$$\left(x^5e^{-x}\right)^{(7)}=\sum_{k=0}^{5}\binom{7}{k}(x^5)^{(k)}\left(e^{-x}\right)^{(7-k)} .$$
当 $k<5$ 时，$(x^5)^{(k)}$ 仍含正幂 $x^{5-k}$，代入 $x=0$ 得 $0$；只有 $k=5$ 时 $(x^5)^{(5)}=5!=120$ 是非零常数。于是
$$\left(x^5e^{-x}\right)^{(7)}\Big|_{x=0}=\binom{7}{5}\cdot 120\cdot\left(e^{-x}\right)^{(2)}\Big|_{x=0}=21\times 120\times 1=2520 .$$
（$\binom{7}{5}=21$，且 $\left(e^{-x}\right)^{(2)}=e^{-x}$ 在 $0$ 处为 $1$。）
> **为什么只剩一项**：在 $x=0$ 处求值等于"只要常数项"。$x^5$ 至少要 5 阶导数才能变成常数，而总共只有 7 阶——多出来的 2 阶全部给 $e^{-x}$。这类"高次多项式 × 简单函数在 0 处求 $n$ 阶导数"的题，答案总是 $\binom{n}{m}m!\,f^{(n-m)}(0)$（这里 $m=5$）。

#### L7. $\left(x^2\ln x\right)^{(n)}=(-1)^{\,n-1}\dfrac{2(n-3)!}{x^{\,n-2}}\quad(n\ge 3)$，故 $n=5$ 时为 $\dfrac{4}{x^3}$

$(x^2)^{(j)}$ 只在 $j=0,1,2$ 时非零，所以求和只有三项（记 $j=n-k$）：
$$\left(x^2\ln x\right)^{(n)}=x^2(\ln x)^{(n)}+n\cdot 2x\,(\ln x)^{(n-1)}+\frac{n(n-1)}{2}\cdot 2\,(\ln x)^{(n-2)} .$$
用 $(\ln x)^{(m)}=(-1)^{m-1}(m-1)!/x^{m}$，三项依次为
$$(-1)^{n-1}\frac{(n-1)!}{x^{n-2}},\qquad
2n\,(-1)^{n-2}\frac{(n-2)!}{x^{n-2}},\qquad
n(n-1)(-1)^{n-3}\frac{(n-3)!}{x^{n-2}} .$$
提出公共因子 $(-1)^{n-3}\dfrac{(n-3)!}{x^{n-2}}$（注意 $(-1)^{n-1}=(-1)^{n-3}\cdot(-1)^{2}=(-1)^{n-3}$，故三项的符号可以统一），括号内系数为
$$(n-1)(n-2)-2n(n-2)+n(n-1)=2 .$$
所以
$$\left(x^2\ln x\right)^{(n)}=2(-1)^{n-3}\frac{(n-3)!}{x^{n-2}}=(-1)^{n-1}\frac{2(n-3)!}{x^{n-2}} .$$
**$n=5$**：$2\cdot 2!/x^3=4/x^3$。**$n=3$** 时得 $2/x$——与逐次求导 $y''=2\ln x+3$、$y'''=2/x$ 一致 ✓。

#### L8. $\left(x\ln x\right)^{(n)}=(-1)^{n}\dfrac{(n-2)!}{x^{\,n-1}}\quad(n\ge 2)$

两项：
$$\left(x\ln x\right)^{(n)}=x(\ln x)^{(n)}+n\cdot 1\cdot(\ln x)^{(n-1)}
=(-1)^{n-1}\frac{(n-1)!}{x^{n-1}}+n(-1)^{n-2}\frac{(n-2)!}{x^{n-1}} .$$
提出 $(-1)^{n-1}\dfrac{(n-2)!}{x^{n-1}}$，括号里是 $(n-1)-n=-1$，故
$$\left(x\ln x\right)^{(n)}=(-1)^{n}\frac{(n-2)!}{x^{n-1}} .$$
**验算** $n=2$：结果为 $1/x$，而 $(x\ln x)'=\ln x+1$、$(x\ln x)''=1/x$ ✓。

#### L9. $\left(x^2\cos 2x\right)^{(n)}=2^{n}\left[\left(x^2-\dfrac{n(n-1)}{4}\right)\cos\!\left(2x+\frac{n\pi}{2}\right)+nx\sin\!\left(2x+\frac{n\pi}{2}\right)\right]$

先记住链式法则的效果：$(\cos 2x)^{(m)}=2^{m}\cos\!\left(2x+\frac{m\pi}{2}\right)$。三项为
$$x^2\cdot 2^{n}\cos\!\left(2x+\frac{n\pi}{2}\right)
+2nx\cdot 2^{n-1}\cos\!\left(2x+\frac{(n-1)\pi}{2}\right)
+n(n-1)\cdot 2^{n-2}\cos\!\left(2x+\frac{(n-2)\pi}{2}\right).$$
取 $\theta=2x+\frac{n\pi}{2}$，由 $\cos\!\left(\theta-\frac{\pi}{2}\right)=\sin\theta$、$\cos(\theta-\pi)=-\cos\theta$：
$$=2^{n}\left[x^2\cos\theta+nx\sin\theta-\frac{n(n-1)}{4}\cos\theta\right]
=2^{n}\left[\left(x^2-\frac{n(n-1)}{4}\right)\cos\theta+nx\sin\theta\right].$$
（第二项用了 $2nx\cdot 2^{n-1}=2^{n}nx$；第三项用了 $n(n-1)2^{n-2}=2^{n}\frac{n(n-1)}{4}$。）

**验算** $n=1$：$2\left[x^2\cos\!\left(2x+\frac{\pi}{2}\right)+x\sin\!\left(2x+\frac{\pi}{2}\right)\right]=2\left[-x^2\sin 2x+x\cos 2x\right]$，正是 $(x^2\cos 2x)'$ ✓。

## 本组易错点

1. **阶数要配平**：两种写法都行，但 $u$ 的导数阶数 $+\ v$ 的导数阶数必须 $=n$。写 $\sum\binom{n}{k}u^{(k)}v^{(n-k)}$ 时最容易把 $k$ 与 $n-k$ 写反。
2. **漏掉 $\binom{n}{k}$**：例如 L3 里 $(x^3)''=6x$ 前面是 $\binom{n}{2}=\frac{n(n-1)}{2}$，不是 6；$(x^3)'=3x^2$ 前面是 $n$。
3. **指数因子的底数**：$(e^{2x})^{(m)}=2^{m}e^{2x}$，漏掉 $2^{m}$ 是 L1、L9 最常见的错。
4. **三角相位**：$(\sin x)^{(n)}$ 的相位是 $x+\frac{n\pi}{2}$，不是 $nx$；先统一写成 $\sin\theta$、$\cos\theta$ 再用 $\sin\!\left(\theta-\frac{\pi}{2}\right)=-\cos\theta$。
5. **系数题别硬算**：先由目标幂次反推唯一的 $k$（L5），或先判断"哪些项在 $x=0$ 处为零"（L6），能省掉大量展开。
6. **适用范围**：含 $\ln x$ 的题要注明 $n\ge2$ 或 $n\ge3$（L7、L8），因为 $(\ln x)^{(m)}$ 的公式从 $m=1$ 起才成立，且需 $x>0$。
