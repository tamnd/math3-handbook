---
title: Polytopes with given facet normals
---

Among all convex bodies the ball has the least surface area for its volume. A polytope cannot be a ball, so we ask a narrower question. Fix the outer normals of the facets. Which polytope with these normals has the least surface area for its volume? The table of @sec:isym-opening suggests the answer: each of the five solids there has an inscribed ball that touches all its facets, and $V = Sr/3$.

## Lindelöf's theorem

::: theorem thm:isym-lindelof (Lindelöf's theorem) {lean="none: Mathlib has no facets of polytopes and no mixed volumes"}
Let $P \subseteq \mathbb{R}^n$ be a polytope with interior points, and let $u_1, \dots, u_m$ be the outer unit normals of its facets. Let
$$ Q = \{ x \in \mathbb{R}^n : \langle x, u_i \rangle \le 1 \text{ for } i = 1, \dots, m \} . $$
Then $Q$ is a polytope with interior points, its facet normals are $u_1, \dots, u_m$, and each facet $F(Q, u_i)$ touches $B$ at $u_i$. Also
$$ S(P)^n \ge n^n \operatorname{vol}(Q) \operatorname{vol}(P)^{n-1} , $$ {#eq:isym-lindelof}
with equality if and only if $P = \lambda Q + x$ for a number $\lambda > 0$ and a vector $x$.
:::

::: proof
The set $Q$ contains $B$, since $\langle x, u_i \rangle \le |x|$. It is bounded: otherwise there are points $x_k \in Q$ with $|x_k| \to \infty$, and a limit point $d$ of the unit vectors $x_k / |x_k|$ has $\langle d, u_i \rangle \le \lim 1/|x_k| = 0$ for all $i$. By part 1 of @thm:pltp-facets, $P$ is the set of $x$ with $\langle x, u_i \rangle \le h_P(u_i)$ for all $i$. So with $x \in P$ also $x + sd \in P$ for all $s \ge 0$, and $P$ is unbounded, which is false. A bounded intersection of finitely many closed half-spaces is a polytope by @thm:pltp-main.

For $j \ne i$ we have $\langle u_i, u_j \rangle < 1$, since $u_i$ and $u_j$ are different unit vectors. So $u_i \in Q$, and $h_Q(u_i) = 1$. Near $u_i$ the other inequalities are strict, so $Q$ agrees near $u_i$ with the half-space $\langle x, u_i \rangle \le 1$. Thus $F(Q, u_i)$ contains a ball of the hyperplane $\langle x, u_i \rangle = 1$ about $u_i$, so it is a facet, and it touches $B$ at $u_i$. Conversely, let $F$ be any facet of $Q$, with outer normal $v$. Let $y$ be a point of $F$ such that $F$ contains a ball $D$ about $y$ in the hyperplane of $F$. Some inequality is an equality at $y$, say $\langle y, u_i \rangle = 1$, since $y \in \partial Q$. Then $\langle x - y, u_i \rangle \le 0$ for all $x \in Q$. For $x \in D$ this forces $u_i$ to be orthogonal to the hyperplane of $F$, and for an interior point $x$ of $Q$ it forces $u_i = v$. So the facet normals of $Q$ are exactly $u_1, \dots, u_m$.

Now @lem:mixv-first-variation, $h_Q(u_i) = 1$ and part 1 of @prop:isym-surface-area give
$$ n V(P[n-1], Q) = \sum_{i=1}^m h_Q(u_i) \, |F(P, u_i)|_{n-1} = \sum_{i=1}^m |F(P, u_i)|_{n-1} = S(P) . $$
By @thm:mixv-first with $K = P$ and $L = Q$, $(S(P)/n)^n \ge \operatorname{vol}(P)^{n-1} \operatorname{vol}(Q)$, and equality holds if and only if $Q = \lambda P + x$, that is, $P = \lambda^{-1}(Q - x)$.
:::

The bound in @eq:isym-lindelof depends only on the normals. The polytopes that attain it are the sets $c + \rho Q$. These are the polytopes $\{x : \langle x - c, u_i \rangle \le \rho\}$, and each facet of such a polytope touches the ball $c + \rho B$. Conversely, if a ball $c + \rho B$ lies in $P$ and touches all the facets of $P$, then $h_P(u_i) = \langle c, u_i \rangle + \rho$, and $P = c + \rho Q$ by part 1 of @thm:pltp-facets. So a polytope has the least surface area among the polytopes with its facet normals and its volume if and only if it contains a ball that touches all its facets. With $P = Q$, equality in @eq:isym-lindelof gives $S(Q) = n \operatorname{vol}(Q)$. For $n = 3$ this is the formula $V = Sr/3$ of @sec:isym-opening with $r = 1$.

L. Lindelöf proved this for polyhedra in space. He showed that the polyhedron of largest volume for given face directions and a given surface area is "nécessairement circonscrit à une sphère", that is, it is circumscribed about a sphere [@lindelof1869, p. 153].

## Boxes and prisms

::: example ex:isym-box (Boxes)
A box in $\mathbb{R}^n$ has the facet normals $\pm e_1, \dots, \pm e_n$. Here $Q = [-1, 1]^n$ with $\operatorname{vol}(Q) = 2^n$. So each box satisfies $S(P)^n \ge (2n)^n \operatorname{vol}(P)^{n-1}$, and only the cubes give equality. In space this is $S^3 \ge 216 V^2$, and for a box with the edges $1$, $2$ and $3$ it reads $22^3 = 10648 \ge 7776$.
:::

::: example ex:isym-prism (Prisms over a triangle)
Let $P$ be the right prism of height $h$ over the equilateral triangle with side $a$. Its facet normals are $\pm e_3$ and three unit vectors in the plane $x_3 = 0$. The inradius of the triangle is $\varrho = \frac{a}{2\sqrt3}$. A ball touches all five facets exactly when it touches the top and the bottom and its radius is $\varrho$, that is, when $h = 2\varrho = \frac{a}{\sqrt3}$. So among these prisms with a given volume $V$, the best one has $h = \frac{a}{\sqrt3}$ and $V = \frac{\sqrt3}{4} a^2 h = \frac{a^3}{4}$. Our program minimised $S$ at $V = 1$ over $a$ and $h$, and it found $a^3 = 4$ and $h / (2\varrho) = 1$ to seven digits. @fig:isym-prism shows this prism.
:::

::: figure fig:isym-prism {fig=g26-isym-prism width=0.7}
The best prism over an equilateral triangle, with its inscribed ball. The ball touches the top, the bottom and the three side faces, so the height is twice the inradius of the triangle.
:::

The best prism does not have the least surface area among all polytopes with five facets. The theorem compares only polytopes with the same five normals.

::: check chk:isym-lindelof

1. Find $Q$ and $\operatorname{vol}(Q)$ for the facet normals of a regular tetrahedron in space, and check the case of equality for the regular tetrahedron with edge $1$.
2. Why must $P$ have interior points in @thm:isym-lindelof?
3. Show that a triangle in the plane always attains equality in @eq:isym-lindelof.
:::
