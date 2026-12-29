---
title: Spectrahedra and their shadows
---

The unit disc is the set of $x \in \mathbb{R}^2$ with
$$ \begin{pmatrix} 1 + x_1 & x_2 \\ x_2 & 1 - x_1 \end{pmatrix} \succeq 0 . $$
A symmetric $2 \times 2$ matrix is $\succeq 0$ if and only if its trace and its determinant are $\ge 0$. Here the trace is $2$ and the determinant is $1 - x_1^2 - x_2^2$. Sets of this kind are the feasible sets of the dual semidefinite program.

::: definition def:cprg-spectrahedron (Spectrahedron, spectrahedral shadow) {lean="none: Mathlib has no spectrahedra"}
Let $A_0, A_1, \dots, A_n \in \mathbb{S}^d$ and $A(x) = A_0 + x_1 A_1 + \dots + x_n A_n$. The set $\{ x \in \mathbb{R}^n : A(x) \succeq 0 \}$ is a **spectrahedron**. The image of a spectrahedron under a linear map is a **spectrahedral shadow**.
:::

A spectrahedron is closed and convex, as the preimage of $\mathbb{S}^d_+$ under an affine map. A block diagonal matrix is $\succeq 0$ when each block is, so finite intersections of spectrahedra are spectrahedra, and a polyhedron is a spectrahedron with diagonal matrices. The spectrahedral shadows are exactly the sets that are representable for the semidefinite family. Every second-order representable set is one, by @prop:cprg-eigenvalue-sums.

## Faces

A *face* of a convex set $C$ is a convex subset $F \subseteq C$ such that, whenever a point of an open segment between $y, z \in C$ lies in $F$, both $y$ and $z$ lie in $F$. A face $F$ is *exposed* when $F = C \cap \{ x : \langle a, x \rangle = \beta \}$ for some $a$ and $\beta$ with $\langle a, x \rangle \le \beta$ on $C$. With $a = 0$ this includes $F = C$ ($\beta = 0$) and $F = \emptyset$ ($\beta = 1$). Each exposed face is a face.

::: proposition prop:cprg-faces-exposed (Faces of spectrahedra are exposed) {lean="none: Mathlib has no spectrahedra"}
Every face of a spectrahedron is exposed. No interior point is needed.
:::

::: proof
Let $S = \{ x : A(x) \succeq 0 \}$ and let $F$ be a face of $S$. The case $F = \emptyset$ is done. Otherwise choose $\bar x \in F$ such that $A(\bar x)$ has the largest rank on $F$. Let the columns of $V$ form a basis of $\ker A(\bar x)$. For $x \in S$ the number $g(x) = \operatorname{tr}(V^{\mathsf T} A(x) V)$ is $\ge 0$, and it is affine in $x$. If $g(x) = 0$, then $V^{\mathsf T} A(x) V = 0$, so $A(x)^{1/2} V = 0$ and $A(x) V = 0$. So
$$ G = \{ x \in S : g(x) = 0 \} = \{ x \in S : \ker A(\bar x) \subseteq \ker A(x) \} $$
is an exposed face of $S$, with $\langle a, x \rangle - \beta = -g(x)$. We show $F = G$.

For positive semidefinite $P$ and $Q$ we have $\ker(P + Q) = \ker P \cap \ker Q$, since $v^{\mathsf T} (P + Q) v = 0$ forces $v^{\mathsf T} P v = v^{\mathsf T} Q v = 0$. Let $y \in F$. Then $z = \frac12 (\bar x + y) \in F$ and $\ker A(z) = \ker A(\bar x) \cap \ker A(y)$. By the choice of $\bar x$ the rank of $A(z)$ is not larger, so $\ker A(z) = \ker A(\bar x)$ and $\ker A(\bar x) \subseteq \ker A(y)$. So $F \subseteq G$.

Let $y \in G$, and let $W = \ker A(\bar x)^\perp$. Both $A(\bar x)$ and $A(y)$ vanish on $W^\perp$ and map $W$ into $W$, and $A(\bar x)$ is positive definite on $W$, with smallest eigenvalue $\mu > 0$ there. Choose $\delta > 0$ with $\delta \lVert A(y) - A(\bar x) \rVert \le \mu$. The point $w = \bar x - \delta (y - \bar x)$ has $A(w) = A(\bar x) - \delta (A(y) - A(\bar x)) \succeq 0$, so $w \in S$. Now $\bar x = (w + \delta y)/(1 + \delta)$ lies on the open segment between $w$ and $y$, and $\bar x \in F$. Since $F$ is a face, $y \in F$. So $G \subseteq F$.
:::

Shadows can have faces that are not exposed. The stadium, the set of the points at distance at most $1$ from the segment $[-1, 1] \times \{ 0 \}$, is the sum of a polyhedron and the unit disc, so it is a shadow by @prop:cprg-calculus. @exr:cprg-not-exposed shows that it has a face that is not exposed, so it is no spectrahedron.

## A shadow that is no spectrahedron

::: example ex:cprg-tv-screen (The set of $x_1^4 + x_2^4 \le 1$) {lean="none: Mathlib has no spectrahedra"}
Let $C = \{ x \in \mathbb{R}^2 : x_1^4 + x_2^4 \le 1 \}$ (@fig:cprg-tv-screen). Then $x \in C$ if and only if there is $u \in \mathbb{R}^2$ with
$$ \begin{pmatrix} u_1 & x_1 \\ x_1 & 1 \end{pmatrix} \succeq 0 , \quad \begin{pmatrix} u_2 & x_2 \\ x_2 & 1 \end{pmatrix} \succeq 0 , \quad \begin{pmatrix} 1 + u_1 & u_2 \\ u_2 & 1 - u_1 \end{pmatrix} \succeq 0 . $$ {#eq:cprg-tv-lift}
So $C$ is a spectrahedral shadow. But $C$ is no spectrahedron.
:::

::: proof
By the test with trace and determinant, the first two conditions say $u_i \ge x_i^2$, and the third says $u_1^2 + u_2^2 \le 1$. If $u$ exists, then $x_i^4 \le u_i^2$, so $x_1^4 + x_2^4 \le 1$. Conversely $u_i = x_i^2$ works.

Suppose that $C = \{ x : A(x) \succeq 0 \}$ with $A(x) = A_0 + x_1 A_1 + x_2 A_2$ in $\mathbb{S}^d$. First we make $A_0 = I$. Let $v \in \ker A_0$. Since $0$ is an interior point of $C$, $A(x) \succeq 0$ for all small $x$, and $v^{\mathsf T} A(x) v = x_1 v^{\mathsf T} A_1 v + x_2 v^{\mathsf T} A_2 v \ge 0$ for $\pm x$, so $v^{\mathsf T} A(x) v = 0$. Then $A(x) v = 0$, that is $x_1 A_1 v + x_2 A_2 v = 0$ for all small $x$, so $A_1 v = A_2 v = 0$. So all $A_i$ map $W = (\ker A_0)^\perp$ into itself and vanish on $\ker A_0$. On $W$ the matrix $A_0$ is positive definite, and $W \ne \{ 0 \}$, since $C \ne \mathbb{R}^2$. Restrict to $W$ and multiply by $A_0^{-1/2}$ on both sides (@thm:spec-square-root): this gives $C = \{ x : I + x_1 B_1 + x_2 B_2 \succeq 0 \}$ with symmetric $B_1, B_2$.

Let $p(x) = \det(I + x_1 B_1 + x_2 B_2)$. For a unit vector $e$, the matrix $B(e) = e_1 B_1 + e_2 B_2$ has real eigenvalues $\mu_1, \dots, \mu_m$, so
$$ p(t e) = \prod_{i=1}^m (1 + t \mu_i) $$
has only real zeros in $t$, and $p(0) = 1$. Let $x$ be a boundary point of $C$, $x = r e$ with $r > 0$. The numbers $1 + r \mu_i$ are $\ge 0$, and for $s > r$ some $1 + s \mu_i$ is negative, as $s e \notin C$. Let $s$ decrease to $r$: one index $i$ occurs for a sequence of such $s$, and then $1 + r \mu_i = 0$. So $p(x) = 0$. Thus $p$ vanishes on the curve $x_1^4 + x_2^4 = 1$.

Let $f = x_2^4 + x_1^4 - 1$. It is monic of degree $4$ in $x_2$, so division in $\mathbb{R}[x_1][x_2]$ gives $p = q f + h$ with $h = h_0 + h_1 x_2 + h_2 x_2^2 + h_3 x_2^3$, $h_i \in \mathbb{R}[x_1]$. For $\lvert x_1 \rvert < 1$ put $s = (1 - x_1^4)^{1/4} > 0$. Then $h(x_1, \pm s) = 0$. The sum and the difference of these two equations give $h_0 + h_2 s^2 = 0$ and $h_1 + h_3 s^2 = 0$. If $h_2 \ne 0$, then $h_0^2 = (1 - x_1^4) h_2^2$ on $(-1, 1)$, hence as polynomials. The factor $1 - x_1$ divides $1 - x_1^4 = (1 - x_1)(1 + x_1)(1 + x_1^2)$ once, so it divides the right side an odd number of times and the left side an even number of times. This is false. So $h_2 = 0$, then $h_0 = 0$, and in the same way $h_1 = h_3 = 0$. So $f$ divides $p$.

Take $e = (1, 0)$. Then $f(t e) = t^4 - 1$ divides $p(t e)$, so $p(t e)$ vanishes at $t = i$. This contradicts the real zeros.
:::

On each line through $0$ a spectrahedron with $A_0 = I$ has a determinant with real zeros only. Here $t \mapsto t^4 - 1$ has two real zeros and two others. The lift @eq:cprg-tv-lift has four variables, and the shadow is its image under $(x, u) \mapsto x$.

::: figure fig:cprg-tv-screen (A shadow that is no spectrahedron) {fig=c17-cprg-tv-screen}
(a) The set $x_1^4 + x_2^4 \le 1$, with the unit circle dashed. The line through $0$ in the direction $e$, at $30^\circ$, meets the boundary at $\pm r e$. (b) Along this line the function $t \mapsto f(t e)$ with $f = x_1^4 + x_2^4 - 1$ has degree $4$ but only two real zeros.
:::

Which convex sets are shadows? Helton and Nie conjectured that every convex semialgebraic set is one, and Scheiderer proved that this is false. The next statement is stated and not proved here [@scheiderer2018, Corollary 4.25]. Let $P_{n, 2d}$ be the cone of the nonnegative forms of degree $2d$ in $n$ variables, and $\Sigma_{n, 2d}$ the cone of the sums of squares of forms. Then $P_{n, 2d}$ is a spectrahedral shadow only when $P_{n, 2d} = \Sigma_{n, 2d}$, that is only for $2d = 2$, or $n \le 2$, or $(n, 2d) = (3, 4)$.

::: check chk:cprg-spectrahedra
(a) Is $x = (1/2, 1/2)$ in the set of @eq:cprg-tv-lift? Give $u$. (b) Find the exposed face of the unit disc for $a = (0, 1)$ and $\beta = 1$. (c) Write the square $\lvert x_1 \rvert \le 1$, $\lvert x_2 \rvert \le 1$ as a spectrahedron with a diagonal $A(x)$.
:::
