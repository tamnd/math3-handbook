---
title: Polar bodies
---

## Rules for polars

The polar $A^\circ$ of a set $A$ is the intersection of the closed half-spaces $\{ y : \langle x, y \rangle \le 1 \}$ with $x \in A$. So $A^\circ$ is closed and convex, and it contains $0$. In this section we find the polar of a convex body, and we write its volume as an integral of the support function.

::: proposition prop:plbd-polar-rules (Rules for polars) {lean="none: Mathlib has LinearMap.polar, the absolute polar with the norm at most 1, which is our polar only for sets with A = -A"}
Let $A, A' \subseteq \mathbb{R}^n$, let $\lambda > 0$, let $r > 0$ and let $T$ be an invertible linear map of $\mathbb{R}^n$. Then:

1. If $A \subseteq A'$, then $A'^\circ \subseteq A^\circ$.
2. $(A \cup A')^\circ = A^\circ \cap A'^\circ$.
3. $(\lambda A)^\circ = \lambda^{-1} A^\circ$.
4. $(TA)^\circ = (T^{\mathsf T})^{-1} A^\circ$.
5. $(rB)^\circ = r^{-1} B$.
:::

::: proof
Parts 1 and 2 follow from the definition, since each point of $A$ gives one condition on $y$. For part 3, $\langle \lambda x, y \rangle = \langle x, \lambda y \rangle$, so $y \in (\lambda A)^\circ$ if and only if $\lambda y \in A^\circ$. For part 4, $\langle Tx, y \rangle = \langle x, T^{\mathsf T} y \rangle$, so $y \in (TA)^\circ$ if and only if $T^{\mathsf T} y \in A^\circ$. For part 5, the largest value of $\langle x, y \rangle$ on $rB$ is $r |y|$, which is at most $1$ if and only if $|y| \le r^{-1}$.
:::

## The bipolar theorem

Part 2 of @thm:pltp-polar gives $K^{\circ\circ} = K$ for convex bodies with $0 \in K$. We now find $A^{\circ\circ}$ for each set $A$, and we decide when the polar is bounded.

::: theorem thm:plbd-bipolar (The bipolar theorem) {lean="none: Mathlib has LinearMap.subset_bipolar, the inclusion of a set in its bipolar for the absolute polar"}

1. For each set $A \subseteq \mathbb{R}^n$, $A^{\circ\circ}$ is the closure of $\operatorname{conv}(A \cup \{0\})$. In particular $C^{\circ\circ} = C$ for each closed convex set $C$ with $0 \in C$.

2. Let $K$ be a convex body. Then $K^\circ$ is bounded if and only if $0 \in \operatorname{int} K$.
3. Let $K$ be a convex body with $0 \in \operatorname{int} K$. Then $K^\circ$ is a convex body with $0 \in \operatorname{int} K^\circ$, and $K^{\circ\circ} = K$.
:::

::: proof
Part 1. Let $C$ be the closure of $\operatorname{conv}(A \cup \{0\})$. Each $x \in A$ has $\langle x, y \rangle \le 1$ for all $y \in A^\circ$, so $A \subseteq A^{\circ\circ}$, and also $0 \in A^{\circ\circ}$. The set $A^{\circ\circ}$ is closed and convex, so $C \subseteq A^{\circ\circ}$. Conversely, let $x \notin C$. By part 1 of @thm:cvxh-separation there are $y$ and $c$ with $\langle w, y \rangle \le c < \langle x, y \rangle$ for all $w \in C$. Since $0 \in C$, $c \ge 0$. Put $c' = (c + \langle x, y \rangle)/2 > 0$. Then $\langle w, y/c' \rangle \le 1$ for all $w \in C$, so $y/c' \in A^\circ$, and $\langle x, y/c' \rangle > 1$. So $x \notin A^{\circ\circ}$.

Part 2. If $rB \subseteq K$ with $r > 0$, then $K^\circ \subseteq (rB)^\circ = r^{-1} B$ by parts 1 and 5 of @prop:plbd-polar-rules. Conversely, let $0 \notin \operatorname{int} K$. We find $y \ne 0$ with $\langle x, y \rangle \le 0$ for all $x \in K$. If $\operatorname{int} K = \varnothing$, then $K$ lies in an affine hyperplane $\{ x : \langle x, y \rangle = c \}$, and we choose the sign of $y$ with $c \le 0$. If $\operatorname{int} K \ne \varnothing$, part 2 of @thm:cvxh-separation separates $\{0\}$ and the convex set $\operatorname{int} K$. This gives $y \ne 0$ with $\langle x, y \rangle \le 0$ on $\operatorname{int} K$, and so on its closure $K$ (@prop:cvxh-closure, part 4). Then $ty \in K^\circ$ for all $t \ge 0$, and $K^\circ$ is not bounded.

Part 3. Let $K \subseteq RB$. Then $R^{-1} B \subseteq K^\circ$ by parts 1 and 5 of @prop:plbd-polar-rules. So $K^\circ$ is closed, convex, bounded by part 2, and has $0$ in its interior. Part 1 gives $K^{\circ\circ} = K$.
:::

The condition $0 \in \operatorname{int} K$ is needed. The polar of $[0, 1]$ in $\mathbb{R}$ is $(-\infty, 1]$, and the polar of a segment in the plane is a strip.

## Gauge and radial function

Let $K$ be a convex body with $0 \in \operatorname{int} K$. For $x \in \mathbb{R}^n$ the set of the $t \ge 0$ with $x \in tK$ is a closed half-line, since $K$ is convex, closed and contains $0$. We write $\|x\|_K$ for its least point, the gauge of $K$ at $x$. If $x \ne 0$, then $\|x\|_K > 0$ since $K$ is bounded, and we put $\rho_K(x) = 1/\|x\|_K$. This is the radial function: $\rho_K(x)$ is the largest $t$ with $tx \in K$. So $K = \{ x : \|x\|_K \le 1 \}$, and for $u \ne 0$ and $r \ge 0$ we have $ru \in K$ if and only if $r \le \rho_K(u)$.

::: proposition prop:plbd-radial (Gauge, support function and volume) {lean="none: Mathlib has the gauge as gauge with gauge_le_one_iff_mem_closure, but no support functions of convex bodies"}
Let $K$ be a convex body with $0 \in \operatorname{int} K$. Then:

1. $h_{K^\circ}(x) = \|x\|_K$ and $h_K(x) = \|x\|_{K^\circ}$ for all $x \in \mathbb{R}^n$.
2. $\rho_{K^\circ}(u) = 1/h_K(u)$ for all $u \ne 0$.
3. $\operatorname{vol}(K) = \frac1n \int_{S^{n-1}} \rho_K(u)^n \, d\sigma(u)$.
4. $\operatorname{vol}(K^\circ) = \frac1n \int_{S^{n-1}} h_K(u)^{-n} \, d\sigma(u)$.
:::

::: proof
Part 1. Let $\lambda > 0$. By @thm:plbd-bipolar, $K = K^{\circ\circ}$. So $x \in \lambda K$ if and only if $\langle x/\lambda, y \rangle \le 1$ for all $y \in K^\circ$, that is, if and only if $h_{K^\circ}(x) \le \lambda$. Since $0 \in K^\circ$, $h_{K^\circ}(x) \ge 0$, and the least $\lambda \ge 0$ with $x \in \lambda K$ is $h_{K^\circ}(x)$. The second formula is the first one for the body $K^\circ$, since $K^{\circ\circ} = K$.

Part 2. By part 1, $\rho_{K^\circ}(u) = 1/\|u\|_{K^\circ} = 1/h_K(u)$. Here $h_K(u) > 0$, since $0 \in \operatorname{int} K$.

Part 3. Apply @thm:cvar-polar to the indicator function of the closed set $K$. For $u \in S^{n-1}$ the point $ru$ lies in $K$ exactly for $0 \le r \le \rho_K(u)$, so
$$ \operatorname{vol}(K) = \int_{S^{n-1}} \int_0^{\rho_K(u)} r^{n-1} \, dr \, d\sigma(u) = \frac1n \int_{S^{n-1}} \rho_K(u)^n \, d\sigma(u) . $$

Part 4 is part 3 for the body $K^\circ$, with part 2.
:::

The gauge is sublinear. If $x \in sK$ and $x' \in tK$ with $s, t > 0$, then $x + x' \in (s + t) K$ by convexity, and $\|\lambda x\|_K = \lambda \|x\|_K$ for $\lambda \ge 0$. This also follows from part 1, since support functions are sublinear.

::: example ex:plbd-square-integral (The polar of a square from the integral)
Let $Q = [-1, 1]^2$. For $u = (\cos \theta, \sin \theta)$ we have $h_Q(u) = |\cos \theta| + |\sin \theta|$. In the plane $\sigma$ is the arc length $d\theta$, and part 4 of @prop:plbd-radial gives
$$ \operatorname{vol}(Q^\circ) = \frac12 \int_0^{2\pi} \frac{d\theta}{(|\cos \theta| + |\sin \theta|)^2} = 4 \cdot \frac12 \int_0^{\pi/2} \frac{d\theta}{2 \cos^2(\theta - \pi/4)} = \Big[ \tan \Big( \theta - \frac{\pi}{4} \Big) \Big]_0^{\pi/2} = 2 . $$
Here we used $\cos \theta + \sin \theta = \sqrt{2} \cos(\theta - \pi/4)$ and the four quarters of the circle, which give the same integral. The polar of $Q$ is the square with the vertices $\pm e_1$ and $\pm e_2$, of area $2$. A program that sums the integral over $400{,}000$ angles also gives $2.000000$.
:::

::: example ex:plbd-polar-disc (The polar of a disc is an ellipse)
Let $|a| < 1$ and let $D = B + a e_1$ be the disc with the centre $(a, 0)$ in the plane. Then $h_D(y) = |y| + a y_1$, and $y \in D^\circ$ if and only if $h_D(y) \le 1$, that is, $|y| \le 1 - a y_1$. Square both sides and complete the square:
$$ (1 - a^2) \Big( y_1 + \frac{a}{1 - a^2} \Big)^2 + y_2^2 \le \frac{1}{1 - a^2} . $$
On this ellipse $y_1$ lies between $-1/(1 - a)$ and $1/(1 + a)$, so $1 - a y_1 > 0$ there, and squaring lost nothing. So $D^\circ$ is the ellipse with the semi-axes $1/(1 - a^2)$ and $1/\sqrt{1 - a^2}$, and
$$ \operatorname{vol}(D^\circ) = \frac{\pi}{(1 - a^2)^{3/2}} . $$
For $a = 0.5$ this is $4.836798$, and the integral of @prop:plbd-radial, summed by a program, gives the same value. The product $\pi^2 (1 - a^2)^{-3/2}$ is least for $a = 0$. @fig:plbd-polar-disc shows the disc and its polar for three values of $a$.
:::

::: figure fig:plbd-polar-disc {fig=g26-plbd-polar-disc width=0.85}
The disc $D = B + a e_1$ (solid) and its polar ellipse $D^\circ$ (dashed) for $a = 0$, $a = 0.3$ and $a = 0.6$. The ellipse grows and moves to the left when the centre of the disc moves to the right.
:::

## Sections and projections

Let $E$ be a linear subspace of dimension $k \ge 1$, and let $K|E$ be the orthogonal projection of $K$ onto $E$. For a set $A \subseteq E$ we take its polar inside $E$:
$$ A^{\circ_E} = \{ y \in E : \langle x, y \rangle \le 1 \text{ for all } x \in A \} . $$
An orthonormal basis of $E$ identifies $E$ with $\mathbb{R}^k$ and keeps the scalar product. So the results above hold in $E$ with $A^{\circ_E}$.

::: proposition prop:plbd-sections (Sections and projections change places) {lean="none: Mathlib has no polar of a convex body inside a subspace"}
Let $K$ be a convex body with $0 \in \operatorname{int} K$, and let $E$ be a linear subspace of dimension $k \ge 1$. Then:

1. $(K|E)^{\circ_E} = K^\circ \cap E$.
2. $(K \cap E)^{\circ_E} = K^\circ | E$.
:::

::: proof
Let $\pi$ be the orthogonal projection onto $E$. For $y \in E$ and $x \in \mathbb{R}^n$ we have $\langle \pi x, y \rangle = \langle x, \pi y \rangle = \langle x, y \rangle$.

Part 1. Let $y \in E$. Then $\langle \pi x, y \rangle \le 1$ for all $x \in K$ if and only if $\langle x, y \rangle \le 1$ for all $x \in K$. So $y \in (K|E)^{\circ_E}$ if and only if $y \in K^\circ$.

Part 2. The body $K^\circ$ has $0$ in its interior (@thm:plbd-bipolar), so part 1 applies to it: $(K^\circ|E)^{\circ_E} = K^{\circ\circ} \cap E = K \cap E$. The set $K^\circ|E$ is a convex body in $E$, and it contains $rB \cap E$ if $rB \subseteq K^\circ$. So part 3 of @thm:plbd-bipolar in $E$ gives $K^\circ|E = (K^\circ|E)^{\circ_E \circ_E} = (K \cap E)^{\circ_E}$.
:::

For the cube $K = [-1, 1]^3$ and the plane $E = \{ x_3 = 0 \}$, the section $K \cap E$ and the projection $K|E$ are the same square. The polar $K^\circ$ is the octahedron with the vertices $\pm e_i$, and $K^\circ \cap E$ and $K^\circ|E$ are both the square with the vertices $\pm e_1$, $\pm e_2$. For a plane in another position the section and the projection of the cube differ, and so do the two sets in the octahedron.

::: check chk:plbd-polar

1. Find the polar of the triangle with the edges on the lines $x_1 = -1$, $x_2 = -1$ and $x_1 + x_2 = 1$.
2. Find the gauge $\|x\|_K$ of $K = [-1, 2]$ in $\mathbb{R}$, and check part 1 of @prop:plbd-radial for $K^\circ$.
3. In part 4 of @prop:plbd-radial, what goes wrong when $0$ lies on the boundary of $K$?
:::
