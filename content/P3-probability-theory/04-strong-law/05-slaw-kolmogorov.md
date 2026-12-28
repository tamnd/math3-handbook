---
title: Kronecker's lemma and Kolmogorov's strong law
---

@sec:slaw-random-series reduced the strong law to a random series: if $\sum_k (X_k - \mu)/k$ converges, then the averages tend to $\mu$. This step is a fact about real numbers, and it has nothing random in it. We first see it on one path of the harmonic series with signs.

::: example ex:slaw-kronecker-signs (From a series to an average)
Let $\varepsilon_k$ be fair signs, $u_n = \sum_{k \le n} \varepsilon_k / k$, and $u_0 = 0$. Each sign is $\varepsilon_k = k (u_k - u_{k-1})$, so a sum by parts gives
$$ \varepsilon_1 + \cdots + \varepsilon_n = \sum_{k \le n} k (u_k - u_{k-1}) = n u_n - \sum_{k=0}^{n-1} u_k . $$
Divide by $n$:
$$ \frac{\varepsilon_1 + \cdots + \varepsilon_n}{n} = u_n - \frac1n \sum_{k=0}^{n-1} u_k . $$
The series converges almost surely, by @thm:slaw-variance-series. On such a path $u_n \to u$, and the average of $u_0, \ldots, u_{n-1}$ tends to the same $u$. So the average of the signs tends to $0$. @fig:slaw-kronecker draws $u_n$ and the average of the $u_k$ for one path: the two curves meet, and their gap is the average of the signs.
:::

::: figure fig:slaw-kronecker {fig=p3-slaw-kronecker width=1.0 panels=2}
One path of fair signs, against $\log_{10} n$ for $n$ up to $10^5$. (a) The partial sums $u_n = \sum_{k \le n} \varepsilon_k / k$ (solid) and their running average $\frac1n \sum_{k < n} u_k$ (dashed); both settle at the same value. (b) The weights $1/n$ that the average gives to $u_0, \ldots, u_{n-1}$, for $n = 10$ and $n = 40$: each fixed $u_k$ gets a weight that tends to $0$.
:::

## Kronecker's lemma

::: lemma lem:slaw-kronecker (Kronecker's lemma)
Let $0 < b_1 \le b_2 \le \cdots$ with $b_n \to \infty$, and let $x_1, x_2, \ldots$ be real numbers. If $\sum_n x_n / b_n$ converges, then
$$ \frac{1}{b_n} \sum_{k \le n} x_k \to 0 . $$
:::

::: proof
Let $u_n = \sum_{k \le n} x_k / b_k$, with $u_0 = 0$ and $b_0 = 0$, and let $u = \lim_n u_n$. Then $x_k = b_k (u_k - u_{k-1})$, and a sum by parts gives
$$ \sum_{k \le n} x_k = b_n u_n - \sum_{k \le n} (b_k - b_{k-1}) u_{k-1} . $$
Put $w_k = (b_k - b_{k-1}) / b_n$ for $k \le n$. These weights are at least $0$ and add up to $1$. So
$$ \frac{1}{b_n} \sum_{k \le n} x_k = u_n - \sum_{k \le n} w_k u_{k-1} = (u_n - u) - \sum_{k \le n} w_k (u_{k-1} - u) . $$
The first term tends to $0$. For the second, fix $\varepsilon > 0$ and choose $K$ with $|u_{k-1} - u| < \varepsilon$ for $k > K$. Let $B = \max_k |u_k - u|$, which is finite since $(u_k)$ converges. Then
$$ \Big| \sum_{k \le n} w_k (u_{k-1} - u) \Big| \le \frac{b_K}{b_n} B + \varepsilon , $$
and the right side is less than $2\varepsilon$ for large $n$, since $b_n \to \infty$.
:::

::: lean lem:slaw-kronecker
:::

The proof shows that a weighted average with weights $w_k$ keeps the limit, when the weight of each fixed term tends to $0$. This is **Kronecker's lemma**. The weights of @fig:slaw-kronecker are the case $b_k = k$, with $w_k = 1/n$.

## Kolmogorov's strong law

::: theorem thm:slaw-kolmogorov (Kolmogorov's strong law)
Let $X_1, X_2, \ldots$ be independent with finite variances, and suppose that
$$ \sum_n \frac{\operatorname{Var}(X_n)}{n^2} < \infty . $$
Then $\frac1n \sum_{k \le n} (X_k - \mathbb{E}[X_k]) \to 0$ almost surely.
:::

::: proof
The variables $(X_k - \mathbb{E}[X_k])/k$ are independent, with the mean $0$ and the variances $\operatorname{Var}(X_k)/k^2$. The sum of these variances is finite, so $\sum_k (X_k - \mathbb{E}[X_k])/k$ converges almost surely by @thm:slaw-variance-series. On this event, @lem:slaw-kronecker with $b_k = k$ and $x_k = X_k - \mathbb{E}[X_k]$ gives the claim.
:::

::: lean thm:slaw-kolmogorov
:::

This is **Kolmogorov's strong law**. It needs no common law, and the variances may grow.

::: example ex:slaw-growing-terms (Growing terms)
Let $X_n = \varepsilon_n n^{0.4}$ with fair signs. The variances $n^{0.8}$ grow, but $\sum_n n^{0.8}/n^2 = \sum_n n^{-1.2} < \infty$. So $S_n / n \to 0$ almost surely. For $X_n = \varepsilon_n n^{a}$ the condition holds when $a < \frac12$. At $a = \frac12$ it fails, and so does the conclusion: $\operatorname{Var}(S_n / n) = (n+1)/(2n) \to \frac12$, and Chapter 7 shows that $S_n / n$ is close to a normal law with the variance $\frac12$. The condition is still not necessary, and @exr:slaw-not-necessary gives a sequence where it fails but $S_n / n \to 0$.
:::

::: example ex:slaw-varying-coins (Coins with varying biases)
Let $X_n$ be independent indicators with $\mathbb{P}(X_n = 1) = p_n$, for any numbers $p_n \in [0, 1]$. Then $\operatorname{Var}(X_n) \le \frac14$, so
$$ \frac{X_1 + \cdots + X_n}{n} - \frac{p_1 + \cdots + p_n}{n} \to 0 \quad \text{almost surely.} $$
The frequency of heads follows the average bias, even when the biases have no limit.
:::

## The i.i.d. case by truncation

For an i.i.d. sequence with a finite mean but no variance, @thm:slaw-kolmogorov does not apply directly. Truncation at the level $n$ for the $n$th term repairs this. The result is the strong law of N6 (@thm:fub-strong-law) for mutually independent variables, by a second proof.

::: proposition prop:slaw-iid-truncation (The strong law by truncation)
Let $X_1, X_2, \ldots$ be i.i.d. with $\mathbb{E}[|X_1|] < \infty$ and the mean $\mu$. Then $S_n / n \to \mu$ almost surely.
:::

::: proof
Let $Y_n = X_n \mathbf{1}\{|X_n| \le n\}$, the truncation at the level $n$ (@def:slaw-truncation).

Step 1. By the tail formula of N6 (@prop:fub-tail-formula),
$$ \sum_{n \ge 1} \mathbb{P}(|X_n| > n) = \sum_{n \ge 1} \mathbb{P}(|X_1| > n) \le \int_0^\infty \mathbb{P}(|X_1| > t) \, dt = \mathbb{E}[|X_1|] < \infty . $$
By @thm:borel-cantelli-first, $X_n = Y_n$ for all large $n$, almost surely. So $\frac1n \sum_{k \le n} (X_k - Y_k) \to 0$ almost surely.

Step 2. For $y > 0$ we have $\sum_{n \ge \max(y, 1)} 1/n^2 \le 2 / \max(y, 1)$. Indeed, for $m \ge 1$, $\sum_{n \ge m} 1/n^2 \le 1/m^2 + 1/m \le 2/m$, and the smallest whole number $m \ge \max(y, 1)$ satisfies $2/m \le 2/\max(y, 1)$. So by @prop:mct-series, which exchanges the sum and the expectation,
$$ \sum_n \frac{\operatorname{Var}(Y_n)}{n^2} \le \sum_n \frac{\mathbb{E}[X_1^2 \mathbf{1}\{|X_1| \le n\}]}{n^2} = \mathbb{E}\Big[ X_1^2 \sum_{n \ge \max(|X_1|, 1)} \frac{1}{n^2} \Big] \le \mathbb{E}\Big[ \frac{2 X_1^2}{\max(|X_1|, 1)} \Big] \le 2 \, \mathbb{E}[|X_1|] . $$
By @thm:slaw-kolmogorov, $\frac1n \sum_{k \le n} (Y_k - \mathbb{E}[Y_k]) \to 0$ almost surely.

Step 3. $\mathbb{E}[Y_k] = \mathbb{E}[X_1 \mathbf{1}\{|X_1| \le k\}] \to \mu$ by dominated convergence (@thm:mct-dominated), with the bound $|X_1|$. So the averages $\frac1n \sum_{k \le n} \mathbb{E}[Y_k]$ also tend to $\mu$, by the same argument as the end of the proof of @lem:slaw-kronecker. The three steps give $S_n / n \to \mu$.
:::

::: lean prop:slaw-iid-truncation
:::

::: example ex:slaw-pareto-means (A Pareto law with a finite mean)
Let $X$ have the Pareto law with $\mathbb{P}(X > x) = x^{-1.5}$ for $x \ge 1$. It has the mean $3$ and an infinite variance. In Step 1, $\sum_{n \ge 1} \mathbb{P}(X > n) = \sum_n n^{-1.5} = \zeta(1.5) = 2.612$, which is less than $\mathbb{E}[X] = 3$. The program prints the running means for the seeds $17$, $18$ and $19$:

| seed | $n = 10^2$ | $10^4$ | $10^6$ |
| --- | --- | --- | --- |
| $17$ | $2.171$ | $2.993$ | $2.984$ |
| $18$ | $3.628$ | $2.838$ | $2.996$ |
| $19$ | $2.626$ | $2.933$ | $2.952$ |

The means tend to $3$, but slowly. At $n = 10^6$ all three are a little below $3$: the rare large values that pull the mean up have not all appeared yet.
:::

Etemadi's proof in N6 needs only pairwise independence, and this proof needs mutual independence for the maximal inequality. In return, the series method gives @thm:slaw-kolmogorov for variables with different laws, which Etemadi's method does not cover.

::: check chk:slaw-kolmogorov
1. Apply @lem:slaw-kronecker with $b_n = n$ and $x_n = (-1)^n$. What does it say?
2. Let $X_n$ be independent with the mean $0$ and $\operatorname{Var}(X_n) = \sqrt{n}$. Does $S_n / n \to 0$ almost surely?
3. In the proof of @prop:slaw-iid-truncation, what goes wrong with a truncation at a fixed level $c$ in place of the level $n$?
:::
