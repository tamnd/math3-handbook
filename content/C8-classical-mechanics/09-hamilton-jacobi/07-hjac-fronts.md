---
title: Wave fronts and rays
---

Optics describes light by rays or by wave fronts. The Hamilton-Jacobi equation gives mechanics the same two pictures [@arnold1989, §46].

## Motions as rays

Let $H = \frac12\lvert p \rvert^2 + U(q)$ be the Hamiltonian function of a natural system. Here $\langle v, w \rangle$ is the [[riemannian-metric|Riemannian metric]] for which $\frac12\langle v, v \rangle$ is the kinetic energy, called $g$ in Chapter 3, and $\lvert p \rvert$ is the length of a covector in it. Let $\operatorname{grad}$ be its gradient (@def:tlie-gradient). Then the velocity that belongs to $p = dS$ is $\operatorname{grad}S$.

::: proposition prop:hjac-fronts (Fronts and rays) {lean="none: math3-lean proves this for a set that is an open set of a vector space, not yet for an open set of every manifold"}
Let $S$ be a smooth solution of $\frac12\lvert dS \rvert^2 + U = E$ on an open set $V$ with $U < E$.

1. Each solution of $q' = \operatorname{grad}S(q)$ is a motion with the energy $E$, and its momentum is $dS$. We call these motions the rays of $S$.
2. The levels of $S$, the fronts, are hypersurfaces. The rays cross them at right angles in the metric $\langle\cdot, \cdot\rangle$.
3. Let $g_E$ be the Jacobi metric (@def:varp-jacobi-metric). Every curve in $V$ from $q_0$ to $q_1$ has a $g_E$-length of at least $S(q_1) - S(q_0)$. A regular curve has exactly this length if and only if it is a ray, up to its parameter.
:::

::: proof
1. In coordinates $p_i(t) = \partial_iS(q(t))$ and $q'^j = \partial H/\partial p_j$. Differentiate $H(q, dS(q)) = E$ in $q^i$:
$$ \frac{\partial H}{\partial q^i} + \sum_j\frac{\partial H}{\partial p_j}\,\partial_i\partial_jS = 0 , \qquad \text{so} \qquad p_i' = \sum_j\partial_i\partial_jS\;q'^j = -\frac{\partial H}{\partial q^i} . $$
2. We have $\lvert\operatorname{grad}S\rvert^2 = 2(E - U) > 0$, so $dS \ne 0$, and the levels are hypersurfaces. If $v$ is tangent to a level, then $\langle\operatorname{grad}S, v\rangle = dS(v) = 0$.
3. For each tangent vector $v$ the Cauchy-Schwarz inequality gives
$$ dS(v) = \langle\operatorname{grad}S, v\rangle \le \sqrt{2(E - U)}\,\lvert v \rvert = \lvert v \rvert_{g_E} . $$ {#eq:hjac-calibration}
Integrate along the curve. For $v \ne 0$ equality holds exactly when $v$ is a positive multiple of $\operatorname{grad}S$.
:::

Part 3 is the link with Maupertuis. By @thm:varp-jacobi-metric the motions of the energy $E$ are stationary for the $g_E$-length, the reduced action. Here a ray is even the shortest curve in $V$ between its ends. This needs one smooth $S$ on all of $V$. Where rays cross, there is no such $S$, and a motion need not be shortest.

::: pitfall pit:hjac-normal (Normal in which metric?)
The momentum $dS$ is a covector, and the velocity is a vector. For a point in space with one mass they have the same direction, and the rays are normal to the fronts in the usual sense. For $H = \frac12(p_1^2 + \frac14p_2^2)$, two bodies on a line with the masses $1$ and $4$, take $S = q^1 + 2q^2$. The fronts are the lines $q^1 + 2q^2 = \text{const}$, with the normal $(1, 2)$ in the plane of $q^1$, $q^2$. But the velocity is $(1, \frac12)$.
:::

## Huygens's principle

How do we find the front $S = s + \delta$ from the front $S = s$? Take a point $q_0$ of the first front. By part 3, every point at the $g_E$-distance less than $\delta$ from $q_0$, along curves in $V$, has $S < s + \delta$. The ray from $q_0$ reaches the new front at the distance exactly $\delta$. So the small sphere of radius $\delta$ about $q_0$ touches the new front at the end of this ray and does not cross it.

This is Huygens's principle for a motion of fixed energy: the new front is the envelope of the spheres about the points of the old front. This needs a small $\delta$ and a compact piece of the old front, so that all of it stays inside $V$. In the metric $\langle\cdot, \cdot\rangle$ the radius of the spheres is about $\delta/\sqrt{2(E - U)}$ and changes from place to place. @fig:hjac-fronts shows them in a uniform field.

::: figure fig:hjac-fronts {fig=c8-hjac-fronts width=0.8}
Huygens's construction for a unit mass in $U = y$ with $E = 1$. From points of the front $S = 0$ (lower black curve) start the curves of the $g_E$-distance $0.3$. They touch the front $S = 0.3$ (accent). Higher up the body is slower, and the curves are larger.
:::

The function $S - Et$ solves the equation with time, and its levels move. A level passes from one front to the next in the time $\delta/E$ if $E > 0$. So the levels move with the speed $E/\sqrt{2(E - U)}$, fast where the body is slow.

::: check chk:hjac-fronts
1. Find the fronts and the rays of $S = \sqrt{2E}\,\lvert q \rvert$ for a free unit mass in the plane without $0$.
2. Let $E = 1$ and $U = y$ for a unit mass in the plane. What is the usual radius of a small $g_E$-circle with the $g_E$-radius $0.1$ about $(0, 0)$ and about $(0, \frac12)$, to first order?
3. The great circles on a sphere from the north pole are the rays of $S =$ distance from the pole. On which set $V$ is $S$ smooth, and what does part 3 of @prop:hjac-fronts say there?
:::
