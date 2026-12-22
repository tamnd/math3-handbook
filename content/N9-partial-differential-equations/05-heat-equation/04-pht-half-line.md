---
title: The half-line
---

## Reflection

A long rod lies along $x > 0$, and its end $x = 0$ is held at the temperature $0$. The start is $g(x)$ for $x > 0$. We have a formula for the whole line, and we use a trick to keep the end at $0$. Extend $g$ to the whole line as an odd function, with $g(-y) = -g(y)$. The solution on the line is then odd too, so it is $0$ at $x = 0$. For each hot drop at $y > 0$ there is a cold drop at $-y$, its reflection, and at $x = 0$ their effects cancel.

::: proposition prop:pht-half-line (A wall at a fixed temperature)
Let $g$ be bounded and measurable on $(0, \infty)$, and for $x \ge 0$ and $t > 0$ let
$$ u(x, t) = \int_0^\infty \big( K_t(x - y) - K_t(x + y) \big) g(y) \, dy . $$ {#eq:pht-half-line}
Then $u$ is continuous on $[0, \infty) \times (0, \infty)$ with $u(0, t) = 0$. It is smooth on $(0, \infty) \times (0, \infty)$ and solves $u_t = u_{xx}$ there. If $g$ is continuous at $x_0 > 0$, then $u(x, t) \to g(x_0)$ as $(x, t) \to (x_0, 0)$. For $g = 1$,
$$ u(x, t) = \operatorname{erf}\Big( \frac{x}{\sqrt{4t}} \Big) . $$ {#eq:pht-wall}
:::

::: proof
Let $\tilde g(y) = g(y)$ for $y > 0$, $\tilde g(y) = -g(-y)$ for $y < 0$ and $\tilde g(0) = 0$. Then $\tilde g$ is bounded and measurable, and
$$ (K_t * \tilde g)(x) = \int_0^\infty K_t(x - y) g(y) \, dy - \int_{-\infty}^0 K_t(x - y) g(-y) \, dy . $$
The substitution $y \to -y$ in the last integral gives @eq:pht-half-line. So $u$ is the restriction of the solution of @thm:pht-cauchy with the data $\tilde g$, and parts 1 and 2 of that theorem give the smoothness, the equation and the limit. For $x = 0$ the two kernels are equal, so $u(0, t) = 0$.

For $g = 1$ the integral is $\int_{-\infty}^x K_t(z) \, dz - \int_x^\infty K_t(z) \, dz$. Since $K_t$ is even, this is $\int_{-x}^x K_t(z) \, dz = \operatorname{erf}\big( \frac{x}{\sqrt{4t}} \big)$.
:::

The function @eq:pht-wall is a similarity solution with $\alpha = 0$. It depends on $\frac{x}{\sqrt t}$ only. By linearity, a body with the start $T_0$ whose wall is held at $T_1$ from $t = 0$ on has the temperature
$$ T_1 + (T_0 - T_1) \operatorname{erf}\Big( \frac{x}{\sqrt{4kt}} \Big) , $$ {#eq:pht-wall-general}
now with the diffusivity $k$. Its gradient at the wall is
$$ \frac{T_0 - T_1}{\sqrt{\pi k t}} , $$ {#eq:pht-wall-gradient}
since $\operatorname{erf}'(0) = \frac{2}{\sqrt\pi}$. For an insulated end, where $u_x(0, t) = 0$, one uses the even extension and the sum of the two kernels (@exr:pht-odd).

## The age of the Earth

In a mine the temperature rises with the depth. Heat flows out of the Earth, so the Earth cools. In 1862 William Thomson, later Lord Kelvin, turned this into a clock [@thomson1862]. He assumed that the Earth was once solid rock at the melting temperature everywhere, and that since then the surface has been cold.

::: example ex:pht-kelvin (Kelvin's age of the Earth)
Let the rock start at $T_0 = 3900 \, \mathrm{K}$ above the temperature of the surface, with the diffusivity $k = 1.2 \cdot 10^{-6} \, \mathrm{m^2/s}$. Near the surface the measured gradient is $G = 1 \, \mathrm{K}$ in $27.4 \, \mathrm{m}$. We treat the Earth as a half-space, because the cooling has not reached far, as we will see. By @eq:pht-wall-gradient, $G = T_0/\sqrt{\pi k t}$, so
$$ t = \frac{T_0^2}{\pi k G^2} = \frac{(3900 \cdot 27.4)^2}{\pi \cdot 1.2 \cdot 10^{-6}} \, \mathrm{s} = 3.03 \cdot 10^{15} \, \mathrm{s} , $$
which is $96$ million years. In this time the length $\sqrt{4kt}$ is $121 \, \mathrm{km}$, small against the radius $6371 \, \mathrm{km}$ of the Earth. So the half-space was a good approximation.

The Earth is about $4.5$ billion years old, nearly $50$ times older. The arithmetic is right, and the model is wrong. It leaves out two things. Radioactive elements in the rock produce heat, which is a source $f > 0$ in the equation, and nobody knew them in 1862. And the hot rock below is not at rest. Over millions of years it flows slowly and carries heat from below to the cold layer near the surface. So the gradient at the surface stays large for a much longer time. After $4.5$ billion years the model gives a gradient of only $5.3 \, \mathrm{K}$ per kilometer, in place of the measured $36.5$.
:::

## A cellar

The temperature of the surface goes up and down with the seasons. How far down does one feel this?

::: proposition prop:pht-cellar (A periodic surface temperature)
Let $B$ be a real number, let $\omega, k > 0$, and put $\beta = \sqrt{\frac{\omega}{2k}}$. The function
$$ u(x, t) = B e^{-\beta x} \cos(\omega t - \beta x) $$ {#eq:pht-cellar}
is bounded on $[0, \infty) \times \mathbb{R}$, solves $u_t = k u_{xx}$ and has the values $u(0, t) = B \cos \omega t$ at the surface.
:::

::: proof
Look for a solution $e^{i\omega t - \mu x}$ with a complex number $\mu$. The equation holds if and only if $i\omega = k\mu^2$. Since $(1 + i)^2 = 2i$, the root with a positive real part is $\mu = (1 + i)\beta$. The equation is linear with real coefficients, so the real part of $B e^{i\omega t - (1 + i)\beta x}$ is a solution too, and it is @eq:pht-cellar.
:::

At the depth $x$ the swing is smaller by the factor $e^{-\beta x}$, and it comes later by the time $\frac{\beta x}{\omega}$. Both are fixed by the same number $\beta x$.

::: example ex:pht-cellar (The yearly wave)
Let $k = 1.2 \cdot 10^{-6} \, \mathrm{m^2/s}$ again, and let $\frac{2\pi}{\omega}$ be one year. Then $\frac1\beta = \sqrt{\frac{2k}{\omega}} = 3.5 \, \mathrm{m}$. Every $3.5 \, \mathrm{m}$ the swing falls by the factor $e$.

Let the surface go $12 \, \mathrm{K}$ up and down around its mean. At the depth $\frac{\pi}{2\beta} = 5.5 \, \mathrm{m}$ the swing is $12 \, e^{-\pi/2} = 2.5 \, \mathrm{K}$, a quarter of a year late. At $\frac{\pi}{\beta} = 10.9 \, \mathrm{m}$ it is $0.5 \, \mathrm{K}$, and it is half a year late: the cellar is warmest in winter. For the daily wave $\frac1\beta$ is only $0.18 \, \mathrm{m}$, since it is proportional to the square root of the period. @fig:pht-cellar shows the yearly wave.
:::

::: figure fig:pht-cellar {fig=n9-pht-cellar width=0.95}
The yearly wave @eq:pht-cellar with $B = 1$ and $\frac1\beta = 3.5 \, \mathrm{m}$. (a) The temperature at the depths $0$, $3.5$ and $7$ meters over two years. (b) The temperature against the depth at the times $0$, $\frac14$, $\frac12$ and $\frac34$ of a year, where the surface has the values $1$, $0$, $-1$ and $0$, between the curves $\pm e^{-\beta x}$. The depth grows downward.
:::

Fourier treated this problem in his book of 1822 [@fourier1822]. The solution has no start, since it is defined for all times. Another start at $t = 0$ changes little in the end. A difference of at most $A$ in the start adds a solution with the surface at $0$. By @prop:pht-half-line there is one that is at most $A \operatorname{erf}\big( \frac{x}{\sqrt{4kt}} \big)$, and this tends to $0$.

::: check chk:pht-half-line
1. A thick wall at $20$ degrees is cooled at its surface to $0$ degrees from $t = 0$ on. Let $k = 10^{-6} \, \mathrm{m^2/s}$. What is the temperature at the depth $0.1 \, \mathrm{m}$ after $10^4$ seconds? Use $\operatorname{erf}(0.5) = 0.5205$.
2. Kelvin's age is proportional to a power of $T_0$. Which one? Which age follows from $T_0 = 1950 \, \mathrm{K}$?
3. For which period is the damping length $\frac1\beta$ equal to $35 \, \mathrm{m}$, with $k = 1.2 \cdot 10^{-6} \, \mathrm{m^2/s}$?
:::
