---
title: Compact operators
---

The integral operator of @sec:nsp-operators sends each function $f$ of the unit ball of $C[a, b]$ to a function $Tf$ with one modulus of continuity. So the images form an equicontinuous family, and the Arzelà-Ascoli theorem makes the set of images relatively compact. This section gives a name to such linear maps and proves that integral operators have the property.

::: definition def:asc-compact-operator (Compact operator)
Let $V$ and $W$ be normed spaces, and let $B = \{ x \in V : \lVert x \rVert \le 1 \}$ be the closed unit ball of $V$. A linear map $T \colon V \to W$ is a **compact operator** when the set $T(B)$ is relatively compact in $W$.
:::

::: lean def:asc-compact-operator
:::

Three facts follow at once from the definition. First, a compact operator is bounded, since a relatively compact set is bounded and $\lVert Tx \rVert \le \sup T(B)$ for $\lVert x \rVert \le 1$. Second, a bounded set $A \subseteq V$ lies in some ball $rB$, so $T(A) \subseteq r T(B)$ is relatively compact as well. Third, by @prop:asc-relatively-compact, $T$ is compact exactly when for each bounded sequence $(x_n)$ in $V$ the sequence $(T x_n)$ has a subsequence that converges in $W$. The limit need not be of the form $Tx$.

::: example ex:asc-compact-operators (Compact and not compact)
1. A bounded linear map $T$ with a finite-dimensional range $T(V)$ is a [finite rank operator]{.idx}. It is compact. The set $T(B)$ is bounded in the finite-dimensional space $T(V)$, and its closure there is closed and bounded, so it is compact by @cor:nsp-finite-dim.
2. The identity map of an infinite-dimensional normed space $V$ is not compact, since the closed unit ball of $V$ is not compact (@cor:nsp-compact-ball).
3. On $\ell^2$, let $D(x_1, x_2, x_3, \dots) = (x_1, x_2/2, x_3/3, \dots)$. For $\lVert x \rVert_2 \le 1$ the image $y = Dx$ has $|y_n| \le 1/n$. The set of the $y \in \ell^2$ with $|y_n| \le 1/n$ for each $n$ is compact by @exr:cpt-l2-tails, since $\sum 1/n^2$ converges. So $D$ is compact. The map $x \mapsto (x_1, x_2, x_3, \dots)$ with no weights is the identity, which is not compact.
:::

## Integral operators

Let $k$ be a continuous function on the square $[a, b]^2$, and let $T$ be the integral operator
$$ (Tf)(x) = \int_a^b k(x, y) f(y) \, dy . $$ {#eq:asc-integral-operator}

::: theorem thm:asc-integral-operator (Integral operators are compact)
The integral operator @eq:asc-integral-operator is a compact operator on $C[a, b]$ with the sup norm, and $\lVert T \rVert \le (b - a) \max |k|$.
:::

::: proof
Let $B$ be the closed unit ball of $C[a, b]$, and put $M = \max |k|$. For $f \in B$ and each $x$ we have $|Tf(x)| \le (b - a) M$. So $T(B)$ is a bounded set, and the bound on $\lVert T \rVert$ follows. The square is compact, so $k$ is uniformly continuous by @thm:mcont-heine-cantor. Let $\varepsilon > 0$, and take $\delta > 0$ with $|k(x, y) - k(x', y)| < \varepsilon$ for all $y$ when $|x - x'| < \delta$. For $f \in B$ and $|x - x'| < \delta$,
$$ |Tf(x) - Tf(x')| \le \int_a^b |k(x, y) - k(x', y)| \, |f(y)| \, dy \le (b - a) \varepsilon . $$
The number $\delta$ does not depend on $f$, so $T(B)$ is uniformly equicontinuous. By @thm:asc-arzela-ascoli, $T(B)$ is relatively compact in $C[a, b]$.
:::

The proof uses only $|f| \le 1$ and the integrals of $k(x, \cdot) f$. So the same proof applies to bounded functions $f$ that are integrable in the sense of N1. It shows that $T$ sends the bounded integrable functions with $|f| \le 1$ to a relatively compact set of $C[a, b]$. Rough functions have smooth images, and @fig:asc-integral-operator shows this for the kernel
$$ k(x, y) = \min(x, y) - xy \qquad (0 \le x, y \le 1) . $$
For this kernel the function $u = Tf$ solves $-u'' = f$ with $u(0) = u(1) = 0$. Let $s_n(y)$ be the sign of $\sin(n \pi y)$, a square wave with $n$ pieces. Any two of the $s_n$ differ by $2$ at some point, so no subsequence of $(s_n)$ converges uniformly. The images $T s_n$ are smooth, with maxima $1/(8n^2)$, and they converge uniformly to $0$.

::: figure fig:asc-integral-operator {fig=n3-asc-integral-operator width=1}
The integral operator with the kernel $\min(x, y) - xy$ on $[0, 1]^2$. (a) The square waves $s_2$ and $s_5$, where $s_n(y)$ is the sign of $\sin(n \pi y)$. Any two square waves differ by $2$ somewhere, so no subsequence converges uniformly. Rounded corners at the jumps would make them continuous with the same picture. (b) The images $T s_1$, $T s_2$ and $T s_5$, where $s_1 = 1$ and $T s_1(x) = x(1 - x)/2$. The images are smooth, and their maxima $\tfrac18$, $\tfrac1{32}$ and $\tfrac1{200}$ tend to $0$.
:::

## Limits of compact operators

The compact operators from $V$ to $W$ form a subset of the space $L(V, W)$ of @def:nsp-operator-norm. A sum of two compact operators is compact. When $W$ is complete, a limit of compact operators in the operator norm is compact as well.

::: proposition prop:asc-compact-limit (Limits of compact operators)
Let $V$ be a normed space, and let $W$ be a Banach space. Let $T_n \colon V \to W$ be compact operators, and let $T \in L(V, W)$ with $\lVert T_n - T \rVert \to 0$. Then $T$ is compact.
:::

::: proof
By @prop:asc-relatively-compact part 2 it is enough to show that $T(B)$ is totally bounded. Let $\varepsilon > 0$, and take $n$ with $\lVert T_n - T \rVert < \varepsilon/2$. The set $T_n(B)$ is relatively compact, so it is totally bounded, and it has a finite $\varepsilon/2$-net $\{ w_1, \dots, w_m \}$. Let $x \in B$. Some $w_j$ has $\lVert T_n x - w_j \rVert < \varepsilon/2$, and $\lVert Tx - T_n x \rVert < \varepsilon/2$. So $\lVert Tx - w_j \rVert < \varepsilon$, and the points $w_j$ form a finite $\varepsilon$-net of $T(B)$.
:::

::: lean prop:asc-compact-limit
:::

This gives a second proof of @thm:asc-integral-operator. Divide $[a, b]$ by the points $x_i = a + i(b - a)/m$ for $i = 0, \dots, m$, and let $\varphi_i$ be the hat function with $\varphi_i(x_i) = 1$ that is linear on each piece and vanishes at the other points. Then $\sum_i \varphi_i = 1$ on $[a, b]$, and $\varphi_i(x) \ne 0$ only for $|x - x_i| < (b - a)/m$. The kernel
$$ k_m(x, y) = \sum_{i = 0}^{m} k(x_i, y) \varphi_i(x) $$
gives an operator $T_m$ whose values are sums of the $m + 1$ functions $\varphi_i$, so $T_m$ has finite rank. For each $(x, y)$ the number $k_m(x, y) - k(x, y) = \sum_i (k(x_i, y) - k(x, y)) \varphi_i(x)$ is at most $\omega_k((b - a)/m)$ in absolute value, where $\omega_k$ is the modulus of continuity of $k$ (@def:mcont-modulus). The bound of the theorem gives $\lVert T_m - T \rVert \le (b - a) \, \omega_k((b - a)/m) \to 0$. So $T$ is compact by @prop:asc-compact-limit.

A compact operator on an infinite-dimensional space has no bounded inverse. Suppose that $T \colon V \to W$ is compact and bijective with a bounded inverse $S$. Then $B = S(T(B))$ lies in the set $S(\overline{T(B)})$, which is compact as the continuous image of a compact set. So $B$ is a closed subset of a compact set, and it is compact, against @cor:nsp-compact-ball. For this reason the integral equation $Tf = g$, the equation of the first kind, cannot be solved by a bounded map $g \mapsto f$. Small changes in $g$ can cause large changes in $f$, as @exr:asc-no-inverse shows. The equations of the second kind, $f - \lambda Tf = g$, behave much better. For small $\lambda$, Chapter 8 solved them by contractions. The Fredholm alternative in N7 treats each $\lambda$ with the compactness of $T$.

::: check chk:asc-compact-operators
1. Is the map $(x_1, x_2, \dots) \mapsto (x_1, 0, 0, \dots)$ on $\ell^2$ compact? What is its rank?
2. Let $k(x, y) = xy$ on $[0, 1]^2$. Describe the range of the integral operator $T$, and say why $T$ is compact without the Arzelà-Ascoli theorem.
3. On $\ell^2$, is the map $(x_1, x_2, x_3, \dots) \mapsto (0, x_1, x_2, \dots)$ compact?
:::
