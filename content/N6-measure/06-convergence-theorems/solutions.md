---
title: Solutions
---

## Check yourself

::: answer chk:mct-escape
1. Each $x$ lies in $[n, 2n]$ only for $\frac{x}{2} \le n \le x$, so $f_n(x) = 0$ for $n > x$ and $\int \lim_n f_n = 0$. But $\int f_n = n \to \infty$. The smallest envelope is $\sup_n f_n = \mathbf{1}_{[1, \infty)}$, since every $x \ge 1$ lies in $[n, 2n]$ for $n = \lfloor x \rfloor$.
2. No. For every $n$, $\sup_{(0, 1]} |t_n - 0| = n$, which does not tend to $0$.
3. $\int f_n = n^2 \cdot \frac1n = n \to \infty$, while $f_n \to 0$ at every point. The mass goes up, as for the spikes, and it grows without bound.
:::

::: answer chk:mct-monotone
1. $x^{-1/3} > n$ exactly when $x < n^{-3}$. So the integral is $n \cdot n^{-3} + \int_{n^{-3}}^1 x^{-1/3} \, dx = n^{-2} + \frac32 (1 - n^{-2}) = \frac32 - \frac{1}{2n^2}$, and the limit is $\frac32 = \int_0^1 x^{-1/3} \, dx$.
2. It gives $\psi_k \le \psi_{k + 1}$: each term $\varphi_{n, k}$ of the maximum $\psi_k$ is at most the term $\varphi_{n, k + 1}$ of $\psi_{k + 1}$. Without this the $\psi_k$ need not increase, and @thm:lint-simple-increasing does not apply.
3. $\nu([\frac12, 3]) = \int_{[1/2, 3]} 2 \cdot \mathbf{1}_{[0, 1]} \, dm = 2 \cdot \frac12 = 1$, and $\int x \, d\nu = \int_0^1 2x \, dx = 1$ by @eq:mct-density.
:::

::: answer chk:mct-fatou
1. $\liminf_n f_n = \min(\mathbf{1}_{[0, 1]}, 2 \cdot \mathbf{1}_{[0, 1/2]}) = \mathbf{1}_{[0, 1/2]}$, with integral $\frac12$. Every $\int f_n = 1$. So @eq:mct-fatou reads $\frac12 \le 1$.
2. $g_k = \inf_{n \ge k} f_n$ is the infimum of a sequence of measurable functions, and @thm:mfn-limits makes it measurable. The limit of $f_n$ need not exist, but the infimum always does.
3. $f_n = n^2 \mathbf{1}_{(0, 1/n)}$ on $\mathbb{R}$. At $x \le 0$ every $f_n(x) = 0$, and at $x > 0$, $f_n(x) = 0$ once $\frac1n \le x$. Its integral is $n$.
:::

::: answer chk:mct-dominated
1. Since $2nx \le 1 + n^2 x^2$, the functions are at most $\frac12$, an integrable envelope on $[0, 1]$. For $x > 0$ they tend to $0$. So the limit is $0$. A check: the integral is $\frac{\ln(1 + n^2)}{2n} \to 0$.
2. If $\int 2g = \infty$, the inequality reads $\infty \le \infty - \limsup_n \int |f_n - f|$, which says nothing, and $\infty - \infty$ has no meaning.
3. Yes: $m([0, 1]) = 1$, $|x^n| \le 1$, and $x^n \to 0$ for $x < 1$, so almost everywhere. The limit of $\int_0^1 x^n \, dx = \frac{1}{n + 1}$ is $0$.
:::

::: answer chk:mct-parameter
1. $\partial_t e^{tx} = x e^{tx}$, and for $|t| < 1$ it has the envelope $e$ on $[0, 1]$. So $F'(0) = \int_0^1 x \, dx = \frac12$. From the formula, $F(t) = \frac{e^t - 1}{t} = 1 + \frac{t}{2} + \frac{t^2}{6} + \cdots$, so $F'(0) = \frac12$.
2. An envelope for all $t > 0$ must be at least $\sup_{t > 0} e^{-tx} |\sin x| = |\sin x|$, which is not integrable on $(0, \infty)$.
3. $F(t) = t$ for $t \in [0, 1]$, which is continuous. At $t_0 = \frac12$, the map $t \mapsto \mathbf{1}_{[0, t]}(x)$ is continuous for every $x \ne \frac12$, so almost everywhere, and the constant $1$ is an integrable envelope on $[0, 1]$. So the theorem applies.
:::

::: answer chk:mct-uniform-integrability
1. For $M < 1$, $\tau(M) = \sup_A \mu(A) = \mu(X)$. For $M \ge 1$, $\{\mathbf{1}_A > M\} = \varnothing$, so $\tau(M) = 0$. The family is uniformly integrable.
2. Yes. $\int (n \mathbf{1}_{(0, 1/n^2)})^2 = n^2 \cdot \frac{1}{n^2} = 1$ for every $n$, so $\tau(M) \le \frac1M$ by the second fact.
3. Here $m([0, \infty)) = \infty$, so the constant $2M$ is not an integrable envelope. Indeed, for $M \ge 1$, $\varphi_M(w_n) = w_n$ and $\int |\varphi_M(w_n) - 0| = 1$ for every $n$.
:::

::: answer chk:mct-series
1. Here $\int_0^1 \frac{x^k}{k^2} \, dx = \frac{1}{k^2 (k + 1)}$, and these have a finite sum. So the integral is $\sum_{k \ge 1} \frac{(-1)^k}{k^2 (k + 1)}$.
2. The bound $\frac{1}{N (N + 1)^N}$ is about $2.9 \cdot 10^{-9}$ for $N = 8$ and $1.1 \cdot 10^{-10}$ for $N = 9$. So $N = 9$ terms.
3. $\sum_n \frac1n = \infty$. A point $x > 0$ lies in $[0, \frac1n]$ only for $n \le \frac1x$, and $0$ lies in all of them. So $\limsup_n A_n = \{0\}$, with measure $0$. A divergent sum does not force $\limsup_n A_n$ to be large.
:::

::: answer chk:mct-link-p1
1. Dominated convergence, with the envelope $|X|$: $|X_n| \le |X|$, and $X_n \to X$ at every outcome.
2. $\mathbb{E}[N] = 6$ and $\mu = \frac72$, so the mean of the sum is $21$. The die rolls are independent and $N$ is a stopping time.
3. There $\{N \ge 2\} = \{X_2 = 1\}$. This event is not independent of $X_2$.
:::

## Exercises

::: solution exr:mct-hypotheses
1. The functions increase to $\mathbf{1}_{[0, \infty)}$, and $\int f_n = n \to \infty = \int f$. The monotone convergence theorem applies. The dominated convergence theorem does not: the smallest envelope is $\mathbf{1}_{[0, \infty)}$, which is not integrable.
2. $x^n \to 0$ for $x < 1$, so $f = 0$ almost everywhere, and $\int_0^1 x^n \, dx = \frac{1}{n + 1} \to 0$. The constant $1$ is an integrable envelope on $[0, 1]$, so the dominated convergence theorem applies. The sequence decreases, so the monotone convergence theorem does not apply as stated, but @exr:mct-decreasing does.
3. $e^{-nx} \to 0$ for $x > 0$, so $f = 0$ almost everywhere, and $\int_0^\infty e^{-nx} \, dx = \frac1n \to 0$. The envelope $e^{-x}$ is integrable, so the dominated convergence theorem applies. Again the sequence decreases.
:::

::: solution exr:mct-nxn
$\int_0^1 n x^n \, dx = \frac{n}{n + 1} \to 1$. For $x < 1$, $n x^n \to 0$, so the limit is $0$ almost everywhere. The mass moves to the point $1$, as a spike. For $x$ near $1$, with $n = \lfloor \frac{1}{1 - x} \rfloor$, we get $n x^n \ge \frac{c}{1 - x}$ for a constant $c > 0$, since $x^n \ge x^{1/(1-x)} \to e^{-1}$. So $\sup_n n x^n \ge \frac{c}{1 - x}$ near $1$, and its integral is infinite.
:::

::: solution exr:mct-decreasing
Since $\int f_1 < \infty$, $f_1$ is finite almost everywhere (@prop:lint-finite-ae). Off this null set, $g_n = f_1 - f_n$ is defined, $0 \le g_1 \le g_2 \le \cdots$, and $g_n \to f_1 - f$. By @thm:mct-monotone, $\int (f_1 - f_n) \to \int (f_1 - f)$. All these integrals are finite, and $\int (f_1 - f_n) = \int f_1 - \int f_n$ by @thm:lint-additive, and in the same way for $f$. Subtract from $\int f_1$: $\int f_n \to \int f$. For $f_n = \mathbf{1}_{[n, \infty)}$ the limit is $0$, but every $\int f_n = \infty$.
:::

::: solution exr:mct-dct-example
Let $f_n(x) = (1 + \frac{x}{n})^{-n} \sin \frac{x}{n}$ on $[0, \infty)$. For $n \ge 2$, $(1 + \frac{x}{n})^n \ge (1 + \frac{x}{2})^2$, so $|f_n(x)| \le (1 + \frac{x}{2})^{-2}$, which has the integral $2$. For each $x$, $\sin \frac{x}{n} \to 0$ and the first factor is at most $1$, so $f_n(x) \to 0$. By @thm:mct-dominated the limit is $0$.
:::

::: solution exr:mct-gaussian-derivative
$\partial_t e^{-t x^2} = -x^2 e^{-t x^2}$, and for $t > \delta$ it has the envelope $x^2 e^{-\delta x^2}$, which is integrable on $[0, \infty)$. By @thm:mct-parameter-derivative on $(\delta, \infty)$, for every $\delta > 0$,
$$ -\int_0^\infty x^2 e^{-t x^2} \, dx = F'(t) = -\frac{\sqrt \pi}{4} t^{-3/2} . $$
At $t = 1$, $\int_0^\infty x^2 e^{-x^2} \, dx = \frac{\sqrt \pi}{4} \approx 0.4431$. Differentiate once more, with the envelope $x^4 e^{-\delta x^2}$: $\int_0^\infty x^4 e^{-t x^2} \, dx = \frac{3 \sqrt \pi}{8} t^{-5/2}$, so at $t = 1$ it is $\frac{3 \sqrt \pi}{8} \approx 0.6647$.
:::

::: solution exr:mct-fatou-strict
At each $x$, $f_n(x)$ takes the value $1$ for infinitely many $n$, and never less. So $\liminf_n f_n = 1$, with integral $1$, while every $\int f_n = \frac32$. So $1 < \frac32$. For the second question, take $f_n = 1 + n^2 \mathbf{1}_{(0, 1/n)}$ on $[0, 1]$. Then $\liminf_n f_n = 1$ at every point, and $\int f_n = 1 + n \to \infty$.
:::

::: solution exr:mct-density-chain
For measurable $A$, @eq:mct-density for $\nu$ with $f = h \mathbf{1}_A \ge 0$ gives $\rho(A) = \int_A h \, d\nu = \int h \mathbf{1}_A g \, d\mu = \int_A hg \, d\mu$. So $\rho = (hg) \cdot \mu$. In the example, $\rho([0, \frac12]) = \int_0^{1/2} 2x \, dx = \frac14$.
:::

::: solution exr:mct-series-limit
On $\mathbb{N}$ with counting measure, a function is a sequence, and its integral is its sum (@prop:lint-counting). The functions $k \mapsto a_{n, k}$ tend to $k \mapsto a_k$ at every point, with the envelope $k \mapsto b_k$, which is integrable since $\sum_k b_k < \infty$. So @thm:mct-dominated gives $\sum_k a_{n, k} \to \sum_k a_k$.

For the example, let $a_{n, k} = \binom{n}{k} n^{-k}$ for $k \le n$ and $0$ for $k > n$. Then
$$ a_{n, k} = \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n - 1}{n} \cdots \frac{n - k + 1}{n} , $$
so $0 \le a_{n, k} \le \frac{1}{k!}$ and $a_{n, k} \to \frac{1}{k!}$. With $b_k = \frac{1}{k!}$, the sums $\sum_k a_{n, k} = (1 + \frac1n)^n$ tend to $\sum_k \frac{1}{k!} = e$.
:::

::: solution exr:mct-second-dream
On $(0, 1]$, $x^x = e^{x \ln x} = \sum_{k \ge 0} \frac{(x \ln x)^k}{k!}$. As in the proof of @prop:mct-sophomore, $\int_0^1 \frac{|x \ln x|^k}{k!} \, dx = \frac{1}{(k + 1)^{k + 1}}$, and these have a finite sum. By @cor:mct-series-signed, since $(x \ln x)^k = (-1)^k |x \ln x|^k$,
$$ \int_0^1 x^x \, dx = \sum_{k \ge 0} \frac{(-1)^k}{(k + 1)^{k + 1}} = \sum_{n \ge 1} \frac{(-1)^{n + 1}}{n^n} . $$
The terms decrease to $0$ in absolute value, so the error after $N$ terms is at most the next term $(N + 1)^{-(N + 1)}$. For $N = 8$ it is $9^{-9} \approx 2.6 \cdot 10^{-9}$, and for $N = 9$ it is $10^{-10}$. The partial sum is $0.7834305082$ for $N = 8$ and $0.7834305108$ for $N = 9$, so $\int_0^1 x^x \, dx = 0.78343051$ to eight digits.
:::

::: solution exr:mct-lean
Mathlib states the lemma for any measure, with the sum of the measures in $[0, \infty]$.

```lean
import Mathlib.MeasureTheory.Measure.Basic
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli

open MeasureTheory Filter ENNReal

theorem borel_cantelli_one {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (s : ℕ → Set α) (hs : ∑' i, μ (s i) ≠ ∞) :
    μ (limsup s atTop) = 0 :=
  measure_limsup_atTop_eq_zero hs
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:mct-sinc-limit
1. Integration by parts gives
$$ \int_R^S h(x) \sin x \, dx = h(R) \cos R - h(S) \cos S + \int_R^S h'(x) \cos x \, dx . $$
Since $h' \le 0$, the last integral is at most $\int_R^S |h'| = h(R) - h(S)$ in absolute value. So the whole is at most $h(R) + h(S) + h(R) - h(S) = 2 h(R)$.
2. With $h(x) = \frac1x$, part 1 gives $\big| \int_R^S \frac{\sin x}{x} \, dx \big| \le \frac2R$ for $S > R$. So the integrals over $(0, R]$ form a Cauchy family as $R \to \infty$, and $I$ exists, with $\big| I - \int_0^R \frac{\sin x}{x} \, dx \big| \le \frac2R$. With $h(x) = \frac{e^{-tx}}{x}$, which decreases and has $h(R) \le \frac1R$, part 1 gives $\big| \int_R^S e^{-tx} \frac{\sin x}{x} \, dx \big| \le \frac2R$. Let $S \to \infty$. The integral of @eq:mct-sinc-laplace converges absolutely, so the integrals over $(0, S]$ tend to $F(t)$, and the bound follows.
3. On $(0, R]$, the functions $e^{-tx} \frac{\sin x}{x}$ tend to $\frac{\sin x}{x}$ as $t \to 0$, with the envelope $1$ on a set of finite measure. By @cor:mct-bounded, applied along any sequence $t_n \to 0$, the integrals converge. So, for every $R$,
$$ \limsup_{t \to 0} |F(t) - I| \le \frac2R + 0 + \frac2R . $$
Hence $F(t) \to I$. But $F(t) = \frac{\pi}{2} - \arctan t \to \frac{\pi}{2}$. So $I = \frac{\pi}{2}$.
:::

::: solution exr:mct-vitali-converse
Let $\varepsilon > 0$. Choose $N$ with $\int |f_n - f| < \varepsilon$ for $n > N$. The finitely many functions $f, f_1, \dots, f_N$ are integrable. By @thm:lint-absolute-continuity there is $\delta > 0$ with $\int_A |g| < \varepsilon$ whenever $\mu(A) < \delta$, for each of these $N + 1$ functions $g$. The integrals $\int |f_n|$ are bounded by some $C$, since $\int |f_n| \le \int |f| + \int |f_n - f|$. By @prop:lint-markov, $\mu(\{|f_n| > M\}) \le \frac{C}{M} < \delta$ for $M > \frac{C}{\delta}$. Then, for $n \le N$, $\int_{\{|f_n| > M\}} |f_n| < \varepsilon$. For $n > N$, with $A = \{|f_n| > M\}$,
$$ \int_A |f_n| \le \int_A |f_n - f| + \int_A |f| < \varepsilon + \varepsilon . $$
So $\tau(M) \le 2\varepsilon$ for all $M > \frac{C}{\delta}$.
:::

::: solution exr:mct-ui-equivalent
Let $\mathcal{F}$ be uniformly integrable. Part 1 is the third fact of @sec:mct-uniform-integrability. For part 2, choose $M$ with $\tau(M) < \frac{\varepsilon}{2}$ and put $\delta = \frac{\varepsilon}{2M}$. If $\mu(A) < \delta$, then
$$ \int_A |f| \le \int_{A \cap \{|f| \le M\}} |f| + \int_{\{|f| > M\}} |f| \le M \mu(A) + \tau(M) < \varepsilon . $$
Conversely, let parts 1 and 2 hold, with $\int |f| \le C$ for all $f \in \mathcal{F}$. Given $\varepsilon$, take $\delta$ from part 2. By @prop:lint-markov, $\mu(\{|f| > M\}) \le \frac{C}{M} < \delta$ for $M > \frac{C}{\delta}$ and every $f$. So $\int_{\{|f| > M\}} |f| < \varepsilon$ for all $f$, and $\tau(M) \le \varepsilon$.
:::

::: solution exr:mct-densities-converge
Since $(f - f_n)^+ \le f$, $f$ is integrable, and $(f - f_n)^+ \to 0$ almost everywhere, @thm:mct-dominated gives $\int (f - f_n)^+ \to 0$. For a real number $y$, $|y| = 2 y^+ - y$, so $|f_n - f| = 2 (f - f_n)^+ - (f - f_n)$, and
$$ \int |f_n - f| = 2 \int (f - f_n)^+ + \int f_n - \int f \to 0 + 0 . $$
The spikes have $\int t_n = 1$ but the limit $0$ has integral $0$, so $\int f_n \to \int f$ fails there. The condition $\int f_n \to \int f$ is exactly what stops mass from escaping.
:::

::: solution exr:mct-levi
Let $G = \sum_k g_k$. By @prop:mct-series, $\int G = \sum_k \int g_k < \infty$. So $G$ is integrable, and it is finite almost everywhere by @prop:lint-finite-ae.

For the second part, let $g_k = \frac1k \mathbf{1}_{[0, 1]}$. Then $\int g_k = \frac1k \to 0$, but $\sum_k g_k = \infty$ at every point of $[0, 1]$.
:::
