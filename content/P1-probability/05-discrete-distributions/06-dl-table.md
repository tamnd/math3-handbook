---
title: A table of discrete laws
---

The six laws of this chapter come from one model, a sequence of trials with success or failure. This section collects their formulas in one table and shows how the laws are related. It ends with a guide for choosing a law in a problem.

## The table

In the table, $0 < p < 1$ is the probability of success, $q = 1 - p$, and $\lambda > 0$. For the hypergeometric law, $p = K/N$.

| law | values $k$ | $\mathbb{P}(X = k)$ | $\mathbb{E}[X]$ | $\operatorname{Var}(X)$ |
|---|---|---|---|---|
| $\operatorname{Ber}(p)$ | $0, 1$ | $p^k q^{1-k}$ | $p$ | $pq$ |
| $\operatorname{Bin}(n, p)$ | $0, \ldots, n$ | $\binom{n}{k} p^k q^{n-k}$ | $np$ | $npq$ |
| $\operatorname{Geom}(p)$ | $1, 2, \ldots$ | $q^{k-1} p$ | $1/p$ | $q/p^2$ |
| $\operatorname{NegBin}(r, p)$ | $r, r+1, \ldots$ | $\binom{k-1}{r-1} p^r q^{k-r}$ | $r/p$ | $rq/p^2$ |
| $\operatorname{Hyp}(N, K, n)$ | $0, \ldots, n$ | $\binom{K}{k}\binom{N-K}{n-k} / \binom{N}{n}$ | $np$ | $npq \frac{N-n}{N-1}$ |
| $\operatorname{Poisson}(\lambda)$ | $0, 1, 2, \ldots$ | $e^{-\lambda} \lambda^k / k!$ | $\lambda$ | $\lambda$ |

The means and variances come from @thm:binomial-mean-variance, @prop:dl-geometric-mean-variance, @prop:dl-negative-binomial-sum, @prop:dl-hypergeometric-mean-variance and @thm:poisson-mean-variance. The variance $rq/p^2$ of the negative binomial law needs the variance of a sum of independent variables, which Chapter 7 proves. Chapter 9 adds a column: the generating function of each law, which gives all the moments at once.

## How the laws are related

@fig:dl-law-table draws the six laws and the links between them.

::: figure fig:dl-law-table {fig=p1-law-table width=1}
The six classic discrete laws. A solid arrow from one law to another means "a sum of independent copies of the first has the second law". A dashed arrow means "the first law tends to the second in a limit". An equals sign marks a special case.
:::

1. A Bernoulli variable is the binomial case $n = 1$: $\operatorname{Ber}(p) = \operatorname{Bin}(1, p)$. A sum of $n$ independent $\operatorname{Ber}(p)$ variables is $\operatorname{Bin}(n, p)$.
2. The geometric law is the negative binomial case $r = 1$: $\operatorname{Geom}(p) = \operatorname{NegBin}(1, p)$. The gaps between successes are independent and geometric, so the time of the $r$-th success is a sum of $r$ independent $\operatorname{Geom}(p)$ variables.
3. The binomial and the negative binomial laws describe the same trials from two sides. With $X_n$ the number of successes in $n$ trials and $T_r$ the time of the $r$-th success, the events $\{X_n \ge r\}$ and $\{T_r \le n\}$ are equal.
4. The hypergeometric law tends to the binomial law when the urn grows and $K/N \to p$ (@prop:hypergeometric-binomial-limit).
5. The binomial law tends to the Poisson law when $n \to \infty$ and $np \to \lambda$ (@thm:poisson-limit).
6. A sum of independent Poisson variables is again Poisson, with the sum of the means. @exr:dl-poisson-sum proves this.

Item 3 turns a question about waiting into a question about counting. For example, the third six of a die comes by the tenth roll if and only if ten rolls show at least three sixes. So $\mathbb{P}(T_3 \le 10) = \mathbb{P}(X_{10} \ge 3)$, with $X_{10} \sim \operatorname{Bin}(10, 1/6)$, and this is about 0.225.

## Choosing a law

In a problem, ask three questions about the experiment.

1. Is the number of trials fixed, or do we wait for a success? A fixed number of trials suggests the binomial law. A wait suggests the geometric or the negative binomial law.
2. Are the trials independent with the same chance? Draws without replacement from a small population are not, and they give the hypergeometric law.
3. Are the trials many and the successes rare, so that only the mean is known? Then use the Poisson law.

::: pitfall pit:dl-wrong-law (Using a law outside its model)
Each law in the table is a theorem about a model, not a description of data. The number of boys in families with 4 children is not exactly $\operatorname{Bin}(4, 1/2)$: the chance of a boy is near 0.51, and it can vary from family to family. Before using a law, check that its model fits the experiment.
:::

::: check chk:dl-table
1. Which law describes each count? (a) The number of rolls of a die up to the first six. (b) The number of hearts in a hand of 5 cards. (c) The number of misprints in a book of 300 pages. (d) The number of heads in 20 tosses of a coin.
2. Use item 3 of the list above to write $\mathbb{P}(T_2 > 5)$ for the time $T_2$ of the second head of a fair coin as a binomial probability, and compute it.
3. A variable has the mean 4 and the variance 4. Which laws of the table can it have?
:::
