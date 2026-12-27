---
title: Zeros and the second problem of Cousin
---

Now we prescribe zeros. In one variable a list of points with multiplicities is sufficient. In several variables the zeros of a function are not isolated, so we prescribe a function near each point, up to a holomorphic factor without zeros.

::: definition def:lvpb-cousin-two (Second Cousin problem) {lean="none: not in Mathlib"}
Let $(U_i)$ be an open cover of the open set $\Omega \subseteq \mathbb{C}^n$. Let $f_i \in \mathcal{O}(U_i)$ be functions that are not 0 on any component of $U_i$, and let
$$ f_i = g_{ij} f_j \quad \text{on } U_i \cap U_j , $$ {#eq:lvpb-two-data}
where $g_{ij} \in \mathcal{O}(U_i \cap U_j)$ has no zeros. The **second Cousin problem** for these data asks for $f \in \mathcal{O}(\Omega)$ such that $f = f_i e_i$ on each $U_i$, with $e_i \in \mathcal{O}(U_i)$ without zeros. The problem is *solvable with continuous functions* if there are continuous $c_i \colon U_i \to \mathbb{C} \setminus \{0\}$ with
$$ c_i = g_{ij} \, c_j \quad \text{on } U_i \cap U_j \text{ for all } i, j . $$ {#eq:lvpb-two}
:::

By @thm:hsev-identity the zeros of $f_j$ contain no nonempty open set. So @eq:lvpb-two-data determines $g_{ij}$, and $g_{ij} \, g_{jk} = g_{ik}$ on $U_i \cap U_j \cap U_k$. If $f$ is a solution, the functions $c_i = 1/e_i$ have no zeros and satisfy @eq:lvpb-two. Conversely, if holomorphic $c_i$ without zeros satisfy @eq:lvpb-two, the functions $f_i / c_i$ agree on the overlaps, and together they are a solution.

The logarithm changes @eq:lvpb-two into a first Cousin problem.

::: lemma lem:lvpb-log (Continuous logarithms) {lean="none: not in Mathlib in this form"}
Let $X \subseteq \mathbb{R}^N$ be convex, and open or compact. Let $g \colon X \to \mathbb{C} \setminus \{0\}$ be continuous. Then there is a continuous $\beta \colon X \to \mathbb{C}$ with $g = e^\beta$. Two such functions differ by a constant in $2\pi i \mathbb{Z}$.
:::

::: proof
The difference of two such functions is continuous with values in $2\pi i \mathbb{Z}$, and $X$ is connected. So it is constant. For the existence let $0 \in X$ and $g(0) = e^{\beta_0}$.

Let $X$ be compact. Since $g$ is uniformly continuous and $\lvert g \rvert$ has a positive minimum, there is $M$ such that each quotient $q_k(x) = g(\frac kM x) / g(\frac{k-1}M x)$ with $x \in X$ and $1 \le k \le M$ has a distance less than 1 from 1. Then $\beta = \beta_0 + \sum_k \operatorname{Log} q_k$ with the principal logarithm has the property. If $X$ is open, it is the union of an increasing sequence of compact convex sets that contain 0, and their interiors cover $X$. The functions $\beta$ with $\beta(0) = \beta_0$ on these sets agree.
:::

::: theorem thm:lvpb-cousin-two (Second Cousin problem) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex. A second Cousin problem on $\Omega$ has a solution exactly if it is solvable with continuous functions.
:::

::: proof
A solution gives the holomorphic $c_i = 1/e_i$ of @eq:lvpb-two. For the converse let $c_i$ be continuous with @eq:lvpb-two.

*Small balls.* Each point has a ball around it that lies in one of the sets $U_i$. We replace the cover by balls $V_k \subseteq U_{i(k)}$. A solution $f$ for the balls is a solution for the $U_i$, since $g_{i(k) i}$ has no zeros on $U_i \cap V_k$. So we may assume that each $U_i$ is a ball.

*Logarithms.* By @lem:lvpb-log $c_i = e^{\beta_i}$ with $\beta_i$ continuous on $U_i$. On $U_i \cap U_j$ we have $e^{\beta_i - \beta_j} = c_i / c_j = g_{ij}$. Near each point $g_{ij}$ has a holomorphic logarithm, and it differs from $\beta_i - \beta_j$ by a constant. So $\beta_i - \beta_j$ is holomorphic, although $\beta_i$ is only continuous.

*Smooth functions.* Let $(\phi_k)$ be a smooth partition of unity with the support of $\phi_k$ in $U_k$. As in @eq:lvpb-split, the function
$$ b_i = \sum_k \phi_k \, (\beta_i - \beta_k) $$ {#eq:lvpb-two-split}
is smooth on $U_i$, and $b_i - b_j = \beta_i - \beta_j$ on $U_i \cap U_j$.

*Holomorphic functions.* The forms $\bar\partial b_i$ agree on the overlaps. So there is $u \in C^\infty(\Omega)$ with $\bar\partial u = \bar\partial b_i$ on each $U_i$, by part 2 of @thm:dbar-smooth. The functions $a_i = b_i - u$ are holomorphic, and $a_i - a_j = \beta_i - \beta_j$. So $e^{a_i} = g_{ij} e^{a_j}$, and the functions $f_i e^{-a_i}$ together are a solution.
:::

So the only obstacle on a pseudoconvex set is topological. If $\Omega$ is homeomorphic to $\mathbb{R}^{2n}$, there is no obstacle: @exr:lvpb-cousin-ball finds the continuous functions. For other sets there can be one.

::: example ex:lvpb-oka (Zeros that cannot be separated)
Let $A = \{ z \in \mathbb{C} : \frac34 < \lvert z \rvert < \frac54 \}$ and $\Omega = A \times A$. As a product of plane sets $\Omega$ is a domain of holomorphy. Let $Z = \{ (z, w) \in \Omega : w = z + 1 \}$.

*Two pieces.* A real $z$ with $z \in A$ and $z + 1 \in A$ does not exist: $z > \frac34$ gives $z + 1 > \frac74$, and $-\frac54 < z < -\frac34$ gives $\lvert z + 1 \rvert < \frac14$. So $Z$ is the disjoint union of its parts $Z_+$ with $\operatorname{Im} z > 0$ and $Z_-$ with $\operatorname{Im} z < 0$, and both are closed in $\Omega$. Each part is connected. For $\operatorname{Im} z > 0$ the numbers $r = \lvert z \rvert$ and $s = \lvert z + 1 \rvert$ are the sides of a triangle over the segment from $-1$ to 0. They determine $z$, and all $(r, s) \in (\frac34, \frac54)^2$ occur. @fig:lvpb-oka shows the two pieces.

*The data.* We want the zeros of $w - z - 1$ on $Z_+$, and no others. Let $U_1 = \Omega \setminus Z_-$ and $f_1 = w - z - 1$, and let $U_2 = \Omega \setminus Z_+$ and $f_2 = 1$. On $U_1 \cap U_2$ the quotient $w - z - 1$ has no zeros. We show that there is no solution, not even with continuous functions.

*A winding number.* Suppose that there are continuous $c_1$ and $c_2$. The functions $f_i / c_i$ together are a continuous $F \colon \Omega \to \mathbb{C}$. It has zeros on $Z_+$ only, and $q = F/(w - z - 1)$ continues to a continuous function without zeros on $U_1$. On the torus $\lvert z \rvert = \lvert w \rvert = 1$ the equation $w = z + 1$ holds at two points: all sides of the triangle are 1, so $z = e^{\pm 2\pi i/3}$ and $w = e^{\pm \pi i/3}$. The upper signs give the point in $Z_+$.

For a function $h$ on the torus let $n_h(\theta)$ be the winding number around 0 of the closed curve $t \mapsto h(e^{i\theta}, e^{it})$, $0 \le t \le 2\pi$. By @lem:lvpb-log on rectangles it is an integer that depends continuously on $\theta$, as long as $h$ has no zero on the circle. So it is constant on intervals of such $\theta$.

- For $h = w - z - 1$ the curve is a unit circle with center $-1 - e^{i\theta}$. It goes around 0 exactly if $\lvert 1 + e^{i\theta} \rvert < 1$. So $n_h = 0$ for $\lvert \theta \rvert < \frac{2\pi}3$ and $n_h = 1$ for $\frac{2\pi}3 < \theta < \frac{4\pi}3$.
- For $h = q$ and $\theta$ near $\frac{2\pi}3$ there are no zeros, so $n_q$ is constant there.
- The winding number of a product is the sum. So $n_F = n_h + n_q$ grows by 1 when $\theta$ passes $\frac{2\pi}3$.
- But $F$ has only one zero on the torus. So $n_F$ is constant on $\frac{2\pi}3 < \theta < \frac{2\pi}3 + 2\pi$, and it has the same value on both sides of $\frac{2\pi}3$.

This is a contradiction. @fig:lvpb-torus shows the jump for $h$.
:::

::: figure fig:lvpb-oka {fig=n15-lvpb-oka width=0.95 panels=2}
The set $w = z + 1$ in the product of two annuli. Left: the $z$-plane with $A$, the points $z \in A$ with $z + 1 \in A$ in two shaded pieces, and the two points $e^{\pm 2\pi i/3}$. Right: the same two pieces in the $w$-plane, moved by 1.
:::

::: figure fig:lvpb-torus {fig=n15-lvpb-torus width=0.95 panels=2}
Left: the torus $z = e^{i\theta}$, $w = e^{it}$ as a square with opposite sides joined. The two marked points are the zeros of $w - z - 1$, and $n$ is the winding number on the vertical circles. Right: the curves $w - z - 1$ for $\theta = \frac{\pi}2$ and $\theta = \frac{5\pi}6$. Only the second goes around 0.
:::

The first Cousin problem has a solution for all data on this $\Omega$. The second has none for the data of the example. In Chapter 10 the obstacle becomes a class in the cohomology group $H^2(\Omega, \mathbb{Z})$.

::: check chk:lvpb-cousin-two
1. In the proof of @thm:lvpb-cousin-two, why is it not sufficient to apply $\bar\partial$ to $\beta_i$?
2. In @ex:lvpb-oka, take both pieces $Z_+$ and $Z_-$ together. Why is there no contradiction now?
3. Let $\Omega = \{ (z, w) : 1 < \lvert z \rvert < 2 \}$ with the cover $U_1 = \{ (z, w) \in \Omega : \lvert z - \frac32 \rvert < \frac14 \}$ and $U_2 = \{ (z, w) \in \Omega : z \ne \frac32 \}$. Let $f_1 = z - \frac32$ and $f_2 = 1$. Give a solution.
:::
