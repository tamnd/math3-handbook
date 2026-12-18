---
title: Solutions
---

## Check yourself

::: answer chk:lsp-norms
1. $\lVert f \rVert_1 = \frac12$, $\lVert f \rVert_2 = (\frac13)^{1/2} \approx 0.577$ and $\lVert f \rVert_\infty = 1$.
2. $7$, $5$ and $4$.
3. The set $\{|f| > 1\}$ is now the point $\frac12$, a null set. So $1$ is still the least $M$ with $|f| \le M$ almost everywhere.
:::

::: answer chk:lsp-holder
1. $\frac43$ and $5$.
2. $ab = 3$ and $\frac{a^2}{2} + \frac{b^2}{2} = 5$, so $3 \le 5$. Equality needs $b = a^{p - 1} = 3$.
3. $\int_0^1 x^{-p/3} \, dx < \infty$ exactly for $p < 3$. The function is not bounded, so it is not in $L^\infty$.
:::

::: answer chk:lsp-complete
1. $h_{k+1} - h_k = 2^{-k} \mathbf{1}_{[0, 2^{-k}]}$, so its norm is $4^{-k}$. The envelope is $G = \sum_{j \ge 1} 2^{-j} \mathbf{1}_{[0, 2^{-j}]}$, which is $1 - 2^{-m}$ on $(2^{-m-1}, 2^{-m}]$, with $\int G = \sum_j 4^{-j} = \frac13$.
2. By Minkowski's inequality, $\lVert G_K \rVert_p \le \lVert h_1 \rVert_p + \sum_{j < K} \lVert h_{j+1} - h_j \rVert_p$, and each term of the sum is at most $2^{-j}$.
3. Yes, since $\lVert f_m - f_n \rVert_\infty \le \sup |f_m - f_n|$.
:::

::: answer chk:lsp-dense
1. $\frac{1}{2n} \le 0.01$ needs $n \ge 50$.
2. The intervals $[0, 2]$ and $[-h, 2 - h]$ differ by two pieces of length $|h|$, so the norm is $2|h|$.
3. Since $a^+ - a^- = a$, the difference is $t_1 + \sum_{j < k} (t_{j+1} - t_j) = t_k$.
:::

::: answer chk:lsp-modes
1. Almost everywhere: yes, since $f_n(x) = 0$ for $n > 1/x$, so only $x = 0$ fails. In measure and in $L^1$: yes, since $\lVert f_n \rVert_1 = \frac1n$. In $L^\infty$: no, since $\lVert f_n \rVert_\infty = 1$.
2. The set is $(0, \frac1n)$, of measure $\frac1n$.
3. The finite measure, $m(\mathbb{R}) = \infty$. The bumps tend to $0$ everywhere, but $m\{\mathbf{1}_{[n, n + 1]} > \frac12\} = 1$.
:::

::: answer chk:lsp-convolution
1. $f * g(x) = m([0, 1] \cap [x - 2, x])$ rises from $0$ to $1$ on $[0, 1]$, is $1$ on $[1, 2]$ and falls to $0$ on $[2, 3]$. For $p = \infty$: $1 \le 1 \cdot 1$. For $p = 1$: $\int f * g = 2 = 1 \cdot 2$, an equality.
2. The value is $\int_{x - 1}^{x} \varphi_\varepsilon$, which is $1$ when $[-\varepsilon, \varepsilon] \subseteq [x - 1, x]$, that is, for $\varepsilon \le x \le 1 - \varepsilon$.
3. Hölder's inequality bounds $\int |g(x - y)| \varphi_\varepsilon(y) \, dy$ by $\lVert g \rVert_p \lVert \varphi_\varepsilon \rVert_q$ at every $x$, so no point is lost.
:::

::: answer chk:lsp-hilbert
1. The constant is $\int_0^1 x^2 \, dx = \frac13$. The squared distance is $\frac15 - \frac19 = \frac{4}{45}$, so the distance is $\frac{2}{3 \sqrt 5} \approx 0.298$.
2. $\lVert x + y \rVert_\infty = \lVert x - y \rVert_\infty = 1$, so the left side is $2$. The right side is $4$.
3. $g(x) = x$. The best $A$ is $\lVert g \rVert_2 = \frac{1}{\sqrt 3}$, reached at $f = g$.
:::

::: answer chk:lsp-compact
1. They are bounded, and $\lVert \tau_h f - f \rVert_1 = 2|h|$ for $|h| \le 1$ and each of them. The tails fail: for $k > R$ the whole mass $1$ lies in $|x| > R$.
2. On $[0, 1 - h]$, $\sin(2 \pi k (x + h)) = -\sin(2 \pi k x)$, so the difference is $-2 w_k$ there. Its squared norm is about $4 \cdot \frac12 = 2$, so the norm is about $\sqrt 2$.
3. Yes. The map $t \mapsto \mathbf{1}_{[0, t]}$ is continuous into $L^1$, since $\lVert \mathbf{1}_{[0, s]} - \mathbf{1}_{[0, t]} \rVert_1 = |s - t|$. So the set is the image of the compact $[0, 1]$, and it is compact.
:::

::: answer chk:lsp-link-p1
1. $\frac12$, $\frac{1}{\sqrt 3} \approx 0.577$ and $1$.
2. In probability, since $\mathbb{P}(X_n > \varepsilon) \le \frac1n$, and in $L^p$ for $p < \infty$, since $\lVert X_n \rVert_p = n^{-1/p}$. Not in $L^\infty$, and not always almost surely: lay intervals of length $\frac1n$ end to end around $[0, 1)$. Since $\sum \frac1n = \infty$, they cover each point infinitely often.
3. $\sigma = \frac12$, so $\lVert \overline{X}_n - \frac12 \rVert_2 = \frac{1}{2 \sqrt n}$.
:::

## Exercises

::: solution exr:lsp-indicator
For $p < \infty$, $\int |c \mathbf{1}_A|^p = |c|^p \mu(A)$, so $\lVert c \mathbf{1}_A \rVert_p = |c| \mu(A)^{1/p}$. Since $\mu(A) > 0$, $\lVert c \mathbf{1}_A \rVert_\infty = |c|$. If $\mu(A) = \infty$, then $\mathbf{1}_A$ is in $L^\infty$ only.
:::

::: solution exr:lsp-conjugate
The conjugates are $3$, $2$ and $\frac32$. From $\frac1p + \frac1q = 1$ we get $p + q = pq$, so $(p - 1)(q - 1) = pq - p - q + 1 = 1$, and $q = 1 + \frac{1}{p - 1} = \frac{p}{p - 1}$.
:::

::: solution exr:lsp-inverse-sqrt
On $(0, 1)$, $\int_0^1 x^{-ap} \, dx < \infty$ exactly when $ap < 1$. The function is not bounded near $0$, so it is not in $L^\infty(0, 1)$. On $(1, \infty)$, $\int_1^\infty x^{-ap} \, dx < \infty$ exactly when $ap > 1$, and $x^{-a} \le 1$ gives $L^\infty$. On $(0, \infty)$ a finite $p$ would need $ap < 1$ and $ap > 1$, and $p = \infty$ fails near $0$.
:::

::: solution exr:lsp-decay
For $1 < s < \infty$, $\int_{\mathbb{R}} (1 + |x|)^{-s} \, dx = \frac{2}{s - 1}$, and for $s = 1$ the integral is $\infty$. The function is at most $1$. This proves the first claim. Now $(1 + |x|)^{-1/p}$ is in $L^r$, since $\frac rp > 1$, but not in $L^p$. And $x^{-1/r} \mathbf{1}_{(0, 1)}$ is in $L^p$, since $\frac pr < 1$, but not in $L^r$.
:::

::: solution exr:lsp-ell-p
$\sum_k k^{-r/p} < \infty$ for $r < \infty$, since $\frac rp > 1$, and $k^{-1/p} \le 1$ for $r = \infty$. But $\sum_k (k^{-1/p})^p = \sum_k \frac1k = \infty$.
:::

::: solution exr:lsp-typewriter
The function $f_n$ is the indicator of a piece of length $2^{-k}$, with $2^k \le n + 1 < 2^{k+1}$. So $\lVert f_n \rVert_p = 2^{-k/p} \to 0$, and $m\{f_n > \varepsilon\} \le 2^{-k} \to 0$. But $\lVert f_n \rVert_\infty = 1$. The first piece of the sweep with pieces of length $2^{-k}$ is $[0, 2^{-k}]$, and these indicators tend to $0$ at every $x > 0$.
:::

::: solution exr:lsp-three-holder
Let $\frac1s = \frac1q + \frac1r$, so $s > 1$ and $s$ is the conjugate of $p$. Hölder's inequality gives $\int |f g h| \le \lVert f \rVert_p \lVert g h \rVert_s$. The exponents $\frac qs$ and $\frac rs$ are conjugate, so Hölder's inequality again gives
$$ \int |g|^s |h|^s \le \Big( \int |g|^q \Big)^{s/q} \Big( \int |h|^r \Big)^{s/r} , $$
that is, $\lVert g h \rVert_s \le \lVert g \rVert_q \lVert h \rVert_r$.
:::

::: solution exr:lsp-limit-infinity
Let $M = \lVert f \rVert_\infty$, and let $0 < t < M$. The set $A = \{|f| > t\}$ has $\mu(A) > 0$, and $\mu(A) \le t^{-r} \lVert f \rVert_r^r < \infty$ by Markov's inequality. Then $\lVert f \rVert_p \ge t \mu(A)^{1/p} \to t$, so $\liminf_p \lVert f \rVert_p \ge M$. If $M < \infty$ and $p > r$, then $|f|^p \le M^{p - r} |f|^r$ almost everywhere, so $\lVert f \rVert_p \le M^{1 - r/p} \lVert f \rVert_r^{r/p} \to M$.
:::

::: solution exr:lsp-interpolation
Write $|f|^p = |f|^{p \theta} |f|^{p (1 - \theta)}$, and use Hölder's inequality with the exponents $\frac{p_0}{p \theta}$ and $\frac{p_1}{p (1 - \theta)}$. They are conjugate, since $\frac{p \theta}{p_0} + \frac{p (1 - \theta)}{p_1} = 1$. So
$$ \int |f|^p \le \Big( \int |f|^{p_0} \Big)^{p \theta / p_0} \Big( \int |f|^{p_1} \Big)^{p (1 - \theta) / p_1} = \lVert f \rVert_{p_0}^{p \theta} \lVert f \rVert_{p_1}^{p (1 - \theta)} . $$
Take the root of order $p$.
:::

::: solution exr:lsp-escape
For each $x$, $f_k(x) = 0$ once $k > x$. But $m\{f_k > \frac12\} = 1$ and $\lVert f_k \rVert_p = 1$ for each $k$ and $p$. The condition $\mu(X) < \infty$ fails.
:::

::: solution exr:lsp-nearest-step
$V_n$ has finite dimension, so it is closed. Let $P f$ be $c_j = n \int_{I_j} f$ on $I_j = (\frac{j - 1}{n}, \frac jn)$. Then $\int (f - Pf) \mathbf{1}_{I_j} = 0$ for each $j$, so $f - Pf \in V_n^\perp$, and part 3 of @thm:lsp-projection applies. For $f(x) = x$, on each $I_j$ the error $f - Pf$ is $x - c_j$ with $c_j$ the midpoint, so $\int_{I_j} (x - c_j)^2 \, dx = \frac{1}{12 n^3}$. The squared distance is $\frac{1}{12 n^2}$, and the distance is $\frac{1}{2 \sqrt 3 \, n}$.
:::

::: solution exr:lsp-mollify-error
Let $u = \mathbf{1}_{[0, 1]} * \varphi_\varepsilon$, so $u(x) = \int_{x - 1}^x \varphi_\varepsilon$, and let $\Phi(x) = \int_{-\infty}^x \varphi_\varepsilon$. For $x \le 1 - \varepsilon$, $u(x) = \Phi(x)$, and $\Phi = 1$ on $[\varepsilon, \infty)$. So on $(-\infty, 1 - \varepsilon]$ the error is $\Phi$ for $x < 0$ and $1 - \Phi$ for $x \ge 0$. By Tonelli's theorem,
$$ \int_{-\infty}^0 \Phi + \int_0^\infty (1 - \Phi) = \int y^- \varphi_\varepsilon(y) \, dy + \int y^+ \varphi_\varepsilon(y) \, dy = \int |y| \varphi_\varepsilon(y) \, dy = \varepsilon \int |y| \varphi(y) \, dy . $$
Since $\varphi$ is even, $u(1 - x) = u(x)$, and the error on $[\varepsilon, \infty)$ is the same. The two pieces $(-\infty, 1 - \varepsilon]$ and $[\varepsilon, \infty)$ cover $\mathbb{R}$ and overlap on $[\varepsilon, 1 - \varepsilon]$, where $u = 1$ and the error is $0$. So the total error is $2 \varepsilon \int |y| \varphi(y) \, dy$.
:::

::: solution exr:lsp-compute
The package `examples/N6/lp` finds the two ratios as below. `Trials(p, 10, 10000, 1)` draws the vectors with a fixed seed and returns the largest ratios.

```go file=examples/N6/lp/lp.go region=ratios
q := Conjugate(p)
prod := make([]float64, len(a))
sum := make([]float64, len(a))
for i := range a {
    prod[i] = a[i] * b[i]
    sum[i] = a[i] + b[i]
}
h = Norm(prod, 1) / (Norm(a, p) * Norm(b, q))
m = Norm(sum, p) / (Norm(a, p) + Norm(b, p))
```

For $p = \frac32, 2, 3, 6$ the largest $H$ were $0.979$, $0.989$, $0.984$ and $0.960$, and the largest $M$ were $0.981$, $0.974$, $0.987$ and $0.998$. All are below $1$, as Hölder and Minkowski say. $H$ stays below $0.99$, while $M$ comes close to $1$ for large $p$. Equality in Hölder's inequality holds for $b_i = |a_i|^{p - 1} \operatorname{sign} a_i$, since then $|b|^q = |a|^p$. Equality in Minkowski's inequality holds for $b = 2a$. The tests of the package check both.
:::

::: solution exr:lsp-lean
Mathlib's `eLpNorm` takes $p \in [0, \infty]$, and the triangle inequality needs no measurability.

```lean
import Mathlib.MeasureTheory.Function.LpSeminorm.TriangleInequality

open MeasureTheory
open scoped ENNReal

theorem minkowski_eLpNorm {α : Type*} [MeasurableSpace α] (μ : Measure α) {p : ℝ≥0∞}
    (hp : 1 ≤ p) (f g : α → ℝ) :
    eLpNorm (f + g) p μ ≤ eLpNorm f p μ + eLpNorm g p μ :=
  eLpNorm_add_le hp
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:lsp-dominated-measure
If not, there are $\delta > 0$ and a subsequence with $\lVert f_k - f \rVert_p \ge \delta$. It still converges in measure, so by @prop:lsp-riesz-subsequence a further subsequence converges to $f$ almost everywhere. Then $|f| \le g$ almost everywhere, and $|f_k - f|^p \le (2g)^p$, which is integrable. By the dominated convergence theorem, $\lVert f_k - f \rVert_p \to 0$ along it, which contradicts the choice of $\delta$.
:::

::: solution exr:lsp-clarkson
1. By part 2 of @prop:lsp-inclusions for the pair $(a + b, a - b)$, $|a + b|^p + |a - b|^p \le \big( (a + b)^2 + (a - b)^2 \big)^{p/2} = 2^{p/2} (a^2 + b^2)^{p/2}$. Since $t \mapsto t^{p/2}$ is convex, $\big( \frac{a^2 + b^2}{2} \big)^{p/2} \le \frac{|a|^p + |b|^p}{2}$. Together they give the bound $2^{p/2} \cdot 2^{p/2 - 1} = 2^{p - 1}$.
2. Put $a = f(x)$ and $b = g(x)$, divide by $2^p$ and integrate.
3. By part 2, $\lVert \frac{f + g}{2} \rVert_p^p \le 1 - \lVert \frac{f - g}{2} \rVert_p^p \le 1 - (\delta / 2)^p$.
:::

::: solution exr:lsp-riesz-dual
1. By @prop:lsp-inclusions with $\mu[0, 1] = 1$, $\lVert f \rVert_p \le \lVert f \rVert_2$. So $\Lambda$ is bounded on $L^2$, and @prop:lsp-l2-functional gives $g \in L^2$ with $\Lambda f = \int f g$ for $f \in L^2$.
2. Let $g_N = g \mathbf{1}_{\{|g| \le N\}}$. The test function $f$ is bounded, so it is in $L^2$, and $f g = |g_N|^q$. Since $(q - 1) p = q$,
$$ \int |g_N|^q = \Lambda f \le C \lVert f \rVert_p = C \Big( \int |g_N|^q \Big)^{1/p} . $$
So $\lVert g_N \rVert_q \le C$, and the monotone convergence theorem gives $\lVert g \rVert_q \le C$.
3. For $f \in L^p$, the truncations $f \mathbf{1}_{\{|f| \le N\}}$ are in $L^2$ and tend to $f$ in $L^p$ by dominated convergence. Both $\Lambda f$ and $\int f g$ change by at most $C \lVert f - f' \rVert_p$ when $f$ changes to $f'$, by Hölder's inequality for the second. So the formula passes to the limit.
:::

::: solution exr:lsp-kr-converse
Let $\delta > 0$, and let the balls of radius $\delta$ about $f_1, \dots, f_N$ cover $\mathcal{F}$. Each $f \in \mathcal{F}$ has an $i$ with $\lVert f - f_i \rVert_p < \delta$.

1. $\lVert f \rVert_p < \max_i \lVert f_i \rVert_p + \delta$.
2. By @prop:lsp-translation there is $\eta > 0$ with $\lVert \tau_h f_i - f_i \rVert_p < \delta$ for all $i$ and $|h| < \eta$. Since $\tau_h$ keeps norms, $\lVert \tau_h f - f \rVert_p \le \lVert \tau_h (f - f_i) \rVert_p + \lVert \tau_h f_i - f_i \rVert_p + \lVert f_i - f \rVert_p < 3 \delta$.
3. For each $i$, $|f_i|^p \mathbf{1}_{\{|x| > R\}} \to 0$ as $R \to \infty$ under the bound $|f_i|^p$. So dominated convergence gives $R$ with $\lVert f_i \mathbf{1}_{\{|x| > R\}} \rVert_p < \delta$ for all $i$. Then $\lVert f \mathbf{1}_{\{|x| > R\}} \rVert_p < 2 \delta$.
:::
