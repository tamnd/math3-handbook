---
title: Two dimensions, and maps into spheres
---

## No singular set in the plane

All examples of this chapter have $n \ge 3$. This must be so.

::: corollary cor:esy-plane (Systems in the plane)
Let $n = 2$ and let $U \subset \mathbb{R}^2$ be open.
1. Let $A$ be measurable on $U$ with the Legendre condition and the constants $a_0$, $a_1$, and let $u \in H^1(U; \mathbb{R}^N)$ be a weak solution of $\operatorname{div}(A \nabla u) = 0$. Then $u$ is Hölder continuous on compact subsets of $U$ with the exponent $1 - \frac2p$, where $p > 2$ is the number in @lem:esy-meyers. It depends only on $N$, $a_0$ and $a_1$.
2. In @thm:esy-partial the singular set is empty for $n = 2$.
:::

::: proof
*Part 1.* By @lem:esy-meyers $\nabla u \in L^p$ on the ball $B_{R/2}(x_0)$ if $B_R(x_0) \subset U$. Now use @thm:esm-embedding for $p > n = 2$.

*Part 2.* For $n = 2$ we have $E(x, r) = \int_{B_r(x)} |\nabla u|^2 \, dy$, and this goes to $0$ as $r \to 0$ at each point.
:::

So in the plane the coupling of the equations does no harm. In part 1 the coefficients can be anything, and so they can also be $A(x, u(x))$ with a function $A(x, z)$ that is only bounded. In higher dimensions the gain from @lem:ecz-gehring is too small to reach $p > n$. For the field of De Giorgi with $n = 3$ we have $\nabla u \in L^p$ exactly for $p < \frac{3}{\gamma} = 2.64$.

## Maps into a sphere

The hedgehog has a second life. In a liquid crystal thin molecules point in a direction $u(x)$ at each point $x$ of a body. In the simplest model the energy is $\int_U |\nabla u|^2 \, dx$, as for harmonic functions. But the values are bound to the unit sphere: $|u(x)| = 1$.

To find the equation, take $\varphi \in C_c^\infty(U; \mathbb{R}^N)$ and compare $u$ with $u_t = \frac{u + t\varphi}{|u + t\varphi|}$. If the derivative of the energy at $t = 0$ is $0$ for all $\varphi$, then $u$ is a *weakly harmonic map* into the sphere, and
$$ \int_U \nabla u : \nabla \varphi \, dx = \int_U |\nabla u|^2 \, u \cdot \varphi \, dx , \qquad \text{in short} \quad -\Delta u = |\nabla u|^2 \, u , \quad |u| = 1 . $$ {#eq:esy-harmonic-map}
@exr:esy-harmonic-map derives this equation and shows that $\frac{x}{|x|}$ solves it on the ball of $\mathbb{R}^3$.

The left side is as simple as possible. The right side is quadratic in $\nabla u$, and for $u \in H^1$ it is only in $L^1$. So @thm:esy-partial says nothing here. In fact there is no such theorem for all weak solutions: Rivière found weakly harmonic maps from the ball of $\mathbb{R}^3$ to the sphere that are discontinuous at every point [@riviere1995]. A theorem needs more than the equation. It needs that $u$ has the least energy.

::: remark rem:esy-schoen-uhlenbeck (The theorem of Schoen and Uhlenbeck)
Let $u \in H^1(U; \mathbb{R}^N)$ with $|u| = 1$ minimize the energy: $\int_U |\nabla u|^2 \, dx \le \int_U |\nabla v|^2 \, dx$ for all $v \in H^1(U; \mathbb{R}^N)$ with $|v| = 1$ and $v = u$ outside of a compact subset of $U$. Then $u$ is smooth outside of a closed set $S$ of the [[hausdorff-dimension|Hausdorff dimension]] at most $n - 3$. For $n = 3$ the points of $S$ are isolated, and for $n = 2$ the set is empty. Schoen and Uhlenbeck proved this in 1982, for all compact target manifolds [@schoenuhlenbeck1982].
:::

The first step is as in @lem:esy-small-energy: small scaled energy implies regularity. The gain of one dimension comes from a formula for minimizers. With $E(x, r)$ from @eq:esy-scaled-energy the function $r \mapsto E(x, r)$ is *increasing*. So the density has a limit at every point, and if we magnify $u$ near a singular point, we get a map that is constant along rays. Such maps can be studied one dimension lower, and this is the way to the number $3$.

The number is the best possible. Brezis, Coron and Lieb proved that $\frac{x}{|x|}$ has the least energy of all maps from the ball of $\mathbb{R}^3$ to the unit sphere with the boundary values $x$ [@breziscoronlieb1986]. Lin found a short proof [@lin1987]. A crystal that must point outward at the wall cannot avoid the singular point, and its cheapest state is the hedgehog. For $n > 3$ the map $\frac{(x_1, x_2, x_3)}{|(x_1, x_2, x_3)|}$ is singular on a set of dimension $n - 3$.

::: figure fig:esy-dimensions {fig=n11-esy-dimensions width=0.8}
Bounds for the dimension of the singular set, for $n = 2, \dots, 7$. The hollow points are at $n - 2$: for systems as in @thm:esy-partial the measure $\mathcal{H}^{n-2}(S)$ is $0$. The filled points are at $n - 3$: for maps into a sphere that minimize the energy the dimension is at most $n - 3$, and examples reach it. For $n = 2$ there are no singular points in both cases.
:::

::: check chk:esy-plane
1. Which exponent does De Giorgi's system have for $n = 2$? Compare with part 1 of @cor:esy-plane.
2. Let $u = (\cos v, \sin v)$ with a real function $v$. Show that @eq:esy-harmonic-map for $u$ means $\Delta v = 0$.
3. Is $E(0, r)$ increasing for De Giorgi's field? Is this a contradiction to the formula for harmonic maps?
4. Why is $\frac{x}{|x|}$ not a weakly harmonic map of finite energy for $n = 2$?
:::
