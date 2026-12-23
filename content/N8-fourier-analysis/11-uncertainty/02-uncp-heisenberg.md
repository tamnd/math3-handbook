---
title: Heisenberg's inequality
---

For $f \in L^2(\mathbb{R})$, $f \ne 0$, the function $\frac{|f|^2}{\lVert f \rVert^2}$ is a probability density. Its mean says where $f$ is, and its standard deviation says how far $f$ reaches from there.

::: definition def:uncp-spread (Mean and spread)
Let $f \in L^2(\mathbb{R})$ with $f \ne 0$ and $xf \in L^2(\mathbb{R})$. The mean and the spread of $f$ are
$$ \mu(f) = \frac{1}{\lVert f \rVert^2} \int_{\mathbb{R}} x \, |f(x)|^2 \, dx , \qquad \Delta(f) = \frac{\lVert (x - \mu(f)) f \rVert}{\lVert f \rVert} . $$ {#eq:uncp-spread}
If $xf \notin L^2(\mathbb{R})$, we put $\Delta(f) = \infty$.
:::

::: lean def:uncp-spread
:::

The first integral converges by the Cauchy-Schwarz inequality. A translation of $f$ changes $\mu(f)$ but not $\Delta(f)$, and a factor $e^{2\pi i \eta x}$ changes neither.

## The inequality for Schwartz functions

Let $f \in \mathcal{S}(\mathbb{R})$. The derivative of $|f|^2 = \overline f f$ is $2 \operatorname{Re}(\overline f f')$. Integration by parts gives
$$ \lVert f \rVert^2 = \int_{\mathbb{R}} |f(x)|^2 \, dx = -2 \operatorname{Re} \int_{\mathbb{R}} x \, \overline{f(x)} \, f'(x) \, dx \le 2 \, \lVert xf \rVert \, \lVert f' \rVert . $$ {#eq:uncp-parts}
The transform of $f'$ is $2\pi i \xi \hat f$ (@prop:ftr-derivative), so $\lVert f' \rVert = 2\pi \lVert \xi \hat f \rVert$ by Plancherel's theorem. So $\lVert f \rVert^2 \le 4\pi \lVert xf \rVert \lVert \xi \hat f \rVert$. To extend this to $L^2(\mathbb{R})$, we need a derivative of $f$ under the only assumption $\xi \hat f \in L^2(\mathbb{R})$.

::: lemma lem:uncp-derivative (The derivative in L²) {lean="none: Mathlib has no weak derivative in L2 by the transform"}
Let $f \in L^2(\mathbb{R})$ with $\xi \hat f \in L^2(\mathbb{R})$. Let $g \in L^2(\mathbb{R})$ be the function with $\hat g = 2\pi i \xi \hat f$. After a change on a null set, $f$ is continuous, and $f(b) - f(a) = \int_a^b g(x) \, dx$ for all $a < b$.
:::

::: proof
By the Cauchy-Schwarz inequality for $\frac{1}{1 + |\xi|}$ and $(1 + |\xi|) |\hat f|$, $\hat f$ is integrable. So, by the two parts of @thm:plch-plancherel, $f$ is almost everywhere the inverse transform of $\hat f$, given by the integral, which is continuous. We take $f$ to be this function. Since $e^{2\pi i b \xi} - e^{2\pi i a \xi} = 2\pi i \xi \int_a^b e^{2\pi i x \xi} \, dx$, and the last integral is the conjugate of the transform of $\mathbf{1}_{[a, b]}$,
$$ f(b) - f(a) = \int_{\mathbb{R}} \overline{\widehat{\mathbf{1}_{[a, b]}}(\xi)} \; 2\pi i \xi \hat f(\xi) \, d\xi = \langle \widehat{\mathbf{1}_{[a, b]}}, \hat g \rangle = \langle \mathbf{1}_{[a, b]}, g \rangle = \int_a^b g(x) \, dx , $$
by part 1 of @thm:plch-plancherel.
:::

So on each bounded interval $f$ is the integral of $g$, and its real and imaginary parts are absolutely continuous (@thm:ldiff-ftc).

::: theorem thm:uncp-heisenberg (Heisenberg's inequality) {lean="none: Mathlib has no Heisenberg uncertainty inequality"}
Let $f \in L^2(\mathbb{R})$ with $f \ne 0$. Then
$$ \lVert f \rVert^2 \le 4\pi \, \lVert xf \rVert \, \lVert \xi \hat f \rVert , $$ {#eq:uncp-heisenberg}
where a factor on the right is $\infty$ if its function is not in $L^2(\mathbb{R})$. Moreover
$$ \Delta(f) \, \Delta(\hat f) \ge \frac{1}{4\pi} . $$ {#eq:uncp-heisenberg-spread}
:::

::: proof
We integrate by parts on $[-R, R]$, show that the boundary terms tend to $0$, and then translate and modulate to obtain the second form.

Neither factor in @eq:uncp-heisenberg is $0$, since $xf = 0$ almost everywhere only for $f = 0$, and $\hat f \ne 0$ by @thm:plch-plancherel. So the inequality holds if one factor is $\infty$. Let both be finite, and take $f$ and $g$ as in @lem:uncp-derivative. A product of absolutely continuous functions on $[-R, R]$ is absolutely continuous. So $x|f|^2$ is the integral of its derivative $|f|^2 + 2x \operatorname{Re}(\overline f g)$ (@thm:ldiff-ftc), and
$$ R \big( |f(R)|^2 + |f(-R)|^2 \big) = \int_{-R}^{R} |f|^2 \, dx + 2 \operatorname{Re} \int_{-R}^R x \, \overline{f} \, g \, dx . $$ {#eq:uncp-boundary}
The functions $|f|^2$ and $x \overline f g$ are integrable, since $f$, $xf$ and $g$ are in $L^2(\mathbb{R})$. So the right side has a limit $L$ as $R \to \infty$, and $L \ge 0$ because of the left side. If $L > 0$, then $|f(R)|^2 + |f(-R)|^2 \ge \frac{L}{2R}$ for all large $R$. This contradicts the integrability of $|f|^2$. So $L = 0$, and
$$ \lVert f \rVert^2 = -2 \operatorname{Re} \langle xf, g \rangle \le 2 \, \lVert xf \rVert \, \lVert g \rVert = 4\pi \, \lVert xf \rVert \, \lVert \xi \hat f \rVert . $$ {#eq:uncp-cs}

For the second form we may assume that both spreads are finite. Let $h = \mu(f)$, $\eta = \mu(\hat f)$ and $k(x) = e^{-2\pi i \eta x} f(x + h)$. By @prop:ftr-rules, extended to $L^2(\mathbb{R})$ by continuity, $|\hat k(\xi)| = |\hat f(\xi + \eta)|$. So $\lVert k \rVert = \lVert f \rVert$, $\lVert xk \rVert = \Delta(f) \lVert f \rVert$ and $\lVert \xi \hat k \rVert = \Delta(\hat f) \lVert f \rVert$. Now apply @eq:uncp-heisenberg to $k$.
:::

The inequality @eq:uncp-heisenberg-spread is the **Heisenberg uncertainty principle**. In quantum mechanics $|f|^2$ is the density of the position of a particle, and $|\hat f|^2$ gives that of its momentum $p = h\xi$, where $h$ is Planck's constant. There it says that the standard deviations of position and momentum have a product of at least $\frac{h}{4\pi}$.

::: proposition prop:uncp-equality (The case of equality) {lean="none: Mathlib has no Heisenberg inequality and no case of equality"}
Let $f \in L^2(\mathbb{R})$ with $f \ne 0$.

1. Equality holds in @eq:uncp-heisenberg if and only if $f(x) = c \, e^{-\pi a x^2}$ almost everywhere, with $a > 0$ and $c \ne 0$.
2. Equality holds in @eq:uncp-heisenberg-spread if and only if $f(x) = c \, e^{2\pi i \eta x} e^{-\pi a (x - h)^2}$ almost everywhere, with $a > 0$, $h, \eta \in \mathbb{R}$ and $c \ne 0$.
:::

::: proof
Let equality hold in @eq:uncp-heisenberg. Both factors are finite, and @eq:uncp-cs is an equality. So the Cauchy-Schwarz inequality is an equality with a negative inner product, and $g = -\lambda x f$ for a constant $\lambda > 0$. Then $g$ is continuous. By @lem:uncp-derivative $f$ is differentiable with $f' = -\lambda x f$, so $(f e^{\lambda x^2 / 2})' = 0$. Hence $f = c \, e^{-\lambda x^2/2}$, and $a = \frac{\lambda}{2\pi}$.

Conversely, let $f(x) = e^{-\pi a x^2}$. Then $|f|^2 = e^{-2\pi a x^2}$ is a multiple of the normal density of variance $\frac{1}{4\pi a}$, so $\lVert xf \rVert^2 = \frac{1}{4\pi a} \lVert f \rVert^2$. The transform is a multiple of $e^{-\pi \xi^2 / a}$, so $\lVert \xi \hat f \rVert^2 = \frac{a}{4\pi} \lVert f \rVert^2$. The product of the roots is $\frac{1}{4\pi} \lVert f \rVert^2$.

Part 2 follows from part 1 for the function $k$ in the proof of @thm:uncp-heisenberg. For the converse, note that the moved Gaussian has the means $h$ and $\eta$, so its $k$ is a multiple of $e^{-\pi a x^2}$.
:::

So a moved Gaussian has equality in the second form, but not in the first.

## Examples and computation

::: example ex:uncp-exponential (The two-sided exponential)
Let $f(x) = e^{-|x|}$. Then $\lVert f \rVert^2 = 1$ and $\lVert xf \rVert^2 = 2 \int_0^\infty x^2 e^{-2x} \, dx = \frac12$. By @ex:ftr-four, $\xi \hat f(\xi) = \frac{2\xi}{1 + 4\pi^2\xi^2}$ is in $L^2(\mathbb{R})$. So @lem:uncp-derivative applies, with $g(x) = -\operatorname{sgn}(x) e^{-|x|}$, and $2\pi \lVert \xi \hat f \rVert = \lVert g \rVert = 1$. Both means are $0$, and
$$ \Delta(f) \, \Delta(\hat f) = \frac{1}{\sqrt2} \cdot \frac{1}{2\pi} = \frac{\sqrt2}{4\pi} = 0.1125395 . $$
This is $\sqrt2$ times the bound $\frac{1}{4\pi} = 0.0795775$. @fig:uncp-heisenberg shows the spreads as boxes in the plane of $x$ and $\xi$.
:::

::: figure fig:uncp-heisenberg {fig=n8-uncp-heisenberg width=0.9}
The boxes $[-\Delta(f), \Delta(f)] \times [-\Delta(\hat f), \Delta(\hat f)]$. Left: for $e^{-\pi x^2}$ (filled) and $e^{-\pi x^2/4}$ (dashed), both of the least area $\frac1\pi = 0.3183$. Right: for $e^{-|x|}$, of area $\frac{\sqrt2}{\pi} = 0.4502$, with the curve on which the corners of the boxes of least area lie.
:::

For the box $\mathbf{1}_{[-1/2, 1/2]}$, $\Delta(f) = \frac{1}{\sqrt{12}}$. But $|\xi \hat f(\xi)| = \frac{|\sin \pi \xi|}{\pi}$ is not square integrable, so $\Delta(\hat f) = \infty$. A jump costs an infinite spread of the frequencies.

The integral for $\lVert \xi \hat f \rVert$ converges slowly when $f$ has a corner. The algorithm uses $\lVert f' \rVert = 2\pi \lVert \xi \hat f \rVert$ and difference quotients instead.

::: algorithm alg:uncp-spreads (The two spreads by quadrature)
1. input: $f$ with both means $0$ and small outside $[-R, R]$, and a number $N$
2. set $h = \frac{2R}{N}$, $x_j = -R + jh$ and $y_j = f(x_j)$ for $j = 0, \dots, N$
3. set $n_0 = h \sum_j |y_j|^2$ and $n_1 = h \sum_j x_j^2 |y_j|^2$
4. set $n_2 = \frac1h \sum_{j < N} |y_{j+1} - y_j|^2$
5. return $\sqrt{n_1 / n_0}$ and $\frac{1}{2\pi} \sqrt{n_2 / n_0}$
:::

```go file=examples/N8/uncertainty/uncertainty.go region=spreads
h := 2 * r / float64(n)
var n0, n1, n2 float64
for j := 0; j <= n; j++ {
    x := -r + float64(j)*h
    y := f(x)
    n0 += h * y * y
    n1 += h * x * x * y * y
    if j < n {
        d := f(x+h) - y
        n2 += d * d / h
    }
}
return math.Sqrt(n1 / n0), math.Sqrt(n2/n0) / (2 * math.Pi)
```

With $R = 20$ and $N = 100000$ the products are $0.0795775$ for the Gaussian and $0.1125395$ for $e^{-|x|}$. For the box the second output grows without bound: it is $2.2508$ for $h = 10^{-2}$ and $22.508$ for $h = 10^{-4}$.

::: check chk:uncp-heisenberg
1. How do $\Delta(f)$ and $\Delta(\hat f)$ change when $f(x)$ is replaced by $f(2x)$?
2. Find $\Delta(f)$ and $\Delta(\hat f)$ for $f(x) = e^{-\pi x^2}$.
3. Why is there no $f \ne 0$ with $\lVert xf \rVert \le \frac{1}{10} \lVert f \rVert$ and $\lVert \xi \hat f \rVert \le \frac12 \lVert f \rVert$?
:::
