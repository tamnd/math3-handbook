---
title: Exercises
---

::: exercise exr:pexp-two-ways-exp {level=1}
Let $X$ be exponential with mean $1$, built on $\Omega = (0, 1)$ with the uniform probability as $X(\omega) = -\log(1 - \omega)$. Compute $\mathbb{E}[e^{X/2}]$ in two ways: as an integral over $\Omega$, and as an integral against the law of $X$. For which $\theta$ is $\mathbb{E}[e^{\theta X}]$ finite?
:::

::: exercise exr:pexp-markov-poisson {level=1}
Let $X$ be Poisson with mean $2$. Bound $\mathbb{P}(X \ge 6)$ with Markov's inequality, with Chebyshev's inequality, and with the Chernoff bound $\mathbb{P}(X \ge a) \le e^{-\theta a} \mathbb{E}[e^{\theta X}]$ at the best $\theta > 0$. Compare the three bounds with the exact value.
:::

::: exercise exr:pexp-geometric-tail {level=1}
Let $N$ be geometric on $\{1, 2, \ldots\}$ with the success probability $p$, so $\mathbb{P}(N > k) = (1 - p)^k$. Use the tail formula to find $\mathbb{E}[N]$. Then use $\mathbb{E}[N^2] = \sum_{k \ge 0} (2k + 1) \, \mathbb{P}(N > k)$ to find $\mathbb{E}[N^2]$ and the variance. Prove this formula for $\mathbb{E}[N^2]$ from the form $\mathbb{E}[X^p] = \int_0^\infty p t^{p-1} \, \mathbb{P}(X > t) \, dt$.
:::

::: exercise exr:pexp-l2-l1 {level=2}
Let $X_n \to X$ in $L^2$.

1. Show that $X_n \to X$ in $L^1$, and that $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
2. Show that $\mathbb{E}[X_n^2] \to \mathbb{E}[X^2]$ and $\operatorname{Var}(X_n) \to \operatorname{Var}(X)$. Hint: use the triangle inequality in $L^2$.
3. Give a sequence that converges in $L^1$ and not in $L^2$.
:::

::: exercise exr:pexp-ui-sums {level=2}
1. Let $(X_i)_{i \in I}$ and $(Y_i)_{i \in I}$ be uniformly integrable. Show that $(X_i + Y_i)_{i \in I}$ is uniformly integrable.
2. Let $X_1, X_2, \ldots$ be integrable with one common law, and let $\bar X_n = (X_1 + \cdots + X_n)/n$. Show that $(\bar X_n)$ is uniformly integrable. Hint: use the second form of @prop:pexp-ui-forms.
3. Deduce from Vitali's theorem that the weak law of P1 also holds in $L^1$: if $\bar X_n \to \mathbb{E}[X_1]$ in probability, then $\mathbb{E}|\bar X_n - \mathbb{E}[X_1]| \to 0$.
:::

::: exercise exr:pexp-typewriter {level=2}
For the typewriter of @ex:pexp-four-sequences:

1. Compute $\mathbb{E}|X_n|^p$ for each $p \ge 1$, and show that $X_n \to 0$ in each $L^p$.
2. Show that $\sup_n X_n = 1$ at each point. So the typewriter is dominated by the constant $1$. Why does the dominated convergence theorem not give almost sure convergence?
3. Show that the subsequence $n_k = 2^{k + 1} - 1$ converges to $0$ at each $\omega \in [0, 1)$.
:::

::: exercise exr:pexp-scheffe-normal {level=2}
Let $f_\mu$ be the density of the normal law with mean $\mu > 0$ and variance $1$.

1. Show that $f_\mu(x) > f_0(x)$ exactly when $x > \mu/2$.
2. Deduce that $\int |f_\mu - f_0| \, dx = 2\big(2\Phi(\mu/2) - 1\big)$, and find the event $A$ where $|P_\mu(A) - P_0(A)|$ is largest.
3. The example @ex:pexp-scheffe-normal takes $\mu = \frac1n$. Check its values for $n = 1$ and $n = 16$ from a table of $\Phi$ or with a program.
:::

::: exercise exr:pexp-wald-stopping {level=2}
Let $X_1, X_2, \ldots$ be independent and uniform on $[0, 1]$, and let $N$ be the first $n$ with $X_1 + \cdots + X_n > 1$.

1. Show that $\mathbb{P}(N > n) = 1/n!$ for $n \ge 0$, and deduce that $\mathbb{E}[N] = e$.
2. Show that $X_i$ is independent of the event $\{N \ge i\}$, and find $\mathbb{E}[X_1 + \cdots + X_N]$ with @prop:pexp-random-sum.
3. Show that $\mathbb{E}[X_1 + \cdots + X_{N - 1}] = e - 2$, with the density $s^{n-1}/(n-1)!$ of $X_1 + \cdots + X_n$ on $[0, 1]$. Deduce $\mathbb{E}[X_N]$. Is the last term $X_N$ uniform on $[0, 1]$?
:::

::: exercise exr:pexp-tilt-laws {level=2}
Use @eq:pexp-tilt to find the tilted law in each case.

1. $X$ is normal with mean $0$ and variance $\sigma^2$, tilted by $\theta$.
2. $X$ is exponential with the rate $\lambda$, tilted by $\theta < \lambda$.
3. $X$ is Poisson with the mean $\lambda$, tilted by $\theta$.

In each case check that the mean of the tilted law is $M'(\theta)/M(\theta)$.
:::

::: exercise exr:pexp-vitali-converse {level=3}
Prove the converse half of @thm:pexp-vitali: if $X_n$ and $X$ are integrable and $\mathbb{E}|X_n - X| \to 0$, then $(X_n)$ is uniformly integrable. Hint: for $\varepsilon > 0$ choose $n_0$ with $\mathbb{E}|X_n - X| < \varepsilon$ for $n > n_0$. Use part 1 of @prop:pexp-bounded-lp-ui for the finite family $X_1, \ldots, X_{n_0}, X$, and the second form of @prop:pexp-ui-forms.
:::

::: exercise exr:pexp-vallee-poussin-converse {level=3}
Prove the "only if" part of @thm:pexp-vallee-poussin. Let $(X_i)$ be uniformly integrable.

1. Choose $K_1 < K_2 < \cdots$ with $\sup_i \mathbb{E}\big[(|X_i| - K_j)^+\big] \le 2^{-j}$, which is possible since $(x - K)^+ \le x \mathbf{1}\{x > K\}$.
2. Put $G(x) = \sum_j (x - K_j)^+$. Show that $G$ is convex, nondecreasing and finite, and that $G(x)/x \to \infty$.
3. Show that $\sup_i \mathbb{E}[G(|X_i|)] \le 1$.
:::

::: exercise exr:pexp-density-machine {level=3}
Let $X$ have the density $f$, so that $\mu_X(B) = \int_B f \, dx$ for each Borel set $B$. Prove with the standard machine that $\mathbb{E}[g(X)] = \int g f \, dx$ for each Borel $g \ge 0$, and for each $g$ with $\int |g| f \, dx < \infty$. Which theorems of N6 do you use at each step? Deduce the formula of P1 for $\mathbb{E}[X]$ and for $\operatorname{Var}(X)$.
:::

::: exercise exr:pexp-metric-probability {level=3}
Let $d$ be the distance of @prop:pexp-metric-probability.

1. Show that $d(cX, 0) \ne |c| \, d(X, 0)$ in general, so $d$ does not come from a norm.
2. Show that a Cauchy sequence for $d$ converges in probability. Hint: take a subsequence with $d(X_{n_{k+1}}, X_{n_k}) < 4^{-k}$, and use the lemma of Borel and Cantelli.
3. Prove that no distance $\rho$ on the random variables has the property that $\rho(X_n, X) \to 0$ if and only if $X_n \to X$ almost surely. Use the typewriter and part 2 of @prop:pexp-subsequence.
:::

::: exercise exr:pexp-escape-ui {level=3}
Let $X_n \ge 0$ with $X_n \to X$ almost surely and $\mathbb{E}[X] < \infty$. Use @prop:pexp-escape, and not Vitali's theorem, to prove that $\mathbb{E}[X_n] \to \mathbb{E}[X]$ if and only if the family $(X_n)_{n \ge n_0}$ is uniformly integrable for some $n_0$. Why is the index $n_0$ needed in this statement, and why can it be dropped if each $X_n$ is integrable?
:::

::: exercise exr:pexp-vallee-poussin-1915 {level=4 source=vallee1915}
In his paper of 1915 on the Lebesgue integral, Charles de la Vallée Poussin studied when a limit of integrals is the integral of the limit. Read the part of the paper on the passage to the limit under the integral sign. State his condition in the language of this chapter and compare it with @thm:pexp-vallee-poussin. Then prove that a family that is bounded in the Orlicz sense, $\sup_i \mathbb{E}[|X_i| \log^+ |X_i|] < \infty$, is uniformly integrable, and give a family that is uniformly integrable and does not satisfy this bound.
:::

::: exercise exr:pexp-scheffe-1947 {level=4 source=scheffe1947}
Henry Scheffé published his lemma in 1947 under the title "A useful convergence theorem for probability distributions". Read the paper and state his theorem. Then prove these consequences.

1. If the densities $f_n$ tend to $f$ almost everywhere, then the laws converge in distribution.
2. The converse is false: the densities $f_n(x) = 1 + \sin(2\pi n x)$ on $[0, 1]$ have laws that converge in distribution to the uniform law, and $\int_0^1 |f_n - 1| \, dx = 2/\pi$ for each $n$.
3. Use part 2 to explain why convergence in distribution does not control $|P_n(A) - P(A)|$ for all events $A$ at once.
:::

::: exercise exr:pexp-ui-compute {level=2 compute=true}
Use `SupTailMean` of `examples/P3/integrability` to estimate $\sup_n \mathbb{E}[|X_n| \mathbf{1}\{|X_n| > K\}]$ over $n = 1, 2, 4, \ldots, 1024$ for the three families of @ex:pexp-ui-three-families, at $K = 1, 4, 16, 64$. Compare with the exact values. Then increase the number of draws for the Pareto family from $2 \times 10^5$ to $2 \times 10^6$ and explain why the estimate barely changes.
:::

::: exercise exr:pexp-lean {level=2 lean=true}
In Mathlib the law of $X$ under a measure `P` is `P.map X`, and `P.real s` is the probability of `s` as a real number. Prove the change of variables formula of @thm:pexp-change-variables for real $X$ and $g$, and Markov's inequality in the form $a \, \mathbb{P}(X \ge a) \le \mathbb{E}[X]$.

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ} (hX : Measurable X)
    {g : ℝ → ℝ} (hg : Measurable g) :
    ∫ x, g x ∂(P.map X) = ∫ ω, g (X ω) ∂P := by
  sorry

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ}
    (hX0 : 0 ≤ᵐ[P] X) (hXi : Integrable X P) (a : ℝ) :
    a * P.real {ω | a ≤ X ω} ≤ ∫ ω, X ω ∂P := by
  sorry
```
:::
