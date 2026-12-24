---
title: Exercises
---

::: exercise exr:dl-classic {level=1}
Name the law in each part, and then compute the probability.

1. At least 2 heads in 6 tosses of a fair coin.
2. Exactly 4 sixes in 10 rolls of a fair die.
3. The first six comes at the fourth roll of a fair die.
4. $X \ge 3$, where $X$ is the number of goals in a football match, modelled as $\operatorname{Poisson}(1.5)$.
:::

::: exercise exr:dl-lotto-prizes {level=1}
In the lottery of @ex:dl-lotto, a player wins a prize with at least 3 right numbers.

1. Find the probabilities of exactly 4 and exactly 5 right numbers.
2. Find the probability of a prize.
3. Find the mean number of right numbers, with @prop:dl-hypergeometric-mean-variance.
:::

::: exercise exr:dl-which-law {level=1}
Give the law and its parameters for each random variable, or explain why none of the six laws fits.

1. The number of red cards in 8 cards dealt from a deck of 52.
2. The number of tosses of a coin up to the fifth head.
3. The number of left-handed people among 40 people chosen at random from a large city, where 10% of the people are left-handed.
4. The number of meteorites larger than 1 kg that fall on a country in a year.
5. The number of tosses of a coin up to the second time that two heads in a row appear.
6. The indicator that a randomly chosen bulb from the box of @ex:dl-lotto is bad.
:::

::: exercise exr:dl-typos-book {level=1}
A book has 300 pages. The number of misprints on each page is $\operatorname{Poisson}(0.4)$, and the pages are independent.

1. Find the probability that a page has no misprint.
2. Find the law and the mean of the number of pages with no misprint.
3. Find the probability that a page has at least 2 misprints.
:::

::: exercise exr:dl-binomial-indicators {level=2}
Let $X = I_1 + \cdots + I_n$ be the number of successes in $n$ independent trials, where $I_i$ is the indicator of a success at trial $i$, and $\mathbb{P}(I_i = 1) = p$.

1. Use @thm:linearity-expectation to prove $\mathbb{E}[X] = np$.
2. Show that $\mathbb{E}[I_i I_j] = p^2$ for $i \ne j$ and $\mathbb{E}[I_i^2] = p$.
3. Expand $X^2$ and prove $\operatorname{Var}(X) = np(1-p)$. Compare with the proof of @thm:binomial-mean-variance.
:::

::: exercise exr:dl-memoryless-characterization {level=2}
Let $N$ be a random variable with values in $\{1, 2, 3, \ldots\}$ and $\mathbb{P}(N > 1) < 1$. Suppose that $N$ is memoryless: $\mathbb{P}(N > m + n \mid N > m) = \mathbb{P}(N > n)$ for all $m, n \ge 0$ with $\mathbb{P}(N > m) > 0$.

1. Let $q = \mathbb{P}(N > 1)$. Show that $\mathbb{P}(N > n) = q^n$ for all $n \ge 0$.
2. Conclude that $N \sim \operatorname{Geom}(1 - q)$, with the case $q = 0$ as $N = 1$.
3. Show that a variable with values in $\{0, 1, 2, \ldots\}$ and $\mathbb{P}(N = 0) > 0$ cannot have this property unless it is constant 0.
:::

::: exercise exr:dl-poisson-mode {level=2}
1. Let $X \sim \operatorname{Bin}(n, p)$. Compute the ratio $\mathbb{P}(X = k) / \mathbb{P}(X = k - 1)$, and use it to prove @prop:dl-binomial-mode again.
2. Let $X \sim \operatorname{Poisson}(\lambda)$. Find the value of $\lambda$ that makes $\mathbb{P}(X = k)$ largest, for a fixed $k \ge 1$.
3. A count is $\operatorname{Poisson}(\lambda)$, and we observe the value 3. Which $\lambda$ makes this observation most likely?
:::

::: exercise exr:dl-geometric-variance {level=2}
Let $N \sim \operatorname{Geom}(p)$.

1. Find $\mathbb{E}[N(N-1)]$ by differentiating the geometric series twice, and deduce $\operatorname{Var}(N)$.
2. Find $\mathbb{E}[N^2]$ again with the formula $\mathbb{E}[N^2] = \sum_{n \ge 1} (2n - 1) \mathbb{P}(N \ge n)$ of @exr:exp-tail-moments.
3. For which $p$ is the standard deviation of $N$ larger than its mean?
:::

::: exercise exr:dl-hypergeometric-symmetry {level=2}
1. Show that $\operatorname{Hyp}(N, K, n)$ and $\operatorname{Hyp}(N, n, K)$ are the same law, by a computation with binomial coefficients.
2. Explain the equality without computation: colour $K$ of $N$ balls red, and mark $n$ of them as drawn.
3. Check that the formula for the variance in @prop:dl-hypergeometric-mean-variance is symmetric in $K$ and $n$.
:::

::: exercise exr:dl-lean-poisson-limit {level=2 lean=true}
Mathlib states the Poisson limit for real numbers $p_n$ with $n p_n \to r$ as the theorem `ProbabilityTheory.tendsto_choose_mul_pow_of_tendsto_mul_atTop`. It takes $k$ as an explicit argument. Complete the proof, and compare the statement with @thm:poisson-limit. Which hypothesis of the book is missing?

```lean
open Filter Topology ProbabilityTheory

example (p : ℕ → ℝ) (r : ℝ) (k : ℕ)
    (hr : Tendsto (fun n : ℕ => (n : ℝ) * p n) atTop (𝓝 r)) :
    Tendsto (fun n : ℕ => (n.choose k : ℝ) * p n ^ k * (1 - p n) ^ (n - k)) atTop
      (𝓝 (Real.exp (-r) * r ^ k / k.factorial)) := by
  sorry
```
:::

::: lean exr:dl-lean-poisson-limit
:::

::: exercise exr:dl-horsekick-compute {level=2 compute=true}
This exercise uses the package `examples/P1/horsekick`.

1. Run `Fit` and `Expected` on the table `Deaths`, and check the numbers of @sec:dl-rare-events.
2. Write a function that computes the sum of $(\text{observed} - \text{predicted})^2 / \text{predicted}$ over the cells $0$, $1$, $2$ and "3 or more".
3. Simulate 10000 tables of 200 corps-years from $\operatorname{Poisson}(0.61)$, fit each one again, and compute its sum. What fraction of the sums are at least the value 0.32 of the real data? What does this fraction say about the fit?
:::

::: exercise exr:dl-poisson-sum {level=3}
Let $X \sim \operatorname{Poisson}(\lambda)$ and $Y \sim \operatorname{Poisson}(\mu)$ be independent.

1. Prove that $X + Y \sim \operatorname{Poisson}(\lambda + \mu)$. Use $\mathbb{P}(X + Y = n) = \sum_{k=0}^{n} \mathbb{P}(X = k) \mathbb{P}(Y = n - k)$ and the binomial theorem.
2. Show that the conditional law of $X$ given $X + Y = n$ is $\operatorname{Bin}\big(n, \frac{\lambda}{\lambda + \mu}\big)$.
3. Explain part 1 with the slot model of @sec:dl-rare-events.
:::

::: exercise exr:dl-poisson-thinning {level=3}
The number $N$ of customers who enter a shop in a day is $\operatorname{Poisson}(\lambda)$. Each customer buys something with the probability $p$, independently of the others and of $N$. Let $B$ be the number of buyers and $L = N - B$ the number of the others.

1. Show that $\mathbb{P}(B = b, L = l) = \mathbb{P}(N = b + l) \binom{b + l}{b} p^b (1 - p)^l$.
2. Prove that $B \sim \operatorname{Poisson}(\lambda p)$, $L \sim \operatorname{Poisson}(\lambda (1 - p))$, and that $B$ and $L$ are independent.
3. Explain why the independence of $B$ and $L$ is surprising. Does it hold when $N$ is a fixed number?
:::

::: exercise exr:dl-matchbox {level=3 source=feller1968}
A man carries two boxes of matches, one in each pocket, and each box first holds $M$ matches. Each time he needs a match, he takes a pocket at random, with probability $\frac12$ for each, independently of the past. One day he takes a box and finds it empty [@feller1968].

1. Show that the other box then holds $r$ matches, for $r = 0, 1, \ldots, M$, with the probability $u_r = \binom{2M - r}{M} 2^{-(2M - r)}$. Use the negative binomial law of the choices of one pocket.
2. Compute $u_0$ for $M = 50$.
3. Show that $\sum_r u_r = 1$ without computing the sum, by the meaning of the $u_r$.
:::

::: exercise exr:dl-binomial-parity {level=3}
Let $X \sim \operatorname{Bin}(n, p)$.

1. Expand $(q + p)^n$ and $(q - p)^n$, with $q = 1 - p$, and prove $\mathbb{P}(X \text{ is even}) = \frac12 \big(1 + (1 - 2p)^n\big)$.
2. Find the limit as $n \to \infty$ for a fixed $p \in (0, 1)$. What happens for $p = 1$?
3. Let $X \sim \operatorname{Poisson}(\lambda)$. Find $\mathbb{P}(X \text{ is even})$ in the same way, and compare with the limit of part 1 with $p = \lambda / n$.
:::

::: exercise exr:dl-horse-kicks-corps {level=4 source=bortkiewicz1898}
Bortkiewicz pooled 10 army corps over 20 years [@bortkiewicz1898]. If the corps had different risks, the count of a corps-year would be a mixture of Poisson laws.

1. Let $\Lambda$ be a random rate with the values $\lambda_1, \ldots, \lambda_m$ and the probabilities $w_1, \ldots, w_m$. Given $\Lambda = \lambda_j$, let $X$ be $\operatorname{Poisson}(\lambda_j)$. Show that $\mathbb{E}[X] = \mathbb{E}[\Lambda]$ and $\operatorname{Var}(X) = \mathbb{E}[\Lambda] + \operatorname{Var}(\Lambda)$.
2. The data have the sample mean 0.61 and the sample variance 0.6079. What does part 1 suggest about the spread of the risks between the corps?
3. Find the table of Bortkiewicz by corps and by year, in the book or in a later study of it. Fit a Poisson law to each corps, and discuss whether the corps differ. A full answer needs a test from a statistics course, so give your reasoning and its limits.
:::

## Talk about it

- Explain to a friend why the count of horse kick deaths, a rare event with many causes, can follow a simple formula. What would have to change for the formula to fail?
- Discuss with a partner: a lottery gives a prize for exactly 3 right numbers with the probability about 1 in 57. Is a ticket that costs 2 euros and pays 10 euros for 3 right numbers a good bet? What else do you need to know?
- Find counts of rare events in the news: accidents, goals, earthquakes or server failures. Compare the mean and the variance of the counts, and decide whether a Poisson law could fit.
- Explain to someone who knows no probability why the chance of the first six at the tenth roll does not depend on the nine failed rolls before, and why many players believe that it does.
- Small project: count the misprints, or the uses of a rare word, on 50 pages of a book. Fit a Poisson law, and compare the observed counts with the predicted counts in a table.
