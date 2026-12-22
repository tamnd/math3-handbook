---
title: Hypergeometric
---

A factory ships boxes of 100 light bulbs. The buyer tests 10 bulbs of each box, chosen at random, and accepts the box if all 10 work. A box has 5 bad bulbs. What is the chance that the buyer accepts it? The tests are draws without replacement: a bulb that has been tested is not tested again. So the draws are not independent, and the number of bad bulbs in the sample is not binomial. This section gives its law, and shows when the binomial law is still a good approximation.

## Drawing without replacement

An urn holds $N$ balls, and $K$ of them are red. We draw $n \le N$ balls at random without replacement, so that each of the $\binom{N}{n}$ sets of $n$ balls has the same probability. Let $X$ be the number of red balls drawn. A set with exactly $k$ red balls consists of $k$ of the $K$ red balls and $n - k$ of the $N - K$ others. So there are $\binom{K}{k} \binom{N-K}{n-k}$ such sets.

::: definition def:hypergeometric (Hypergeometric distribution)
Let $N \ge 1$, $0 \le K \le N$ and $1 \le n \le N$ be integers. A random variable $X$ has the **hypergeometric distribution** with the parameters $N$, $K$ and $n$ if
$$ \mathbb{P}(X = k) = \frac{\binom{K}{k} \binom{N - K}{n - k}}{\binom{N}{n}} , \qquad k = 0, 1, \ldots, n , $$
with the convention $\binom{a}{b} = 0$ for $b > a$. We write $X \sim \operatorname{Hyp}(N, K, n)$.
:::

::: lean def:hypergeometric
:::

The convention makes the probability 0 when $k > K$ or $n - k > N - K$, that is, when the urn has too few balls of one colour. The probabilities add up to 1, because the sets of $n$ balls split by their number of red balls. @fig:dl-hypergeometric-urn shows an urn and the law of the number of red balls.

::: figure fig:dl-hypergeometric-urn {fig=p1-hypergeometric-urn width=1}
Drawing without replacement. (a) An urn with $N = 20$ balls, $K = 8$ of them red (dark); a draw of $n = 5$ balls is ringed. (b) The law $\operatorname{Hyp}(20, 8, 5)$ of the number of red balls drawn (bars) and the law $\operatorname{Bin}(5, 0.4)$ of the draws with replacement (dots). The hypergeometric law is a little narrower.
:::

::: example ex:dl-lotto (Examples: a lottery and a box of bulbs)
1. In a lottery 6 of the numbers 1 to 49 are drawn, and a player has chosen 6 numbers. The number of the player's numbers among those drawn has the law $\operatorname{Hyp}(49, 6, 6)$: the urn holds 49 numbers, and the 6 chosen ones are "red". The chance of exactly 3 right numbers is $\binom63 \binom{43}{3} / \binom{49}{6} \approx 0.0177$, and the chance of all 6 is $1 / 13\,983\,816$.
2. In the box of bulbs, the number of bad bulbs in the sample has the law $\operatorname{Hyp}(100, 5, 10)$. The buyer accepts the box with the probability $\binom{95}{10} / \binom{100}{10} \approx 0.584$. With replacement, the count would be $\operatorname{Bin}(10, 0.05)$, and the chance of no bad bulb would be $0.95^{10} \approx 0.599$.
:::

## Mean and variance

We put the balls in the order of the draw. Then each of the $N (N-1) \cdots (N - n + 1)$ ordered draws has the same probability. Let $I_i$ be the indicator that the $i$-th ball drawn is red, so that $X = I_1 + \cdots + I_n$. The indicators are not independent, but linearity does not need independence.

::: proposition prop:dl-hypergeometric-mean-variance (Mean and variance of the hypergeometric law)
Let $X \sim \operatorname{Hyp}(N, K, n)$, and let $p = K / N$. Then
$$ \mathbb{E}[X] = np \qquad \text{and} \qquad \operatorname{Var}(X) = np(1 - p) \, \frac{N - n}{N - 1} , $$
where the last factor is read as 1 when $N = 1$.
:::

::: proof
The $i$-th ball drawn is equally likely to be each of the $N$ balls, by symmetry: exchanging the roles of the positions $1$ and $i$ maps the ordered draws one to one onto themselves. So $\mathbb{P}(I_i = 1) = K / N = p$, and $\mathbb{E}[X] = np$ by @thm:linearity-expectation. In the same way, for $i \ne j$ the pair of the $i$-th and $j$-th balls is equally likely to be each of the $N(N-1)$ ordered pairs of distinct balls. So $\mathbb{E}[I_i I_j] = \mathbb{P}(I_i = I_j = 1) = \frac{K(K-1)}{N(N-1)}$. Now $X(X - 1) = X^2 - X = \sum_{i \ne j} I_i I_j$, because $I_i^2 = I_i$. There are $n(n-1)$ ordered pairs $i \ne j$, so
$$ \mathbb{E}[X(X-1)] = n(n-1) \frac{K(K-1)}{N(N-1)} = n(n-1) \, p \, \frac{K - 1}{N - 1} . $$
Then $\operatorname{Var}(X) = \mathbb{E}[X(X-1)] + np - n^2 p^2$. Factor out $np$ and put the rest over $N - 1$:
$$ \operatorname{Var}(X) = np \Big( \frac{(n - 1)(K - 1) + (N - 1) - np(N - 1)}{N - 1} \Big) . $$
With $K = pN$ the numerator is $nK - n - K + 1 + N - 1 - npN + np = N - n - K + np = (N - n)(1 - p)$. This gives the formula.
:::

::: lean prop:dl-hypergeometric-mean-variance
:::

The mean is the same as for draws with replacement. The variance is smaller by the factor $\frac{N - n}{N - 1}$, called the finite population correction. Without replacement, each red ball drawn makes the next red ball less likely, and the count spreads less. If we draw all $N$ balls, the factor is 0: then $X = K$ for sure.

## When the urn is large

If the urn holds a million balls and we draw ten, it hardly matters whether we put the balls back. The next statement makes this precise.

::: proposition prop:hypergeometric-binomial-limit (The hypergeometric law tends to the binomial law)
Fix $n \ge 1$ and $0 \le k \le n$. For each $N$ let $X_N \sim \operatorname{Hyp}(N, K_N, n)$, and suppose that $K_N / N \to p$ as $N \to \infty$. Then
$$ \lim_{N \to \infty} \mathbb{P}(X_N = k) = \binom{n}{k} p^k (1 - p)^{n - k} . $$
:::

::: proof
Write $(a)_j = a(a-1) \cdots (a - j + 1)$ for the falling product of $j$ factors. Since $\binom{a}{j} = (a)_j / j!$,
$$ \mathbb{P}(X_N = k) = \frac{(K_N)_k}{k!} \cdot \frac{(N - K_N)_{n-k}}{(n-k)!} \cdot \frac{n!}{(N)_n} = \binom{n}{k} \frac{(K_N)_k \, (N - K_N)_{n-k}}{(N)_n} . $$
Split $(N)_n$ into its first $k$ factors and its last $n - k$ factors. Then the fraction is a product of $n$ ratios:
$$ \prod_{i=0}^{k-1} \frac{K_N - i}{N - i} \cdot \prod_{j=0}^{n-k-1} \frac{N - K_N - j}{N - k - j} . $$
For fixed $i$ and $j$, divide the numerator and the denominator by $N$: the first ratios tend to $p$ and the second ratios tend to $1 - p$. The product of finitely many convergent factors converges to the product of the limits, which is $p^k (1-p)^{n-k}$.
:::

::: lean prop:hypergeometric-binomial-limit
:::

The box of bulbs shows the size of the error for a moderate urn: 0.584 against 0.599. A rule used in practice is that the binomial approximation is good when the sample is less than about a tenth of the urn.

::: pitfall pit:dl-sampling-independence (Samples from a population)
A poll that asks 1000 people of a city is a draw without replacement, so the number of "yes" answers is hypergeometric, not binomial. For a city of a million people the difference is too small to matter, by @prop:hypergeometric-binomial-limit. For a class of 30 students and a sample of 10, it is not: the factor $\frac{N-n}{N-1} = \frac{20}{29}$ cuts the variance by almost a third.
:::

::: check chk:dl-hypergeometric
1. A committee of 4 is chosen at random from 6 women and 4 men. Find the probability that it has exactly 2 women, and the mean number of women.
2. A hand of 13 cards is dealt from a deck of 52. Find the mean and the variance of the number of aces.
3. Explain without computation why $\operatorname{Hyp}(N, K, N)$ is the law of a constant.
:::
