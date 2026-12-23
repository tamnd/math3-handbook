---
title: A thousand coins
---

Toss a fair coin 1,000 times, and let $H$ be the number of heads. Its mean is 500, its variance is 250, and its standard deviation is about 15.8. How probable are 600 heads or more?

| method | what it uses | value for $\mathbb{P}(H \ge 600)$ |
| --- | --- | --- |
| Chebyshev (@thm:chebyshev-inequality) | the variance | at most $0.025$ |
| Hoeffding (@thm:hoeffding) | the values lie in $[0, 1]$ | at most $e^{-20} \approx 2.1 \cdot 10^{-9}$ |
| exact sum | the whole law | $1.4 \cdot 10^{-10}$ |

Chebyshev's inequality gives $\frac{250}{100^2}$ for both tails together. This is wrong by eight powers of ten. The Go function `LogBinomialTail` of @sec:sgv-computing adds the 401 terms of the exact tail and gives $1.3642 \cdot 10^{-10}$. Hoeffding's inequality loses only a factor of about 15. @fig:sgv-opening shows the law of $H$ and the bounds for all thresholds up to 620.

::: figure fig:sgv-opening {fig=p8-sgv-opening width=1.0 panels=2}
The number $H$ of heads in 1,000 tosses of a fair coin. (a) The law of $H$, with the threshold 600 far out in its tail. (b) The probability $\mathbb{P}(H \ge 500 + t)$ on a logarithmic scale. From bottom to top on the right: the exact tail (dots), Hoeffding's bound $e^{-t^2/500}$ (solid) and Chebyshev's bound $250/t^2$ (dashed). At $t = 100$ the values are $1.4 \cdot 10^{-10}$, $2.1 \cdot 10^{-9}$ and $0.025$.
:::

## Which property is it?

Which property of a coin gives a tail like $e^{-t^2}$? The proof of Hoeffding's inequality in P1 has the answer. It writes $\mathbb{P}(S \ge t) \le e^{-\lambda t}\,\mathbb{E}[e^{\lambda S}]$, and it splits the last mean into a product over the independent terms. The fact that the terms are bounded enters in one place only. It gives $\mathbb{E}[e^{\lambda X}] \le e^{\lambda^2/8}$ for one centred coin $X$.

So every variable with a bound of the form $\mathbb{E}[e^{\lambda X}] \le e^{a\lambda^2}$ will do as well. A Gaussian variable satisfies it with equality, and it is not bounded. Section 1.2 shows that this property is a property of the tail: it says that $\mathbb{P}(|X| \ge t)$ is at most of the order $e^{-ct^2}$ for some $c > 0$. A coin and a Gaussian variable belong to the same class, and their sums behave in the same way.

## What is left without it?

Now let $X_1, \ldots, X_n$ be independent waiting times with the exponential law with mean 1. One of them has the tail $\mathbb{P}(X_1 \ge s) = e^{-s}$. Their sum $S$ has the mean $n$ and the variance $n$, as a sum of $n$ variables with mean 1 and variance 1. No bound of the form $2e^{-ct^2/n}$ can hold for all $t$, because one large term is enough:
$$ \mathbb{P}(S \ge n + t) \ge \mathbb{P}(X_1 \ge n + t) = e^{-n-t} . $$
For large $t$ this is much larger than $2e^{-ct^2/n}$.

But the central limit theorem says that $S$ looks like a Gaussian variable near its mean. So there must be two regimes. For $n = 1000$ the exact tail of $S$ is a finite sum, and `LogGammaTail` computes it.

| $t$ | $50$ | $100$ | $200$ | $400$ | $1000$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(S \ge 1000 + t)$ | $5.9 \cdot 10^{-2}$ | $1.1 \cdot 10^{-3}$ | $1.3 \cdot 10^{-9}$ | $8.0 \cdot 10^{-30}$ | $6.8 \cdot 10^{-136}$ |
| Gaussian tail with the variance $1000$ | $5.7 \cdot 10^{-2}$ | $7.8 \cdot 10^{-4}$ | $1.3 \cdot 10^{-10}$ | $5.7 \cdot 10^{-37}$ | $9.0 \cdot 10^{-220}$ |

For $t = 50$ and $t = 100$ the two rows are close. For $t = 1000$ they differ by 84 powers of ten. Bernstein's inequality in @sec:sgv-bernstein describes both regimes with one formula.

::: check chk:sgv-opening
1. What does Hoeffding's inequality give for the probability of at least 550 heads in 1,000 tosses? The exact value is $8.7 \cdot 10^{-4}$. Compare.
2. Why does Chebyshev's inequality not improve when we know that the tosses are independent, and not only uncorrelated?
3. Let $X$ have the density $\frac{3}{2}|x|^{-4}$ for $|x| \ge 1$. For which $\lambda$ is $\mathbb{E}[e^{\lambda X}]$ finite? Can $X$ satisfy a bound $\mathbb{E}[e^{\lambda X}] \le e^{a\lambda^2}$?
:::
