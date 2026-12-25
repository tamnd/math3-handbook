---
title: Analytic data
---

For an ordinary equation with analytic coefficients the initial value gives the power series of the solution. The Cauchy-Kovalevskaya theorem does the same on a noncharacteristic surface.

## Functions of several complex variables

Let $\Omega \subseteq \mathbb{C}^n$ be open. We call $v \colon \Omega \to \mathbb{C}$ holomorphic if it is continuous and is a [[holomorphic-function]] of each variable $x_j$ when the others are fixed. A real analytic function near $0$ in $\mathbb{R}^n$ extends to a holomorphic function near $0$ in $\mathbb{C}^n$, since its power series converges there. For $r > 0$ let
$$ P_r = \{ x \in \mathbb{C}^n : |x_j| < r \text{ for } j = 1, \dots, n \} , \qquad \lVert v \rVert_r = \sup_{x \in P_r} \max_i |v_i(x)| $$
for $v \colon P_r \to \mathbb{C}^N$. For a matrix function $A$ of size $N \times N$ let $\lVert A \rVert_r = \sup_{x \in P_r} \max_i \sum_l |A_{il}(x)|$. Then $\lVert Av \rVert_r \le \lVert A \rVert_r \lVert v \rVert_r$.

::: lemma lem:pcl-loss (A derivative costs a part of the radius) {lean="none: this library has it only in one complex variable, not on a polydisc"}
Let $v \colon P_r \to \mathbb{C}^N$ be holomorphic, and let $0 < \varepsilon < r$. Then each $v_{x_j}$ is holomorphic on $P_r$. If $\lVert v \rVert_r < \infty$, then $\lVert v_{x_j} \rVert_{r - \varepsilon} \le \frac{1}{\varepsilon} \lVert v \rVert_r$.
:::

::: proof
First we prove the bound. Let $\lVert v \rVert_r < \infty$, $x \in P_{r - \varepsilon}$ and $0 < \rho < \varepsilon$. As a function of the variable $x_j$ only, each component $v_i$ is holomorphic on an open set that contains the closed disc of radius $\rho$ about $x_j$. Cauchy's estimate (@thm:cif-estimates) gives $|\partial_{x_j} v_i(x)| \le \lVert v \rVert_r / \rho$. Let $\rho \to \varepsilon$. For the first claim, let $x$ be near a point $x^0 \in P_r$. By @thm:cif-derivative-formula, with a fixed small circle $\Gamma$ about $x^0_j$,
$$ v_{x_j}(x) = \frac{1}{2\pi i} \oint_\Gamma \frac{v(x_1, \dots, \zeta, \dots, x_n)}{(\zeta - x_j)^2} \, d\zeta , $$
with $\zeta$ in the place $j$. The integrand is continuous in $(\zeta, x)$ and holomorphic in each $x_l$. So the integral is continuous in $x$, and it is holomorphic in each $x_l$ by @prop:cif-integral-holomorphic.
:::

## The theorem

Let $R > 0$. Let $A_1, \dots, A_n$ and $B$ be $N \times N$ matrices whose entries are bounded holomorphic functions on $P_R$. Let
$$ Lv = \sum_{j=1}^{n} A_j(x) v_{x_j} + B(x) v . $$ {#eq:pcl-operator}

::: theorem thm:pcl-kovalevskaya (Cauchy-Kovalevskaya, linear systems) {lean="none: Mathlib has no Cauchy-Kovalevskaya theorem and no majorant method for power series in several variables"}
Let $u_0 \colon P_R \to \mathbb{C}^N$ be holomorphic and bounded, let $0 < \delta < R$, and let
$$ C = \sum_{j=1}^{n} \lVert A_j \rVert_R + \delta \lVert B \rVert_R , \qquad T = \frac{\delta}{eC} \quad (T = \infty \text{ if } C = 0) . $$

1. The series
$$ u(t, x) = \sum_{k=0}^{\infty} \frac{t^k}{k!} L^k u_0(x) $$ {#eq:pcl-exponential-series}
converges for $|t| < T$, $x \in P_{R - \delta}$, and uniformly for $|t| \le T'$ if $T' < T$. The sum is holomorphic in $(t, x)$, it satisfies $|u_i(t, x)| \le \frac{\lVert u_0 \rVert_R}{1 - |t|/T}$, and
$$ u_t = Lu , \qquad u(0, x) = u_0(x) . $$ {#eq:pcl-system}
2. Let $w$ be holomorphic for $|t| < T_1$, $x \in P_{r}$, with $r \le R - \delta$, and let $w$ satisfy @eq:pcl-system there. Then $w = u$ for $|t| < \min(T, T_1)$ and $x \in P_r$.
:::

This is the **Cauchy-Kovalevskaya theorem** for linear systems. For a matrix $L$ the series is $e^{tL} u_0$, and it always converges. Here $L$ contains derivatives, and @fig:pcl-radius shows how the proof pays for them.

::: figure fig:pcl-radius {fig=n9-pcl-radius width=0.85}
The loss of radius in the proof, for $k = 5$. Each use of $L$ goes to a smaller polydisc. The $k$ steps have the length $\delta/k$ and lead from the radius $R$ to $R - \delta$.
:::

::: proof
The plan has four steps. Step 1 bounds one use of $L$. Step 2 bounds $L^k u_0$ by sharing the loss $\delta$ among $k$ steps. Step 3 sums the series, and Step 4 proves the uniqueness.

Step 1. Let $v$ be holomorphic and bounded on $P_r$ with $r \le R$, and let $0 < \varepsilon < r$. By @lem:pcl-loss, $Lv$ is holomorphic on $P_r$, and
$$ \lVert Lv \rVert_{r - \varepsilon} \le \Big( \frac{1}{\varepsilon} \sum_j \lVert A_j \rVert_R + \lVert B \rVert_R \Big) \lVert v \rVert_r . $$

Step 2. Fix $k \ge 1$ and let $\varepsilon = \delta/k$. Since $\varepsilon \lVert B \rVert_R \le \delta \lVert B \rVert_R$, the factor in Step 1 is at most $C/\varepsilon = Ck/\delta$. Let $r_i = R - i\delta/k$ for $i = 0, \dots, k$. The functions $L^i u_0$ are holomorphic on $P_R$. Step 1 with $v = L^i u_0$, $r = r_i$ gives
$$ \lVert L^{i+1} u_0 \rVert_{r_{i+1}} \le \frac{Ck}{\delta} \lVert L^i u_0 \rVert_{r_i} , \qquad i = 0, \dots, k - 1 . $$
Here $L^i u_0$ is bounded on $P_{r_i}$ by the inequality before. After $k$ steps
$$ \lVert L^k u_0 \rVert_{R - \delta} \le \Big( \frac{Ck}{\delta} \Big)^k \lVert u_0 \rVert_R . $$ {#eq:pcl-power-bound}

Step 3. One term of the series $e^k = \sum_m k^m/m!$ is $k^k/k!$, so $k^k \le e^k k!$. With @eq:pcl-power-bound, for $x \in P_{R - \delta}$,
$$ \Big| \frac{t^k}{k!} (L^k u_0)_i(x) \Big| \le \frac{|t|^k}{k!} \cdot \frac{C^k e^k k!}{\delta^k} \lVert u_0 \rVert_R = \Big( \frac{|t|}{T} \Big)^k \lVert u_0 \rVert_R . $$ {#eq:pcl-term-bound}
This is also true for $k = 0$. For $|t| \le T' < T$ the series has a convergent geometric majorant. So it converges uniformly, the sum is continuous, and it has the bound of part 1. By @cor:cif-series the sum is holomorphic in $t$ and in each $x_j$, and it can be differentiated term by term. The derivative in $t$ is
$$ u_t = \sum_{k=1}^{\infty} \frac{t^{k-1}}{(k-1)!} L^k u_0 = \sum_{k=0}^{\infty} \frac{t^k}{k!} L (L^k u_0) = L u . $$
In the last equality we took $L$ out of the sum. This is allowed, since $L$ contains only first derivatives in the $x_j$ and products with functions of $x$. At $t = 0$ the sum is $u_0$.

Step 4. Let $w$ be as in part 2. By @lem:pcl-loss all derivatives of $w$ are holomorphic, so they are continuous and their order does not matter. The coefficients of $L$ do not contain $t$. So $\partial_t (Lw) = L(\partial_t w)$, and by induction $\partial_t^k w = L^k w$. At $t = 0$ this is $\partial_t^k w(0, x) = L^k u_0(x)$. So for fixed $x$ the functions $w$ and $u$ of $t$ have the same Taylor series at $0$, and they agree for $|t| < \min(T, T_1)$ by @thm:cif-analytic.
:::

A translation gives the theorem near any point $x^0$. If the coefficients and $u_0$ are real for real $x$, then so are all $L^k u_0$, and $u$ is real for real $t$. So real analytic data near a point of $\mathbb{R}^n$ give a real analytic solution near this point.

::: example ex:pcl-laplace-system (The Laplace equation as a system)
Let $p = u_x$ and $q = u_y$ for a harmonic function $u(x, y)$, and let $y$ play the part of $t$. Then $p_y = q_x$ and $q_y = -p_x$. So $w = (p, q)$ satisfies $w_y = A w_x$ with $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. Here $\lVert A \rVert = 1$ and $B = 0$, so $C = 1$ for each $\delta$. If the data are holomorphic and bounded for $|x| < R$, the solution exists for $|x| < R - \delta$ and $|y| < \delta/e$. This does not contradict @prop:pcl-hadamard. The bound of the theorem uses the disc $|x| < R$ in $\mathbb{C}$, and there Hadamard's data are large: $|\sin nx|$ is close to $\frac12 e^{nR}$ near $x = iR$.
:::

## More general equations

::: remark rem:pcl-time-dependent (Coefficients that depend on $t$, and a right side)
Let the coefficients be holomorphic functions $A_j(t, x)$, $B(t, x)$. Add a variable $s$ and solve
$$ W_t = -W_s + \sum_j A_j(s, x) W_{x_j} + B(s, x) W , \qquad W(0, s, x) = u_0(x) . $$
Its coefficients do not contain $t$. Then $u(t, x) = W(t, t, x)$ satisfies $u_t = W_t + W_s = \sum_j A_j(t, x) u_{x_j} + B(t, x) u$ and $u(0, x) = u_0(x)$. A right side $f(t, x)$ needs one more unknown: write it as $f \cdot u_{N+1}$, with the equation $\partial_t u_{N+1} = 0$ and the data $u_{N+1} = 1$.
:::

::: corollary cor:pcl-second-order (Second-order equations) {lean="none: follows from the Cauchy-Kovalevskaya theorem, which Mathlib does not have"}
Let $a_{ij}$, $b_i$, $e_i$, $d$, $g$ be bounded holomorphic functions on $P_R$, and let $u_0$, $u_1$ be holomorphic on $P_R$ with $u_0$, $\nabla u_0$ and $u_1$ bounded. Then for each $r < R$ there is a $T > 0$ such that the problem
$$ u_{tt} = \sum_{i,j} a_{ij} u_{x_i x_j} + \sum_i e_i u_{t x_i} + \sum_i b_i u_{x_i} + d u_t + g u , \qquad u(0, x) = u_0 , \ u_t(0, x) = u_1 $$ {#eq:pcl-ck-second}
has exactly one holomorphic solution for $|t| < T$, $x \in P_r$.
:::

::: proof
Let $q = u_t$ and $p_i = u_{x_i}$. A solution of @eq:pcl-ck-second gives a solution of the system
$$ u_t = q , \qquad (p_i)_t = q_{x_i} , \qquad q_t = \sum_{i,j} a_{ij} (p_i)_{x_j} + \sum_i e_i q_{x_i} + \sum_i b_i p_i + d q + g u $$ {#eq:pcl-first-order-system}
with the data $u_0$, $\partial_{x_i} u_0$, $u_1$. This has the form @eq:pcl-system with $N = n + 2$, so by @thm:pcl-kovalevskaya with $\delta = R - r$ it has exactly one holomorphic solution. So @eq:pcl-ck-second has at most one. Conversely, let $(u, p, q)$ solve the system. Then $(p_i - u_{x_i})_t = q_{x_i} - q_{x_i} = 0$, and $p_i = u_{x_i}$ at $t = 0$, so $p_i = u_{x_i}$ for all $t$. Put this and $q = u_t$ in the last equation to get @eq:pcl-ck-second.
:::

An equation of order $2$ can be solved for $u_{tt}$ if and only if the coefficient of $u_{tt}$ is not $0$, that is, if the surface $t = 0$ is not characteristic. The same method works for order $m$. A noncharacteristic analytic surface becomes a plane by an analytic change of variables.

::: remark rem:pcl-nonlinear (The nonlinear theorem, stated)
Let $F(t, x, u, p_1, \dots, p_n)$ be real analytic near $(0, 0, u_0(0), \nabla u_0(0))$ and let $u_0$ be real analytic near $0$. Then the system $u_t = F(t, x, u, u_{x_1}, \dots, u_{x_n})$ with $u(0, x) = u_0(x)$ has exactly one real analytic solution near $(0, 0)$. The proof compares the power series with the series of a simpler problem that has larger coefficients. It is in [@evans2010, Section 4.6] and [@john1982, Chapter 3], and @exr:pcl-majorants does the linear case.
:::

::: check chk:pcl-kovalevskaya
1. For $u_t = 3u_x$ with $n = N = 1$ and $\delta = 1$, find $C$ and $T$.
2. Where does the proof use that $L$ contains only derivatives of order $1$ in $x$?
3. Can the heat equation $u_t = u_{xx}$ be solved near $x = 0$ with analytic data $u(0, t)$ and $u_x(0, t)$ on the line $x = 0$?
:::
