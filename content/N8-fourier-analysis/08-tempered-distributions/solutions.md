---
title: Solutions
---

## Check yourself

::: answer chk:tdis-examples
1. By @eq:tdis-one it is $\varphi(0) = e^{-\pi}$.
2. $\cos 2\pi x = \frac12(e^{2\pi i x} + e^{-2\pi i x})$, so the functional is $\varphi \mapsto \frac12(\varphi(1) + \varphi(-1))$.
3. By inversion $\hat \varphi$ can be any function in $\mathcal{S}(\mathbb{R})$, for example a positive one that equals $e^{-x/2}$ for $x \ge 0$. Then the integral diverges.
:::

::: answer chk:tdis-definition
1. $|\varphi'(2)| \le \sup |\varphi'| \le q_1(\varphi)$, so $C = N = 1$.
2. Yes. The function $\frac{\log|x|}{1 + x^2}$ is integrable, so part 1 of @prop:tdis-examples applies with $m = 1$.
3. $e^{-x}$ is not, because no polynomial bounds it as $x \to -\infty$. $e^{ix^3}$ is, because each derivative is a polynomial times $e^{ix^3}$.
:::

::: answer chk:tdis-operations
1. $(x^2 \delta'')(\varphi) = (x^2 \varphi)''(0) = 2\varphi(0)$, so $x^2 \delta'' = 2\delta$.
2. Here $B = tI$ and $|\det B| = t^n$, so $\delta(t \, \cdot)(\varphi) = t^{-n} \varphi(0)$.
3. For $T = 1$ it is the constant $\int \varphi$. For $T = x$ it is $\int (x - y) \varphi(y) \, dy = x \int \varphi - \int y \varphi(y) \, dy$.
:::

::: answer chk:tdis-fourier
1. $e^{-2\pi i \xi} - e^{2\pi i \xi} = -2i \sin 2\pi \xi$.
2. $\hat x = \frac{i}{2\pi} \delta'$, and the wave translates it by $1$. The transform is $\frac{i}{2\pi} \delta_1'$.
3. $f = \frac12(1 + \operatorname{sgn})$ almost everywhere, so $\hat f = \frac12 \delta + \frac{1}{2\pi i} \operatorname{pv} \frac1\xi$.
:::

::: answer chk:tdis-milestone
1. $\hat{\hat T}(\varphi) = T(\hat{\hat \varphi}) = T(\tilde \varphi) = -T(\varphi)$.
2. Step 1. If $\varphi \ne 0$ has compact support, then $\hat \varphi$ does not, so $T(\hat \varphi)$ has no meaning.
3. $T = 1 + \delta$ has $\hat T = \delta + 1$.
:::

::: answer chk:tdis-comb
1. $e^{-\pi i \xi} \delta_{\mathbb{Z}} = \sum_k (-1)^k \delta_k$.
2. $c_n(\delta_{\mathbb{Z}}) = 1$, so $c_n(T) = 2\pi i n$.
3. No. By part 1 of @prop:tdis-periodic the coefficients would have polynomial growth.
:::

::: answer chk:tdis-sobolev
1. The transform is $\frac{2}{1 + 4\pi^2 \xi^2}$. Its square decays like $|\xi|^{-4}$, so the condition is $2s - 4 < -1$, that is $s < \frac32$.
2. No. Its transform is $\delta$, which is not a function.
3. In $H^{s-2}(\mathbb{R}^n)$, since $\widehat{\Delta T} = -4\pi^2 |\xi|^2 \hat T$ and $|\xi|^4 (1 + |\xi|^2)^{s - 2} \le (1 + |\xi|^2)^s$.
:::

::: answer chk:tdis-fundamental
1. The integral is $\hat E_1(0) = 1$.
2. Yes, because $\int_0^1 r^{-2} r^3 \, dr$ is finite.
3. $P(\xi) = 4\pi^2 \xi^2 - a^2$ has simple zeros at $\pm \frac{a}{2\pi}$. Near them $1/P$ behaves like a multiple of $\frac{1}{\xi \mp a/(2\pi)}$, which is not integrable. A principal value at each zero gives a solution.
:::

## Solutions

::: solution exr:tdis-delta-pairs
By @prop:tdis-delta-transform the first is $\frac12(e^{-2\pi i a \xi} + e^{2\pi i a \xi}) = \cos 2\pi a \xi$, and the second is $-2i \sin 2\pi a \xi$. By @prop:tdis-rules the third is $2\pi i \xi \, e^{-2\pi i a \xi}$.
:::

::: solution exr:tdis-square
$(x - 1)^2 = x^2 - 2x + 1$ has the transform $-\frac{1}{4\pi^2} \delta'' - \frac{i}{\pi} \delta' + \delta$. The Gaussian $\varphi$ is its own transform, with $\varphi(0) = 1$, $\varphi'(0) = 0$ and $\varphi''(0) = -2\pi$. So the transform gives $\frac{1}{2\pi} + 1 = 1.159155$. Directly, $\int (x - 1)^2 e^{-\pi x^2} \, dx = \frac{1}{2\pi} - 0 + 1$.
:::

::: solution exr:tdis-sign
Integration by parts gives $\int_0^\infty x \varphi' = -\int_0^\infty \varphi$ and $\int_{-\infty}^0 (-x) \varphi' = \int_{-\infty}^0 \varphi$. So $|x|'(\varphi) = -\int |x| \varphi' = \int_0^\infty \varphi - \int_{-\infty}^0 \varphi = \operatorname{sgn}(\varphi)$. With @eq:tdis-sign-derivative, $|x|'' = \operatorname{sgn}' = 2\delta$. The transform of this equation is $(2\pi i \xi)^2 U = 2$, and we divide by $-4\pi^2$.
:::

::: solution exr:tdis-not-tempered
1. The function $\sin(e^x)$ is bounded, so it is tempered, and so is its derivative. On $C_c^\infty(\mathbb{R})$ this derivative is the function $e^x \cos(e^x)$.
2. By @eq:tdis-weight, $k^5 |\varphi(k)| \le C_4 \, k^5 (1 + k^2)^{-4} q_8(\varphi)$, and the sum over $k$ converges. For the second one take $\psi \in C_c^\infty(\mathbb{R})$ with support in $(-\frac12, \frac12)$ and $\psi(0) = 1$. The functions $\varphi_k(x) = e^{-k/2} \psi(x - k)$ tend to $0$ in $\mathcal{S}(\mathbb{R})$, as in Section 8.2. The value at $\varphi_k$ is $e^k e^{-k/2} = e^{k/2}$, which tends to $\infty$.
:::

::: solution exr:tdis-cos
Since $\cos 2\pi a x = \frac12(e^{2\pi i a x} + e^{-2\pi i a x})$, the first transform is $\frac12(\delta_a + \delta_{-a})$. Next, $\cos^2 2\pi a x = \frac12 + \frac12 \cos 4\pi a x$ gives $\frac12 \delta + \frac14(\delta_{2a} + \delta_{-2a})$. By part 2 of @prop:tdis-rules the third is $\frac{1}{2\pi i} \big( \operatorname{pv} \frac{1}{\xi - a} + \operatorname{pv} \frac{1}{\xi + a} \big)$, where the terms are the translates of $\operatorname{pv} \frac1\xi$ by $a$ and $-a$.
:::

::: solution exr:tdis-pv
Fubini's theorem gives $m_{\varepsilon, R}(\xi) = \int_{\varepsilon \le |x| \le R} \frac{e^{-2\pi i x \xi}}{x} \, dx$. The even part cancels, and with $u = 2\pi x |\xi|$
$$ m_{\varepsilon, R}(\xi) = -2i \operatorname{sgn}(\xi) \int_{2\pi \varepsilon |\xi|}^{2\pi R |\xi|} \frac{\sin u}{u} \, du . $$
By the Dirichlet integral this tends to $-2i \operatorname{sgn}(\xi) \cdot \frac\pi2$ as $\varepsilon \to 0$ and $R \to \infty$. The integrals $\int_0^t \frac{\sin u}{u} \, du$ are bounded in $t$, so the $m_{\varepsilon, R}$ are bounded by one constant. By dominated convergence $\operatorname{pv} \frac1x(\hat \varphi) = -\pi i \int \operatorname{sgn}(\xi) \varphi(\xi) \, d\xi$.
:::

::: solution exr:tdis-delta-h
The transform of $\delta^{(m)}$ is $(2\pi i \xi)^m$. The integral of $(1 + \xi^2)^s \xi^{2m}$ is finite exactly for $2s + 2m < -1$, that is $s < -m - \frac12$. The transform of $\operatorname{pv} \frac1x$ has absolute value $\pi$ for $\xi \ne 0$, so the condition is $s < -\frac12$, as for $\delta$. If $\operatorname{sgn}$ were in $H^s(\mathbb{R})$, then $\frac{1}{\pi i} \operatorname{pv} \frac1\xi$ would be a function $g$ that is square integrable on $[-1, 1]$. Test functions with support off $0$ show that $g(\xi) = \frac{1}{\pi i \xi}$ almost everywhere, and this function is not square integrable near $0$.
:::

::: solution exr:tdis-division
1. Let $\chi \in C_c^\infty(\mathbb{R})$ with $\chi(0) = 1$, and let $\varphi \in \mathcal{S}(\mathbb{R})$. The function $\rho = \varphi - \varphi(0) \chi$ vanishes at $0$, so $\rho = x\theta$ with $\theta(x) = \int_0^1 \rho'(tx) \, dt$. Then $\theta$ is smooth, and for $|x| \ge 1$ it is $\rho(x)/x$, so $\theta \in \mathcal{S}(\mathbb{R})$. Hence $T(\rho) = (xT)(\theta) = 0$, and $T(\varphi) = \varphi(0) \, T(\chi)$.
2. Since $x \operatorname{pv} \frac1x = 1$, part 1 gives $T = \operatorname{pv} \frac1x + c \, \delta$. The principal value is odd and $\delta$ is even, so only $c = 0$ gives an odd $T$.
3. Let $U$ be the transform of $\operatorname{sgn}$. Then $2\pi i \xi \, U = 2$, so $\pi i U$ is a solution of part 2. It is odd, because $\operatorname{sgn}$ is odd. So $\pi i U = \operatorname{pv} \frac1\xi$.
:::

::: solution exr:tdis-chirp
Let $\varphi \in \mathcal{S}(\mathbb{R})$. For $z > 0$, @thm:ftr-gaussian and the multiplication formula give
$$ \int e^{-\pi z x^2} \, \hat \varphi(x) \, dx = z^{-1/2} \int e^{-\pi \xi^2 / z} \, \varphi(\xi) \, d\xi . $$
Both sides are holomorphic for $\operatorname{Re} z > 0$, by differentiation under the integral sign. So they agree there, by the identity theorem (@thm:cif-identity). Let $z = \varepsilon - i$ with $\varepsilon \to 0$. Both exponentials have absolute value at most $1$, so dominated convergence applies. Since $1/z \to i$ and $z^{-1/2} \to e^{i\pi/4}$, the limit is $\int e^{i\pi x^2} \hat \varphi = e^{i\pi/4} \int e^{-i\pi \xi^2} \varphi$.
:::

::: hint exr:tdis-isomorphism
Take an even mollifier $\rho_{1/j}$ and $f_j(x) = \chi(x/j) \, (T * \rho_{1/j})(x)$ with $\chi$ as in @lem:tdis-dense. Then $f_j(\varphi) = T\big( \rho_{1/j} * (\chi(\cdot/j) \varphi) \big)$ by @prop:tdis-convolution-smooth. The mean value theorem gives $q_N(\rho_{1/j} * \theta - \theta) \le \frac{C}{j} q_{N+1}(\theta)$. For part 2, two weak-star continuous maps that agree on the $f_j$ agree at $T$.
:::

::: hint exr:tdis-l2-restriction
If the bound holds, $T$ extends to a continuous functional on $L^2(\mathbb{R}^n)$, because $\mathcal{S}(\mathbb{R}^n)$ is dense. The Riesz-Fréchet theorem (@thm:hilb-riesz-frechet) gives $T(\varphi) = \langle y, \varphi \rangle$, so the function is $\overline{y}$. Then $|\hat T(\varphi)| \le C \lVert \hat \varphi \rVert_2 = C \lVert \varphi \rVert_2$ by @thm:plch-schwartz. The inverse transform satisfies the same bound, so the least constants of $T$ and $\hat T$ are equal. A linear isometry of $L^2(\mathbb{R}^n)$ onto itself is unitary by polarization.
:::

::: hint exr:tdis-comb
If $\varphi \in C_c^\infty(\mathbb{R})$ vanishes at every integer, then $\varphi = (e^{2\pi i x} - 1) \theta$ with $\theta \in C_c^\infty(\mathbb{R})$, so $T(\varphi) = 0$. Take $\chi \in C_c^\infty(\mathbb{R})$ with support in $(-1, 1)$ and $\chi(0) = 1$, and compare $\varphi$ with $\sum_k \varphi(k) \chi(\cdot - k)$. This gives $T(\varphi) = T(\chi) \sum_k \varphi(k)$, and @lem:tdis-dense passes to $\mathcal{S}(\mathbb{R})$. In part 2 the rules exchange the two properties. The Gaussian is its own transform and has a positive sum over $\mathbb{Z}$, so $c = 1$.
:::

::: hint exr:tdis-sobolev-embedding
For part 1 let $h = |x - y|$. By the Cauchy-Schwarz inequality, $|f(x) - f(y)|^2 \le \lVert f \rVert_{H^s}^2 \int |\xi|^{-n - 2\sigma} \min(4, 4\pi^2 h^2 |\xi|^2) \, d\xi$. Split the integral at $|\xi| = \frac1h$; each part is a constant times $h^{2\sigma}$. For part 2, $\int_2^\infty \frac{dr}{r \log^2 r}$ is finite and $\int_2^\infty \frac{dr}{r \log r}$ is not. If $|T| \le M$, then $\int \hat T(\xi) e^{-\pi \delta |\xi|^2} \, d\xi = \int T(x) \, \delta^{-n/2} e^{-\pi |x|^2/\delta} \, dx \le M$. Let $\delta \to 0$ and use $\hat T \ge 0$.
:::

::: hint exr:tdis-liouville
The equation says $|\xi|^2 \hat T = 0$. So $\hat T(\varphi) = 0$ for each $\varphi \in C_c^\infty(\mathbb{R}^n)$ with support off $0$, since $\varphi / |\xi|^2$ is a test function. By @prop:lcvx-point-support a distribution with support $\{0\}$ is a finite sum $\sum_\alpha c_\alpha \partial^\alpha \delta$. Transform back with @prop:tdis-delta-transform. A bounded function is tempered, and a bounded polynomial is constant.
:::

::: hint exr:tdis-schwartz-structure
1. For $x \ge 0$ write $(1 + x)^N \varphi^{(j)}(x)$ as minus the integral of its derivative over $[x, \infty)$, and do the same for $x \le 0$.
2. The map $\varphi \mapsto \big( (1 + |x|)^N \varphi^{(j)} \big)_{j \le N + 1}$ takes $\mathcal{S}(\mathbb{R})$ one to one into a sum of $N + 2$ copies of $L^1(\mathbb{R})$. On its image $T$ is a bounded functional. Extend it by the Hahn-Banach theorem (@thm:hahn-complex), and use $(L^1)' = L^\infty$ (@thm:refl-l1-dual).
3. A primitive of $g_j$ is continuous and has polynomial growth. Take $N + 2 - j$ primitives of $g_j$, and add the results.
:::

::: hint exr:tdis-bochner
Use $|e^{-iu} - 1 + iu| \le \frac{u^2}{2}$ for $|x| \le 1$. The integrand is then at most $\frac{\xi^2}{2} |f(x)|$ there, and at most $\frac{|f(x)|}{4\pi^2 x^2}$ for $|x| > 1$. Dominated convergence gives the continuity. For $f_R = f \, \mathbf{1}_{[-R, R]}$ we may differentiate twice under the integral sign, and $\ell$ has degree at most $1$ in $\xi$. So $E_R'' = \hat f_R$. Let $R \to \infty$ in $\mathcal{S}'(\mathbb{R})$. For $f = 1$, $E'' = \delta$, and $E(\xi) = \frac12 |\xi|$ up to a polynomial of degree $1$.
:::

::: solution exr:tdis-delta-compute
By @eq:tdis-comb-series the limit is $\sum_k b(k) = b(0) = 1$. The test of the package finds the errors $3.1 \cdot 10^{-3}$, $6.8 \cdot 10^{-4}$, $3.0 \cdot 10^{-5}$ and $4.0 \cdot 10^{-7}$. The pairing is $\sum_{|k| \le N} \hat b(k)$, so the error is $\sum_{|k| > N} \hat b(k)$. Since $b \in \mathcal{S}(\mathbb{R})$, $\hat b$ decays faster than any power of $\frac{1}{|k|}$, and so does this tail.
:::

::: solution exr:tdis-lean
This is $\hat \delta = 1$, part 1 of @prop:tdis-delta-transform for $a = 0$. The constant function $1$ appears as the measure that it defines.

```lean
import Mathlib.Analysis.Distribution.TemperedDistribution

open MeasureTheory FourierTransform TemperedDistribution

example : 𝓕 (delta (0 : ℝ)) =
    (volume : Measure ℝ).toTemperedDistribution :=
  fourier_delta_zero
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
