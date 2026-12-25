---
title: Dimension reduction
---

What do the cones in low dimensions say about singular points in high dimensions? The answer comes from cones that do not change in one direction. There we can drop a variable.

## Products with a line

::: lemma lem:mnsr-product (Products) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E \subset \mathbb{R}^n$ have locally finite perimeter, $n \ge 2$. Then $E \times \mathbb{R}$ is a minimizer in $\mathbb{R}^{n+1}$ if and only if $E$ is a minimizer in $\mathbb{R}^n$. In this case $\operatorname{sing}(E \times \mathbb{R}) = \operatorname{sing}(E) \times \mathbb{R}$.
:::

::: proof
We write points of $\mathbb{R}^{n+1}$ as $(y, t)$. Let $B \subset \mathbb{R}^n$ be an open ball and $I \subset \mathbb{R}$ a bounded open interval. For a Borel set $F \subset \mathbb{R}^{n+1}$ let $F_t = \{ y : (y, t) \in F \}$.

*Slices.* We claim that
$$ \int_I P(F_t; B) \, dt \le P(F; B \times I) , \qquad P(E \times \mathbb{R}; B \times I) = |I| \, P(E; B) . $$ {#eq:mnsr-slices}
The function $t \mapsto P(F_t; B)$ is measurable, because it is the supremum of the integrals $\int_{F_t} \operatorname{div} X \, dy$ over countably many fields $X$, which are dense in the $C^1$ norm among the admitted ones. Let $P(F; B \times I) < \infty$, and let $u_h$ be the functions of @thm:fper-approximation for $1_F$ in $B \times I$. For a subsequence $u_h(\cdot, t) \to 1_{F_t}$ in $L^1(B)$ for almost every $t$. So @prop:fper-semicontinuous and @thm:mct-fatou give
$$ \int_I P(F_t; B) \, dt \le \liminf_{h \to \infty} \int_I \int_B |\nabla_y u_h| \, dy \, dt \le \lim_{h \to \infty} \int_{B \times I} |\nabla u_h| = P(F; B \times I) . $$
For $F = E \times \mathbb{R}$ this is one half of the second claim. For the other half take $u_h$ for $1_E$ in $B$ and use @prop:fper-semicontinuous for $(y, t) \mapsto u_h(y)$.

*From $E$ to $E \times \mathbb{R}$.* Let $F$ be a competitor for $E \times \mathbb{R}$. By @eq:mnsr-compact-form we may take $W = B \times I$. For almost every $t \in I$ the slice $F_t$ is a competitor for $E$ in $B$. So $P(F; B \times I) \ge \int_I P(F_t; B) \, dt \ge |I| \, P(E; B) = P(E \times \mathbb{R}; B \times I)$.

*From $E \times \mathbb{R}$ to $E$.* Let $F$ be a competitor for $E$ in $B$ with $P(F; B) < \infty$. For $T > 0$ let $F_T$ be the set that agrees with $F \times \mathbb{R}$ for $|t| < T$ and with $E \times \mathbb{R}$ for $|t| \ge T$. Let $X = (X', X_{n+1})$ be a field in $C_c^1(B \times (-T-1, T+1); \mathbb{R}^{n+1})$ with $|X| \le 1$. We integrate the part $X'$ over $y$ first and $\partial_t X_{n+1}$ over $t$ first. On the caps $t = \pm T$ only the points of $E \Delta F$ do not cancel. So
$$ P\big( F_T; B \times (-T-1, T+1) \big) \le 2T \, P(F; B) + 2 P(E; B) + 2 |E \Delta F| . $$ {#eq:mnsr-caps}
The left side is at least $(2T + 2) \, P(E; B)$. We divide by $2T$ and let $T \to \infty$: $P(E; B) \le P(F; B)$.

*The singular sets.* We have $\partial(E \times \mathbb{R}) = \partial E \times \mathbb{R}$, and if $y$ is regular for $E$, then $(y, t)$ is regular for $E \times \mathbb{R}$. Conversely let $(y, t)$ be regular for $E \times \mathbb{R}$, and let $C$ be a blow-up cone of $E$ at $y$. Then $C \times \mathbb{R}$ is a blow-up cone of $E \times \mathbb{R}$ at $(y, t)$. By @cor:mnsr-regular-cone it is a half-space, and it does not change in the direction $e_{n+1}$. So $C$ is a half-space, and $y$ is regular.
:::

::: lemma lem:mnsr-split (Blow-up away from the vertex) {lean="none: Mathlib has no sets of finite perimeter"}
Let $C \subset \mathbb{R}^n$ be a minimizing cone, $p \in \partial C$ and $p \ne 0$. Let $C^*$ be a blow-up cone of $C$ at $p$.

1. If $n = 2$, then $C^*$ is a half-plane. So $p$ is a regular point.
2. If $n \ge 3$, choose coordinates in which $p$ is a positive multiple of $e_n$. Then $C^* = C' \times \mathbb{R}$ up to a null set, where $C'$ is a minimizing cone in $\mathbb{R}^{n-1}$. The cone $C'$ is singular if and only if $p \in \operatorname{sing}(C)$. Moreover $\operatorname{sing}(C^*) = \operatorname{sing}(C') \times \mathbb{R}$.
:::

::: proof
Let $C_{p,r_j} \to C^*$ and $s \in \mathbb{R}$. Since $C$ is a cone, for $1 + r_j s > 0$ and almost every $z$ we have
$$ z + sp \in C_{p,r_j} \iff (1 + r_j s) \, p + r_j z \in C \iff p + \frac{r_j z}{1 + r_j s} \in C \iff \frac{z}{1 + r_j s} \in C_{p,r_j} . $$ {#eq:mnsr-translate}
For $j \to \infty$ the left side converges to $1_{C^*}(z + sp)$ in $L^1_{\mathrm{loc}}$. The right side converges to $1_{C^*}(z)$, because $C^*$ is invariant under dilations. So $1_{C^*}(z + sp) = 1_{C^*}(z)$ for each $s$ and almost every $z$. By Fubini's theorem, almost every line parallel to $p$ has a point $z$ for which this holds for almost every $s$. So $1_{C^*}$ is constant almost everywhere on that line. So $C^* = C' \times \mathbb{R}$ up to a null set, and $C'$ is a cone in $\mathbb{R}^{n-1}$.

If $n = 2$, then $C'$ is, up to a null set, one of the sets $\emptyset$, $\mathbb{R}$, $(0, \infty)$ and $(-\infty, 0)$. The first two are not possible, since $0 \in \partial C^*$. So $C^*$ is a half-plane, and $p$ is regular by @cor:mnsr-regular-cone.

If $n \ge 3$, then $C'$ is a minimizer and $\operatorname{sing}(C^*) = \operatorname{sing}(C') \times \mathbb{R}$ by @lem:mnsr-product. The point $p$ is singular if and only if $C^*$ is not a half-space. This holds if and only if $C'$ is not a half-space, that is, if $C'$ is singular.
:::

The cone in @fig:mnsr-reduction is a drawing of the mechanism. In $\mathbb{R}^3$ a minimizing cone has no singular ray, as Section 11.7 shows.

::: figure fig:mnsr-reduction {fig=n20-mnsr-reduction width=0.95}
(a) A cone with a singular ray. (b) The blow-up at a point $p$ of the ray. In the limit the cone becomes a product with the line through $p$. The section orthogonal to the line is a singular cone in one dimension less.
:::

## The size of the singular set

::: lemma lem:mnsr-content (The content does not fall in the limit) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E_j \to E$ in $L^1_{\mathrm{loc}}(U)$ as in @thm:mnsr-compactness, let $K \subset U$ be compact and $s > 0$. Then
$$ \limsup_{j \to \infty} \mathcal{H}^s_\infty\big( \operatorname{sing}(E_j) \cap K \big) \le \mathcal{H}^s_\infty\big( \operatorname{sing}(E) \cap K \big) . $$
If $E$ is a minimizer in $U$ with $\mathcal{H}^s(\operatorname{sing}(E)) > 0$, then $\mathcal{H}^s$-almost every point of $\operatorname{sing}(E)$ has a blow-up cone $C$ with $\mathcal{H}^s(\operatorname{sing}(C)) > 0$.
:::

::: proof
Let $\varepsilon > 0$. Cover $\operatorname{sing}(E) \cap K$ by countably many sets for which the sum in @eq:hcov-hausdorff is at most $\varepsilon$ larger than the content. Since $s > 0$, we may make each set a little larger, so that it is open and the sum grows by at most $\varepsilon$. Let $O$ be the union. Then $\operatorname{sing}(E_j) \cap K \subset O$ for all large $j$. If not, then there are points $x_j \in \operatorname{sing}(E_j) \cap K \setminus O$ for infinitely many $j$, with a limit point $x \in K \setminus O$. By @lem:mnsr-singular-limits $x \in \operatorname{sing}(E) \cap K \subset O$, a contradiction. This shows the first claim.

By @prop:hcov-content-density almost every $x \in \operatorname{sing}(E)$ has radii $r_j \to 0$ with
$$ \mathcal{H}^s_\infty\big( \operatorname{sing}(E) \cap \overline{B}(x, r_j) \big) \ge 2^{-s-1} \omega_s r_j^s . $$ {#eq:mnsr-content-point}
A subsequence of $E_{x,r_j}$ converges to a blow-up cone $C$. The sets $\operatorname{sing}(E_{x,r_j}) \cap \overline{B}(0, 1)$ have at least the content $2^{-s-1} \omega_s$. By the first claim $\operatorname{sing}(C) \cap \overline{B}(0, 1)$ has it too, and $\mathcal{H}^s \ge \mathcal{H}^s_\infty$.
:::

The measure $\mathcal{H}^s$ does not have the first property: segments of length $1$ in a zigzag can approach a shorter segment. The content sees only covers, and an open cover of the limit covers all late sets.

::: theorem thm:mnsr-dimension-reduction (Dimension reduction) {lean="none: Mathlib has no sets of finite perimeter"}
Let $N \ge 2$ be a number such that $\mathbb{R}^k$ contains no singular minimizing cone for $2 \le k < N$. Let $E$ be a minimizer in an open set $U \subset \mathbb{R}^n$, $n \ge 2$.

1. If $n < N$, then $\operatorname{sing}(E) = \emptyset$.
2. If $n = N$, then $\operatorname{sing}(E)$ has no limit point in $U$.
3. If $n > N$, then $\mathcal{H}^s(\operatorname{sing}(E)) = 0$ for all $s > n - N$. So the Hausdorff dimension of $\operatorname{sing}(E)$ is at most $n - N$.
:::

This method is **Federer's dimension reduction**.

::: proof
*Part 1.* A blow-up cone at a point $x \in \operatorname{sing}(E)$ is a minimizing cone in $\mathbb{R}^n$, and it is singular by @lem:mnsr-singular-limits. But there is none.

*Part 2.* Let $x_j \in \operatorname{sing}(E)$ with $x_j \ne x$ and $x_j \to x \in U$. Then $x \in \operatorname{sing}(E)$. Let $r_j = |x_j - x|$. For a subsequence $E_{x,r_j}$ converges to a minimizing cone $C$ in $\mathbb{R}^N$, and the points $\frac{x_j - x}{r_j}$ of the unit sphere converge to a point $p$. By @lem:mnsr-singular-limits $p \in \operatorname{sing}(C)$, and $p \ne 0$. For $N = 2$ this contradicts part 1 of @lem:mnsr-split. For $N \ge 3$ part 2 of that lemma gives a singular minimizing cone in $\mathbb{R}^{N-1}$, a contradiction.

*Part 3.* First let $k \ge 3$ and $\sigma > 1$, and let $C$ be a minimizing cone in $\mathbb{R}^k$ with $\mathcal{H}^\sigma(\operatorname{sing}(C)) > 0$. We claim that there is a minimizing cone $C'$ in $\mathbb{R}^{k-1}$ with $\mathcal{H}^{\sigma - 1}(\operatorname{sing}(C')) > 0$. The point $0$ is a null set for $\mathcal{H}^\sigma$. So by @lem:mnsr-content there is a point $p \ne 0$ in $\operatorname{sing}(C)$ with a blow-up cone $C^*$ for which $\mathcal{H}^\sigma(\operatorname{sing}(C^*)) > 0$. By @lem:mnsr-split $\operatorname{sing}(C^*) = \operatorname{sing}(C') \times \mathbb{R}$. Suppose that $\mathcal{H}^{\sigma-1}(\operatorname{sing}(C')) = 0$. Then $\operatorname{sing}(C')$ has a cover by sets $A_i$ of diameter at most $d_i$, where $0 < d_i \le 1$ and $\sum_i d_i^{\sigma-1} < \varepsilon$. For each $i$ at most $2 / d_i$ sets $A_i \times J$ with intervals $J$ of length $d_i$ cover $A_i \times [0, 1]$, and their diameters are at most $\sqrt2 \, d_i$. Now
$$ \sum_i \frac{2}{d_i} \big( \sqrt2 \, d_i \big)^\sigma = 2^{1 + \sigma/2} \sum_i d_i^{\sigma-1} < 2^{1 + \sigma/2} \, \varepsilon . $$ {#eq:mnsr-product-cover}
So $\operatorname{sing}(C') \times [0, 1]$ is a null set for $\mathcal{H}^\sigma$, and so is $\operatorname{sing}(C') \times \mathbb{R}$. This is a contradiction.

Now suppose that $\mathcal{H}^s(\operatorname{sing}(E)) > 0$ for some $s > n - N$. By @lem:mnsr-content there is a minimizing cone in $\mathbb{R}^n$ whose singular set has positive measure for $\mathcal{H}^s$. We apply the claim $n - N$ times, for $k = n, n - 1, \dots, N + 1$. The exponent $\sigma$ in these steps is at least $s - (n - N) + 1 > 1$. In the end we have a minimizing cone $C$ in $\mathbb{R}^N$ with $\mathcal{H}^\sigma(\operatorname{sing}(C)) > 0$ for $\sigma = s - (n - N) > 0$. So $\operatorname{sing}(C)$ contains a point $p \ne 0$, and with it all points $\frac1j p$. They have the limit point $0$, which contradicts part 2.
:::

*Is the bound the best one?* Suppose that $\mathbb{R}^N$ has a singular minimizing cone $C$. By part 2 its singular set is $\{ 0 \}$. Then $C \times \mathbb{R}^m$ is a minimizer in $\mathbb{R}^{N+m}$ by @lem:mnsr-product, and its singular set is the plane $\{ 0 \} \times \mathbb{R}^m$ of dimension $m$. So part 3 is best possible in terms of $N$. The proof uses only four facts: compactness, a monotone quotient, regularity at points with a flat blow-up, and the splitting in @eq:mnsr-translate. It works in the same way for other variational problems with these facts.

::: check chk:mnsr-dimension-reduction
1. Why is part 2 of @thm:mnsr-dimension-reduction not a case of part 3 with $n - N = 0$?
2. Where does the proof of part 3 use that $s - (n - N)$ is positive, and not only nonnegative?
3. Suppose that someone finds a singular minimizing cone in $\mathbb{R}^k$. What does this say about $N$?
:::
