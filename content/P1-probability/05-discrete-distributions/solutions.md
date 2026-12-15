---
title: Solutions
---

## Check yourself

::: answer chk:dl-binomial
1. The number of sixes is $\operatorname{Bin}(6, \frac16)$. So $\mathbb{P}(X = 2) = \binom62 \frac{1}{36} \big(\frac56\big)^4 = \frac{9375}{46656} \approx 0.201$, and the mean is $6 \cdot \frac16 = 1$.
2. At least one six in 4 rolls has the probability $1 - (\frac56)^4 \approx 0.518$. At least one double six in 24 rolls of two dice has the probability $1 - (\frac{35}{36})^{24} \approx 0.491$. The first is more likely.
3. $n - X$ counts the failures. Each trial is a failure with the probability $1 - p$, independently, so $n - X \sim \operatorname{Bin}(n, 1 - p)$. In formulas, $\mathbb{P}(n - X = k) = \binom{n}{n-k} p^{n-k} (1-p)^k$, and $\binom{n}{n-k} = \binom{n}{k}$.
:::

::: answer chk:dl-geometric
1. The first miss is $\operatorname{Geom}(0.2)$. So the probability is $0.8^4 \cdot 0.2 = 0.08192$, and the mean is $1/0.2 = 5$ throws.
2. By @thm:geometric-memoryless, $\mathbb{P}(T > 10 \mid T > 4) = \mathbb{P}(T > 6) = (1 - p)^6$. Also $\mathbb{P}(T \text{ is even}) = \sum_{j \ge 1} (1 - p)^{2j - 1} p = \frac{p(1 - p)}{1 - (1 - p)^2} = \frac{1 - p}{2 - p}$.
3. With $r = 1$, $\binom{n - 1}{0} p (1 - p)^{n - 1} = (1 - p)^{n-1} p$ for $n \ge 1$, which is the geometric probability.
:::

::: answer chk:dl-hypergeometric
1. The number of women is $\operatorname{Hyp}(10, 6, 4)$. So $\mathbb{P}(X = 2) = \binom62 \binom42 / \binom{10}{4} = \frac{90}{210} = \frac37 \approx 0.429$, and the mean is $4 \cdot \frac{6}{10} = 2.4$.
2. The number of aces is $\operatorname{Hyp}(52, 4, 13)$, with $p = \frac{1}{13}$. The mean is $13 \cdot \frac{1}{13} = 1$, and the variance is $13 \cdot \frac{1}{13} \cdot \frac{12}{13} \cdot \frac{39}{51} = \frac{12}{17} \approx 0.706$.
3. If we draw all $N$ balls, we draw all $K$ red balls. So $X = K$ for each outcome.
:::

::: answer chk:dl-poisson
1. $\mathbb{P}(X = 0) = e^{-3} \approx 0.050$, and $\mathbb{P}(X \ge 2) = 1 - e^{-3}(1 + 3) \approx 0.801$.
2. $\lambda e^{-\lambda} = \frac{\lambda^2}{2} e^{-\lambda}$ gives $\lambda = 2$, since $\lambda > 0$. Then $\operatorname{Var}(X) = 2$.
3. The mean is $1000 \cdot 0.003 = 3$. So $\mathbb{P}(X \le 1) \approx e^{-3}(1 + 3) \approx 0.199$. The exact binomial value is about $0.1987$.
:::

::: answer chk:dl-rare-events
1. Four pages are an interval of length 4, so the number of mistakes is $\operatorname{Poisson}(2)$. The probability of no mistake is $e^{-2} \approx 0.135$, and the mean is 2.
2. The intervals $[0, 1]$ and $[1, 2]$ use disjoint sets of slots, up to one slot at the end. The intervals $[0, 2]$ and $[1, 3]$ share the slots of $[1, 2]$. Many events in $[1, 2]$ make both counts large. For example, both counts are 0 with the probability $e^{-3\lambda}$ in the limit, but the product of the two probabilities is $e^{-4\lambda}$.
3. $200 \big(1 - e^{-0.61}(1 + 0.61)\big) \approx 25.0$. The data have $22 + 3 + 1 = 26$ such corps-years.
:::

::: answer chk:dl-table
1. (a) $\operatorname{Geom}(\frac16)$. (b) $\operatorname{Hyp}(52, 13, 5)$. (c) Nearly $\operatorname{Poisson}(\lambda)$, with $\lambda$ the mean number of misprints in the book. (d) $\operatorname{Bin}(20, \frac12)$.
2. $T_2 > 5$ means that 5 tosses show at most one head. So $\mathbb{P}(T_2 > 5) = \mathbb{P}(X_5 \le 1) = \frac{1 + 5}{32} = \frac{3}{16}$.
3. $\operatorname{Poisson}(4)$ has the mean 4 and the variance 4. So has $\operatorname{NegBin}(2, \frac12)$: $r/p = 4$ and $rq/p^2 = 4$. The binomial law would need $q = 1$, and the Bernoulli law has a mean at most 1. The geometric law with the mean 4 has the variance 12, and the hypergeometric law has a variance smaller than its mean.
:::

## Exercises

::: solution exr:dl-classic
1. $\operatorname{Bin}(6, \frac12)$: $1 - \frac{1 + 6}{64} = \frac{57}{64} \approx 0.891$.
2. $\operatorname{Bin}(10, \frac16)$: $\binom{10}{4} \big(\frac16\big)^4 \big(\frac56\big)^6 \approx 0.0543$.
3. $\operatorname{Geom}(\frac16)$: $\big(\frac56\big)^3 \frac16 = \frac{125}{1296} \approx 0.0965$.
4. $\operatorname{Poisson}(1.5)$: $1 - e^{-1.5}(1 + 1.5 + 1.125) \approx 0.191$.
:::

::: solution exr:dl-lotto-prizes
1. $\mathbb{P}(X = 4) = \binom64 \binom{43}{2} / \binom{49}{6} = \frac{13\,545}{13\,983\,816} \approx 0.00097$, and $\mathbb{P}(X = 5) = \binom65 \binom{43}{1} / \binom{49}{6} = \frac{258}{13\,983\,816} \approx 0.000018$.
2. Add $\mathbb{P}(X = 3) \approx 0.017650$, $\mathbb{P}(X = 4)$, $\mathbb{P}(X = 5)$ and $\mathbb{P}(X = 6)$: the probability of a prize is about $0.0186$, or 1 in 54.
3. $\mathbb{E}[X] = 6 \cdot \frac{6}{49} = \frac{36}{49} \approx 0.73$.
:::

::: solution exr:dl-which-law
1. $\operatorname{Hyp}(52, 26, 8)$.
2. $\operatorname{NegBin}(5, \frac12)$.
3. Exactly $\operatorname{Hyp}(N, N/10, 40)$ for a city of $N$ people, and nearly $\operatorname{Bin}(40, 0.1)$ by @prop:hypergeometric-binomial-limit.
4. Nearly $\operatorname{Poisson}(\lambda)$: there are many possible meteorites, each with a small chance. The mean $\lambda$ must come from data.
5. None. The events "two heads in a row" at neighbouring places share a toss, so they are not independent trials with the same chance.
6. $\operatorname{Ber}(0.05)$.
:::

::: solution exr:dl-typos-book
1. $e^{-0.4} \approx 0.670$.
2. Each page has no misprint with the probability $e^{-0.4}$, independently of the other pages. So the number of such pages is $\operatorname{Bin}(300, e^{-0.4})$, with the mean $300 e^{-0.4} \approx 201$.
3. $1 - e^{-0.4}(1 + 0.4) \approx 0.062$.
:::

::: solution exr:dl-binomial-indicators
1. $\mathbb{E}[I_i] = \mathbb{P}(I_i = 1) = p$, so $\mathbb{E}[X] = np$ by linearity.
2. $I_i I_j$ is the indicator of $\{I_i = 1\} \cap \{I_j = 1\}$. For $i \ne j$ the two events are independent, so $\mathbb{E}[I_i I_j] = p^2$. Also $I_i^2 = I_i$, so $\mathbb{E}[I_i^2] = p$.
3. $X^2 = \sum_i I_i^2 + \sum_{i \ne j} I_i I_j$, with $n(n-1)$ ordered pairs in the second sum. So $\mathbb{E}[X^2] = np + n(n-1)p^2$, and $\operatorname{Var}(X) = np + n(n-1)p^2 - n^2 p^2 = np - np^2 = np(1 - p)$. The proof of @thm:binomial-mean-variance computes the same sum with binomial coefficients; the indicators replace the identity $k \binom{n}{k} = n \binom{n-1}{k-1}$ by independence.
:::

::: solution exr:dl-memoryless-characterization
1. By the definition of conditional probability, the property says $\mathbb{P}(N > m + n) = \mathbb{P}(N > m) \, \mathbb{P}(N > n)$ when $\mathbb{P}(N > m) > 0$. When $\mathbb{P}(N > m) = 0$, both sides are 0, since $\{N > m + n\} \subseteq \{N > m\}$. So the equation holds for all $m, n \ge 0$. Also $\mathbb{P}(N > 0) = 1$, since $N \ge 1$. By induction on $n$, with $m = n$ and the step 1, $\mathbb{P}(N > n + 1) = \mathbb{P}(N > n) \, q = q^{n+1}$.
2. For $n \ge 1$, $\mathbb{P}(N = n) = \mathbb{P}(N > n - 1) - \mathbb{P}(N > n) = q^{n - 1}(1 - q)$. Since $q < 1$, this is $\operatorname{Geom}(1 - q)$. When $q = 0$, $\mathbb{P}(N = 1) = 1$, which is $\operatorname{Geom}(1)$.
3. Take $m = 0$ and suppose $\mathbb{P}(N > 0) > 0$. Then $\mathbb{P}(N > n) = \mathbb{P}(N > n) \, \mathbb{P}(N > 0)$ for each $n$. If $\mathbb{P}(N = 0) > 0$, then $\mathbb{P}(N > 0) < 1$, so $\mathbb{P}(N > n) = 0$ for each $n$, and with $n = 0$ this contradicts $\mathbb{P}(N > 0) > 0$. So $\mathbb{P}(N > 0) = 0$, that is, $N = 0$ with probability 1.
:::

::: solution exr:dl-poisson-mode
1. $\frac{\mathbb{P}(X = k)}{\mathbb{P}(X = k - 1)} = \frac{\binom{n}{k}}{\binom{n}{k-1}} \cdot \frac{p}{q} = \frac{(n - k + 1) p}{k q}$. This is larger than 1 exactly when $(n - k + 1) p > k(1 - p)$, that is, when $k < (n + 1)p$. So the probabilities rise up to $\lfloor (n+1)p \rfloor$ and then fall, with a tie when $(n + 1)p$ is an integer. This is @prop:dl-binomial-mode with $k$ in place of $k + 1$.
2. The derivative of $\lambda \mapsto e^{-\lambda} \lambda^k$ is $e^{-\lambda} \lambda^{k-1} (k - \lambda)$. It is positive for $\lambda < k$ and negative for $\lambda > k$. So $\lambda = k$ makes $\mathbb{P}(X = k)$ largest.
3. $\lambda = 3$, by part 2. This is the first example of a maximum likelihood estimate.
:::

::: solution exr:dl-geometric-variance
1. With $q = 1 - p$, differentiate $\sum_{n \ge 0} q^n = \frac{1}{1-q}$ twice (@thm:power-series-differentiable): $\sum_{n \ge 2} n(n-1) q^{n-2} = \frac{2}{(1 - q)^3}$. So $\mathbb{E}[N(N-1)] = \sum_{n \ge 2} n(n-1) q^{n-1} p = pq \frac{2}{p^3} = \frac{2q}{p^2}$. Then $\mathbb{E}[N^2] = \frac{2q}{p^2} + \frac1p$, and $\operatorname{Var}(N) = \frac{2q}{p^2} + \frac1p - \frac{1}{p^2} = \frac{2q + p - 1}{p^2} = \frac{q}{p^2}$.
2. $\mathbb{P}(N \ge n) = q^{n-1}$. So $\mathbb{E}[N^2] = \sum_{n \ge 1} (2n - 1) q^{n-1} = \frac{2}{p^2} - \frac1p = \frac{2 - p}{p^2}$, the same value as in part 1.
3. For no $p$: the standard deviation $\frac{\sqrt{q}}{p}$ is smaller than the mean $\frac1p$, since $q < 1$.
:::

::: solution exr:dl-hypergeometric-symmetry
1. Write the binomial coefficients with factorials:
$$ \frac{\binom{K}{k} \binom{N-K}{n-k}}{\binom{N}{n}} = \frac{K! \, (N - K)! \, n! \, (N - n)!}{k! \, (K - k)! \, (n - k)! \, (N - K - n + k)! \, N!} . $$
The right side does not change when $K$ and $n$ are exchanged.
2. Both laws count the balls that are red and drawn. One can first colour $K$ balls and then draw $n$ at random, or first mark $n$ balls and then colour $K$ at random. In both cases the pair of sets is a uniform random pair of a $K$-set and an $n$-set, so the size of their intersection has the same law.
3. With $p = K/N$, $np(1 - p)\frac{N - n}{N - 1} = \frac{nK(N - K)(N - n)}{N^2 (N - 1)}$, which is symmetric in $K$ and $n$.
:::

::: solution exr:dl-lean-poisson-limit
The theorem takes the number $k$ and the hypothesis on $n p_n$, so the proof is one line:

```lean
open Filter Topology ProbabilityTheory

example (p : ℕ → ℝ) (r : ℝ) (k : ℕ)
    (hr : Tendsto (fun n : ℕ => (n : ℝ) * p n) atTop (𝓝 r)) :
    Tendsto (fun n : ℕ => (n.choose k : ℝ) * p n ^ k * (1 - p n) ^ (n - k)) atTop
      (𝓝 (Real.exp (-r) * r ^ k / k.factorial)) := by
  exact tendsto_choose_mul_pow_of_tendsto_mul_atTop k hr
```

The statement in Mathlib does not ask that $p_n \in [0, 1]$, nor that $r > 0$. The limit is a fact about real numbers. From $n p_n \to r$ it follows that $p_n \to 0$, so $p_n \in [0, \frac12]$ for large $n$, and the first terms do not matter for a limit. The book needs $p_n \in [0, 1]$ only to speak of the law $\operatorname{Bin}(n, p_n)$.
:::

::: solution exr:dl-horsekick-compute
1. The tests `TestFit` and `TestExpected` of the package check the values $n = 200$, the mean 0.61, the variance 0.6079 and the predicted counts.
2. The functions `Merge`, `ChiSquare` and `Statistic` of the package do this. For the data, `Statistic(Deaths, 4)` is about 0.32.
3. The function `Exceed` simulates the tables. It draws Poisson values by inversion, fits each table again and computes its sum over 4 cells. With the seed $(2026, 5)$ and 10000 tables, the fraction of the sums at least 0.32 is about 0.85. So 85% of the tables from a true Poisson law fit worse than the data. The data give no reason to doubt the Poisson model.
:::

::: hint exr:dl-poisson-sum
1. The sum is $e^{-(\lambda + \mu)} \frac{1}{n!} \sum_{k} \binom{n}{k} \lambda^k \mu^{n-k}$.
2. Divide $\mathbb{P}(X = k) \mathbb{P}(Y = n - k)$ by $\mathbb{P}(X + Y = n)$ from part 1. The factorials give $\binom{n}{k}$.
3. Cut the time into slots with the chance $(\lambda + \mu)/n$ of an event, and give each event the type $X$ with the probability $\frac{\lambda}{\lambda + \mu}$.
:::

::: hint exr:dl-poisson-thinning
1. $\{B = b, L = l\} = \{N = b + l\} \cap \{\text{exactly } b \text{ of the } b + l \text{ customers buy}\}$.
2. Write $e^{-\lambda} = e^{-\lambda p} e^{-\lambda(1-p)}$ and $\lambda^{b + l} = (\lambda p)^b (\lambda(1-p))^l / (p^b (1-p)^l)$. The joint probability splits into a function of $b$ times a function of $l$.
3. For a fixed $N = n$, $B + L = n$, so $L$ is a function of $B$. A large $B$ then forces a small $L$.
:::

::: hint exr:dl-matchbox
1. Call the first pocket "success". He finds the first box empty at the choice of the first pocket number $M + 1$, when the second pocket has been chosen $M - r$ times. So the number of choices up to then is $2M - r + 1$, and the last of them is a success. This gives $\binom{2M - r}{M} 2^{-(2M - r + 1)}$. The same holds with the pockets exchanged, and the two cases are disjoint.
2. $u_0 = \binom{100}{50} 2^{-100} \approx 0.0796$.
3. With probability 1 he finds a box empty at some time, and the other box then holds some number $r$ from 0 to $M$.
:::

::: hint exr:dl-binomial-parity
1. $(q + p)^n + (q - p)^n = 2 \sum_{k \text{ even}} \binom{n}{k} p^k q^{n-k}$.
2. $|1 - 2p| < 1$, so the limit is $\frac12$. For $p = 1$, $X = n$, and the probability is 1 or 0 by the parity of $n$.
3. $\sum_{k \text{ even}} e^{-\lambda} \frac{\lambda^k}{k!} = e^{-\lambda} \cosh \lambda = \frac12(1 + e^{-2\lambda})$, and $(1 - 2\lambda/n)^n \to e^{-2\lambda}$.
:::

::: hint exr:dl-horse-kicks-corps
1. $\mathbb{E}[X] = \sum_j w_j \lambda_j$ and $\mathbb{E}[X(X - 1)] = \sum_j w_j \lambda_j^2$, by the formulas of @thm:poisson-mean-variance for each $j$. Chapter 8 gives the general formula with the conditional variance.
2. Part 1 gives $\operatorname{Var}(X) \ge \mathbb{E}[X]$. The sample variance is a little below the mean, so the data show no sign of a spread of the risks. A small spread cannot be excluded with 200 corps-years.
3. Compare the 10 means of 20 years each. Under one common rate of 0.61, each mean has the variance $0.61/20$, by @thm:poisson-mean-variance and the variance of a mean of independent values (Chapter 7). Ask whether the 10 means spread more than this.
:::
