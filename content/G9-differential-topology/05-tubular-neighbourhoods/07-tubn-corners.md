---
title: Corners
---

The square $[0, 1] \times [0, 1]$ is a product of two manifolds with boundary, but it is not a manifold with boundary in our sense. It has four corners. A disc has none, and still we want to say that the square "is" a disc. This section says how.

## Where corners come from

Let $\mathbb{R}^n_{++}$ be the set $[0, \infty)^2 \times \mathbb{R}^{n-2}$, for $n \geq 2$. A map from an open subset of it is smooth if near each point it extends to a smooth map on an open subset of $\mathbb{R}^n$.

::: definition def:tubn-corners (Manifold with corners) {lean="none: Mathlib has corners in the model EuclideanQuadrant, and no pair of sides"}
A *manifold with corners* in this chapter is a second countable Hausdorff space $W$ with an atlas of charts onto open subsets of $\mathbb{R}^n_{++}$ and smooth changes of charts. It has two closed subsets $\partial_0W$ and $\partial_1W$, the *sides*. Near each point there is a chart $(x_1, \dots, x_n)$ such that $\partial_0W$ is empty or $\{ x_1 = 0 \}$, and $\partial_1W$ is empty or $\{ x_2 = 0 \}$, and no other coordinate has a boundary. The set $C = \partial_0W \cap \partial_1W$ is the *corner set*.
:::

A change of charts sends corner points to corner points. The velocities at a point of all curves that start there and stay in the set form a cone. It is all of $\mathbb{R}^n$ at an inner point, a half-space at a point of one side, and a set $\{ v_1 \geq 0, v_2 \geq 0 \}$ at a corner. No linear isomorphism takes one of these cones to another. So $C$ is a closed subset, and it is a manifold of dimension $n - 2$ without boundary. Each side is a manifold with boundary $C$.

The main example is a product. If $X$ and $Y$ are manifolds with boundary, $W = X \times Y$ has the sides $\partial X \times Y$ and $X \times \partial Y$ and the corner set $\partial X \times \partial Y$. Only two sides meet at a corner here. A cube has points where three sides meet, and we do not treat them. We also exclude the drop with one corner, whose boundary is a single arc from the corner to itself: it does not have two sides.

## Rounding a corner

The idea is in the plane. In polar coordinates the quadrant is given by angles $\alpha$ between $0$ and $\pi/2$. Double the angle:
$$ q(\rho \cos \alpha, \rho \sin \alpha) = (\rho \cos 2\alpha, \rho \sin 2\alpha) , \qquad q(s, t) = \frac{1}{\sqrt{s^2 + t^2}} \, (s^2 - t^2, \ 2st) . $$ {#eq:tubn-doubling}
This is a homeomorphism from the quadrant $[0, \infty)^2$ onto the half-plane $\{ (a, b) : b \geq 0 \}$, as in @fig:tubn-corner. Outside the corner it is a diffeomorphism. At the corner it is not smooth: the boundary turns by a right angle in front of $q$ and goes straight on behind it.

::: figure fig:tubn-corner {fig=g9-tubn-corner width=0.95}
The map $q$ of @eq:tubn-doubling. (a) The quadrant with circles and rays around the corner. (b) Their images in the half-plane. All angles at the corner are doubled, and the distances to the corner stay the same.
:::

For the general case we need a collar of the corner set. This is a diffeomorphism $c$ from $C \times [0, 1)^2$ onto an open neighbourhood of $C$ in $W$ with $c(y, 0, 0) = y$. The points $c(y, 0, t)$ lie in $\partial_0W$ and the points $c(y, s, 0)$ in $\partial_1W$.

::: proposition prop:tubn-corners (Smoothing corners) {lean="none: Mathlib has no smoothing of corners"}
Let $W$ be a manifold with corners, with the corner set $C$.

1. The corner set has a collar $c$. There is exactly one structure of a smooth manifold with boundary on the space $W$ with two properties. It agrees with the given one on $W \setminus C$, and $(\mathrm{id} \times q) \circ c^{-1}$ is a diffeomorphism from the image of $c$ onto an open subset of $C \times \{ (a, b) : b \geq 0 \}$. We write $W_c$ for this manifold. Its boundary is $\partial_0W \cup \partial_1W$.
2. Let $C$ be compact, let $c'$ be another collar of $C$, and let $U$ be a neighbourhood of $C$. There is a homeomorphism $\Theta \colon W \to W$ that is a diffeomorphism from $W_c$ to $W_{c'}$. It maps each side to itself, and it is the identity on $C$ and outside $U$.
:::

::: proof
*Part 1, the collar.* We repeat the proof of part 1 of @thm:tubn-collar. As there, the inclusion of $C$ in some $\mathbb{R}^K$ and a retraction give a smooth map $r$ from a neighbourhood of $C$ to $C$ with $r(y) = y$ on $C$. With a partition of unity, which exists here for the same reason as on a manifold with boundary, we add the local functions $x_1$, or $1$ in charts that do not meet $\partial_0W$. This gives a smooth function $b_0 \geq 0$ on $W$ that is zero exactly on $\partial_0W$. In the same way we get $b_1$ for $\partial_1W$. Near a corner point $b_0 = x_1 g_0$ and $b_1 = x_2 g_1$ with smooth $g_0, g_1 > 0$.

So the differential of $G = (r, b_0, b_1)$ at a point of $C$ is the identity on $TC$, and it sends $\partial/\partial x_1$ and $\partial/\partial x_2$ to vectors with the last components $(g_0, 0)$ and $(0, g_1)$. It is an isomorphism. Extend $g_0$, $g_1$ and $r$ to an open subset of $\mathbb{R}^n$. The extended $b_0$ and $b_1$ have the signs of $x_1$ and $x_2$. So by the inverse function theorem $G$ maps a neighbourhood of the point in $W$ diffeomorphically onto an open subset of $C \times [0, \infty)^2$. The rest of the proof is the same: $G$ is injective on a neighbourhood of $C$, its image contains all $(y, s, t)$ with $s, t < \varepsilon(y)$, and $c(y, s, t) = G^{-1}(y, \varepsilon(y)s, \varepsilon(y)t)$.

*Part 1, the smooth structure.* The open sets $W \setminus C$ and $c(C \times [0, 1)^2)$ cover $W$. The first is a manifold with boundary. The second gets the structure for which $(\mathrm{id} \times q) \circ c^{-1}$ is a diffeomorphism. On the intersection both structures agree, because $c$ is a diffeomorphism and $q$ is one outside the corner.

*Part 2.* As in part 2 of @thm:tubn-collar, we look at $f = c'^{-1} \circ c = (p, u, v)$ near $C \times \{(0, 0)\}$ under the microscope. Here $p(y, 0, 0) = y$, and $u = 0$ exactly for $s = 0$, and $v = 0$ exactly for $t = 0$. So the first derivatives of $(u, v)$ at $(y, 0, 0)$ form a diagonal matrix with positive entries $u_s(y)$ and $v_t(y)$. The maps
$$ f_\tau(y, s, t) = \bigl( p(y, \tau s, \tau t), \ \tfrac1\tau u(y, \tau s, \tau t), \ \tfrac1\tau v(y, \tau s, \tau t) \bigr) , \qquad f_0(y, s, t) = (y, \ u_s(y) s, \ v_t(y) t) $$ {#eq:tubn-corner-microscope}
are smooth in all variables together with $\tau \in [0, 1]$. After $f_0$ we go on to the identity by convex combinations of the two positive factors with $1$. All maps on this way are diffeomorphisms from one neighbourhood of $C \times \{(0,0)\}$ in $C \times [0,1)^2$ onto open sets, and they send each of the sets $s = 0$ and $t = 0$ to itself. Take this neighbourhood so small that all images lie in $C \times [0, 1)^2$.

The velocity of the points $c'(f_\tau(y, s, t))$ is a time dependent field near $C$. It is zero on $C$ and tangent to both sides. Multiply it by a function with compact support in $U$ that is $1$ near $C$. The proof of @lem:tubn-time-flow works for such a field on $W$: a curve that starts in a side stays in it, since the field restricts to a field on the side. So the field has a flow by diffeomorphisms of $W$ as a manifold with corners. As in @thm:tubn-collar its final map $\Theta$ satisfies $\Theta \circ c = c'$ near $C \times \{(0, 0)\}$. So $\Theta$ is the identity of $C \times \{ b \geq 0 \}$ in the new charts near $C$. Outside of $C$ it is a diffeomorphism for the common structure.
:::

The function $2\alpha$ is one choice of many. Let $\lambda$ be any diffeomorphism from $[0, \pi/2]$ to $[0, \pi]$ with $\lambda(0) = 0$. It gives a diffeomorphic result. To see this, map the point $(\rho, \alpha)$ of the quadrant to $(\rho, \mu_\rho(\alpha))$. Here $\mu_\rho(\alpha)$ is $\lambda^{-1}(2\alpha)$ for small $\rho$, it is $\alpha$ for $\rho \geq 1/2$, and between them it is a convex combination. This map is a diffeomorphism outside the corner, and near the corner it carries one new chart to the other.

The way back also exists. Let $Y$ be a smooth manifold with boundary, and let a closed submanifold $C$ of $\partial Y$ of codimension $1$ cut $\partial Y$ into two sides. A collar of $\partial Y$ and a tube of $C$ in $\partial Y$ give coordinates $(y, a, b)$ near $C$, and $q^{-1}$ makes a corner along $C$.

## The product of two discs

::: example ex:tubn-disc-product (The product of two discs is a disc)
Let $k, l \geq 1$ and $W = D^k \times D^l$. With $b_0 = 1 - |x|^2$ and $b_1 = 1 - |y|^2$ the map
$$ c(u, w, s, t) = \bigl( \sqrt{1 - s} \, u, \ \sqrt{1 - t} \, w \bigr) , \qquad u \in S^{k-1}, \ w \in S^{l-1}, \ s, t \in [0, 1) $$ {#eq:tubn-disc-corner}
is a collar of the corner set $S^{k-1} \times S^{l-1}$. In it $b_0 = s$ and $b_1 = t$. We show that $W_c$ is diffeomorphic to $D^{k+l}$.

*A height function.* Let $b = 2b_0b_1 / \sqrt{b_0^2 + b_1^2}$, and $b = 0$ on the corner set. By @eq:tubn-doubling this is the second coordinate of $q$, so $b$ is smooth on $W_c$, and $db \neq 0$ at the corner set. At the other points $b$ is a smooth function of $b_0$ and $b_1$ with
$$ \frac{\partial b}{\partial b_0} = \frac{2b_1^3}{(b_0^2 + b_1^2)^{3/2}} , \qquad \frac{\partial b}{\partial b_1} = \frac{2b_0^3}{(b_0^2 + b_1^2)^{3/2}} . $$ {#eq:tubn-height-derivatives}
Since $\sqrt{b_0^2 + b_1^2} \leq \sqrt2 \max(b_0, b_1)$, we have $b \geq \sqrt2 \min(b_0, b_1)$. So where $b \leq 1$, one of $b_0$ and $b_1$ is less than $1$. If $b_0 < 1$ and $b_1 > 0$, then $db_0 \neq 0$ and $db \neq 0$. If $b_1 = 0 < b_0$, then $db_1 \neq 0$ and $db \neq 0$. The other cases are the same with $b_0$ and $b_1$ exchanged. Hence $b$ has no critical point where $b \leq 1$.

*Pushing inside.* Choose a metric on $W_c$. The field $\operatorname{grad} b / |\operatorname{grad} b|^2$, times a cut-off function, has a flow that raises $b$ with speed $1$ in the region $b \leq 3/4$. It starts at the boundary, and it gives a diffeomorphism from $\partial W_c \times [0, 3/4]$ onto this region. Change the height with a diffeomorphism from $[0, 3/4]$ to $[1/2, 3/4]$ that is the identity near $3/4$. So $W_c$ is diffeomorphic to $Y = \{ b \geq 1/2 \}$, and $Y$ lies in the inside of $W$, where the smooth structure is that of $\mathbb{R}^{k+l}$.

*The region is star-shaped.* On a ray from the origin $b_0$ and $b_1$ do not grow, and one of them has a negative derivative. By @eq:tubn-height-derivatives $b$ falls with a nonzero derivative. At the origin $b = \sqrt2$. So each ray in the direction $e \in S^{k+l-1}$ meets $b = 1/2$ at one point $R(e)e$, and $R$ is smooth and positive by the implicit function theorem. Hence $Y = \{ \lambda e : 0 \leq \lambda \leq R(e) \}$.

*From a star to a ball.* Let $0 < \delta < \min(1, \min R)$, and let $\chi \colon [0, \infty) \to [0, 1]$ be smooth with $\chi = 1$ near $0$ and $\chi = 0$ for $\lambda \geq \delta$. Let $g(\cdot, e)$ be the function with $g(0, e) = 0$ and the derivative $\chi + a(e)(1 - \chi)$. Here $a(e) > 0$ is the number for which $g(R(e), e) = 1$. The map $\lambda e \mapsto g(\lambda, e)e$ is a diffeomorphism from $Y$ onto $D^{k+l}$, and it is the identity near the origin.
:::

For $k = l = 1$ this is the statement on the square and the disc. We need the general case in the next chapter: there $D^k \times D^l$ is the piece that is glued to a manifold.

The last step of the example is useful by itself. A compact region in $\mathbb{R}^n$ that is star-shaped, with a smooth positive radius function $R$, is diffeomorphic to $D^n$.

::: check chk:tubn-corners
1. Name the two sides and the corner set of $[0, 1] \times [0, 1]$, and of $D^2 \times [0, 1]$.
2. Compute $q(1, 1)$ and $q(3, 4)$. What is the length of the image of a vector $(s, t)$?
3. Which smooth curve in the half-plane is the image under $q$ of the boundary of the quadrant? Why is $q^{-1}$ not smooth along it?
4. In part 2 of @prop:tubn-corners, why is the matrix of the first derivatives of $(u, v)$ diagonal?
:::
