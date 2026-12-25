---
title: Exercises
---

::: exercise exr:exp-means-variances {level=1}
Find the mean and the variance of each random variable.

1. $X$ uniform on $\{1, 2, \ldots, n\}$.
2. $X$ with the density $3x^2$ on $[0, 1]$.
3. $X$ with $\mathbb{P}(X = -1) = \mathbb{P}(X = 1) = \frac14$ and $\mathbb{P}(X = 0) = \frac12$.
:::

::: exercise exr:exp-lotus-compute {level=1}
Let $X$ be uniform on $[0, 2]$. Use @thm:lotus to find $\mathbb{E}[X^3]$, $\mathbb{E}[e^X]$ and $\mathbb{E}\big[\frac{1}{1 + X}\big]$. Compare each with the function of $\mathbb{E}[X] = 1$.
:::

::: exercise exr:exp-indicators {level=1}
Let $A$ and $B$ be events.

1. Show that $\mathbb{E}[\mathbf{1}_A^k] = \mathbb{P}(A)$ for each $k \ge 1$.
2. For which value of $\mathbb{P}(A)$ is $\operatorname{Var}(\mathbf{1}_A)$ largest?
3. Show that $\mathbf{1}_A \mathbf{1}_B = \mathbf{1}_{A \cap B}$ and $\mathbf{1}_{A \cup B} = \mathbf{1}_A + \mathbf{1}_B - \mathbf{1}_{A \cap B}$. Take expectations, and compare with @thm:probability-properties.
:::

::: exercise exr:exp-markov-chebyshev {level=1}
The number $X \ge 0$ of customers in a shop in one hour has the mean 5.

1. Bound $\mathbb{P}(X \ge 20)$ with Markov's inequality.
2. Now suppose also that $\operatorname{Var}(X) = 4$. Bound $\mathbb{P}(X \ge 20)$ with Chebyshev's inequality.
3. Bound $\mathbb{P}(1 < X < 9)$ from below.
:::

::: exercise exr:exp-geometric-tail {level=2}
Let $N$ be the number of tosses until the first head of a coin with the head probability $q \in (0, 1]$.

1. Find $\mathbb{P}(N \ge n)$, and use @prop:tail-formula to find $\mathbb{E}[N]$.
2. For an integer $m \ge 1$, find $\mathbb{E}[\min(N, m)]$ with the tail formula.
3. A player tosses until the first head, but at most $m$ times. How large must $m$ be for the mean number of tosses to be at least $99\%$ of $\mathbb{E}[N]$ when $q = \frac12$?
:::

::: exercise exr:exp-affine-variance {level=2}
1. Prove $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ from @def:variance, without the formula $\mathbb{E}[X^2] - \mathbb{E}[X]^2$.
2. A test score $X$ has the mean 50 and the standard deviation 10. Find numbers $a > 0$ and $b$ such that $aX + b$ has the mean 100 and the standard deviation 15.
3. Let $\sigma_X > 0$. Show that $Z = (X - \mu)/\sigma_X$ has the mean 0 and the variance 1.
:::

::: exercise exr:exp-empty-boxes {level=2}
Put $n$ balls into $n$ boxes, each ball into a box chosen uniformly at random, independently of the other balls.

1. Use indicators to show that the expected number of empty boxes is $n (1 - \frac1n)^n$.
2. Show that this number divided by $n$ tends to $\frac1e$.
3. Find the expected number of boxes with exactly one ball.
:::

::: exercise exr:exp-best-constant {level=2}
Let $\mathbb{E}[X^2] < \infty$ and $\mu = \mathbb{E}[X]$.

1. Show that $\mathbb{E}[(X - c)^2] = \operatorname{Var}(X) + (\mu - c)^2$ for each number $c$.
2. Conclude that the mean is the best constant guess for $X$ in the sense of the mean squared error.
3. For $X$ uniform on $\{0, 1, 5\}$, compare the mean squared error of the guess $\mu$ with that of the median 1.
:::

::: exercise exr:exp-exponential-moments {level=2}
Let $X$ be exponential with the rate $\lambda > 0$. Prove by induction on $k$, with integration by parts, that $\mathbb{E}[X^k] = \frac{k!}{\lambda^k}$ for $k = 0, 1, 2, \ldots$ Then find the third central moment $\mathbb{E}[(X - \frac1\lambda)^3]$.
:::

::: exercise exr:exp-running-means {level=2 compute=true}
This exercise uses the package `examples/P1/runningmean`.

1. Let $U$ be uniform in $(0, 1)$. Show that $\tan(\pi(U - \frac12))$ has the distribution function $\frac12 + \frac1\pi \arctan x$, so it has the Cauchy law.
2. Write a program that computes the running means of $10^6$ Cauchy samples and of $10^6$ standard normal samples. Print them at $n = 10, 100, \ldots, 10^6$, and compare with the table of @sec:exp-densities.
3. Run 400 runs of 1000 samples each, and count the runs whose final mean lies outside $[-1, 1]$, for both laws. Explain the counts.
:::

::: exercise exr:exp-lean-chebyshev {level=2 lean=true}
In Mathlib, the expectation of `X` under the measure `P` is the integral `P[X]`, and `variance X P` is the variance. The condition `MemLp X 2 P` says that $\mathbb{E}[X^2] < \infty$. Chebyshev's inequality is the theorem `ProbabilityTheory.meas_ge_le_variance_div_sq`. Complete the proof.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : Ω → ℝ) (hX : MemLp X 2 P) (t : ℝ) (ht : 0 < t) :
    P {ω | t ≤ |X ω - P[X]|} ≤ ENNReal.ofReal (variance X P / t ^ 2) := by
  sorry
```
:::

::: lean exr:exp-lean-chebyshev
:::

::: exercise exr:exp-jensen-cases {level=3}
Prove @thm:jensen without @def:expectation-general, in the two cases of this chapter.

1. Let $X$ be discrete with values in an open interval $I$, and let $\varphi$ be convex on $I$, with $\sum |x| \, p_X(x) < \infty$ and $\sum |\varphi(x)| \, p_X(x) < \infty$. Prove $\varphi(\mathbb{E}[X]) \le \mathbb{E}[\varphi(X)]$ with sums only.
2. Do the same for $X$ with a density, with integrals only.
3. Let $\varphi$ be strictly convex. Show that equality holds only when $\mathbb{P}(X = \mathbb{E}[X]) = 1$.
:::

::: exercise exr:exp-cauchy-no-mean {level=3}
Let $f(x) = \frac{1}{\pi(1 + x^2)}$ be the Cauchy density.

1. Show that $\int_{-b}^{b} x f(x) \, dx = 0$ for each $b > 0$.
2. Show that $\int_{-b}^{2b} x f(x) \, dx \to \frac{\ln 2}{\pi}$ as $b \to \infty$.
3. For each number $L$, find a way to let the ends go to infinity so that the integrals tend to $L$. Explain why this shows that the Cauchy law has no mean.
4. Show that $\mathbb{E}[|X|^r] < \infty$ for $0 < r < 1$.
:::

::: exercise exr:exp-lyapunov {level=3}
Let $0 < r < s$, and let $\mathbb{E}[|X|^s] < \infty$. Use @thm:jensen with $\varphi(y) = y^{s/r}$ on $(0, \infty)$ to prove
$$ \big(\mathbb{E}[|X|^r]\big)^{1/r} \le \big(\mathbb{E}[|X|^s]\big)^{1/s} . $$
Take care with the case $\mathbb{P}(X = 0) > 0$. Compare with @prop:exp-lower-moments.
:::

::: exercise exr:exp-tail-moments {level=3}
1. Let $N$ have values in $\{0, 1, 2, \ldots\}$. Show that $\mathbb{E}[N^2] = \sum_{n \ge 1} (2n - 1) \, \mathbb{P}(N \ge n)$.
2. Let $X \ge 0$ have a piecewise continuous density. Show that $\mathbb{E}[X^k] = \int_0^\infty k x^{k-1} \, \mathbb{P}(X > x) \, dx$ for $k \ge 1$.
3. Use part 1 to find the variance of the first head $N$ of a coin with the head probability $q$.
:::

::: exercise exr:exp-st-petersburg {level=4 source=feller1945}
In the St Petersburg game of @sec:exp-tail, the payoff of one game is $Y = 2^N$ [@bernoulli1738]. Let $S_n$ be the total payoff of $n$ independent games. William Feller showed in 1945 that $\frac{S_n}{n \log_2 n} \to 1$ in probability: for each $\varepsilon > 0$, $\mathbb{P}\big(\big|\frac{S_n}{n \log_2 n} - 1\big| > \varepsilon\big) \to 0$.

1. Let $b_n = n \log_2 n$, and cut each payoff at $b_n$: $Y' = Y$ when $Y \le b_n$, and $Y' = 0$ otherwise. Show that the probability that some of the $n$ payoffs exceed $b_n$ tends to 0.
2. Show that $\mathbb{E}[Y'] = \log_2 b_n + O(1)$ and $\operatorname{Var}(Y') \le \mathbb{E}[Y'^2] \le 2 b_n$.
3. Use Chebyshev's inequality for the sum $S_n'$ of the cut payoffs, with the fact (Chapter 7) that the variances of independent variables add, to finish the proof.
4. What does the result say about a fair price for each game when you play $n$ games?
:::

## Talk about it

- Explain to a friend why a mean of 3.5 makes sense for a die that never shows 3.5. Use the picture of the balance in @fig:exp-balance.
- Discuss with a partner: would you pay 20 euros to play the St Petersburg game once? And 20 euros a game for a million games? Compare your answers with the three answers of @sec:exp-tail.
- Explain to someone who knows no probability the difference between "the average income" and "a typical income". Which of the two moves more when one billionaire moves into a town?
- Find a quantity in the news that is reported only as an average. What would you need to know about its spread? Use Chebyshev's inequality to say what the average tells you without other data.
- Small project: collect 100 waiting times (for a bus, a lift or a web page). Compute the running mean and the standard deviation, draw the running mean against $n$, and show whether it settles.
