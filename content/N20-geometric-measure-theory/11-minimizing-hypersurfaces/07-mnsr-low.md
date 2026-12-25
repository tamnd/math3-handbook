---
title: Low dimensions
---

For which $k$ does $\mathbb{R}^k$ contain a singular minimizing cone? We exclude $k = 2$ and $k = 3$ here. The first tool is a comparison of two minimizers that touch.

## Two minimizers that touch

::: proposition prop:mnsr-maximum-principle (Strong maximum principle) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E \subset F$ be minimizers in $U$, and let $x \in U \cap \partial E \cap \partial F$ be a regular point for both sets. Then there is an $r > 0$ with $\partial E \cap B(x, r) = \partial F \cap B(x, r)$.
:::

::: proof
The blow-ups of $E$ and $F$ at $x$ are the half-spaces $\{ y \cdot \nu_E(x) < 0 \} \subset \{ y \cdot \nu_F(x) < 0 \}$. So the two normals are the same vector $\nu$. The excess of both sets in $B(x, r)$ with respect to $\nu$ tends to $0$ for $r \to 0$. By @thm:mnsr-epsilon there is one cylinder $Z$ in which $E$ and $F$ are the parts below the graphs of two smooth functions $u$ and $v$ on the same disc $D$. Both solve the minimal surface equation, $u \le v$ because of $E \subset F$, and $u = v$ at the center (@fig:mnsr-touching). For $n \ge 3$ part 2 of @thm:eql-comparison gives $u = v$ in $D$. For $n = 2$ the functions are affine on an interval, and $v - u \ge 0$ is $0$ at an interior point, so $u = v$ again.
:::

::: figure fig:mnsr-touching {fig=n20-mnsr-touching width=0.95}
(a) Two boundaries that touch at $x$, with $E \subset F$. (b) The difference $v - u$ of the two functions. It is nonnegative and has a zero at an interior point. For two solutions of the minimal surface equation this forces $v = u$. So at least one of the two sets in (a) is no minimizer.
:::

The proof of @thm:eql-comparison shows that $w = v - u$ solves a linear elliptic equation without a term of order $0$, and then it uses @thm:emx-strong. We need the regularity of *both* sets at $x$. If $x$ is singular for one of them, the proof says nothing. Miranda studied this principle for minimal boundaries in [@miranda1971].

What follows for whole pieces of the boundary? Let $M$ be a connected component of $\operatorname{reg}(E)$ that contains $x$. The set of the points of $M$ that lie in $\operatorname{reg}(F)$ and near which $\partial E = \partial F$ is open in $M$. If $\operatorname{sing}(F) \cap M = \emptyset$, then this set is closed in $M$ too, since a limit of such points lies in $\partial E \cap \partial F$. So then $M \subset \partial F$. For $n \le 3$ this condition always holds, by @cor:mnsr-low.

## Cones in the plane and in space

::: proposition prop:mnsr-cones-low (Minimizing cones in low dimensions) {lean="none: Mathlib has no sets of finite perimeter"}
Each minimizing cone in $\mathbb{R}^2$ and in $\mathbb{R}^3$ is a half-space.
:::

::: proof
Let $C$ be a minimizing cone in $\mathbb{R}^n$. Then $\partial C \ne \{ 0 \}$. Otherwise the connected set $\mathbb{R}^n \setminus \{ 0 \}$ contains no boundary point, and $C$ or its complement is a null set, against $0 \in \partial C$.

*The plane.* By @lem:mnsr-split each point $p \in \partial C$ with $p \ne 0$ is regular. So $\partial C$ is a smooth curve near $p$. It contains the ray through $p$, so near $p$ it is this ray. Hence the set $\partial C \cap \partial B(0, 1)$ has no limit points. It is compact, so it is finite. The boundary consists of $k \ge 1$ rays, and $C$ lies on one side of each of them. So the sectors between the rays lie in $C$ and in the complement by turns, and $k$ is even. If $k = 2$ and the rays are opposite, then $C$ is a half-plane. In all other cases one of the sectors has an angle $\theta < 180°$. We may suppose that it lies in $C$, since the complement is a minimizer too. The cut of Section 11.1 at the corner of this sector is a competitor, and by @eq:mnsr-saved it lowers the perimeter by $s(\theta) \, t > 0$. So $C$ is no minimizer.

*Space.* Let $p \in \partial C$ and $p \ne 0$. A blow-up cone at $p$ is $C' \times \mathbb{R}$ with a minimizing cone $C'$ in $\mathbb{R}^2$. This is a half-plane, so $p$ is regular by @lem:mnsr-split. Choose coordinates with $p = (|p|, 0, 0)$ and with the tangent plane $\{ t = 0 \}$ at $p$. Near $p$ the boundary is the graph $t = u(z_1, z_2)$ of a smooth solution of the minimal surface equation. At $z = (|p|, 0)$ we have $\nabla u = 0$, and the equation gives $u_{11} + u_{22} = 0$. The set $\partial C$ is invariant under dilations, so $u$ is homogeneous of degree $1$ near this point, and $\nabla u$ is homogeneous of degree $0$. Hence $\partial_1 \nabla u = 0$ on the ray through $p$, that is
$$ u_{11} = u_{12} = 0 , \qquad u_{22} = -u_{11} = 0 . $$ {#eq:mnsr-flat}
So all second derivatives of $u$ vanish at the point, and the derivative of $\nu_C$ along $\partial C$ vanishes at $p$.

The point $p$ was arbitrary. So $\nu_C$ is constant on each connected component $M$ of the surface $\partial C \setminus \{ 0 \}$. The surface contains the ray through each of its points $y$, so $y \cdot \nu_C(y) = 0$. Hence $M$ lies in the plane $\nu^\perp$ with the constant normal $\nu$ of $M$. In $\nu^\perp \setminus \{ 0 \}$ the set $M$ is open, and it is closed, because $\partial C$ is closed. A plane without one point is connected, so $M = \nu^\perp \setminus \{ 0 \}$. Two different planes through $0$ meet in a line, but two components are disjoint. So there is only one component, $\partial C$ is a plane, and $C$ is a half-space.
:::

In $\mathbb{R}^3$ the equation excludes curved cones. In higher dimensions there are curved minimal cones. Which of them are minimizers is the question of Chapter 12.

::: corollary cor:mnsr-low (Minimizers in low dimensions) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a minimizer in an open set $U \subset \mathbb{R}^n$.

1. If $n = 2$ or $n = 3$, then $\operatorname{sing}(E) = \emptyset$. If $n = 4$, then $\operatorname{sing}(E)$ has no limit point in $U$. If $n \ge 5$, then its dimension is at most $n - 4$.
2. If $U = \mathbb{R}^2$ or $U = \mathbb{R}^3$, then $E$ is a half-space, or $E$ or its complement is a null set.
3. A function $u \in C^2(\mathbb{R}^2)$ that solves the minimal surface equation is affine.
:::

::: proof
By @prop:mnsr-cones-low @thm:mnsr-dimension-reduction holds with $N = 4$. This is part 1. In part 2 let $\partial E \ne \emptyset$. A blow-down of $E$ is a minimizing cone by part 3 of @thm:mnsr-cones, with $0$ on its boundary. So it is a half-space, and $E$ is a half-space by @cor:mnsr-regular-cone. In part 3 the region under the graph of $u$ is a minimizer in $\mathbb{R}^3$ by @thm:mnsr-graph-minimizes. By part 2 its boundary, the graph, is a plane.
:::

Part 3 is the theorem of Bernstein [@bernstein1915]. The route from regularity to it is due to Fleming [@fleming1962]: *an entire surface of least area, seen from far away, is a cone*. The scheme works in each $\mathbb{R}^n$ in which every minimizing cone is a half-space. For $\mathbb{R}^4$ to $\mathbb{R}^7$ we have no answer yet. Chapter 12 finds it with the second variation of the area.

::: check chk:mnsr-low
1. The strip $\{ 0 < x_2 < 1 \}$ lies in the half-plane $\{ x_2 < 1 \}$, and the boundaries agree on a line. Is this a contradiction to @prop:mnsr-maximum-principle?
2. In the proof for $\mathbb{R}^2$, why is the number of rays even?
3. For which $n$ does @cor:mnsr-low leave the possibility of a minimizer with exactly one singular point?
:::
