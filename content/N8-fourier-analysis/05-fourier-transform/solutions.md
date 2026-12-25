---
title: Solutions
---

## Check yourself

::: answer chk:ftr-examples
1. $\int_0^1 e^{-2\pi i x \xi} \, dx = \frac{1 - e^{-2\pi i \xi}}{2\pi i \xi} = e^{-\pi i \xi} \, \frac{\sin \pi \xi}{\pi \xi}$, with the value $1$ at $\xi = 0$, the length of $[0, 1]$.
2. @prop:res-gaussian-fourier gives $\int e^{-x^2} e^{i\eta x} \, dx = \sqrt\pi \, e^{-\eta^2/4}$. With $\eta = -2\pi\xi$ the transform is $\sqrt\pi \, e^{-\pi^2 \xi^2}$. At $0$ it is $\sqrt\pi = \int e^{-x^2} \, dx$.
3. For odd $n$ the factor is $1 + e^{-2} = 1.1353$. The points are the curve times $0.8647$ at even $n$ and times $1.1353$ at odd $n$, so they lie below and above it in turn.
:::

::: answer chk:ftr-l1
1. $\mathbf{1}_{[0,1]}(x) = \chi(x - \frac12)$, so the transform is $e^{-\pi i \xi} \frac{\sin \pi \xi}{\pi \xi}$.
2. $e^{-|x|} \cos 2\pi x = \frac12 (e^{2\pi i x} + e^{-2\pi i x}) e^{-|x|}$ has the transform $\frac{1}{1 + 4\pi^2 (\xi - 1)^2} + \frac{1}{1 + 4\pi^2 (\xi + 1)^2}$.
3. The swap matrix $A$ is orthogonal and symmetric, so part 3 of @prop:ftr-rules gives $\hat f(\xi_1, \xi_2) = \hat f(\xi_2, \xi_1)$.
:::

::: answer chk:ftr-convolution
1. The convolution is $\Lambda(x) = \max(1 - |x|, 0)$, the length of an overlap of two intervals. Its transform is $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$.
2. Part 2, used twice, gives $\hat f\,''(0) = -4\pi^2 \int x^2 f$. Since $\frac{2}{1 + 4\pi^2 \xi^2} = 2 - 8\pi^2 \xi^2 + \cdots$, $\hat f\,''(0) = -16\pi^2$, and $\int x^2 e^{-|x|} \, dx = 4$.
3. The box is not continuous, so it is not $C^1$ and has no integrable derivative. Its transform decays only like $\frac{1}{\pi|\xi|}$.
:::

::: answer chk:ftr-gaussian
1. $e^{-\pi y^2/4}$ is $e^{-\pi \delta y^2}$ with $\delta = \frac14$, with the transform $2 e^{-4\pi \xi^2}$. The translation by $1$ multiplies it by $e^{-2\pi i \xi}$, so the transform is $2 e^{-2\pi i \xi} e^{-4\pi \xi^2}$.
2. $M_2 = \frac{1}{2\pi} M_0 = \frac{1}{2\pi}$ and $M_4 = \frac{3}{2\pi} M_2 = \frac{3}{4\pi^2}$. The formula gives $\frac{2!}{1! \cdot 4\pi}$ and $\frac{4!}{2! \cdot 16\pi^2}$, the same values.
3. $A = \operatorname{diag}(1, 4)$ with $\sqrt{\det A} = 2$, so the transform is $\frac12 e^{-\pi (\xi_1^2 + \xi_2^2/4)}$.
:::

::: answer chk:ftr-schwartz
1. Yes: it is a polynomial times the Gaussian. No: the $k$-th derivative of $\sin(e^{x^2})$ contains $(2x)^k e^{k x^2} \sin^{(k)}(e^{x^2})$, and for $k = 4 > \pi$ the product with $e^{-\pi x^2}$ is unbounded.
2. The maximum of $x e^{-\pi x^2}$ is at $x = (2\pi)^{-1/2}$, with the value $(2\pi)^{-1/2} e^{-1/2} = 0.24197$.
3. Take $\alpha = (1, 0)$ and $\beta = (0, 1)$. The constant is $\frac{-2\pi i}{2\pi i} = -1$, and $g = \partial_1 (x_2 f) = x_2 \, \partial_1 f$. So $\xi_1 \, \partial_2 \hat f = -\widehat{x_2 \, \partial_1 f}$.
:::

::: answer chk:ftr-inversion
1. Both sides are $\int e^{-2\pi y^2} \, dy = \frac{1}{\sqrt2}$.
2. $\check g(x) = \int e^{-\pi \xi^2} e^{2\pi i (x + 1) \xi} \, d\xi = e^{-\pi (x + 1)^2}$.
3. $f(x) = \frac{1}{\pi (1 + x^2)}$, by the Cauchy row of @ex:ftr-four. Any other such $f$ agrees with it almost everywhere, by @cor:ftr-injective.
:::

::: answer chk:ftr-table
1. $\frac{1}{a^2 + x^2} = \frac{\pi}{a^2} \, C(\frac{x}{a})$ with $C(x) = \frac{1}{\pi(1 + x^2)}$. Part 3 of @prop:ftr-rules gives the transform $\frac{\pi}{a} e^{-2\pi a |\xi|}$.
2. It is the real part of $\int \hat \Lambda(\xi) e^{2\pi i \xi / 2} \, d\xi = \Lambda(\frac12) = \frac12$.
3. The first term of the series is $\frac{(z/2)^{3/2}}{\Gamma(5/2)}$ with $\Gamma(\frac52) = \frac{3\sqrt\pi}{4}$. So the transform at $0$ is $\frac{\pi^{3/2}}{\Gamma(5/2)} = \frac{4\pi}{3}$.
:::

::: answer chk:ftr-link-p3
1. $\varphi(t) = \hat\chi(-\frac{t}{2\pi}) = \frac{\sin(t/2)}{t/2}$.
2. A law need not have a density, for example a point mass or the Cantor law. @cor:ftr-injective is about functions in $L^1$, so it covers only laws with densities.
3. $\hat f(\xi) = \int_0^\infty e^{-(1 + 2\pi i \xi) x} \, dx = \frac{1}{1 + 2\pi i \xi}$, and $\varphi(t) = \frac{1}{1 - it}$. Then $|\varphi(t)| = (1 + t^2)^{-1/2}$, which is not integrable. It cannot be, since the density jumps at $0$ and @prop:chf-density would make it continuous.
:::

## Solutions

::: solution exr:ftr-exp-scaled
Directly, $\int e^{-a|x|} e^{-2\pi i x \xi} \, dx = 2 \operatorname{Re} \int_0^\infty e^{-(a + 2\pi i \xi) x} \, dx = 2 \operatorname{Re} \frac{1}{a + 2\pi i \xi} = \frac{2a}{a^2 + 4\pi^2 \xi^2}$. By part 3 of @prop:ftr-rules with $\delta = a$, the transform is $\frac1a \cdot \frac{2}{1 + 4\pi^2 \xi^2 / a^2}$, the same function. At $\xi = 0$ it is $\frac2a = \int e^{-a|x|} \, dx$.
:::

::: solution exr:ftr-gaussian-scaled
Part 2 of @thm:ftr-gaussian with $\delta = a$ gives $a^{-1/2} e^{-\pi \xi^2 / a}$. With $a = \frac{1}{2\pi}$, $e^{-x^2/2}$ has the transform $\sqrt{2\pi} \, e^{-2\pi^2 \xi^2}$. The transform equals the function exactly when $a^{-1/2} = 1$ and $\frac1a = a$, that is, $a = 1$.
:::

::: solution exr:ftr-interval
$\int_a^b e^{-2\pi i x \xi} \, dx = \frac{e^{-2\pi i a \xi} - e^{-2\pi i b \xi}}{2\pi i \xi} = e^{-\pi i (a + b) \xi} \, \frac{\sin \pi (b - a) \xi}{\pi \xi}$. With $c = \frac{a + b}{2}$ and $\ell = b - a$, $\mathbf{1}_{[a,b]}(x) = \chi(\frac{x - c}{\ell})$ up to the two end points. Parts 3 and 1 of @prop:ftr-rules give $\ell \, \hat\chi(\ell \xi) \, e^{-2\pi i c \xi}$, the same function. Since $|\sin t| \le |t|$ the modulus is at most $\ell$, and it is at most $\frac{1}{\pi |\xi|}$, which tends to $0$.
:::

::: solution exr:ftr-modulated
$\cos 2\pi a x = \frac12 (e^{2\pi i a x} + e^{-2\pi i a x})$, so the transform is $\frac12 \big( e^{-\pi (\xi - a)^2} + e^{-\pi (\xi + a)^2} \big)$. For $a = 2$ it has two bumps of height close to $\frac12$ centered at $\pm 2$, with little mass near $0$. The oscillation of frequency $a$ moves the mass of the transform to $\pm a$.
:::

::: solution exr:ftr-triangle
1. $\Lambda$ is even, so $\hat \Lambda(\xi) = 2 \int_0^1 (1 - x) \cos kx \, dx$ with $k = 2\pi\xi$. Integration by parts gives $\int_0^1 (1 - x) \cos kx \, dx = \frac{1 - \cos k}{k^2}$. So $\hat\Lambda(\xi) = \frac{2 (1 - \cos 2\pi\xi)}{4\pi^2 \xi^2} = \frac{\sin^2 \pi \xi}{\pi^2 \xi^2}$, as in Section 5.7.
2. By @thm:ftr-convolution, $\Lambda * \Lambda$ has the transform $\hat\Lambda^2$, which is integrable. $\Lambda * \Lambda$ is continuous, so part 2 of @thm:ftr-inversion at $0$ gives $\int \hat\Lambda^2 = (\Lambda * \Lambda)(0) = \int \Lambda(y) \Lambda(-y) \, dy = 2 \int_0^1 (1 - x)^2 \, dx = \frac23$.
:::

::: solution exr:ftr-derivative-gaussian
1. Part 2 of @prop:ftr-derivative gives $\hat g\,' = \widehat{-2\pi i x g}$. Since $\hat g\,'(\xi) = -2\pi \xi e^{-\pi\xi^2}$, $\widehat{xg}(\xi) = \frac{-2\pi\xi}{-2\pi i} e^{-\pi\xi^2} = -i\xi e^{-\pi\xi^2}$.
2. Applying part 2 twice, $\hat g\,'' = \widehat{(-2\pi i x)^2 g} = -4\pi^2 \widehat{x^2 g}$. Since $\hat g\,''(\xi) = (4\pi^2 \xi^2 - 2\pi) e^{-\pi\xi^2}$, $\widehat{x^2 g}(\xi) = (\frac{1}{2\pi} - \xi^2) e^{-\pi\xi^2}$.
3. $\hat h(\xi) = (\frac{1}{2\pi} - \xi^2 - \frac{1}{4\pi}) e^{-\pi\xi^2} = -(\xi^2 - \frac{1}{4\pi}) e^{-\pi\xi^2} = -h(\xi)$. Part 1 says that $\widehat{xg}$ is $-i$ times the function $\xi \mapsto \xi g(\xi)$. These are the eigenvalues $-1$ and $-i$ of Chapter 6.
:::

::: solution exr:ftr-slow-decay
1. Near $0$, $x^{a-1}$ is integrable since $a > 0$, and $e^{-x}$ makes the tail integrable. For real $s > 0$, the substitution $y = sx$ gives $\int_0^\infty x^{a-1} e^{-sx} \, dx = \Gamma(a) s^{-a}$. Both sides are holomorphic on $\operatorname{Re} s > 0$: the left side by differentiation under the integral, dominated on $\operatorname{Re} s \ge \sigma > 0$ by $x^{a-1}(1 + x) e^{-\sigma x}$. By the identity theorem they agree there. Put $s = 1 + 2\pi i \xi$.
2. $|\hat f_a(\xi)| = \Gamma(a) (1 + 4\pi^2 \xi^2)^{-a/2}$, which behaves like $\Gamma(a) (2\pi |\xi|)^{-a}$. For $a \le 1$ this is not integrable. Given $p > 0$, $f_a$ with $a = \min(p, 1)/2$ has a transform that is not $O(|\xi|^{-p})$.
:::

::: solution exr:ftr-radial-plane
1. By @prop:ftr-radial we may take $\xi = (\rho, 0)$ with $\rho = |\xi|$. In polar coordinates $x = (r \cos\theta, r\sin\theta)$, $\hat f(\xi) = \int_0^\infty g(r) \big( \int_0^{2\pi} e^{-2\pi i \rho r \cos\theta} \, d\theta \big) r \, dr = 2\pi \int_0^\infty g(r) J_0(2\pi\rho r) \, r \, dr$, by @thm:cvar-polar and @thm:fub-fubini.
2. The Gaussian gives $\int_0^\infty e^{-\pi r^2} J_0(2\pi\rho r) \, r \, dr = \frac{1}{2\pi} e^{-\pi\rho^2}$. For $e^{-|x|}$, @eq:ftr-exp-rn with $n = 2$ is $\frac{2\pi}{(1 + 4\pi^2\rho^2)^{3/2}}$, so $\int_0^\infty e^{-r} J_0(2\pi\rho r) \, r \, dr = (1 + 4\pi^2\rho^2)^{-3/2}$.
:::

::: solution exr:ftr-multiplication-check
The left side of @eq:ftr-multiplication is $\int_{-1/2}^{1/2} \frac{2}{1 + 4\pi^2 y^2} \, dy$. With $u = 2\pi y$ it equals $\frac{2}{\pi} \int_0^\pi \frac{du}{1 + u^2} = \frac2\pi \arctan \pi$. The right side is $\int e^{-|x|} \hat\chi(x) \, dx$, the integral in the statement.
:::

::: solution exr:ftr-heat
1. Transform in $x$ for fixed $t$. By @eq:ftr-decay, $\widehat{\partial_x^2 u} = -4\pi^2 \xi^2 \hat u$, so $\partial_t \hat u(t, \xi) = -4\pi^2 \xi^2 \hat u(t, \xi)$ for each $\xi$. Since $\hat u(t, \xi) \to \hat f(\xi)$ as $t \to 0$, the solution is $\hat u(t, \xi) = e^{-4\pi^2 t\xi^2} \hat f(\xi)$.
2. $K_t = G_\delta$ with $\delta = 4\pi t$, so $\hat K_t(\xi) = e^{-4\pi^2 t \xi^2}$ by @eq:ftr-gauss-kernel. By @thm:ftr-convolution, $K_t * f$ has the transform $\hat u(t, \cdot)$, and @cor:ftr-injective gives $u(t, \cdot) = K_t * f$. Heat flow for the time $t$ is the Gaussian mean of @eq:ftr-gauss-means with $\delta = 4\pi t$.
:::

::: solution exr:ftr-lean
The integral in Mathlib is the Bochner integral, which is $0$ for a function that is not integrable. If $f$ is not integrable, then neither is $x \mapsto e^{-2\pi i x \xi} f(x)$, for any $\xi$, since the two have the same modulus. So `𝓕 f = 0`, and the limit holds at once. The third example proves this with `Real.fourierIntegral_convergent_iff`, which says that the integrand is integrable exactly when `f` is. The second example is the bound $|\hat f(\xi)| \le \lVert f \rVert_1$.

```lean
import Mathlib

open Filter MeasureTheory
open scoped Topology FourierTransform RealInnerProductSpace

example (f : ℝ → ℂ) : Tendsto (𝓕 f) (cocompact ℝ) (𝓝 0) :=
  Real.zero_at_infty_fourier f

example (f : ℝ → ℂ) (ξ : ℝ) : ‖𝓕 f ξ‖ ≤ ∫ x, ‖f x‖ :=
  Real.norm_fourier_le_integral_norm f ξ

example (f : ℝ → ℂ) (hf : ¬ Integrable f) : 𝓕 f = 0 := by
  ext ξ
  rw [Real.fourier_eq, Pi.zero_apply]
  exact integral_undef fun h => hf ((Real.fourierIntegral_convergent_iff ξ).1 h)
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:ftr-trapezoid
The test `TestTrapezoidError` of the package checks that the error is $\frac{h^2}{6} = 1.6667 \cdot 10^{-5}$ to within $2 \cdot 10^{-8}$ at all ten points, and that the sum over $[-40, 40]$ agrees with the closed form to $10^{-12}$. Let $w = q e^{-i\theta}$ with $\theta = 2\pi h \xi$. The sum over $h\mathbb{Z}$ is $h \big( 1 + \frac{w}{1 - w} + \frac{\overline w}{1 - \overline w} \big) = h \, \frac{1 - |w|^2}{|1 - w|^2} = \frac{h(1 - q^2)}{1 - 2q\cos\theta + q^2}$. At $\xi = 0$ it is $h \frac{1 + q}{1 - q} = h \coth \frac h2$, which the test gives as $2.0000167$. From $\coth y = \frac1y + \frac y3 + O(y^3)$, $h \coth \frac h2 = 2 + \frac{h^2}{6} + O(h^4)$. At other $\xi$, expand the closed form in $h$ for fixed $\xi$: the error is $\frac{h^2}{6} + O(h^4)$. Chapter 7 explains this error as $\sum_{k \ne 0} \hat f(\xi + \frac kh) \approx \sum_{k \ne 0} \frac{h^2}{2\pi^2 k^2} = \frac{h^2}{6}$.
:::

::: hint exr:ftr-rl-translation
The substitution $x \mapsto x - h$ gives $\hat f(\xi) = e^{2\pi i h \cdot \xi} \int f(x - h) e^{-2\pi i x \cdot \xi} \, dx$. Average the two formulas for $\hat f(\xi)$. As $|\xi| \to \infty$, $|h| = \frac{1}{2|\xi|} \to 0$.
:::

::: hint exr:ftr-schwartz-bounds
For part 1, $\int |f| \le \int \frac{dx}{1 + x^2} \cdot \sup (1 + x^2)|f|$. For part 2, @eq:ftr-schwartz-rule with $\alpha = \beta = 1$ has a factor of modulus $1$ and $g = (xf)' = f + x f'$; apply part 1 to $g$. For part 3, $\hat f = f$, and $\lVert f \rVert_{1,1} = 2\pi \sup x^2 e^{-\pi x^2} = \frac2e$. The right side is $\pi \big( 1 + \frac2e + \frac{1}{\pi e} + \frac{8}{\pi e^2} \big)$.
:::

::: hint exr:ftr-abel-inversion
$P_t(x) = \frac1t C(\frac xt)$ with the Cauchy density $C$, so part 3 of @prop:ftr-rules and the Cauchy row give $\hat P_t$. For part 2, apply @thm:ftr-multiplication with $g(\xi) = e^{2\pi i x \xi} e^{-2\pi t|\xi|}$, whose transform is $P_t(y - x)$ by part 2 of @ex:ftr-four and part 3 of @prop:ftr-rules. The tails $\int_{|x| > \eta} P_t = 1 - \frac2\pi \arctan \frac\eta t$ tend to $0$.
:::

::: hint exr:ftr-gaussian-ode
By part 2 of @prop:ftr-derivative, $\hat g\,'$ is the transform of $-2\pi i x g = i g'$, and by part 1 this is $i \cdot 2\pi i \xi \hat g = -2\pi \xi \hat g$. Then $(e^{\pi\xi^2} \hat g)' = 0$, and $\hat g(0) = \int e^{-\pi x^2} \, dx = 1$. For part 3, $e^{-\pi|x|^2}$ is a product of functions of one variable, and Fubini's theorem splits its transform into a product.
:::

::: hint exr:ftr-fourier-integral
For even $F$, $\hat F(\xi) = 2 \int_0^\infty F(\alpha) \cos 2\pi \xi \alpha \, d\alpha$ and $F(x) = 2 \int_0^\infty \hat F(\xi) \cos 2\pi x \xi \, d\xi$; put $q = 2\pi\xi$. The odd part gives a sine formula, and adding the two gives $\pi F(x) = \int_0^\infty dq \int F(\alpha) \cos q(x - \alpha) \, d\alpha$. Fourier treats the integral over $q$ as a sum over the points $q = k \, dq$, a cosine series of period $\frac{2\pi}{dq}$, finds $Q$ from the coefficients of that series, and lets $dq \to 0$. This exchanges a limit with an infinite sum. For the box, @prop:ftr-dirichlet-integral gives the limit at every point, with the value $\frac12$ at the jumps.
:::

::: hint exr:ftr-schwartz-book
For part 1, if every $x^\alpha \partial^\beta f$ is bounded, then $|x|^2 = \sum_j x_j^2$ gives $|x^\alpha \partial^\beta f(x)| \le |x|^{-2} \sum_j \lVert f \rVert_{\alpha + 2e_j, \beta}$, which shows decay; compare the seminorms with weights $(1 + |x|^2)^N$. For part 2, $\lVert g \rVert_p^p \le \lVert g \rVert_\infty^{p-1} \lVert g \rVert_1$, and $\lVert g \rVert_1 \le C \sup (1 + |x|^2)^n |g(x)|$ is at most a finite sum of seminorms of $g = f_k - f$. For part 3, $T(\hat\varphi)$ must be defined, which needs $\hat\varphi \in \mathcal{S}$, and @thm:ftr-multiplication shows that it agrees with $\hat f$ when $T$ is integration against $f \in L^1$.
:::
