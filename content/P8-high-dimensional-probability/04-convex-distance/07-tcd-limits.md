---
title: What the median hides
---

All results of this chapter have the form: $f(X)$ is near its median. They do not say where the median is, and they do not say that the window is the best possible.

## Where is the median?

The proof of @cor:tcd-increasing needed a separate bound for $M$, and the bound $3 \sqrt n$ came from counting chains. The true size is $M/\sqrt n \to 2$. Anatoly Vershik and Sergei Kerov proved this, and Benjamin Logan and Larry Shepp proved the lower bound [@vershik1977; @logan1977]. The methods have nothing in common with this chapter. The same division of work holds for the other examples. The norm of an $n \times n$ matrix of signs is near $2 \sqrt n$, which Chapter 6 treats, and the shortest tour has the order $\sqrt N$ by @prop:tcd-tour-mean.

Concentration helps in one direction. Suppose that $f$ satisfies the hypothesis of @thm:tcd-weights and that $\mathbb{P}(f(X) \ge b) \ge \delta > 0$. Then
$$ Mf \ge b - 2\sigma \sqrt{\log(2/\delta)} . $$ {#eq:tcd-boost}
Indeed, if $Mf < b - t$ with $t \ge 0$, then $\frac\delta2 \le \mathbb{P}(f \le b - t) \, \mathbb{P}(f \ge b) \le e^{-t^2/(4\sigma^2)}$ by the proof of the theorem, so $t \le 2\sigma \sqrt{\log(2/\delta)}$. An event with a small probability $\delta$ is often easier to find than a typical value.

## How wide is the window?

For the longest increasing chain of $n$ uniform points we now have three answers.

| Method | Order of the window | Interval for $n = 10^4$ |
| --- | --- | --- |
| bounded differences | $n^{1/2}$ | mean $\pm 135.8$ |
| convex distance | $n^{1/4}$ | median $-58.0$, $+67.4$ |
| the law itself | $n^{1/6}$ | from LISQLO to LISQHI |

Each interval has a probability of at least $0.95$. For the first line, sort the points by the first coordinate. Then $L_n$ is a function of $n$ independent uniform ranks: the $k$-th rank is the place of the $k$-th second coordinate among the first $k$. A change of one rank moves one point of the sequence, so it changes $L_n$ by at most $1$. Part 2 of @exr:mart-mcdiarmid gives $2e^{-2s^2/n} = 0.05$ for $s = 135.8$. The third line is from the samples of @ex:tcd-lis.

The order $n^{1/6}$ is a theorem, and it comes with the limit law.

::: theorem thm:tcd-bdj (The law of Baik, Deift and Johansson) {lean="none: far from Mathlib; the statement is quoted"}
There is a continuous distribution function $F$ on $\mathbb{R}$ with
$$ \lim_{n \to \infty} \mathbb{P}\Big( \frac{L_n - 2 \sqrt n}{n^{1/6}} \le s \Big) = F(s) \qquad \text{for each } s \in \mathbb{R} . $$ {#eq:tcd-bdj}
:::

The function $F$ is the Tracy-Widom distribution function. The largest eigenvalue of a random Hermitian matrix with Gaussian entries has the same limit law after centring and scaling. The proof uses exact formulas for $\mathbb{P}(L_n \le k)$ and is outside this book [@baikdeiftjohansson1999].

In our samples the standard deviation of $L_n$ divided by $n^{1/6}$ is LISRATS for $n = 10^2$, $10^3$ and $10^4$. So the ratio is nearly constant, as the theorem suggests.

Why does the convex distance lose something? The proof uses only one fact about the chain: it has $L_n$ points, and a change of a point of the chain costs at most $1$. This is also true for simpler functions. For the sum of $n$ independent bits that are $1$ with the probability $p$, the weights $\alpha_i(x) = x_i$ also have $\lvert \alpha(x) \rvert^2 = f(x)$. There the standard deviation is $\sqrt{np(1 - p)}$, the root of the mean for small $p$. So no better bound can follow from these weights only. For the chain, a changed point often has a cheap replacement, and the longest chain loses nothing.

For the matrix norm the situation is similar. @cor:tcd-matrix-norm has a window of constant width for all sizes and all laws of the entries, and no smaller window holds for all of them. For $m = n = 1$ and a uniform entry on $[-1, 1]$ the norm is uniform on $[0, 1]$. For large square matrices of signs @fig:tcd-norms suggests that the fluctuations tend to $0$.

::: check chk:tcd-limits
1. A function $f$ satisfies @eq:tcd-weights with $\sigma = 1$, and $\mathbb{P}(f(X) \ge 100) \ge 0.05$. What follows for $Mf$?
2. Why do bounded differences give a statement about the mean, and the convex distance a statement about the median?
3. For which $n$ is $n^{1/4}$ more than twice $n^{1/6}$?
:::
