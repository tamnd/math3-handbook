---
title: Solutions
---

## Check yourself

::: answer chk:plch-examples
1. $\int e^{-|x|} \, dx = 2$ and $\int e^{-2|x|} \, dx = 1$, so $e^{-|x|}$ lies in both spaces. The function $\frac{1}{1 + |x|}$ is not integrable, since $\int_0^R \frac{dx}{1 + x} = \ln(1 + R)$, but $\int \frac{dx}{(1 + |x|)^2} = 2$, so it lies in $L^2$.
2. $\hat s_R(0) = \frac{2}{\pi} \operatorname{Si}(\pi R)$, which tends to $\frac{2}{\pi} \cdot \frac{\pi}{2} = 1 = \chi(0)$.
3. The square of the distance is close to $\frac{1}{\pi^2 R}$, as Section 6.3 shows, so the distance decays like $R^{-1/2}$. Multiplying $R$ by $4$ halves it.
:::

::: answer chk:plch-schwartz
1. Here $\hat f = f$, and both sides equal $\int e^{-2\pi x^2} \, dx = \frac{1}{\sqrt 2}$.
2. $\check g(x) = \hat g(-x)$, and the substitution $x \mapsto -x$ gives $\lVert \check g \rVert_2 = \lVert \hat g \rVert_2 = \lVert g \rVert_2$.
3. With $b = 2\pi$, $\lVert f \rVert_2^2 = \frac{\sqrt\pi}{2 (2\pi)^{3/2}} = \frac{1}{4\sqrt2 \, \pi}$. Since $\hat f = -i f$, the transform has the same norm.
:::

::: answer chk:plch-extension
1. Given $\varepsilon > 0$, take $\delta = \varepsilon$. Then $\lVert f - g \rVert < \delta$ gives $\lVert T f - T g \rVert < \varepsilon$.
2. $f$ lies in $L^1 \cap L^2$, so $\mathcal{F} f(\xi) = \int_0^1 e^{-2\pi i x \xi} \, dx = \frac{1 - e^{-2\pi i \xi}}{2\pi i \xi} = e^{-\pi i \xi} \frac{\sin \pi \xi}{\pi \xi}$.
3. The function $\frac{\sin 2\pi x}{2\pi x} = s(2x)$ has the transform $\frac12 \chi(\frac{\xi}{2}) = \frac12 \mathbf{1}_{[-1, 1]}$. Both functions are real, so the integral is $\langle \chi, \frac12 \mathbf{1}_{[-1, 1]} \rangle = \frac12$.
:::

::: answer chk:plch-hermite
1. $H_2 = 2y \cdot 2y - 2 = 4y^2 - 2$, and $H_3 = 2y (4y^2 - 2) - 4 \cdot 2y = 8y^3 - 12y$.
2. $\lVert h_2 \rVert_2^2 = 2^{3/2} \cdot 2 = 4\sqrt2$.
3. $\mathcal{F} f = -i e_1 + i e_3$. This is not a multiple of $e_1 + e_3$, because $e_1$ and $e_3$ are independent. So $f$ is not an eigenvector.
:::

::: answer chk:plch-convolution
1. $|f g| \le \frac12 (|f|^2 + |g|^2)$, which is integrable.
2. $A_f(x)$ is the length of $[0, 2] \cap [-x, 2 - x]$, so $A_f(x) = \max(2 - |x|, 0)$.
3. Substitute $y = z + x$ in $A_f(-x) = \int \overline{f(y)} f(y - x) \, dy$. This gives $\int \overline{f(z + x)} f(z) \, dz = \overline{A_f(x)}$.
:::

::: answer chk:plch-hilbert
1. $H(H f) = -f$ and $\lVert H f \rVert_2 = \lVert f \rVert_2$, by @thm:plch-hilbert-unitary.
2. The reflection $g \mapsto g(-\cdot)$ commutes with $\mathcal{F}$ and $\mathcal{F}^{-1}$. So $\mathcal{F} f$ is even, and $m \, \mathcal{F} f$ is odd since $m$ is odd. Hence $H f$ is odd.
3. The box is bounded, but its Hilbert transform is unbounded near $\pm 1$ by @eq:plch-hilbert-box.
:::

::: answer chk:plch-lp
1. For $p = 1$, $p' = \infty$, and it says $\lVert \hat f \rVert_\infty \le \lVert f \rVert_1$. For $p = 2$, it says $\lVert \mathcal{F} f \rVert_2 \le \lVert f \rVert_2$, which Plancherel's theorem improves to an equality.
2. With $q = 2$ and $p = 1$, $\lVert \hat f_\lambda \rVert_2 / \lVert f_\lambda \rVert_1 = \lambda^{1/2} \lVert \hat f \rVert_2 / \lVert f \rVert_1$, which is unbounded as $\lambda \to \infty$ for the Gaussian.
3. For $p = \frac43$ the exponent $\frac14 - \frac{1}{2p} = -\frac18$ is negative. The ratio decreases in $|t|$, and its value at $t = 0$ is the Gaussian ratio $0.936687$.
:::

## Solutions

::: solution exr:plch-exp-norms
$\lVert f \rVert_2^2 = 2 \int_0^\infty e^{-2ax} \, dx = \frac1a$. Next, $\hat f(\xi) = 2 \operatorname{Re} \int_0^\infty e^{-(a + 2\pi i \xi) x} \, dx = 2 \operatorname{Re} \frac{1}{a + 2\pi i \xi} = \frac{2a}{a^2 + 4\pi^2 \xi^2}$. Since $f \in L^1 \cap L^2$, part 2 of @thm:plch-plancherel gives $4a^2 \int \frac{d\xi}{(a^2 + 4\pi^2 \xi^2)^2} = \frac1a$, and the integral is $\frac{1}{4a^3}$.
:::

::: solution exr:plch-sinc-square
$\int_{-a}^{a} e^{-2\pi i x \xi} \, dx = \frac{e^{2\pi i a \xi} - e^{-2\pi i a \xi}}{2\pi i \xi} = \frac{\sin 2\pi a \xi}{\pi \xi}$. The indicator lies in $L^1 \cap L^2$ with $\lVert \mathbf{1}_{[-a, a]} \rVert_2^2 = 2a$, and Plancherel's theorem gives the integral.
:::

::: solution exr:plch-h3
With $y = \sqrt{2\pi} x$, $H_3(y) = 8y^3 - 12y = 4\sqrt{2\pi} \, (4\pi x^3 - 3x)$. Let $g = e^{-\pi x^2}$, so $\hat g = g$. The transform of $x^k g$ is $(\frac{i}{2\pi})^k g^{(k)}$. Here $g' = -2\pi \xi g$ and $g''' = (12\pi^2 \xi - 8\pi^3 \xi^3) g$, so $x g$ and $x^3 g$ have the transforms $-i \xi g$ and $i (\xi^3 - \frac{3\xi}{2\pi}) g$. Hence $\mathcal{F} h_3 = 4\sqrt{2\pi} \, i \, (4\pi \xi^3 - 6\xi + 3\xi) g = i h_3$.
:::

::: solution exr:plch-double
For $f \in \mathcal{S}(\mathbb{R}^n)$, $\mathcal{F}(\hat f)(x) = \int \hat f(\xi) e^{2\pi i (-x) \cdot \xi} \, d\xi = f(-x)$ by the inversion theorem @thm:ftr-inversion. The maps $f \mapsto \mathcal{F} \mathcal{F} f$ and $f \mapsto f(-\cdot)$ are isometries of $L^2(\mathbb{R}^n)$, so they are continuous. They agree on the dense set $\mathcal{S}(\mathbb{R}^n)$, so they agree on $L^2(\mathbb{R}^n)$.
:::

::: solution exr:plch-oscillator
In the variable $y = \sqrt{2\pi} x$, $C = \frac{1}{\sqrt{2\pi}} (y - \frac{d}{dy})$ and $D = \frac{1}{\sqrt{2\pi}} (y + \frac{d}{dy})$. The proof of @prop:plch-hermite-transform gives $C h_n = \frac{1}{\sqrt{2\pi}} h_{n+1}$, and $D h_n = \frac{1}{\sqrt{2\pi}} H_n'(y) e^{-y^2/2} = \frac{2n}{\sqrt{2\pi}} h_{n-1}$. Hence $C D h_n = \frac{n}{\pi} h_n$ and $D C h_n = \frac{n + 1}{\pi} h_n$, so $(C D + D C) h_n = \frac{2n + 1}{\pi} h_n$. On the other hand, $\frac{d}{dx}(x g) = x g' + g$ gives $C D + D C = 2x^2 - \frac{1}{2\pi^2} \frac{d^2}{dx^2}$. Multiplying by $2\pi^2$ gives the claim.
:::

::: solution exr:plch-sinc-cube
$\hat B(x) = \pi \int_{-1/(2\pi)}^{1/(2\pi)} e^{-2\pi i x \xi} \, d\xi = \frac{\sin x}{x}$. The convolution $B * B$ is the triangle $\pi^2 \max(\frac1\pi - |\xi|, 0)$, and its transform is $(\frac{\sin x}{x})^2$ by the convolution theorem @thm:ftr-convolution. All functions are real, so Plancherel's theorem gives
$$ \int \Big( \frac{\sin x}{x} \Big)^3 dx = \langle \mathcal{F}(B * B), \mathcal{F} B \rangle = \langle B * B, B \rangle = \pi^3 \int_{-1/(2\pi)}^{1/(2\pi)} \Big( \frac1\pi - |\xi| \Big) d\xi = \pi^3 \cdot \frac{3}{4\pi^2} = \frac{3\pi}{4} . $$
:::

::: solution exr:plch-hilbert-cos
Expand $\cos(x - y) = \cos x \cos y + \sin x \sin y$. The term with $\frac{\cos y}{y}$ is odd and integrates to $0$ over the symmetric set. So $H_\varepsilon \cos(x) = \frac{2}{\pi} \sin x \int_\varepsilon^{1/\varepsilon} \frac{\sin y}{y} \, dy$, which tends to $\sin x$ by the Dirichlet integral.
:::

::: solution exr:plch-hilbert-interval
Let $c = \frac{a + b}{2}$ and $r = \frac{b - a}{2}$, so $\mathbf{1}_{[a, b]}(x) = \mathbf{1}_{[-1, 1]}(\frac{x - c}{r})$. The multiplier $-i \operatorname{sgn}(\xi)$ does not change under $\xi \mapsto r \xi$ with $r > 0$, so $H$ commutes with this dilation and with translations. By @eq:plch-hilbert-box,
$$ H \mathbf{1}_{[a, b]}(x) = \frac{1}{\pi} \ln \Big| \frac{(x - c)/r + 1}{(x - c)/r - 1} \Big| = \frac{1}{\pi} \ln \Big| \frac{x - a}{x - b} \Big| . $$
This function is real, and @thm:plch-hilbert-unitary gives $\lVert H \mathbf{1}_{[a, b]} \rVert_2^2 = b - a$.
:::

::: solution exr:plch-chirp
$\lVert f_t \rVert_p^p = \int e^{-p\pi x^2} \, dx = p^{-1/2}$, so $\lVert f_t \rVert_p = p^{-1/(2p)}$. With $q = p'$,
$$ \lVert \hat f_t \rVert_q^q = (1 + t^2)^{-q/4} \int e^{-q\pi \xi^2 / (1 + t^2)} \, d\xi = (1 + t^2)^{-q/4} \Big( \frac{1 + t^2}{q} \Big)^{1/2} , $$
so $\lVert \hat f_t \rVert_q = q^{-1/(2q)} (1 + t^2)^{-1/4 + 1/(2q)}$. Since $\frac{1}{2q} = \frac12 - \frac{1}{2p}$, the exponent is $\frac14 - \frac{1}{2p}$, and $c_p = p^{1/(2p)} p'^{-1/(2p')}$. For $p = 4$, $c_4 = 4^{1/8} (\frac43)^{-3/8} = 1.0676$, and the ratio is $c_4 (1 + t^2)^{1/8}$, of the order $t^{1/4}$.
:::

::: hint exr:plch-schwartz-second
$A_f = f^* * f$ with $f^*(x) = \overline{f(-x)}$, and the convolution of two Schwartz functions is a Schwartz function. The transform of $f^*$ is $\overline{\hat f}$. Inversion gives $A_f(0) = \int |\hat f|^2$, and $A_f(0) = \lVert f \rVert_2^2$. Polarization gives the inner products.
:::

::: hint exr:plch-gauss-proof
$|A_f| \le |f^*| * |f|$ is integrable, and $A_f$ is continuous by @prop:lsp-translation. The multiplication formula @thm:ftr-multiplication moves the Gaussian to the other side. The kernels $\delta^{-n/2} e^{-\pi |x|^2 / \delta}$ form an approximate identity, so the right side tends to $A_f(0) = \lVert f \rVert_2^2$. The left side increases to $\int |\hat f|^2$ by monotone convergence.
:::

::: hint exr:plch-generating
Taylor's formula for $t \mapsto e^{-(y - t)^2}$ at $t = 0$ and @eq:plch-rodrigues give the generating function. Then $\sum_n h_n(x) \frac{t^n}{n!} = e^{t^2} e^{-\pi (x - a)^2}$ with $a = \sqrt{2/\pi} \, t$. Its transform is $e^{t^2 - \pi \xi^2 - 2\pi i a \xi}$, which is the same series in $\xi$ with $t$ replaced by $-it$. The series may be transformed term by term by dominated convergence.
:::

::: hint exr:plch-conjugate
Use Parseval's identity of Chapter 3 (@thm:ltwo-parseval-fejer). The coefficients of $\tilde{\tilde f}$ are $(-i \operatorname{sgn} n)^2 \hat f(n)$. A real $f$ has $\hat f(-n) = \overline{\hat f(n)}$, and this property is kept. The function in part 3 has the coefficients $r^{|n|}$, and $\tilde f(\theta) = \frac{2r \sin \theta}{1 - 2r \cos \theta + r^2}$.
:::

::: hint exr:plch-projections
The sum $\sum_{k=0}^{3} i^{jk}$ is $4$ if $4$ divides $j$ and $0$ otherwise. This gives $\sum_k P_k = I$, and with $\mathcal{F}^a \mathcal{F}^b = \mathcal{F}^{a + b}$ and $\mathcal{F}^4 = I$ it gives $P_j P_k = 0$ for $j \ne k$ and $P_k^2 = P_k$. Since $(\mathcal{F}^j)^* = \mathcal{F}^{4 - j}$, $P_k^* = P_k$. If $\mathcal{F} f = (-i)^k f$, then $P_k f = f$.
:::

::: hint exr:plch-plancherel-1910
The kernel is $\int_0^\xi e^{-2\pi i x \eta} \, d\eta$, the transform of $\mathbf{1}_{[0, \xi]}$ for $\xi > 0$ and of $-\mathbf{1}_{[\xi, 0]}$ for $\xi < 0$. For $u, v \in L^2$, Plancherel's theorem and @eq:plch-rules give $\int (\mathcal{F} u) v = \int u (\mathcal{F} v)$. So the integral equals $\int_0^\xi \mathcal{F} f(\eta) \, d\eta$, which has the derivative $\mathcal{F} f(\xi)$ almost everywhere by the Lebesgue differentiation theorem.
:::

::: hint exr:plch-wiener
For part 2, $g = e^{-\pi a^2 / 2} \sum_n h_n \frac{t^n}{n!}$ with $t = \sqrt{\pi/2} \, a$, a series that converges in $L^2$, and the hint of @exr:plch-generating gives $W g = \hat g$. For part 3, the multiplication formula @thm:ftr-multiplication and @prop:plch-hermite-transform give $\int \hat f \, h_n = \int f \, \hat h_n = (-i)^n \int f \, h_n$, and this is $\int (W f) \, h_n$. So $\hat f - W f$ is the sum of a bounded function and a function in $L^2$, and it integrates to $0$ against every $h_n$. The proof of @thm:plch-hermite-basis needs only $\int |u(x)| e^{-\pi x^2 + 2\pi |x \xi|} \, dx < \infty$, which holds for such $u$. So $\hat f = W f$ almost everywhere.
:::

::: solution exr:plch-hermite-compute
The test of the package finds that the matrix differs from the identity by less than $10^{-14}$ in each entry, and that $\mathcal{F} e_5$ differs from $-i e_5$ by less than $10^{-14}$ at each point. By the Euler-Maclaurin formula, the error of the trapezoid rule is a sum of terms with odd derivatives of the integrand at $\pm 10$. For the Hermite functions they are far below rounding error, so the rule is exact up to rounding.
:::

::: solution exr:plch-lean
This is part 1 of @thm:plch-plancherel, that the transform keeps the norm on $L^2$. The notation `𝓕` comes from `open FourierTransform`.

```lean
import Mathlib.Analysis.Fourier.LpSpace

open MeasureTheory FourierTransform

example (f : Lp (α := ℝ) ℂ 2) : ‖𝓕 f‖ = ‖f‖ :=
  MeasureTheory.Lp.norm_fourier_eq f
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
