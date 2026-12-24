---
title: Cauchy's formula
---

How large is the shadow of a cube on average? The sun at a random place of the sky throws shadows between $1$ and $\sqrt3$ times the area of a face. Cauchy's formula gives the mean from the area of the surface, for every convex body.

A *convex body* in $\mathbb{R}^n$ is a compact convex set $K$ with inner points. For a unit vector $e$ let $\pi_e$ be the orthogonal projection onto $e^\perp$, the space of the vectors orthogonal to $e$. The set $\pi_e(K)$ is the *shadow* of $K$ in the direction $e$. It is a compact convex subset of a space of dimension $n - 1$. We measure subsets of $e^\perp$ with $\mathcal{H}^{n-1}$.

## Shadows with multiplicity

::: lemma lem:arco-shadow (The area seen from one direction)
Let $K \subset \mathbb{R}^n$ be a convex body, $n \ge 2$. Then $\mathcal{H}^{n-1}(\partial K) < \infty$, and there is a Borel map $\nu$ on $\partial K$ with $|\nu| = 1$, normal to $\partial K$ at $\mathcal{H}^{n-1}$-almost every point, with
$$ \int_{\partial K} |\nu(x) \cdot e| \, d\mathcal{H}^{n-1}(x) = 2 \, \mathcal{H}^{n-1}(\pi_e(K)) \qquad \text{for every unit vector } e . $$ {#eq:arco-shadow}
:::

::: proof
*The points of $\partial K$ over a point of the shadow.* Let $q$ be a point of the relative interior of $\pi_e(K)$. The image of the interior of $K$ is a convex open subset of $e^\perp$, and it is dense in $\pi_e(K)$. So it is the relative interior, and the line $q + \mathbb{R} e$ contains an inner point $x$ of $K$. The line meets $K$ in a segment with the end points $a \ne b$, which are in $\partial K$. A point between $a$ and $x$ or between $x$ and $b$ is an inner point of $K$, since a small ball around $x$ and an end point span a convex set in $K$. So exactly two points of $\partial K$ lie over $q$.

The other points of the shadow form its relative boundary, which has measure $0$. For let $C$ be a compact convex set of dimension $n - 1$ with the inner point $0$. Then $\lambda C$ lies in the interior of $C$ for every positive $\lambda < 1$. So $\partial C \subset C \setminus \lambda C$, and this difference has the measure $(1 - \lambda^{n-1}) \, \mathcal{H}^{n-1}(C)$. Let $\lambda \to 1$. So
$$ \int_{e^\perp} \mathcal{H}^0 \big( \partial K \cap \pi_e^{-1}(q) \big) \, d\mathcal{H}^{n-1}(q) = 2 \, \mathcal{H}^{n-1}(\pi_e(K)) . $$ {#eq:arco-two-points}

*The normal.* The interior of $K$ is a bounded convex open set, so it is a Lipschitz domain (@ex:esb-domains). Hence $\partial K$ is a finite union of disjoint Borel sets, each of which is a part of the graph of a Lipschitz function after a rotation. Let $\Phi(p) = (p, u(p))$, $p \in P$, be such a part, and put
$$ \nu(\Phi(p)) = \frac{(-Du(p), 1)}{\sqrt{1 + |Du(p)|^2}} $$ {#eq:arco-normal}
where $u$ is differentiable. At the other points, a set of measure $0$, let $\nu$ be any fixed unit vector. The vector @eq:arco-normal is orthogonal to the vectors $\partial_i \Phi(p)$. The set $P$ is bounded and $J\Phi$ is bounded, so $\mathcal{H}^{n-1}(\partial K) < \infty$.

*Two area formulas.* Let $M = D\Phi(p)$, an $n \times (n-1)$ matrix, and let $\nu = \nu(\Phi(p))$. The matrix $(M, e)$ with the additional column $e$ has the determinant $\pm J_M \, (\nu \cdot e)$. To see this, replace $e$ by $(\nu \cdot e) \, \nu$, which differs from $e$ by a combination of the columns of $M$, and note that $\det (M, \nu)^2 = \det M^{\mathsf T} M$. If we subtract multiples of $e$ from the other columns, we get $(\pi_e M, e)$ with the same determinant. Its absolute value is $J_{\pi_e M}$. So
$$ J(\pi_e \circ \Phi) = |\nu \cdot e| \, J\Phi \qquad \text{almost everywhere on } P . $$ {#eq:arco-tilt}
The area formula for $\pi_e \circ \Phi$ on $P$ says that the integral of the left side is the integral of $\mathcal{H}^0(\Phi(P) \cap \pi_e^{-1}(q))$ over $q \in e^\perp$. By @eq:arco-change-injective for $\Phi$ the integral of the right side is the integral of $|\nu \cdot e|$ over $\Phi(P)$. Add over the parts of $\partial K$ and use @eq:arco-two-points.
:::

The factor $|\nu \cdot e|$ is the absolute value of the cosine of the angle between the normal and the direction of the light. A tilted piece of a surface has a smaller shadow by this factor.

## The mean over all directions

::: theorem thm:arco-cauchy (Cauchy's surface area formula)
Let $K \subset \mathbb{R}^n$ be a convex body, $n \ge 2$, and let $\sigma$ be the surface measure of $S^{n-1}$. Then
$$ \mathcal{H}^{n-1}(\partial K) = \frac{1}{\omega_{n-1}} \int_{S^{n-1}} \mathcal{H}^{n-1}(\pi_e(K)) \, d\sigma(e) . $$ {#eq:arco-cauchy}
:::

This is **Cauchy's surface area formula**. The mean of the shadows is the integral divided by $\sigma(S^{n-1}) = n \omega_n$. So the area is $\frac{n \omega_n}{\omega_{n-1}}$ times the mean shadow. The factor is $\pi$ in the plane and $4$ in space.

::: proof
For a unit vector $\nu$ let $c(\nu) = \int_{S^{n-1}} |\nu \cdot e| \, d\sigma(e)$. Since $\sigma$ is invariant under rotations (@thm:cvar-polar), $c(\nu) = c$ does not depend on $\nu$. We find $c$ from the unit ball. For $K = \overline{B}(0, 1)$ the normal of @lem:arco-shadow at $x \in S^{n-1}$ is $\pm x$, and the shadows are unit balls of dimension $n - 1$. With $\sigma = \mathcal{H}^{n-1}$ on the sphere (@prop:arco-surfaces) the lemma gives
$$ c = \int_{S^{n-1}} |x \cdot e| \, d\sigma(x) = 2 \omega_{n-1} . $$ {#eq:arco-cosine}
Now let $K$ be any convex body. Integrate @eq:arco-shadow over $e \in S^{n-1}$ and exchange the integrals, which are over finite measures (@thm:fub-tonelli):
$$ 2 \int_{S^{n-1}} \mathcal{H}^{n-1}(\pi_e(K)) \, d\sigma(e) = \int_{\partial K} c \, d\mathcal{H}^{n-1} = 2 \omega_{n-1} \, \mathcal{H}^{n-1}(\partial K) . $$
:::

For $n = 1$ a convex body is a segment, its boundary has two points, and its two shadows are single points. The formula then reads $2 = 1 + 1$.

::: example ex:arco-cube (The mean shadow of a cube)
Let $K = [0, 1]^3$. On the two faces orthogonal to $e_i$ we have $|\nu \cdot e| = |e_i|$, where now $e = (e_1, e_2, e_3)$. So @eq:arco-shadow gives the shadow $|e_1| + |e_2| + |e_3|$. It is $1$ along an edge, $\sqrt2$ along the diagonal of a face and $\sqrt3$ along the diagonal of the cube (@fig:arco-shadow). The mean of $|e_i|$ over the sphere is $\frac{2 \omega_2}{4\pi} = \frac12$. So the mean shadow is $\frac32$, and this is $\frac64$, a quarter of the area of the cube.
:::

::: figure fig:arco-shadow {fig=n20-arco-shadow width=0.95}
Three shadows of the unit cube on a floor, with light from above. The light falls along (a) an edge, (b) the diagonal of a face, (c) the diagonal of the cube. The shadows have the areas $1$, $\sqrt2$ and $\sqrt3$.
:::

::: corollary cor:arco-monotone (A convex body inside another one)
Let $K \subset K'$ be convex bodies in $\mathbb{R}^n$, $n \ge 2$. Then $\mathcal{H}^{n-1}(\partial K) \le \mathcal{H}^{n-1}(\partial K')$.
:::

::: proof
For every $e$ we have $\pi_e(K) \subset \pi_e(K')$. Integrate over $e$ and use @eq:arco-cauchy.
:::

The inner body must be convex. A star with many thin spikes in the unit disc can have a boundary as long as you like. The proof fails at @eq:arco-two-points: a line can meet the boundary in more than two points.

The outer set need not be convex. Let $K'$ be any compact set that contains the convex body $K$. Let $\pi$ send each point to the nearest point of $K$. The inequalities of part 2 of @thm:lsp-projection for the two points $x$ and $x'$, added, give $|\pi x - \pi x'|^2 \le (x - x') \cdot (\pi x - \pi x')$. So $\pi$ has the constant $1$. For $x \in \partial K$ take a hyperplane through $x$ that has $K$ on one side, and the ray from $x$ orthogonal to it on the other side. All points of this ray have the nearest point $x$. It leaves $K'$ at a point of $\partial K'$. So $\pi$ maps $\partial K'$ onto $\partial K$, and @prop:haus-lipschitz gives the inequality.

::: check chk:arco-cauchy
1. What does Cauchy's formula say in the plane for a disc of radius $r$, and for the lengths of the shadows of a convex polygon?
2. Which convex bodies in $\mathbb{R}^3$ of area $4\pi$ have the mean shadow $\pi$?
3. Where does the proof of @thm:arco-cauchy use the unit ball?
:::
