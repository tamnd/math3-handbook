---
title: Functions that respect the order
---

By @thm:majz-hlp, each sum $\sum_i \varphi(x_i)$ with a convex $\varphi$ grows along the order. Many other functions do too.

::: definition def:majz-schur-convex (Schur-convex function) {lean="none: Mathlib has no majorization"}
Let $K \subseteq \mathbb{R}^n$. A function $f : K \to \mathbb{R}$ is **Schur-convex** on $K$ when $x, y \in K$ and $x \prec y$ imply $f(x) \le f(y)$. It is Schur-concave when $-f$ is Schur-convex.
:::

If $K$ contains $Px$ for each $x \in K$ and each permutation matrix $P$, then a Schur-convex $f$ is symmetric: $f(Px) = f(x)$, since $Px \prec x$ and $x \prec Px$. For example, each $S_k$ is Schur-convex on $\mathbb{R}^n$ by the definition. A Schur-convex function need not be convex: $f(x) = -(x_1 + \dots + x_n)^2$ is constant on each set of lists with a fixed total, so it is Schur-convex, but it is concave.

## The criterion of Schur and Ostrowski

We write $\partial_i f$ for the partial derivative in the direction $e_i$.

::: theorem thm:majz-schur-ostrowski (Schur and Ostrowski) {lean="none: Mathlib has no majorization"}
Let $J$ be an open interval, and let $f : J^n \to \mathbb{R}$ be differentiable at each point of the open set $J^n$. Then $f$ is Schur-convex on $J^n$ if and only if

1. $f$ is symmetric, and
2. $(x_i - x_j)\big(\partial_i f(x) - \partial_j f(x)\big) \ge 0$ for all $x \in J^n$ and all $i, j$.
:::

::: proof
For $z \in J^n$, $i \ne j$ and real $s$ put $z(s) = z - se_i + se_j$. This list keeps the sum of the entries $i$ and $j$. By @thm:bder-chain-rule, the function $g(s) = f(z(s))$ is differentiable wherever $z(s) \in J^n$, with
$$ g'(s) = \partial_j f(z(s)) - \partial_i f(z(s)) . $$ {#eq:majz-path-derivative}

"Only if". We saw that $f$ is symmetric. Fix $z$ and $i \ne j$. The expression in 2 does not change when we exchange $i$ and $j$, so we may assume $z_i \ge z_j$, and the case $z_i = z_j$ is trivial. Let $z_i > z_j$. For $0 < s \le (z_i - z_j)/2$, the entries $z_i - s$ and $z_j + s$ lie between $z_j$ and $z_i$, so $z(s) \in J^n$, and $z(s)$ is a T-transform of $z$. So $z(s) \prec z$ by @thm:majz-doubly-stochastic, and $g(s) \le g(0)$. Hence $g'(0) = \lim_{s \to 0^+} (g(s) - g(0))/s \le 0$, so $\partial_i f(z) \ge \partial_j f(z)$, and 2 holds.

"If". Let $x, y \in J^n$ with $x \prec y$. Part 2 of @lem:majz-transfers gives $x = T_r \cdots T_1 y$. Each list $T_m \cdots T_1 y$ is $Dy$ for a doubly stochastic $D$, so each of its entries is an average of entries of $y$, and it lies in $J^n$, since $J$ is an interval. So it is enough to show $f(Tz) \le f(z)$ for $z \in J^n$ and one T-transform $T = tI + (1 - t)P_{ij}$.

The list $Tz$ has the entries $tz_i + (1 - t)z_j$ and $(1 - t)z_i + tz_j$ at the places $i$ and $j$. For the weight $1 - t$ we get the same two numbers in the other order. Since $f$ is symmetric, we may assume $t \ge 1/2$, and by renaming $i$ and $j$ we may assume $z_i \ge z_j$. Put $d = (1 - t)(z_i - z_j)$, so $0 \le d \le (z_i - z_j)/2$ and $Tz = z(d)$. If $d = 0$, there is nothing to show. Otherwise, for $0 \le s \le d$ the list $z(s)$ has the entries $z_i - s \ge z_j + s$ in $J$, and for $0 < s < d$ the first one is strictly larger. By 2, $\partial_i f(z(s)) \ge \partial_j f(z(s))$ there, so $g' \le 0$ on $(0, d)$ by @eq:majz-path-derivative. The function $g$ is continuous on $[0, d]$, so @prop:derivative-sign-monotone shows that $g$ is decreasing, and $f(Tz) = g(d) \le g(0) = f(z)$.
:::

The symmetry is needed. Let $\psi(u) = u^2$ for $u \ge 0$ and $\psi(u) = 2u^2$ for $u < 0$, and $f(x) = \psi(x_1 - x_2)$ on $\mathbb{R}^2$. Then $\partial_1 f - \partial_2 f = 2\psi'(x_1 - x_2)$, and $u\psi'(u) \ge 0$, so 2 holds. But $(0, 1) \prec (1, 0)$, while $f(0, 1) = 2 > 1 = f(1, 0)$. Lists with entries at an end of a closed interval need another argument, as for the entropy.

## Entropy

The entropy of a probability vector $p$ is $H(p) = -\sum_i p_i \log p_i$, with the convention $0 \log 0 = 0$. Put $\varphi(t) = t \log t$ for $t > 0$ and $\varphi(0) = 0$. On $(0, \infty)$ we have $\varphi''(t) = 1/t > 0$, so $\varphi$ is convex there by @prop:convex-second-derivative. It is convex on $[0, \infty)$ too: for $b > 0$ and $0 < s \le 1$,
$$ \varphi(sb) = sb \log b + sb \log s \le s\varphi(b) = (1 - s)\varphi(0) + s\varphi(b) , $$
since $\log s \le 0$, and the cases $b = 0$ and $s = 0$ are trivial. So @cor:majz-convex-interval with $I = [0, \infty)$ shows that $H$ is Schur-concave on the probability vectors, also on those with zero entries. With @prop:majz-order we get
$$ 0 = H(1, 0, \dots, 0) \le H(p) \le H(1/n, \dots, 1/n) = \log n . $$

@fig:majz-level shows the case $n = 3$.

::: figure fig:majz-level {fig=a17-majz-level width=0.95}
The probability vectors of length $3$ as a triangle, with level lines of the entropy $H$. The shaded hexagon is the set of all $p \prec (1/2, 1/3, 1/6)$. On it $H \ge H(1/2, 1/3, 1/6) \approx 1.011$, and the colored level line passes through its corners.
:::

## Elementary symmetric functions

The elementary symmetric function $e_k(x)$ is the sum of the products $x_{i_1} \cdots x_{i_k}$ over all $i_1 < \dots < i_k$. On $[0, \infty)^n$ it is Schur-concave, and @exr:majz-esym proves this with @thm:majz-schur-ostrowski. The sign of the entries matters: $(0, 0, 0) \prec (2, -1, -1)$, but $e_3(0, 0, 0) = 0 < 2 = e_3(2, -1, -1)$.

::: check chk:majz-schur-convex
1. Use @thm:majz-schur-ostrowski to show that $f(x) = x_1^2 + \dots + x_n^2$ is Schur-convex on $\mathbb{R}^n$.
2. Compare $H(1/2, 1/4, 1/4)$ with $H(1/2, 1/3, 1/6)$ without a calculator.
3. Is $f(x) = x_1x_2$ Schur-concave on $\mathbb{R}^2$? Use $x_1x_2 = ((x_1 + x_2)^2 - x_1^2 - x_2^2)/2$.
:::
