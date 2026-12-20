---
title: Solutions
---

## Check yourself

::: answer chk:mconv-polya
1. Red has the probability $\frac23$, then blue $\frac14$ from $(3, 1)$, then red $\frac35$ from $(3, 2)$, so the sequence has the probability $\frac23 \cdot \frac14 \cdot \frac35 = \frac{1}{10}$. The formula for one sequence with $r = 2$, $b = 1$, $n = 3$ and $k = 2$ gives $B(4, 2) / B(2, 1) = \frac{1}{20} / \frac12 = \frac{1}{10}$. The three orders together give $\mathbb{P}(R_3 = 4) = \frac{3}{10}$, as in @eq:mconv-beta-binomial.
2. $M_2 = \frac12$ means one red draw in two, so $\mathbb{P}(R_2 = 2) = \frac13$.
3. Each draw changes the urn. For $r = b = 1$ the second draw is red with the probability $\frac23$ given a red first draw, but with the probability $\frac12$ in all.
:::

::: answer chk:mconv-upcrossings
1. The path rises from $0$ to $2$, falls to $-1$, rises to $1$, falls to $0$ and rises to $3$. That is $3$ upcrossings.
2. Here $b - a = 1$ and $(X_n + \frac12)^+ \le \frac32$, so $\mathbb{E}\big[U_n[-\frac12, \frac12]\big] \le \frac32$ for each $n$.
3. During the last open trade, $X$ can fall far below $a$, and this loss has no bound. For $Y$ the open trade has gained $Y_n \ge 0$, so the bound holds with no loss term.
:::

::: answer chk:mconv-doob
1. No. $\mathbb{E}\lvert S_n \rvert$ grows like $\sqrt{2n / \pi}$, so it is not bounded. The walk does not converge, since each step changes it by $1$.
2. $(X_n)$ is a nonnegative martingale (@prop:mart-examples), so it converges almost surely by @prop:mconv-supermartingale. Since $\log x \le x - 1$ with equality only at $x = 1$, and $\xi_1$ is not constant, $\mathbb{E}[\log \xi_1] < \mathbb{E}[\xi_1] - 1 = 0$, where the value $-\infty$ is allowed. Let $Y_k = \max(\log \xi_k, -K)$. The $Y_1$ decrease to $\log \xi_1$ as $K$ grows and are at most $\xi_1 - 1$, so by monotone convergence $\mathbb{E}[Y_1] < 0$ for a large $K$. The strong law gives $\frac1n \sum_{k \le n} Y_k \to \mathbb{E}[Y_1]$, and $\log X_n \le \sum_{k \le n} Y_k$. So $\log X_n \to -\infty$ and $X_n \to 0$.
3. The walk reaches $1$ almost surely, so $X_\infty = 1$ and $\mathbb{E}[X_\infty] = 1 \ne 0$. The convergence is not in $L^1$. The few walks that have not stopped are far below $0$, and they keep the mean at $0$.
:::

::: answer chk:mconv-ui
1. $X_n = 2^n$ with the probability $2^{-n}$ and $X_n = 0$ otherwise. So $X_n \to 0$ almost surely, while $\mathbb{E}[X_n] = 1$. The convergence is not in $L^1$, so by @thm:mconv-ui the martingale is not uniformly integrable and not closed.
2. If $\lvert X_n \rvert \le c$, then $\mathbb{E}[\lvert X_n \rvert ; \lvert X_n \rvert > K] = 0$ for $K \ge c$. So the martingale is uniformly integrable, and it converges in $L^1$ by @thm:mconv-ui.
3. None of them holds. $X_n \to 1$ almost surely, but $\mathbb{E}[X_n] = 0$, so statement 2 fails. Then statements 1 and 3 fail too, since the three are equivalent.
:::

::: answer chk:mconv-levy-upward
1. $\mathcal{D}_1$ has the atoms $[0, \frac12)$ and $[\frac12, 1)$. On the first, $\mathbb{E}[U^2 \mid \mathcal{D}_1] = 2 \int_0^{1/2} u^2 \, du = \frac{1}{12}$. On the second, it is $2 \int_{1/2}^1 u^2 \, du = \frac{7}{12} = 0.583333$, the value at $U = 0.7$.
2. Then $\mathcal{F}_\infty = \mathcal{F}_0$, and the theorem says that the constant sequence $\mathbb{E}[X \mid \mathcal{F}_0]$ converges to itself. It says nothing new.
3. For the $f$ that are constant on each dyadic interval of length $2^{-N}$, up to a null set. These are the $f$ measurable for $\mathcal{D}_N$.
:::

::: answer chk:mconv-zero-one
1. After a blue draw the urn holds $1$ red and $2$ blue balls, so $M_\infty$ has the density $\beta_{1,2}(\theta) = 2(1 - \theta)$. Then $\mathbb{P}(A \mid \mathcal{F}_1) = \int_{1/2}^1 2(1 - \theta) \, d\theta = \frac14$.
2. No. $A$ is a tail event, so it is independent of $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$. Then $\mathbb{P}(A \mid \mathcal{F}_n) = \mathbb{P}(A)$, which is $0$ or $1$.
3. Here $\mathcal{F}_\infty = \sigma(X_1)$ and $\mathbb{P}(A \mid \mathcal{F}_n) = \mathbb{P}(A \mid X_1)$ for each $n$. This equals $1_A$ exactly when $A$ agrees almost surely with an event of $\sigma(X_1)$: $\emptyset$, $\Omega$, $\{X_1 = 1\}$ or $\{X_1 = 0\}$.
:::

::: answer chk:mconv-backward
1. The outcomes with $S_3 = 1$ are $100$, $010$ and $001$, each with the probability $\frac18$. $X_1 = 1$ in one of them, so $\mathbb{E}[X_1 \mid S_3 = 1] = \frac13$.
2. A backward martingale is $X_n = \mathbb{E}[X_0 \mid \mathcal{G}_n]$, closed by its first term, so @prop:mconv-cexp-ui applies. A forward martingale need not have a variable that closes it, as the walk stopped at $1$ shows.
3. In the claim that $(X_k, S_n)$ and $(X_1, S_n)$ have the same law. A swap of $X_1$ and $X_k$ leaves the law of the sequence unchanged when the $X_k$ are independent with one law.
:::

::: answer chk:mconv-likelihood
1. $g_k(1) = 1 + 2\varepsilon_k$ and $g_k(0) = 1 - 2\varepsilon_k$, so $\rho_k = \frac12 \sqrt{1 + 2\varepsilon_k} + \frac12 \sqrt{1 - 2\varepsilon_k} = 1 - \frac12 \varepsilon_k^2 + O(\varepsilon_k^4)$. So $\prod_k \rho_k > 0$ exactly when $\sum_k \varepsilon_k^2 < \infty$.
2. Each $g_k = 1$, so $L_n = 1$ and $L_\infty = 1$.
3. $M_n \to 0$ almost surely but not in $L^1$, so $(M_n)$ is not uniformly integrable. Its mean sits on rare paths where $M_n$ is large. Fatou's lemma gives only $\mathbb{E}[M_\infty] \le 1$.
:::

## Exercises

::: solution exr:mconv-urn-one-two
1. By @prop:mconv-polya, $M_\infty$ has the density $\beta_{1,2}(\theta) = 2(1 - \theta)$, so $\mathbb{E}[M_\infty] = \int_0^1 2\theta(1 - \theta) \, d\theta = \frac13$.
2. $\int_{1/2}^1 2(1 - \theta) \, d\theta = \frac14$.
3. Directly, $\frac13 \cdot \frac24 = \frac16$. By @eq:mconv-mixture, the probability is $\int_0^1 \theta^2 \cdot 2(1 - \theta) \, d\theta = 2\big(\frac13 - \frac14\big) = \frac16$.
:::

::: solution exr:mconv-upcrossing-list
Number the terms from $0$. For $[0, 2]$ the upcrossings are the pairs of times $(1, 2)$, $(3, 4)$ and $(5, 7)$, so there are $3$. For $[-1, 3]$ they are $(1, 2)$ and $(5, 7)$, so there are $2$.
:::

::: solution exr:mconv-bounded
1. The family is dominated by the constant $K$, so it is uniformly integrable (@prop:pexp-bounded-lp-ui). @thm:mconv-ui gives both claims.
2. By @thm:mconv-doob, $X_n$ converges almost surely to a finite limit. A convergent sequence of integers is constant from some index on.
:::

::: solution exr:mconv-urn-hit
1. $(M_n)$ is bounded, so it is uniformly integrable, and part 2 of @prop:mconv-ui-stopping gives $\mathbb{E}[M_\tau] = \mathbb{E}[M_\infty] = \mathbb{E}[M_0] = \frac12$. On $\{\tau < \infty\}$, $M_\tau \ge \frac34$, and on $\{\tau = \infty\}$, $M_\tau = M_\infty \ge 0$. So $\frac12 \ge \frac34 \, \mathbb{P}(\tau < \infty)$.
2. On $\{M_\infty > \frac34\}$, $M_n > \frac34$ for each large $n$, so $\tau < \infty$. Since $M_\infty$ is uniform, $\mathbb{P}(\tau < \infty) \ge \mathbb{P}(M_\infty > \frac34) = \frac14$.
:::

::: solution exr:mconv-branching-l2
1. Given $\mathcal{F}_n$, $Z_{n+1}$ is a sum of $Z_n$ independent offspring counts, so $\mathbb{E}[Z_{n+1}^2 \mid \mathcal{F}_n] = \sigma^2 Z_n + m^2 Z_n^2$. Divide by $m^{2n+2}$.
2. Take means: $\mathbb{E}[W_{n+1}^2] = \mathbb{E}[W_n^2] + \sigma^2 m^n / m^{2n+2} = \mathbb{E}[W_n^2] + \sigma^2 m^{-n-2}$. With $W_0 = 1$ and $\mathbb{E}[W_n] = 1$,
$$ \operatorname{Var}(W_n) = \sum_{k=0}^{n-1} \sigma^2 m^{-k-2} = \frac{\sigma^2 (1 - m^{-n})}{m (m - 1)} . $$
3. So $\mathbb{E}[W_n^2] \le 1 + \sigma^2 / (m(m - 1))$, and @prop:mconv-lp gives $W_n \to W$ in $L^2$, so also in $L^1$. Then $\mathbb{E}[W] = \lim_n \mathbb{E}[W_n] = 1$, and $W \ge 0$, so $\mathbb{P}(W > 0) > 0$.
4. Here $m = \frac54$ and $\sigma^2 = \frac94 - \frac{25}{16} = \frac{11}{16}$, so $\operatorname{Var}(W) = \frac{11}{16} \big/ \frac{5}{16} = \frac{11}{5}$. Then $\operatorname{Var}(W_{30}) = \frac{11}{5}(1 - 0.8^{30}) = 2.1973$, against $2.2266$ in the run.
:::

::: solution exr:mconv-double-or-nothing
1. $M_n = 0$ as soon as some $\xi_k = 0$, and $\mathbb{P}(\xi_1, \ldots, \xi_n \ne 0) = 2^{-n} \to 0$. So $M_n \to 0$ almost surely while $\mathbb{E}[M_n] = 1$. There is no convergence in $L^1$, so by @thm:mconv-ui the family is not uniformly integrable.
2. $\rho_k = \frac12 \sqrt{2} = 0.7071$, so $\prod_k \rho_k = 0$, and part 2 of @thm:mconv-kakutani gives $M_\infty = 0$, as in part 1.
3. If it were uniformly integrable, @thm:mconv-ui would give $M_n \to M_\infty$ in $L^1$, and $\mathbb{E}[M_\infty] = \mathbb{E}[M_0] = 1$.
:::

::: solution exr:mconv-dyadic-square
1. With $h = 2^{-n}$, the average is $\frac1h \int_{jh}^{(j+1)h} u^2 \, du = \frac{h^2}{3} \big(3j^2 + 3j + 1\big)$.
2. Both $U^2$ and the average lie in $[(jh)^2, ((j+1)h)^2]$, an interval of length $(2j + 1) h^2 \le 2h$, since $(j + 1) h \le 1$. For $U = 0.7$ and $n = 8$, $j = 179$, the average is $96\,661 / 196\,608 = 0.491643$, and the error $0.001643$ is below $2^{-7} = 0.0078$.
:::

::: solution exr:mconv-l2-cauchy
1. For $m < n$, the orthogonality of the increments gives $\mathbb{E}[(X_n - X_m)^2] = \sum_{k=m+1}^n \mathbb{E}[D_k^2]$. By @eq:mconv-orthogonal the series $\sum_k \mathbb{E}[D_k^2]$ converges, so its tails tend to $0$.
2. $X_n = \sum_{k \le n} \varepsilon_k / k$ is a martingale with $\mathbb{E}[X_n^2] = \sum_{k \le n} k^{-2} \le \frac{\pi^2}{6}$. By @prop:mconv-lp it converges almost surely and in $L^2$. The sum has the mean $0$ and the variance $\frac{\pi^2}{6}$.
:::

::: solution exr:mconv-polya-general
Let $R_n$ and $T_n = r + b + nc$ be the red and the total counts, and $M_n = R_n / T_n$. Then
$$ \mathbb{E}[R_{n+1} \mid \mathcal{F}_n] = R_n + c M_n = R_n \frac{T_n + c}{T_n} , $$
so $(M_n)$ is a bounded martingale, and it converges almost surely. A sequence of $n$ draws with $k$ red has the probability
$$ \frac{\prod_{i<k} (r + ic) \, \prod_{i<n-k} (b + ic)}{\prod_{i<n} (r + b + ic)} = \frac{B(r/c + k, \, b/c + n - k)}{B(r/c, \, b/c)} , $$
after dividing each factor by $c$. This is the formula of @sec:mconv-polya with $r/c$ and $b/c$ in place of $r$ and $b$, and the proof of @prop:mconv-polya works for real parameters. So the limit has the beta density $\beta_{r/c, \, b/c}$.
:::

::: solution exr:mconv-levy-borel-cantelli
1. $M_n$ is integrable, and $\mathbb{E}[1_{A_{n+1}} - p_{n+1} \mid \mathcal{F}_n] = 0$ by the definition of $p_{n+1}$.
2. Each $p_k$ is $\mathcal{F}_{k-1}$-measurable, so $\{\tau = n\}$ is decided by $p_1, \ldots, p_{n+1}$, which are $\mathcal{F}_n$-measurable. Up to time $\tau \wedge n$ the sum of the $p_k$ is at most $K$, so $M_{\tau \wedge n} \ge -\sum_{k \le \tau \wedge n} p_k \ge -K$.
3. The stopped martingale $-M_{\tau \wedge n}$ has $(-M_{\tau \wedge n})^+ \le K$, so it converges almost surely by @thm:mconv-doob. On $\{\sum_n p_n \le K\}$, $\tau = \infty$, so $M_n$ converges, and $\sum_{k \le n} 1_{A_k} = M_n + \sum_{k \le n} p_k$ stays bounded. Take the union over $K = 1, 2, \ldots$.
:::

::: solution exr:mconv-tail-zero-one
1. The path $1, -1, 1, -1, \ldots$ has $S_n = 0$ for each even $n$. Change its first step to $-1$. Then each $S_n$ drops by $2$, so $S_n \in \{-1, -2\}$ for $n \ge 1$ and the new path is not in $A$. The two paths agree from the second step on, so $A \notin \sigma(X_2, X_3, \ldots)$.
2. A permutation of $X_1, \ldots, X_n$ does not change $S_m$ for $m \ge n$, so it does not change $A$. @thm:indep-hewitt-savage applies.
3. Fix $k \ge 1$ and let $\tau_k = \min\{n : S_n = k\}$. The stopped walk $S_{\tau_k \wedge n}$ is a martingale (@prop:mart-stopped) with values at most $k$, so it converges almost surely by @thm:mconv-doob. Its steps are $\pm 1$ before $\tau_k$, so $\tau_k < \infty$. By symmetry the walk reaches $-k$ too. So $\limsup_n S_n = \infty$ and $\liminf_n S_n = -\infty$ almost surely. Between a positive value and a later negative value, a walk with steps $\pm 1$ passes through $0$. So $\mathbb{P}(A) = 1$.
:::

::: solution exr:mconv-doob1953
1. Doob asks that $\sup_n \mathbb{E}\lvert x_n \rvert < \infty$, which is the condition of @thm:mconv-doob.
2. As $n \to -\infty$ he proves convergence with no condition, since the value at the top index closes the martingale. For a martingale the convergence holds also in $L^1$. This is @thm:mconv-backward.
3. For an integrable $x$ and a monotone family of σ-algebras, he finds the limit of $\mathbb{E}[x \mid \mathcal{F}_n]$: it is $\mathbb{E}[x \mid \mathcal{F}_\infty]$ for an increasing family and the conditional expectation given the intersection for a decreasing family. These are @thm:mconv-levy-upward and @thm:mconv-backward.
:::

::: solution exr:mconv-kakutani1948
1. $\int (\sqrt{g} - 1)^2 \, d\mu = \int g \, d\mu - 2 \int \sqrt{g} \, d\mu + 1 = 2 - 2\rho$.
2. Use $1 - x \le -\log x$ for $x \in (0, 1]$, and $-\log x \le 2(1 - x)$ for $x \in [\frac12, 1]$. If $\prod_k \rho_k > 0$, then $\sum_k (1 - \rho_k) \le -\sum_k \log \rho_k < \infty$. If $\sum_k (1 - \rho_k) < \infty$, then $\rho_k \ge \frac12$ for each large $k$, and the second bound gives $-\sum_k \log \rho_k < \infty$.
3. Kakutani proves that, for equivalent factors, the infinite product measures are equivalent when $\prod_k \rho(\mu_k, \nu_k) > 0$ and orthogonal when it is $0$. This is @prop:mconv-kakutani-measures. He works with the integrals $\rho$ directly, not with martingales.
:::

::: solution exr:mconv-ks-compute
1. The seeds $1$ to $5$ give $0.00597$, $0.00292$, $0.00258$, $0.00333$ and $0.00210$. These are of the size $1/\sqrt{10^5} = 0.0032$ of the sampling error. The law of $M_{1000}$ itself is at the distance $1/1002$ from the uniform law.
2. With seed $3$, the distance to $\beta_{1,2}$ is $0.00261$ and the distance to the uniform law is $0.25074$. The exact value is $\max_\theta \big((2\theta - \theta^2) - \theta\big) = \max_\theta \theta(1 - \theta) = \frac14$.
3. $M_{10}$ takes the values $(k + 1)/12$ for $k = 0, \ldots, 10$, each with the probability $\frac{1}{11}$ (@exr:mart-polya). Its distance to the uniform law is $\frac{1}{12}$, at the end points, and all five seeds give $0.08333$. In general the distance is $1/(n + 2)$.
:::

::: solution exr:mconv-lean-convergence
Bound the supremum of the norms by $R$, which is finite, and apply the Mathlib theorem to the submartingale $X$.

```lean
open MeasureTheory Filter Topology
open scoped ENNReal NNReal

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} (hX : Martingale X 𝒢 μ) (R : ℝ≥0)
    (hbdd : ∀ n, eLpNorm (X n) 1 μ ≤ R) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => X n ω) atTop (𝓝 c) := by
  have h : ⨆ n, eLpNorm (X n) 1 μ < ∞ := lt_of_le_of_lt (iSup_le hbdd) ENNReal.coe_lt_top
  filter_upwards [hX.submartingale.ae_tendsto_limitProcess h] with ω hω
  exact ⟨_, hω⟩
```
:::
