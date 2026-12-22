---
title: Exercises
---

::: exercise exr:lln-sample-size {level=1}
Use Chebyshev's inequality, in the form of @thm:weak-law, to find a sample size $n$ in each case.

1. A die is fair. How many rolls make the mean of the rolls lie within $0.1$ of $3.5$ with the probability at least $0.95$?
2. A coin shows heads with an unknown probability $p$. How many tosses make the frequency of heads lie within $0.01$ of $p$ with the probability at least $0.9$, for each $p$?
3. A machine fills bottles with a mean of 500 ml and a standard deviation of 2 ml. How many bottles make the mean content lie within $0.5$ ml of 500 ml with the probability at least $0.99$?
:::

::: exercise exr:lln-weak-law-examples {level=1}
Let $X_1, X_2, \ldots$ be i.i.d. For each law, say whether @thm:weak-law applies, and if it does, give the limit of $\overline{X}_n$.

1. Poisson with the mean $3$ (@def:poisson).
2. Exponential with the rate $2$ (@def:exponential-law).
3. Uniform on $\{-1, 0, 1\}$.
4. The Cauchy law (@def:cauchy-law).
5. The density $\frac{3}{2} x^{-5/2}$ on $[1, \infty)$. Here the mean is finite and the variance is infinite. Which result of @sec:lln-weak-law applies?
:::

::: exercise exr:lln-modes-examples {level=1}
Let $U$ be uniform on $[0, 1]$. For each sequence, decide whether it converges in probability, almost surely and in distribution, and find the limit.

1. $X_n = \frac{U}{n}$.
2. $X_n = U^n$.
3. $X_n = n \, \mathbf{1}_{\{U \le 1/n\}}$. Also compute $\mathbb{E}[X_n]$. Does $\mathbb{E}[X_n]$ tend to the mean of the limit?
4. $X_n = (-1)^n U$.
:::

::: exercise exr:lln-chernoff-binomial {level=2}
Let $S_n$ be binomial with the parameters $n$ and $p$, and let $p < a < 1$.

1. Use @thm:chernoff-bound with the mgf $(1 - p + pe^t)^n$ to show that $\mathbb{P}(S_n \ge an) \le e^{-n D(a \| p)}$, where $D(a \| p) = a \ln\frac ap + (1 - a) \ln\frac{1 - a}{1 - p}$.
2. Show that $D(a \| p) > 0$, and that $D(a \| p) \ge 2(a - p)^2$. Compare with @thm:hoeffding.
3. For $n = 100$, $p = 0.1$ and $a = 0.2$, compute the Chernoff bound, the Chebyshev bound for $\mathbb{P}(|S_n - 10| \ge 10)$, and the exact value $0.0020$.
:::

::: exercise exr:lln-chernoff-poisson {level=2}
Let $X$ be Poisson with the mean $\lambda$, so that $\mathbb{E}[e^{tX}] = e^{\lambda(e^t - 1)}$.

1. For $a > \lambda$, show that $\mathbb{P}(X \ge a) \le e^{-\lambda} \left( \frac{e\lambda}{a} \right)^a$.
2. Compute the bound for $\lambda = 2$ and $a = 6$, and compare with the exact value $0.0166$ and with Markov's inequality.
:::

::: exercise exr:lln-chernoff-normal {level=2}
Let $Z$ be standard normal, with $\mathbb{E}[e^{tZ}] = e^{t^2/2}$ (@prop:mgf-normal).

1. Show that $\mathbb{P}(Z \ge a) \le e^{-a^2/2}$ for $a > 0$.
2. For $a = 3$, compare the bound $0.0111$ with the true value $0.00135$ and with the Chebyshev bound for $\mathbb{P}(|Z| \ge 3)$.
3. Let $Z_1, \ldots, Z_n$ be i.i.d. standard normal. Bound $\mathbb{P}(\overline{Z}_n \ge \varepsilon)$ with the same method.
:::

::: exercise exr:lln-typewriter {level=2}
Prove the claims of @ex:lln-typewriter in full.

1. Write each $n \ge 1$ as $n + 1 = 2^k + j$ with $k \ge 1$ and $0 \le j < 2^k$. Show that piece number $n$ is $[\frac{j}{2^k}, \frac{j + 1}{2^k}]$, that $\mathbb{P}(X_n \ne 0) = 2^{-k}$, and that $X_n \to 0$ in probability.
2. Show that for each $\omega \in [0, 1]$ and each $k \ge 1$, there is an $n$ with $2^k \le n + 1 < 2^{k+1}$ and $X_n(\omega) = 1$. Conclude that $X_n(\omega)$ converges for no $\omega$.
3. Find a subsequence $n_1 < n_2 < \cdots$ with $X_{n_k} \to 0$ almost surely.
:::

::: exercise exr:lln-subsequence {level=2}
Let $X_n \to X$ in probability. Show that there is a subsequence $n_1 < n_2 < \cdots$ with $X_{n_k} \to X$ almost surely. Choose $n_k$ with $\mathbb{P}(|X_{n_k} - X| > 2^{-k}) \le 2^{-k}$, and use @thm:borel-cantelli-first.
:::

::: exercise exr:lln-constant-limit {level=2}
Let $c$ be a number, and let $X_n \to c$ in distribution. Show that $X_n \to c$ in probability. So, when the limit is a constant, the two modes are the same, unlike in @ex:lln-flip.
:::

::: exercise exr:lln-uncorrelated {level=2}
Let $X_1, X_2, \ldots$ have the same mean $\mu$ and variances at most $\sigma^2$, and let $\operatorname{Cov}(X_i, X_j) = 0$ for $i \ne j$ (@def:covariance).

1. Show that $\operatorname{Var}(S_n) \le n\sigma^2$, and that $\overline{X}_n \to \mu$ in probability.
2. Let $Y_1, Y_2, \ldots$ be i.i.d. with $\mathbb{P}(Y_i = 1) = \mathbb{P}(Y_i = -1) = \frac12$. Let the sequence $X_1, X_2, \ldots$ be $Y_1, Y_2, Y_1 Y_2, Y_3, Y_4, Y_3 Y_4, \ldots$, in blocks of three. Show that the $X_n$ are pairwise uncorrelated but not independent, and find the limit of $\overline{X}_n$.
3. Now let only $\operatorname{Cov}(X_i, X_j) \le c^{|i - j|}$ for a constant $0 \le c < 1$. Show that the weak law still holds.
:::

::: exercise exr:lln-hoeffding-poll {level=2}
A poll asks $n$ people, chosen independently, whether they support a plan. Let $p$ be the true fraction of support.

1. Find $n$ such that the poll fraction is within $0.02$ of $p$ with the probability at least $0.99$, by Chebyshev and by @thm:hoeffding.
2. The poll uses $n = 2500$ and finds the fraction $0.52$. Give the Hoeffding interval at the risk $\delta = 0.05$. Can you say that most people support the plan?
3. A newspaper runs 20 such polls a year, each at the risk $0.05$. Use the union bound to bound the probability that some interval of the year misses its $p$.
:::

::: exercise exr:lln-hoeffding-sum {level=2}
A shop rounds each of 100 bills to the nearest euro. The rounding errors are independent and uniform on $[-0.5, 0.5]$. Let $S$ be the total error.

1. Use the first form of @thm:hoeffding to bound $\mathbb{P}(|S| \ge 10)$ and $\mathbb{P}(|S| \ge 20)$.
2. Bound the same probabilities with Chebyshev's inequality. The variance of the uniform law on $[-0.5, 0.5]$ is $\frac{1}{12}$.
3. Which bound is better for 10 euros, and which for 20 euros? Explain, with the information that each inequality uses.
:::

::: exercise exr:lln-monte-carlo-ball {level=2 compute=true}
This exercise uses the package `examples/P1/montecarlo`.

1. The unit ball in $\mathbb{R}^{10}$ has the volume $\frac{\pi^5}{120} \approx 2.550$. Write a program that draws $n$ points uniformly in the cube $[-1, 1]^{10}$ and counts the points in the ball. Give the estimate of the volume, $1024$ times the fraction, with a Hoeffding error bar at $\delta = 0.05$, for $n = 10^4, 10^5, 10^6$.
2. The fraction is about $0.0025$. Explain why the error bar is large compared with the volume. Compare it with the error bar $1.96 \cdot 1024 \cdot \sqrt{\hat p (1 - \hat p)/n}$ of Chapter 11.
3. Run `Pi` from the package 1000 times with $n = 1000$ and $\delta = 0.1$. Count the intervals that contain $\pi$, and compare with the guarantee.
:::

::: exercise exr:lln-lean-strong-law {level=2 lean=true}
In Mathlib, `ProbabilityTheory.strong_law_ae_real` is the strong law for real variables. Its conditions are: `X 0` is integrable, the `X i` are pairwise independent, and each `X i` has the law of `X 0` (`ProbabilityTheory.IdentDistrib`). Complete the proof.

```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : ℕ → Ω → ℝ) (hint : Integrable (X 0) P)
    (hindep : Pairwise fun i j => IndepFun (X i) (X j) P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ range n, X i ω) / n) atTop (𝓝 P[X 0]) := by
  sorry
```

Then explain in words how `MeasureTheory.tendstoInMeasure_of_tendsto_ae` turns this result into the weak law. The Mathlib theorem asks only for pairwise independence. Compare this with @thm:strong-law.
:::

::: lean exr:lln-lean-strong-law
:::

::: exercise exr:lln-strong-law-details {level=3}
Let $Y_1, Y_2, \ldots$ be i.i.d. with $\mathbb{E}[Y_i] = 0$, $\mathbb{E}[Y_i^2] = \sigma^2$ and $\mathbb{E}[Y_i^4] = K < \infty$, and let $T_n = Y_1 + \cdots + Y_n$.

1. Show that $\mathbb{E}[T_n^4] = nK + 3n(n - 1)\sigma^4$ exactly.
2. Check the formula for $n = 2$ and $Y_i = \pm 1$ with the probability $\frac12$ each, by listing the four outcomes.
3. A strong law with a second moment only, along squares: show that $\overline{X}_{k^2} \to \mu$ almost surely when the $X_i$ are i.i.d. with a finite variance. Use Chebyshev and @lem:lln-fast-convergence.
4. Now let also $0 \le X_i \le 1$. For $k^2 \le n < (k + 1)^2$, show that $\frac{k^2}{n} \overline{X}_{k^2} \le \overline{X}_n \le \frac{(k + 1)^2}{n} \overline{X}_{(k+1)^2}$. Conclude that $\overline{X}_n \to \mu$ almost surely.
:::

::: exercise exr:lln-bernstein-lipschitz {level=3}
Let $f : [0, 1] \to \mathbb{R}$ satisfy $|f(s) - f(t)| \le L |s - t|$ for all $s, t$.

1. Use @eq:lln-bernstein-mean and Jensen's inequality to show that $|B_n f(x) - f(x)| \le L \sqrt{\frac{x(1 - x)}{n}} \le \frac{L}{2\sqrt n}$.
2. Let $f$ have a continuous second derivative. Show that $|B_n f(x) - f(x)| \le \frac{\lVert f'' \rVert}{8n}$, where $\lVert f'' \rVert$ is the largest value of $|f''|$ on $[0, 1]$.
3. Compare with the errors of @fig:lln-bernstein and with @exr:fs-bernstein-lipschitz of N1.
:::

::: exercise exr:lln-truncation {level=4 source=khinchin1929}
Khinchin's weak law: let $X_1, X_2, \ldots$ be i.i.d. with $\mathbb{E}[|X_1|] < \infty$ and the mean $\mu$. Then $\overline{X}_n \to \mu$ in probability, with no condition on the variance [@khinchin1929].

1. For $n \ge 1$ and $i \le n$, let $Y_{n,i} = X_i \mathbf{1}_{\{|X_i| \le \varepsilon^3 n\}}$. Show that $\mathbb{P}(Y_{n,i} \ne X_i \text{ for some } i \le n) \le n \, \mathbb{P}(|X_1| > \varepsilon^3 n)$, and that this tends to 0. Use $n \mathbb{P}(|X_1| > cn) \le \frac1c \mathbb{E}[|X_1| \mathbf{1}_{\{|X_1| > cn\}}]$.
2. Show that $\mathbb{E}[Y_{n,1}] \to \mu$.
3. Show that $\operatorname{Var}(Y_{n,1}) \le \mathbb{E}[Y_{n,1}^2] \le \varepsilon^3 n \, \mathbb{E}[|X_1|]$.
4. Apply Chebyshev's inequality to $\frac1n \sum_{i \le n} Y_{n,i}$, and finish the proof.
:::

::: exercise exr:lln-borel-normal {level=4 source=borel1909}
A number $x \in [0, 1)$ is normal in base $b$ when each block of $k$ digits has the limit frequency $b^{-k}$ in its expansion in base $b$. In 1909, Émile Borel proved that almost every number is normal in every base [@borel1909].

1. Let $U$ be uniform on $[0, 1)$, with the digits $D_1, D_2, \ldots$ in base 10. Show that the digits are i.i.d. and uniform on $\{0, \ldots, 9\}$, as in @thm:cp-coin-tossing.
2. Use @cor:lln-frequency to show that each digit has the limit frequency $\frac{1}{10}$, almost surely.
3. For a block of $k$ digits, the events "the block starts at place $i$" are not independent. Split the places $i$ into $k$ classes by $i \bmod k$, and apply the strong law in each class.
4. There are countably many bases, blocks and lengths. Conclude, with @thm:union-bound, that almost every number is normal in every base. Name a number that is not normal in base 10.
:::

## Talk about it

- Explain to a friend the difference between "the frequency of heads is near $\frac12$ after many tosses" and "after many heads, tails become more likely". Which one is the law of large numbers?
- Discuss with a partner: an insurer and a casino both rely on the law of large numbers. What do they need from their customers for it to work? What can go wrong when the risks are dependent, as in a flood?
- Explain to someone who knows no probability why a poll of 2000 people can describe a country of 100 million people. Does the size of the country matter?
- Find a claim in the news that uses an average of many cases. Use Hoeffding's inequality to say how large the sample must be for the claim to be believable.
- Small project: estimate $\pi$ by throwing rice on a square with a quarter circle drawn on it. Count the grains, give an error bar, and discuss whether the throws are independent and uniform.
