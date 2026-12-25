---
title: Heat loses energy
---

For heat we use $\frac12 \int u^2 \, dx$. It is not the heat content, which is $\int u \, dx$. With Poincaré's inequality it gives a rate.

::: proposition prop:pne-heat-decay (Decay and smoothing) {lean="none: needs the energy identity for the heat equation on a bounded domain with the Poincare inequality, which Mathlib does not have"}
Let $U$ be bounded with a smooth boundary, and let $\lambda_1$ be its first Dirichlet eigenvalue. Let $u$ be continuous on $\bar U \times [0, T]$ and of class $C^2$ on $\bar U \times (0, T]$, with $u_t = \Delta u$ in $U \times (0, T]$, $u = 0$ on $\partial U \times [0, T]$ and $u = g$ at $t = 0$. Then for $0 < t \le T$
$$ \lVert u(\cdot, t) \rVert \le e^{-\lambda_1 t} \lVert g \rVert , \qquad \int_U |\nabla u(x, t)|^2 \, dx \le \frac{\lVert g \rVert^2}{2t} . $$ {#eq:pne-heat-bounds}
:::

So $\lVert u \rVert^2$ falls at least with the rate $2\lambda_1$. In particular $g = 0$ gives $u = 0$: two solutions of this class with the same source, boundary values and start are equal. The maximum principle proves this for more functions (@cor:pht-uniqueness-bounded), but it says nothing about rates or gradients. @exr:pne-heat-decay asks for the proof, and here is the idea. Let $y(t) = \lVert u(\cdot, t) \rVert^2$ and $D(t) = D(u(\cdot, t))$. By @eq:pne-heat-energy and Poincaré's inequality in the sharp form $D(v) \ge \lambda_1 \lVert v \rVert^2$ (@thm:psv-eigenfunctions), $y' = -2D \le -2\lambda_1 y$ for $t > 0$. At $t = 0$ the derivative need not exist, because $g$ may be only continuous. So one works on $[\varepsilon, t]$ and lets $\varepsilon \to 0$, which needs only that $y$ is continuous. For the second bound @eq:pne-by-ut shows that $D$ does not increase, and
$$ y(\varepsilon) - y(t) = 2 \int_\varepsilon^t D(s) \, ds \ge 2 (t - \varepsilon) D(t) . $$ {#eq:pne-heat-balance}

The right side of the second bound contains no derivative of $g$. A rough start with the energy $\lVert g \rVert^2$ has a gradient in $L^2(U)$ at each later time, and the bound says how large it can be. With the series of eigenfunctions @prop:psv-heat-general has the better constant $\frac{1}{2et}$. The proof by energy loses the factor $e$, but it needs no eigenfunctions.

::: example ex:pne-rod (The rod of length one)
For $U = (0, 1)$ we have $\lambda_1 = \pi^2$, so $\lVert u \rVert^2$ falls with the rate $2\pi^2 = 19.74$. Take $g(x) = 4x(1 - x)$ as in @ex:psv-ice. Then $\lVert g \rVert^2 = 16 \int_0^1 x^2 (1 - x)^2 \, dx = \frac{8}{15}$. At $t = 0.1$ the bounds are $\lVert u \rVert^2 \le \frac{8}{15} e^{-0.2\pi^2} = 0.0741$ and $\int_0^1 u_x^2 \, dx \le \frac{8}{15} \cdot 5 = 2.67$. In the series only the first term counts: $\lVert u \rVert^2 = \frac12 \big( \frac{32}{\pi^3} \big)^2 e^{-0.2\pi^2} = 0.0740$, and $\int_0^1 u_x^2 \, dx = \pi^2 \cdot 0.0740 = 0.730$. The first bound is almost sharp, since $g$ is almost a multiple of $\sin \pi x$. The second one is safe by a factor of $3.7$.
:::

With insulated walls, $\partial_\nu u = 0$, the mean value of $u$ is constant. So the energy falls to $0$ only if this mean is $0$ (@exr:pne-insulated).

::: check chk:pne-heat
1. A cube with the side $a$ has its surface at $0$. What is the rate of $\lVert u \rVert^2$? How does it change if $a$ is doubled?
2. Let $u_t = \Delta u + 3u$ on $U$ with $u = 0$ on $\partial U$. For which $\lambda_1$ does the energy method prove $u \to 0$ in $L^2(U)$?
3. In @eq:pne-heat-balance, where is it used that $D$ does not increase?
:::
