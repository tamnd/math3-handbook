---
title: What the median hides
---

The results of this chapter say that $f(X)$ is near its median. They do not say where the median is, and the window need not be the best possible.

## Where is the median?

The proof of @cor:tcd-increasing needed a separate bound for $M$, and the bound $3 \sqrt n$ came from counting chains. The true size is $M/\sqrt n \to 2$. Anatoly Vershik and Sergei Kerov proved this, and Benjamin Logan and Larry Shepp proved the lower bound [@vershik1977; @logan1977]. The norm of an $n \times n$ matrix of signs is near $2 \sqrt n$, which Chapter 6 treats, and the shortest tour has the order $\sqrt N$ by @prop:tcd-tour-mean.

## How wide is the window?

For the longest increasing chain of $n$ uniform points we now have three answers.

| Method | Order of the window | Interval for $n = 10^4$ |
| --- | --- | --- |
| bounded differences | $n^{1/2}$ | mean $\pm 135.9$ |
| convex distance | $n^{1/4}$ | median $-58.1$, $+67.5$ |
| the law itself | $n^{1/6}$ | from $185$ to $201$ |

Each of the first two intervals has a probability of at least $0.95$, and the third one contains at least $95$ percent of the samples of @ex:tcd-lis. For the first line, sort the points by the first coordinate. The second coordinates, in this order, are still independent and uniform. A change of one of them moves one point, so it changes $L_n$ by at most $1$. Part 2 of @exr:mart-mcdiarmid is for variables with finitely many values. So round the second coordinates up to multiples of $1/m$ and let $m \to \infty$. The bound $2e^{-2s^2/n}$ is below $0.05$ for $s = 135.9$.

The order $n^{1/6}$ is a theorem, and it comes with the limit law.

::: theorem thm:tcd-bdj (The law of Baik, Deift and Johansson) {lean="none: far from Mathlib; the statement is quoted"}
There is a continuous distribution function $F$ on $\mathbb{R}$ with
$$ \lim_{n \to \infty} \mathbb{P}\Big( \frac{L_n - 2 \sqrt n}{n^{1/6}} \le s \Big) = F(s) \qquad \text{for each } s \in \mathbb{R} . $$ {#eq:tcd-bdj}
:::

The function $F$ is the Tracy-Widom distribution function. It is also the limit law of the largest eigenvalue of a random Hermitian matrix with Gaussian entries. The proof uses exact formulas for $\mathbb{P}(L_n \le k)$ and is outside this book [@baikdeiftjohansson1999].

In our samples the standard deviation of $L_n$ divided by $n^{1/6}$ is $0.74$, $0.85$ and $0.87$ for $n = 10^2$, $10^3$ and $10^4$. It changes slowly, as the theorem suggests.

Why does the convex distance lose something? The proof uses only that the chain has $L_n$ points, and that a change of a point of the chain costs at most $1$. The sum of $n$ independent bits has the same property, with the weights $\alpha_i(x) = x_i$. If the bits are $1$ with a small probability $p$, the standard deviation is $\sqrt{np(1 - p)}$, nearly the root of the mean. So no better order can follow from these weights only.

For the matrix norm the situation is similar. If one entry is uniform on $[-1, 1]$ and all others are $0$, the norm is uniform on $[0, 1]$, for each size. So for general laws of the entries the window in @cor:tcd-matrix-norm has the right order. For large square matrices of signs @fig:tcd-norms suggests that the fluctuations tend to $0$.

::: check chk:tcd-limits
1. Why do bounded differences give a statement about the mean, and the convex distance a statement about the median?
2. For which $n$ is $n^{1/4}$ more than twice $n^{1/6}$?
:::
