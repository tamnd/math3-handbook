---
title: Tonelli's theorem
---

The volume under a surface can be found by slices in either direction. @fig:fub-tonelli shows the solid under $f(x, y) = \frac12 + x^2 y$ over the unit square. The slice at a fixed $x$ has the area
$$ A(x) = \int_0^1 \Big(\frac12 + x^2 y\Big) \, dy = \frac12 + \frac{x^2}{2} , $$
and the slice at a fixed $y$ has the area $B(y) = \frac12 + \frac{y}{3}$. Both integrate to the volume: $\int_0^1 A = \frac12 + \frac16 = \frac23$ and $\int_0^1 B = \frac12 + \frac16 = \frac23$.

::: figure fig:fub-tonelli {fig=n6-fub-tonelli width=0.95}
The solid under $z = \frac12 + x^2 y$ over the unit square. Left: slices at fixed $x$, with the areas $A(x) = \frac12 + \frac{x^2}{2}$. Right: slices at fixed $y$, with the areas $B(y) = \frac12 + \frac{y}{3}$. Both $\int_0^1 A$ and $\int_0^1 B$ are the volume $\frac23$.
:::

For a function $f \ge 0$ and σ-finite measures the order never matters, and no condition of integrability is needed.

::: theorem thm:fub-tonelli (Tonelli's theorem)
Let $\mu$ and $\nu$ be σ-finite, and let $f : X \times Y \to [0, \infty]$ be $\mathcal{A} \otimes \mathcal{B}$-measurable. Then $x \mapsto \int_Y f_x \, d\nu$ is $\mathcal{A}$-measurable, $y \mapsto \int_X f^y \, d\mu$ is $\mathcal{B}$-measurable, and in $[0, \infty]$
$$ \int_{X \times Y} f \, d(\mu \otimes \nu) = \int_X \Big( \int_Y f(x, y) \, d\nu(y) \Big) d\mu(x) = \int_Y \Big( \int_X f(x, y) \, d\mu(x) \Big) d\nu(y) . $$ {#eq:fub-tonelli}
:::

::: proof
For $f = \mathbf{1}_E$ the inner integrals are $\nu(E_x)$ and $\mu(E^y)$, and @eq:fub-tonelli is @thm:fub-product-measure. Both sides of @eq:fub-tonelli are additive in $f$ and respect multiplication by constants $c \ge 0$ (@thm:lint-additive and the rules after @def:lint-nonnegative), so it holds for simple functions $f \ge 0$. For a general $f$, take simple $\varphi_n \ge 0$ that increase to $f$ (@thm:mfn-simple-approx). For each $x$, $\int \varphi_n(x, y) \, d\nu(y)$ increases to $\int f(x, y) \, d\nu(y)$ by @thm:mct-monotone, so the limit is measurable in $x$ (@thm:mfn-limits). Use @thm:mct-monotone again on the outer integral and on the left side of @eq:fub-tonelli. The other order is the same.
:::

For counting measures on $\mathbb{N}$, Tonelli's theorem says that a double series of terms $a_{mn} \ge 0$ can be summed by rows or by columns, with the same result in $[0, \infty]$. The Go tests of @sec:fub-counterexamples check this with $a_{mn} = 2^{-m} 3^{-n}$.

::: example ex:fub-frullani
For $0 < a < b$,
$$ \int_0^\infty \frac{e^{-ax} - e^{-bx}}{x} \, dx = \ln \frac{b}{a} . $$
The integrand has no elementary antiderivative in $x$, but it is an integral in a second variable: $\frac{e^{-ax} - e^{-bx}}{x} = \int_a^b e^{-xy} \, dy$. The function $e^{-xy}$ is continuous and positive on $(0, \infty) \times [a, b]$, so Tonelli's theorem changes the order:
$$ \int_0^\infty \int_a^b e^{-xy} \, dy \, dx = \int_a^b \int_0^\infty e^{-xy} \, dx \, dy = \int_a^b \frac{dy}{y} = \ln \frac{b}{a} . $$
For $a = 1$ and $b = 2$ the value is $\ln 2 \approx 0.6931$.
:::

::: check chk:fub-tonelli
1. Find $\int_0^1 \int_0^1 (x + y)^2 \, dx \, dy$ in both orders.
2. Use Tonelli's theorem to show that $\int_0^1 \int_0^1 \frac{dx \, dy}{(x + y)^{3/2}}$ is finite.
3. Why does the proof of @thm:fub-tonelli need $f \ge 0$?
:::
