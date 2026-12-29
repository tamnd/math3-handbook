---
title: The isoperimetric inequality
---

Chapter 6 proved Minkowski's first inequality, which compares a mixed volume with two volumes. With the ball as the second body it is the isoperimetric inequality, and its case of equality says which bodies are best.

## The theorem

::: theorem thm:isym-isoperimetric (The isoperimetric inequality) {lean="none: Mathlib has no isoperimetric inequality"}
Let $K$ be a convex body in $\mathbb{R}^n$, $n \ge 2$. Then
$$ S(K)^n \ge n^n \kappa_n \operatorname{vol}(K)^{n-1} . $$ {#eq:isym-isoperimetric}
If $K$ has interior points, equality holds if and only if $K$ is a ball.
:::

::: proof
Put $L = B$ in @thm:mixv-first. Then $V(K[n-1], B)^n \ge \operatorname{vol}(K)^{n-1} \kappa_n$, and $S(K) = nV(K[n-1], B)$ by @def:isym-surface-area. Multiply by $n^n$.

Let $K$ have interior points. By @thm:mixv-first, equality holds exactly when $B = \lambda K + x$ for some $\lambda > 0$ and $x \in \mathbb{R}^n$, that is, when $K = \lambda^{-1}(B - x)$ is a ball.
:::

For a ball $rB$ with $r > 0$ both sides of @eq:isym-isoperimetric are $n^n \kappa_n^n r^{n(n-1)}$, since $S(rB) = r^{n-1} S(B) = n \kappa_n r^{n-1}$. If $K$ has no interior points, then $\operatorname{vol}(K) = 0$, and equality means $S(K) = 0$. By @def:isym-surface-area this holds if and only if $\dim K \le n - 2$, for example for a segment in $\mathbb{R}^3$. So the condition on interior points cannot be left out.

Let $B_K$ be the ball with the same volume as $K$. Its radius $\rho$ has $\kappa_n \rho^n = \operatorname{vol}(K)$, so $S(B_K) = n \kappa_n \rho^{n-1} = n \kappa_n^{1/n} \operatorname{vol}(K)^{(n-1)/n}$. Thus @eq:isym-isoperimetric says $S(K) \ge S(B_K)$: among the convex bodies with a given volume, the balls have the least surface area. Since $S$ and $\operatorname{vol}$ have the degrees $n - 1$ and $n$, it also says that among the convex bodies with a given surface area the balls have the largest volume.

::: definition def:isym-deficit (Isoperimetric deficit) {lean="none: Mathlib has no surface area of a convex body"}
Let $K$ be a convex body in $\mathbb{R}^n$ with interior points, and let $B_K$ be the ball with $\operatorname{vol}(B_K) = \operatorname{vol}(K)$. The **isoperimetric deficit** of $K$ is
$$ \delta(K) = \frac{S(K) - S(B_K)}{S(B_K)} . $$
:::

By @thm:isym-isoperimetric, $\delta(K) \ge 0$, with equality only for balls. By part 5 of @prop:isym-surface-area the deficit does not change under rotations, translations and dilations. In space $\delta(K) = q^{1/3} - 1$ with $q = S^3/(36\pi V^2)$, so the cube has $\delta = 1.9099^{1/3} - 1 = 0.2407$. In the plane $\delta(K) = L/\sqrt{4\pi A} - 1$, and the unit square has $\delta = 2/\sqrt{\pi} - 1 = 0.1284$.

## Compact sets

The Minkowski content of @def:brmk-content is defined for all compact sets, and @prop:brmk-content gives the same bound for it.

::: corollary cor:isym-content (Isoperimetric inequality for compact sets) {lean="none: Mathlib has no Minkowski content"}
Each nonempty compact set $A \subseteq \mathbb{R}^n$ satisfies $\mathcal{M}(A)^n \ge n^n \kappa_n \operatorname{vol}(A)^{n-1}$.
:::

::: proof
Raise both sides of the inequality of @prop:brmk-content to the power $n$. Both sides are at least $0$.
:::

For a convex body $\mathcal{M}(K) = S(K)$ by part 2 of @prop:isym-surface-area, so the corollary contains the inequality of @thm:isym-isoperimetric. It makes no claim on equality, and no such claim is true for all compact sets. Let $A \subseteq \mathbb{R}^3$ be the union of $B$ and the segment $[e_1, 2e_1]$. Then $\operatorname{vol}(A) = \kappa_3$, and $A + sB$ is the union of $(1 + s)B$ and the points at distance at most $s$ from the segment. Those of the second kind that are not in $(1 + s)B$ lie in the cylinder of radius $s$ around the segment or in the ball $2e_1 + sB$. So
$$ \kappa_3 \big( (1 + s)^3 - 1 \big) \le \operatorname{vol}(A + sB) - \operatorname{vol}(A) \le \kappa_3 \big( (1 + s)^3 - 1 \big) + \pi s^2 + \tfrac{4\pi}{3} s^3 . $$
Divide by $s$ and let $s \downarrow 0$: $\mathcal{M}(A) = 3\kappa_3 = 4\pi = S(B)$. So $A$ gives equality, and it is not a ball.

## A rope at a wall

::: example ex:isym-wall (A rope at a wall)
A straight wall runs along the line $\mathbb{R} \times \{0\}$, and a rope of length $\ell$ has both ends on it. We look for the largest area between the wall and the rope. We take the regions $K = \{(x, y) : a \le x \le b, \ 0 \le y \le f(x)\}$ with $a < b$, where $f \ge 0$ is a concave continuous function on $[a, b]$ that is not $0$ everywhere. Such a $K$ is a convex body. Its boundary consists of the segment $[a, b] \times \{0\}$ on the wall and the rope. We measure the length of the rope by $\mathcal{H}^1$, so $\ell = S(K) - (b - a)$ by part 3 of @prop:isym-surface-area with $c_1 = 1$.

Reflect $K$ in the wall. The set $M = \{(x, y) : a \le x \le b, \ |y| \le f(x)\}$ is convex, since $f$ is concave. Its area is $2A$, where $A$ is the area of $K$. The boundary of $M$ consists of the rope and its mirror image, and these meet at most at the two points $(a, 0)$ and $(b, 0)$. So $S(M) = 2\ell$. @thm:isym-isoperimetric gives $(2\ell)^2 \ge 4\pi \cdot 2A$, that is,
$$ A \le \frac{\ell^2}{2\pi} , $$
with equality exactly when $M$ is a disc. Its centre is then on the wall, since $M$ is symmetric in the wall. So the best region is a half disc of radius $\ell/\pi$. A rectangle $[0, a] \times [0, c]$ at the wall has $\ell = a + 2c$ and $A = ac = \frac12 a \cdot 2c \le \ell^2/8$, with equality for $a = 2c$. Thus $0.125 \ell^2$ is the best rectangle, and $0.1592 \ell^2$ is the half disc.
:::

The family of regions matters here. For a convex region that leans over the end of its segment on the wall, the reflected set is not convex, and the argument above does not apply to it.

::: check chk:isym-theorem

1. Show that @eq:isym-isoperimetric for $n = 2$ reads $L^2 \ge 4\pi A$, and check it for the rectangle $[0, 2] \times [0, 1]$.
2. Find the deficit $\delta$ of the regular tetrahedron from the table of @sec:isym-opening.
3. Which plane convex bodies without interior points give equality in @eq:isym-isoperimetric?
:::
