---
title: Solutions
---

## Check yourself

::: answer chk:pexp-two-ways
1. Over $\Omega$: $\int_0^1 \omega^2 \, d\omega = \frac13$. Against the law of $V$: $\int_0^1 v \cdot \frac{1}{2\sqrt{v}} \, dv = \int_0^1 \frac{\sqrt{v}}{2} \, dv = \frac13$.
2. The step from simple functions to a measurable $g \ge 0$ needs monotone convergence, to pass to the limit in $\mathbb{E}[g_k(X)]$ and in $\int g_k \, d\mu_X$. The simple functions are nonnegative so that they can increase to $g$ and the theorem applies; with signs, a mean of the form $\infty - \infty$ could appear.
3. No. $\mathbb{E}[X^2] = \int \frac{x^2 \, dx}{\pi (1 + x^2)} = \infty$, since the integrand tends to $\frac1\pi$.
:::

::: answer chk:pexp-inequalities
1. $\mathbb{P}(X \ge 3) = e^{-3} \approx 0.0498$, and Markov gives $\frac13$. Chebyshev gives $\mathbb{P}(|X - 1| \ge 2) \le \frac{1}{4}$, while the exact value is $\mathbb{P}(X \ge 3) \approx 0.0498$, since $X \ge 0$.
2. Take $p = 1$ and $q = 2$ in @prop:pexp-lyapunov.
3. $\mathbb{P}(X > 0) + \mathbb{P}(X > 1) + \mathbb{P}(X > 2) = 1 + \frac23 + \frac13 = 2$, which is $\mathbb{E}[X]$.
:::

::: answer chk:pexp-limits
1. $X_n \to 0$ almost surely, and $\mathbb{E}[X_n] = n \to \infty$. Dominated convergence fails, since there is no integrable variable above all $X_n$. Fatou's lemma holds and says $0 \le \infty$.
2. $\mathbb{E}[N] \cdot \frac12 = 4 \cdot \frac12 = 2$.
3. For $n > K$, $X_n \mathbf{1}\{X_n > K\} = X_n$, so the tail mean is $1$. For $n \le K$, $X_n \le K$, so the tail mean is $0$.
:::

::: answer chk:pexp-ui
1. Yes. $\mathbb{E}[X_n^2] = (\log n)^2 / n$ is bounded (its largest value is about $0.54$, near $n = 7$), so part 3 of @prop:pexp-bounded-lp-ui applies with $p = 2$.
2. $\mathbb{E}[X_n^2] = \sigma_n^2 \le 4$, so part 3 of @prop:pexp-bounded-lp-ui applies with $p = 2$.
3. $\mathbb{E}[|X| \mathbf{1}_A] \le 3 \, \mathbb{P}(A)$, so $\delta = \varepsilon / 3$ works.
:::

::: answer chk:pexp-vitali
1. $\bar X_n \to \frac12$ in probability, so $\bar X_n^2 \to \frac14$ in probability. The variables lie in $[0, 1]$, so they are uniformly integrable and $\mathbb{E}[\bar X_n^2] \to \frac14$. Indeed $\mathbb{E}[\bar X_n^2] = \frac14 + \frac{1}{4n}$.
2. By @thm:pexp-vitali, $\mathbb{E}|X_n - 0| \to 0$, and $\mathbb{E}[X_n] = \mathbb{E}|X_n|$.
3. The total variation distance is $\frac12 \cdot \frac{2}{n + 1} = \frac{1}{n + 1} = \frac{1}{10}$.
:::

::: answer chk:pexp-modes
1. $X_n = 0$ as soon as $n > 1/U$, so $X_n \to 0$ almost surely, hence in probability and in distribution. $\mathbb{E}|X_n| = 1/\sqrt{n} \to 0$, so it converges in $L^1$. $\mathbb{E}[X_n^2] = 1$, so it does not converge in $L^2$.
2. At $\omega = 0$, $X_{2^k}(0) = 1$ for each $k$, so this subsequence does not converge there. The subsequence $n_k = 2^{k + 1} - 1$ is the indicator of $[1 - 2^{-k}, 1)$, and it tends to $0$ at each $\omega \in [0, 1)$.
3. $\min(X_n, 1) = \mathbf{1}\{U < 1/n\}$, so $d(X_n, 0) = 1/n$.
:::

::: answer chk:pexp-change-measure
1. $\mathbb{Q}(\{6\}) = \frac16 \cdot \frac{6}{3.5} = \frac27$, and $\mathbb{E}_\mathbb{Q}[X] = \sum_k k \cdot \frac{k}{21} = \frac{91}{21} = \frac{13}{3}$.
2. The law under $\mathbb{Q}$ has the density $e^{\theta x - \theta^2/2} \cdot \frac{e^{-x^2/2}}{\sqrt{2\pi}} = \frac{e^{-(x - \theta)^2/2}}{\sqrt{2\pi}}$, the normal law with mean $\theta$ and variance $1$.
3. $\mathbb{Q}(\Omega) = \mathbb{E}[Z]$, and a probability must give $\Omega$ the value $1$.
:::

## Exercises

::: solution exr:pexp-two-ways-exp
Over $\Omega$: $e^{X/2} = (1 - \omega)^{-1/2}$, and $\int_0^1 (1 - \omega)^{-1/2} \, d\omega = 2$. Against the law: $\int_0^\infty e^{x/2} e^{-x} \, dx = 2$. In general $\mathbb{E}[e^{\theta X}] = \int_0^\infty e^{-(1 - \theta) x} \, dx$, which is $\frac{1}{1 - \theta}$ for $\theta < 1$ and infinite for $\theta \ge 1$.
:::

::: solution exr:pexp-markov-poisson
Markov: $\mathbb{P}(X \ge 6) \le \frac{2}{6} = \frac13$. Chebyshev: $\mathbb{P}(X \ge 6) \le \mathbb{P}(|X - 2| \ge 4) \le \frac{2}{16} = 0.125$. Chernoff: $\mathbb{E}[e^{\theta X}] = e^{2(e^\theta - 1)}$, and $-6\theta + 2(e^\theta - 1)$ is smallest at $e^\theta = 3$, which gives $e^{4} / 3^6 \approx 0.0749$. The exact value is $1 - e^{-2} \sum_{k=0}^{5} 2^k / k! \approx 0.0166$. Each bound uses more information than the one before, and each is better.
:::

::: solution exr:pexp-geometric-tail
With $q = 1 - p$: $\mathbb{E}[N] = \sum_{k \ge 0} q^k = \frac1p$, and $\mathbb{E}[N^2] = \sum_{k \ge 0} (2k + 1) q^k = \frac{2q}{p^2} + \frac1p = \frac{2 - p}{p^2}$. So $\operatorname{Var}(N) = \frac{2 - p}{p^2} - \frac{1}{p^2} = \frac{1 - p}{p^2}$. For the formula, take $p = 2$ in $\mathbb{E}[N^2] = \int_0^\infty 2t \, \mathbb{P}(N > t) \, dt$. On $[k, k + 1)$ the probability $\mathbb{P}(N > t)$ equals $\mathbb{P}(N > k)$, since $N$ has integer values, and $\int_k^{k+1} 2t \, dt = 2k + 1$.
:::

::: solution exr:pexp-l2-l1
1. By Lyapunov's inequality, $\mathbb{E}|X_n - X| \le (\mathbb{E}|X_n - X|^2)^{1/2} \to 0$, and $|\mathbb{E}[X_n] - \mathbb{E}[X]| \le \mathbb{E}|X_n - X|$.
2. Write $\|Y\|_2 = (\mathbb{E}[Y^2])^{1/2}$. The triangle inequality gives $\big|\|X_n\|_2 - \|X\|_2\big| \le \|X_n - X\|_2 \to 0$, so $\mathbb{E}[X_n^2] \to \mathbb{E}[X^2]$. With part 1, $\operatorname{Var}(X_n) = \mathbb{E}[X_n^2] - \mathbb{E}[X_n]^2 \to \operatorname{Var}(X)$.
3. $X_n = \sqrt{n} \, \mathbf{1}\{U < 1/n\}$ has $\mathbb{E}|X_n| = 1/\sqrt{n} \to 0$ and $\mathbb{E}[X_n^2] = 1$.
:::

::: solution exr:pexp-ui-sums
1. Use @prop:pexp-ui-forms. $\mathbb{E}|X_i + Y_i| \le \mathbb{E}|X_i| + \mathbb{E}|Y_i|$ is bounded. Given $\varepsilon$, take $\delta$ that works with $\varepsilon/2$ for both families; then $\mathbb{E}[|X_i + Y_i| \mathbf{1}_A] < \varepsilon$ when $\mathbb{P}(A) < \delta$.
2. $\mathbb{E}|\bar X_n| \le \mathbb{E}|X_1|$. For each $K$ and each $i$, $\mathbb{E}[|X_i| \mathbf{1}_A] \le K \, \mathbb{P}(A) + \mathbb{E}[|X_i| \mathbf{1}\{|X_i| > K\}]$, and the last term depends only on the law, so it equals $t(K) = \mathbb{E}[|X_1| \mathbf{1}\{|X_1| > K\}]$. Hence $\mathbb{E}[|\bar X_n| \mathbf{1}_A] \le \frac1n \sum_i \mathbb{E}[|X_i| \mathbf{1}_A] \le K \, \mathbb{P}(A) + t(K)$. Choose $K$ with $t(K) < \varepsilon/2$ and $\delta = \varepsilon/(2K)$.
3. By part 2 and @thm:pexp-vitali, with the limit the constant $\mathbb{E}[X_1]$.
:::

::: solution exr:pexp-typewriter
1. $|X_n|^p = X_n$ is the indicator of an interval of length $2^{-k}$ for $2^k \le n < 2^{k + 1}$, so $\mathbb{E}|X_n|^p = 2^{-k} \to 0$.
2. Each block covers $[0, 1)$, so each point lies in one interval of each block and $\sup_n X_n = 1$. The dominated convergence theorem assumes almost sure convergence and concludes convergence of the means. It never proves almost sure convergence.
3. $n_k = 2^{k + 1} - 1 = 2^k + (2^k - 1)$ is the indicator of $[1 - 2^{-k}, 1)$. For $\omega < 1$, this interval misses $\omega$ as soon as $2^{-k} < 1 - \omega$.
:::

::: solution exr:pexp-scheffe-normal
1. $f_\mu(x) / f_0(x) = e^{\mu x - \mu^2/2}$, which is greater than $1$ exactly when $x > \mu/2$.
2. By the proof of @prop:pexp-scheffe, $\int |f_\mu - f_0| = 2 \int (f_\mu - f_0)^+ = 2\big(P_\mu(X > \frac\mu2) - P_0(X > \frac\mu2)\big) = 2\big(\Phi(\frac\mu2) - (1 - \Phi(\frac\mu2))\big)$, which is $2(2\Phi(\mu/2) - 1)$. The largest difference is at $A = (\mu/2, \infty)$.
3. For $n = 1$, $\Phi(0.5) \approx 0.691462$ gives $0.765850$. For $n = 16$, $\Phi(1/32) \approx 0.512465$ gives $0.049860$.
:::

::: solution exr:pexp-wald-stopping
1. $N > n$ exactly when $X_1 + \cdots + X_n \le 1$, and this has the probability $1/n!$, the volume of the simplex $\{x_i \ge 0, \sum x_i \le 1\}$. By the tail formula, $\mathbb{E}[N] = \sum_{n \ge 0} 1/n! = e$.
2. $\{N \ge i\} = \{X_1 + \cdots + X_{i - 1} \le 1\}$ depends only on $X_1, \ldots, X_{i-1}$, so it is independent of $X_i$. Then $\mathbb{E}[X_1 + \cdots + X_N] = \frac12 e \approx 1.359$.
3. Let $S_n = X_1 + \cdots + X_n$. On $\{N = n + 1\}$ we have $S_{N-1} = S_n$, and $N = n + 1$ means $S_n \le 1 < S_n + X_{n+1}$, which has the probability $S_n$ given $S_n \le 1$. So $\mathbb{E}[S_{N - 1}] = \sum_{n \ge 1} \mathbb{E}[S_n^2 \mathbf{1}\{S_n \le 1\}] = \sum_{n \ge 1} \int_0^1 \frac{s^{n+1}}{(n-1)!} \, ds = \sum_{m \ge 0} \frac{1}{(m + 3) \, m!}$. This is $\int_0^1 x^2 e^x \, dx = e - 2$. Hence $\mathbb{E}[X_N] = \frac{e}{2} - (e - 2) = 2 - \frac{e}{2} \approx 0.641$. The last term is not uniform: the term that crosses the level $1$ tends to be large.
:::

::: solution exr:pexp-tilt-laws
1. $M(\theta) = e^{\sigma^2 \theta^2/2}$, and $e^{\theta x} e^{-x^2/(2\sigma^2)} \propto e^{-(x - \sigma^2 \theta)^2/(2\sigma^2)}$: the normal law with mean $\sigma^2 \theta$ and variance $\sigma^2$. $M'/M = \sigma^2 \theta$.
2. $M(\theta) = \frac{\lambda}{\lambda - \theta}$, and the tilted density is $(\lambda - \theta) e^{-(\lambda - \theta) x}$: exponential with the rate $\lambda - \theta$ and mean $\frac{1}{\lambda - \theta} = M'/M$.
3. $M(\theta) = e^{\lambda(e^\theta - 1)}$, and the tilted weights are proportional to $(\lambda e^\theta)^k / k!$: Poisson with mean $\lambda e^\theta = M'/M$.
:::

::: solution exr:pexp-vitali-converse
$\mathbb{E}|X_n| \le \mathbb{E}|X| + \mathbb{E}|X_n - X|$ is bounded. Fix $\varepsilon > 0$ and $n_0$ with $\mathbb{E}|X_n - X| < \varepsilon$ for $n > n_0$. The finite family $X_1, \ldots, X_{n_0}, X$ is uniformly integrable, so by @prop:pexp-ui-forms there is $\delta$ with $\mathbb{E}[|Y| \mathbf{1}_A] < \varepsilon$ for each $Y$ in it when $\mathbb{P}(A) < \delta$. For $n > n_0$, $\mathbb{E}[|X_n| \mathbf{1}_A] \le \mathbb{E}[|X| \mathbf{1}_A] + \mathbb{E}|X_n - X| < 2\varepsilon$. So both parts of @prop:pexp-ui-forms hold.
:::

::: solution exr:pexp-vallee-poussin-converse
1. For each $j$, uniform integrability gives $K$ with $\sup_i \mathbb{E}[|X_i| \mathbf{1}\{|X_i| > K\}] \le 2^{-j}$, and then $\sup_i \mathbb{E}[(|X_i| - K)^+] \le 2^{-j}$. Choose $K_j$ like this with $K_j > K_{j-1}$ and $K_j \ge j$.
2. Each $(x - K_j)^+$ is convex and nondecreasing, and for a fixed $x$ only the finitely many $j$ with $K_j < x$ contribute, so $G$ is finite, convex and nondecreasing. For $x \ge 2K_j$, each of the first $j$ terms is at least $x/2$, so $G(x) \ge jx/2$ and $G(x)/x \ge j/2$.
3. By monotone convergence for series, $\mathbb{E}[G(|X_i|)] = \sum_j \mathbb{E}[(|X_i| - K_j)^+] \le \sum_j 2^{-j} = 1$.
:::

::: solution exr:pexp-density-machine
For $g = \mathbf{1}_B$: $\mathbb{E}[\mathbf{1}_B(X)] = \mu_X(B) = \int \mathbf{1}_B f \, dx$, by the hypothesis. For simple $g \ge 0$: linearity of both sides. For measurable $g \ge 0$: simple $0 \le g_k \uparrow g$ (N6, @thm:mfn-simple-approx), then $g_k(X) \uparrow g(X)$ and $g_k f \uparrow g f$, and monotone convergence (N6, @thm:mct-monotone) on both sides. For $\int |g| f \, dx < \infty$: the case $g \ge 0$ applied to $|g|$ shows that $g(X)$ is integrable, and the parts $g^+$ and $g^-$ give the formula. With $g(x) = x$ this is $\mathbb{E}[X] = \int x f(x) \, dx$, and with $g(x) = (x - m)^2$ it is $\operatorname{Var}(X) = \int (x - m)^2 f(x) \, dx$, the formulas of P1.
:::

::: solution exr:pexp-metric-probability
1. For the constant $X = 1$: $d(2X, 0) = \min(2, 1) = 1$, but $2 \, d(X, 0) = 2$.
2. Choose $n_k$ with $d(X_m, X_{n_k}) < 4^{-k}$ for $m \ge n_k$. By the left inequality in the proof of @prop:pexp-metric-probability with $\varepsilon = 2^{-k}$, $\mathbb{P}(|X_{n_{k+1}} - X_{n_k}| > 2^{-k}) < 2^{-k}$. By the lemma of Borel and Cantelli, almost surely $|X_{n_{k+1}} - X_{n_k}| \le 2^{-k}$ for each large $k$, so $\sum_k |X_{n_{k+1}} - X_{n_k}| < \infty$ and $X_{n_k}$ converges almost surely to a limit $X$. Then $d(X_{n_k}, X) \to 0$ by dominated convergence, and $d(X_m, X) \le d(X_m, X_{n_k}) + d(X_{n_k}, X)$ is small for large $m$.
3. Suppose $\rho$ exists. The typewriter $X_n$ tends to $0$ in probability, so by part 2 of @prop:pexp-subsequence each subsequence has a further subsequence that tends to $0$ almost surely, that is in $\rho$. In a metric space this implies $\rho(X_n, 0) \to 0$: otherwise a subsequence stays at a distance $\ge \eta > 0$ from $0$, and none of its subsequences can tend to $0$. So the typewriter would converge almost surely, which it does not.
:::

::: solution exr:pexp-escape-ui
Since $(x - K)^+ \le x \mathbf{1}\{x > K\} \le 2 (x - K/2)^+$ for $x \ge 0$, the escape in @prop:pexp-escape is $0$ exactly when $\lim_K \limsup_n \mathbb{E}[X_n \mathbf{1}\{X_n > K\}] = 0$. Suppose that $\mathbb{E}[X_n] \to \mathbb{E}[X]$. Then $\mathbb{E}[X_n] < \infty$ for $n \ge n_0$. Given $\varepsilon$, choose $K$ and $n_1$ with $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}] < \varepsilon$ for $n \ge n_1$. The finitely many integrable $X_n$ with $n_0 \le n < n_1$ have tail means below $\varepsilon$ at some larger $K'$. So $(X_n)_{n \ge n_0}$ is uniformly integrable. The converse follows from the same inequality and @prop:pexp-escape. The index $n_0$ is needed because finitely many $X_n$ can have the mean $\infty$ without any effect on the limit, and a uniformly integrable family is integrable. If each $X_n$ is integrable, $n_0 = 1$ works.
:::

::: solution exr:pexp-vallee-poussin-1915
De la Vallée Poussin asked that the integrals $\int_A |f_n|$ be uniformly small on sets $A$ of small measure, the uniform absolute continuity of part 2 of @prop:pexp-ui-forms. He showed that on a set of finite measure this is equivalent to a bound $\sup_n \int G(|f_n|) < \infty$ with $G(x)/x \to \infty$. This is @thm:pexp-vallee-poussin. For the bound with $x \log^+ x$: the function $G(x) = x \log^+ x$ is $\ge 0$ and $G(x)/x = \log^+ x \to \infty$, so the "if" part of the theorem applies; its proof did not use convexity. A family that is uniformly integrable and fails the bound is the single variable $X \ge e$ with the density $c / (x^2 \log^2 x)$ on $[e, \infty)$. It is integrable, since $\int_e^\infty \frac{dx}{x \log^2 x} < \infty$, and $\mathbb{E}[X \log X] = c\int_e^\infty \frac{dx}{x \log x} = \infty$.
:::

::: solution exr:pexp-scheffe-1947
Scheffé's theorem says that if probability densities $f_n$ tend to a probability density $f$ almost everywhere, then $\int |f_n - f| \to 0$, and so $P_n(A) \to P(A)$ uniformly over all Borel sets $A$.

1. $|F_n(x) - F(x)| = |P_n((-\infty, x]) - P((-\infty, x])| \le \frac12 \int |f_n - f| \to 0$ at every $x$.
2. $F_n(x) = x + \frac{1 - \cos(2\pi n x)}{2\pi n} \to x$ for $x \in [0, 1]$, so $P_n \to$ the uniform law in distribution. But $\int_0^1 |\sin(2\pi n x)| \, dx = \frac{2}{\pi}$.
3. By @eq:pexp-total-variation there are events $A_n$ with $P_n(A_n) - P(A_n) = \frac1\pi$ for each $n$, for example the set where $\sin(2\pi n x) > 0$. Convergence in distribution controls each fixed interval, not all events at once.
:::

::: solution exr:pexp-ui-compute
With $200\,000$ draws the program prints the values of @ex:pexp-ui-three-families. They are about $1.019$ at each $K$ for the spikes, $0.706$, $0.176$, $0.045$, $0$ for the smaller spikes, and $16.2$ to $12.1$ for the Pareto family, whose exact values are above $1020$. In a sample of size $m$ the largest values are near $m$, so the estimate of $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}]$ is about $(n + 1)(K^{-1/n} - m^{-1/n}) \approx \log(m/K)$ for large $n$, plus noise. Ten times more draws add only about $\log 10 \approx 2.3$. To reach the exact value $1025$ the sample would need about $e^{1000}$ draws. The theory, not the simulation, shows that the family is not uniformly integrable.
:::

::: solution exr:pexp-lean
The first example is `MeasureTheory.integral_map`, which needs $X$ almost everywhere measurable and $g$ almost everywhere strongly measurable for the image measure. The second one is `MeasureTheory.mul_meas_ge_le_integral_of_nonneg`, Markov's inequality for the Bochner integral.

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ} (hX : Measurable X)
    {g : ℝ → ℝ} (hg : Measurable g) :
    ∫ x, g x ∂(P.map X) = ∫ ω, g (X ω) ∂P := by
  exact integral_map hX.aemeasurable hg.aestronglyMeasurable

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ}
    (hX0 : 0 ≤ᵐ[P] X) (hXi : Integrable X P) (a : ℝ) :
    a * P.real {ω | a ≤ X ω} ≤ ∫ ω, X ω ∂P := by
  exact mul_meas_ge_le_integral_of_nonneg hX0 hXi a
```

Neither statement needs `P` to be a probability. In the first, Mathlib also handles the case where $g$ is not integrable: both sides are then $0$ by the convention of the Bochner integral.
:::

::: hint exr:pexp-geometric-tail
On each interval $[k, k + 1)$ the function $t \mapsto \mathbb{P}(N > t)$ is constant.
:::

::: hint exr:pexp-escape-ui
Compare $(x - K)^+$ and $x \mathbf{1}\{x > K\}$ from both sides.
:::

::: hint exr:pexp-wald-stopping
For part 1, the volume of $\{x \in [0, 1]^n : x_1 + \cdots + x_n \le 1\}$ is $1/n!$.
:::
