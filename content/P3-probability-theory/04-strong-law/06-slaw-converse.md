---
title: The converse and infinite means
---

The strong law of @prop:slaw-iid-truncation asks for a finite mean. This section shows that the condition cannot be dropped. We first watch what happens without it.

::: example ex:slaw-cauchy-means (Running means of Cauchy variables)
The standard Cauchy law has the density $1 / (\pi (1 + x^2))$. It is symmetric about $0$, but $\mathbb{E}[|X|] = \infty$, since $|x| / (1 + x^2)$ is not integrable. The program samples it as $\tan(\pi (U - \frac12))$ with $U$ uniform, and prints the running means $S_n / n$ for three seeds:

| seed | $n = 10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $7$ | $1.931$ | $-2.005$ | $-0.179$ | $-1.404$ | $-7.801$ | $-5.350$ |
| $8$ | $0.570$ | $1.083$ | $-0.248$ | $-0.475$ | $0.299$ | $-0.105$ |
| $9$ | $2.463$ | $521.477$ | $61.459$ | $5.996$ | $1.132$ | $-12.360$ |

The running means of standard normal variables with the same seeds are $-0.0005$, $0.0011$ and $-0.0002$ at $n = 10^6$. The Cauchy means do not settle. With the seed $9$, one value near $5 \cdot 10^4$ among the first $100$ moves the mean to $521$, and the later values pull it back only slowly. @fig:slaw-cauchy draws the two kinds of running means.
:::

::: figure fig:slaw-cauchy {fig=p3-slaw-cauchy width=1.0 panels=2}
Running means $S_n / n$ against $\log_{10} n$ for $n$ up to $10^5$, five seeded paths in each panel. (a) Standard normal variables: the paths close in on $0$. (b) Standard Cauchy variables: the paths jump at single large values and do not close in. The vertical scale of (b) is clipped at $\pm 10$.
:::

The behaviour of the seed $9$ path is the rule, not an accident. Chapter 6 shows with characteristic functions that $S_n / n$ has the standard Cauchy law for every $n$. So averaging a million Cauchy values gives no better estimate of the centre $0$ than one value does.

## The converse of the strong law

::: theorem thm:slaw-converse (Converse of the strong law)
Let $X_1, X_2, \ldots$ be i.i.d. with $\mathbb{E}[|X_1|] = \infty$. Then
$$ \limsup_{n \to \infty} \frac{|S_n|}{n} = \infty \quad \text{almost surely.} $$
:::

::: proof
Fix $C > 0$ and let $Y = |X_1| / C$, so that $\mathbb{E}[Y] = \infty$. By @prop:fub-tail-formula,
$$ \infty = \mathbb{E}[Y] = \int_0^\infty \mathbb{P}(Y > t) \, dt \le \sum_{n \ge 0} \mathbb{P}(Y > n) , $$
since $\mathbb{P}(Y > t) \le \mathbb{P}(Y > n)$ for $n \le t < n + 1$. The events $A_n = \{|X_n| > C n\}$ have $\mathbb{P}(A_n) = \mathbb{P}(Y > n)$, so $\sum_{n \ge 1} \mathbb{P}(A_n) = \infty$, since the term $n = 0$ of the sum above is at most $1$. They are independent, so by @thm:borel-cantelli-second, infinitely many of them occur, almost surely.

Now $X_n = S_n - S_{n-1}$, so $|X_n| \le |S_n| + |S_{n-1}|$. On $A_n$ one of the two terms is more than $C n / 2$. So $|S_n| / n > C/2$, or $n \ge 2$ and $|S_{n-1}| / (n-1) > |S_{n-1}| / n > C/2$, since $S_0 = 0$. Hence $\limsup_n |S_n| / n \ge C/2$ almost surely. Take $C = 1, 2, 3, \ldots$ and intersect the countably many events of probability $1$.
:::

::: lean thm:slaw-converse
:::

With @prop:slaw-iid-truncation, the theorem gives a complete answer for i.i.d. sequences. If $S_n / n$ converges almost surely to a finite limit $c$, then $\mathbb{E}[|X_1|] < \infty$, and then $c = \mathbb{E}[X_1]$. The Cauchy law fails the test, and its running means behave as @ex:slaw-cauchy-means shows.

::: pitfall pit:slaw-symmetric-centre (A symmetric law need not have a mean)
A symmetric law has the centre $0$, and it is tempting to estimate the centre by the sample mean. For the Cauchy law this fails, by @thm:slaw-converse. The sample median does converge to the centre for the Cauchy law, by @exr:slaw-cauchy-median. The strong law needs a finite mean, not a symmetric law.
:::

## Nonnegative variables with an infinite mean

For a nonnegative sequence, an infinite mean has a simpler effect: the running means tend to $\infty$.

::: proposition prop:slaw-infinite-mean (Infinite means)
Let $X_1, X_2, \ldots$ be i.i.d. and nonnegative, with $\mathbb{E}[X_1] = \infty$. Then $S_n / n \to \infty$ almost surely.
:::

::: proof
Fix $M > 0$. The variables $\min(X_k, M)$ are i.i.d. and bounded, so by @prop:slaw-iid-truncation,
$$ \liminf_{n \to \infty} \frac{S_n}{n} \ge \lim_{n \to \infty} \frac1n \sum_{k \le n} \min(X_k, M) = \mathbb{E}[\min(X_1, M)] \quad \text{almost surely.} $$
As $M = 1, 2, 3, \ldots$ grows, $\min(X_1, M)$ increases to $X_1$, so $\mathbb{E}[\min(X_1, M)] \to \infty$ by @thm:mct-monotone. Intersect the countably many events.
:::

::: lean prop:slaw-infinite-mean
:::

::: example ex:slaw-pareto-infinite (A Pareto law with an infinite mean)
Let $\mathbb{P}(X > x) = x^{-0.8}$ for $x \ge 1$. Then $\mathbb{E}[X] = \infty$. The program prints the running means for three seeds:

| seed | $n = 10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $17$ | $3.304$ | $5.826$ | $39.401$ | $107.920$ | $129.920$ | $206.998$ |
| $18$ | $58.744$ | $36.377$ | $17.397$ | $66.976$ | $46.179$ | $392.754$ |
| $19$ | $20.680$ | $11.569$ | $29.513$ | $47.366$ | $39.307$ | $125.254$ |

The means grow, but not steadily: a mean falls while no large value comes, and jumps when one does. The largest of $n$ such values is about $n^{1/0.8} = n^{1.25}$, so the mean grows like $n^{0.25}$. From $n = 10^2$ to $n = 10^6$ the factor $n^{0.25}$ grows by $10$, and the three means grow by the factors $35.5$, $10.8$ and $10.8$.
:::

::: check chk:slaw-converse
1. Let $X$ take the value $2^k$ with the probability $2^{-k}$, for $k = 1, 2, \ldots$ (the St. Petersburg game). What does @prop:slaw-infinite-mean say about the running means?
2. Let $X$ be symmetric with $\mathbb{P}(|X| > x) = 1/x$ for $x \ge 1$. Does $S_n / n$ converge almost surely?
3. In the proof of @thm:slaw-converse, where is independence used?
:::
