---
title: "Link: Brownian motion"
---

This section reads the heat kernel as a probability density.

## Two clocks {#sec:pht-p4-link link=P4}

Follow one particle of the ink. It is pushed by the molecules of the water in all directions, and nobody can predict its path. The model for the path is Brownian motion (@def:brown-brownian). P3 constructs it, and P4 studies its paths. For $n = 1$ the position $B_t$ of a Brownian motion that starts at $0$ has the normal distribution with the mean $0$ and the variance $t$ (@prop:brown-increments). So by @def:normal-law its density is
$$ \frac{1}{\sqrt{2\pi t}} \, e^{-x^2/(2t)} = K_{t/2}(x) . $$ {#eq:pht-brownian-density}
It is the heat kernel, but at the time $\frac t2$. The reason is a choice of units. In analysis the equation is $u_t = \Delta u$, and the mean square distance in one dimension is $2t$ (@prop:pht-kernel). In probability the variance is $t$, and the density $p$ of $B_t$ solves
$$ p_t = \tfrac12 \, p_{xx} . $$
The diffusivity there is $\frac12$. When you move a formula from one book to the other, look first at the clock.

The same holds in $\mathbb{R}^n$, where $B_t$ has $n$ independent coordinates, because the kernel is a product, $K_t(x) = \prod_i K_t(x_i)$ with the kernel in one dimension on the right side. The particle $x + \sqrt2 \, B_t$ has the density $y \mapsto K_t(x - y)$. So the solution @eq:pht-solution with bounded data is a mean over all paths,
$$ u(x, t) = \mathbb{E} \, g\big( x + \sqrt2 \, B_t \big) . $$ {#eq:pht-mean}

::: example ex:pht-brownian (Three facts, read twice)
The rule $K_s * K_t = K_{s+t}$ says that the independent increments of the path over two time intervals add up to the increment over both. The mean of $|x|^2$ under $K_t$ is $2nt$, which is $\mathbb{E}\, |\sqrt2 \, B_t|^2$. The maximum principle for bounded data, $\inf g \le u \le \sup g$, says that a mean lies between the bounds of the values.
:::

Albert Einstein derived the heat equation for the density of particles in 1905, from the independence of the pushes [@einstein1905]. He showed how the mean square distance gives the number of molecules in a mole.

::: check chk:pht-p4-link
1. What is the probability that a Brownian motion has $|B_1| \le 1$? Write it with $\operatorname{erf}$.
2. Write the solution of $u_t = \frac12 u_{xx}$ with bounded continuous data $g$ as a mean, and with the heat kernel.
3. Compute $\mathbb{E} \cos B_t$ with the help of @ex:pht-gaussian.
:::
