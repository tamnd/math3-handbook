---
title: Exercises
---

::: exercise exr:fub-disc {level=1}
Let $E$ be the closed unit disc in $\mathbb{R}^2$. Find the sections $E_x$ and $E^y$, and find $m_2(E)$ from @eq:fub-cavalieri.
:::

::: exercise exr:fub-xy-triangle {level=1}
Find $\int x y \, dm_2$ over the unit square and over the triangle $\{0 \le y \le x \le 1\}$, in both orders each time.
:::

::: exercise exr:fub-dirac-product {level=1}
Let $a \in X$ and $b \in Y$. Show that $\delta_a \otimes \delta_b = \delta_{(a, b)}$. For a σ-finite $\nu$ and measurable $f \ge 0$, show that $\int f \, d(\delta_a \otimes \nu) = \int f(a, y) \, d\nu(y)$.
:::

::: exercise exr:fub-rectangle-algebra {level=2}
Show that the finite disjoint unions of measurable rectangles form an algebra of subsets of $X \times Y$.
:::

::: exercise exr:fub-bad-cube {level=2}
Let $f(x, y) = \dfrac{x - y}{(x + y)^3}$ on $(0, 1]^2$. Show that the two iterated integrals are $\frac12$ and $-\frac12$. Which condition of Fubini's theorem fails?
:::

::: exercise exr:fub-power-log {level=2}
For $0 \le a < b$, show that $\displaystyle\int_0^1 \frac{x^b - x^a}{\ln x} \, dx = \ln \frac{1 + b}{1 + a}$. Write the integrand as an integral of $x^y$ over $y \in [a, b]$.
:::

::: exercise exr:fub-sinc {level=2}
Let $R > 0$. Apply Fubini's theorem to $e^{-xy} \sin x$ on $(0, R) \times (0, \infty)$ to show that
$$ \int_0^R \frac{\sin x}{x} \, dx = \frac{\pi}{2} - \int_0^\infty e^{-Ry} \, \frac{y \sin R + \cos R}{1 + y^2} \, dy . $$
Deduce that $\int_0^R \frac{\sin x}{x} \, dx \to \frac{\pi}{2}$ as $R \to \infty$. This is a second proof of @exr:mct-sinc-limit.
:::

::: exercise exr:fub-layer-exp {level=2}
Check the layer-cake formula @eq:fub-layer-cake for $f(x) = e^{-x}$ on $[0, \infty)$.
:::

::: exercise exr:fub-layer-powers {level=2}
Let $\mu$ be σ-finite, $f$ measurable and $0 < p < \infty$. Show that $\int |f|^p \, d\mu = \int_0^\infty p t^{p - 1} \lambda_f(t) \, dt$.
:::

::: exercise exr:fub-uniform-pair {level=2}
Let $X$ and $Y$ be independent and uniform on $[0, 1]$. Find $\mathbb{E}[|X - Y|]$ with @thm:fub-tonelli, and find the density of $X + Y$ with @def:fub-convolution.
:::

::: exercise exr:fub-graph-null {level=2}
Let $f : \mathbb{R} \to \mathbb{R}$ be Borel measurable. Show that its graph $\{(x, f(x)) : x \in \mathbb{R}\}$ is a Borel set with $m_2$-measure $0$.
:::

::: exercise exr:fub-complete-proof {level=3}
Prove @thm:fub-complete in two steps.

1. Let $E$ be $\lambda$-null. Show that $E_x$ is $\nu$-measurable with $\nu(E_x) = 0$ for almost every $x$.
2. Let $f$ be $\lambda$-measurable. Use a function $g$ that is $\mathcal{A} \otimes \mathcal{B}$-measurable with $f = g$ outside a $\lambda$-null set, and finish the proof.
:::

::: exercise exr:fub-lebesgue-completion {level=3}
Show that Lebesgue measure $m_2$ on the Lebesgue sets of $\mathbb{R}^2$ is the completion of $m \otimes m$ on $\mathcal{L} \otimes \mathcal{L}$.
:::

::: exercise exr:fub-parts {level=3}
Let $F$ and $G$ be increasing and continuous from the right, with the measures $\mu_F$ and $\mu_G$ (@def:omeas-stieltjes), and let $a < b$. Write $F(y-)$ for the limit from the left. Show that
$$ \int_{(a, b]} G \, d\mu_F + \int_{(a, b]} F(y-) \, d\mu_G(y) = F(b) G(b) - F(a) G(a) . $$
Compute the square $(a, b]^2$ for $\mu_F \otimes \mu_G$ in two parts, cut by the diagonal. Check the formula for $F = G = \mathbf{1}_{[0, \infty)}$, $a = -1$ and $b = 1$.
:::

::: exercise exr:fub-normal {level=3}
Fix a base $b \ge 2$. Show that the base-$b$ digits of $x \in [0, 1)$ are independent and uniform on $\{0, \dots, b - 1\}$ under $m$. Then show that for almost every $x$, each block $w$ of $j$ digits appears among the first $n$ places with the frequency tending to $b^{-j}$. Split the places into $j$ classes by their remainder mod $j$, so that the blocks in one class do not overlap.
:::

::: exercise exr:fub-fubini-1907 {level=4 source=fubini1907}
Fubini's note [@fubini1907] proves that a double Lebesgue integral is equal to the iterated integrals. Let $f$ be Lebesgue integrable on $Q = [0, 1]^2$.

1. Use @thm:fub-complete to show that $\int_Q f \, dm_2 = \int_0^1 \big( \int_0^1 f(x, y) \, dy \big) dx$, where the inner integral exists for almost every $x$.
2. Let $V \subseteq [0, 1]$ be a Vitali set, and $f = \mathbf{1}_{\{1/2\} \times V}$. Show that $f$ is Lebesgue integrable on $Q$, but $f_{1/2}$ is not Lebesgue measurable. So "almost every $x$" cannot be "every $x$".
:::

::: exercise exr:fub-tonelli-1909 {level=4 source=tonelli1909}
Tonelli's paper [@tonelli1909] showed that for a function $f \ge 0$ no condition of integrability is needed. Use this to prove: if $\mu$ and $\nu$ are σ-finite, $f$ is measurable on $X \times Y$ and $\int_X \big(\int_Y |f(x, y)| \, d\nu\big) d\mu < \infty$, then $f$ is integrable and @eq:fub-fubini holds. Apply it to $f(x, y) = \frac{e^{-y} \sin(xy)}{1 + x^2}$ on $(0, \infty)^2$, and find $\int f$.
:::

::: exercise exr:fub-compute {level=2 compute=true}
With the package of @alg:fub-digits, make $10\,000$ samples of $U_0, \dots, U_3$ from $b = 30$ digits each, and put $X_i = -\ln(1 - U_i)$.

1. Find the mean of each $X_i$ and the mean of $X_0 X_1$. What should they be?
2. Plot the running means of $X_0$, as in @fig:fub-strong-law.
:::

::: exercise exr:fub-lean {level=2 lean=true}
In Lean with Mathlib, let `μ` and `ν` be s-finite measures and `f : α → β → ℝ≥0∞` with `Measurable (Function.uncurry f)`. Prove `∫⁻ x, ∫⁻ y, f x y ∂ν ∂μ = ∫⁻ y, ∫⁻ x, f x y ∂μ ∂ν` with `MeasureTheory.lintegral_lintegral_swap`.
:::
