---
title: The maximum load
---

Throw $n$ balls into $n$ bins. The mean load is $1$, but the maximum load grows with $n$. This section proves an upper bound with an explicit threshold: with probability at least $1 - \frac{1}{n}$, no bin holds $3\ln n/\ln \ln n$ balls or more. The proof bounds the tail of one load and then takes the union bound over the $n$ bins.

For one bin we could use @thm:bins-chernoff with $\mu = 1$. A direct count gives a slightly better bound, and its proof is shorter.

::: proposition prop:bins-max-load-upper (Upper bound on the maximum load) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Throw $m = n$ balls into $n \ge 3$ bins as in @def:bins-model, and let $X_j$ be the load of the bin $j$. Then for each bin $j$ and each integer $M$ with $1 \le M \le n$,

$$ \mathbb{P}(X_j \ge M) \le \binom{n}{M} \frac{1}{n^M} \le \frac{1}{M!} \le \Bigl(\frac{e}{M}\Bigr)^{M} . $$ {#eq:bins-one-load}

Moreover, the maximum load satisfies

$$ \mathbb{P}\Bigl(\max_j X_j \ge \frac{3 \ln n}{\ln \ln n}\Bigr) \le \frac{1}{n} . $$ {#eq:bins-max-load-upper}
:::

::: proof
First claim. If $X_j \ge M$, then some set of $M$ balls lies in the bin $j$. There are $\binom{n}{M}$ sets of $M$ balls. For a fixed set, the $M$ balls lie in the bin $j$ with probability $n^{-M}$, since the balls are independent. The union bound (@thm:union-bound) gives the first inequality. The second follows from
$$ \binom{n}{M} = \frac{n(n-1)\cdots(n-M+1)}{M!} \le \frac{n^M}{M!} . $$
For the third, the series $e^M = \sum_{k \ge 0} M^k/k!$ has the term $M^M/M!$, so $M! \ge (M/e)^M$.

Second claim. Let $\ell = \ln n$, $\lambda = \ln \ell$ and $x = 3\ell/\lambda$. Since $n \ge 3$, we have $\ell > 1$ and $\lambda > 0$, so $x$ is defined. Also $\lambda < \ell$, so $x > 3$. Let $M = \lceil x \rceil$. If $M > n$, the event $X_j \ge M$ is empty, so we may take $M \le n$. The loads are integers, so $\mathbb{P}(X_j \ge x) = \mathbb{P}(X_j \ge M) \le (e/M)^M$ by the first claim.

The function $y \mapsto y(1 - \ln y)$ has the derivative $-\ln y \le 0$ for $y \ge 1$. So $(e/y)^y = e^{y(1 - \ln y)}$ decreases on $[1, \infty)$, and $(e/M)^M \le (e/x)^x$. It remains to show $(e/x)^x \le n^{-2}$, that is, $x(\ln x - 1) \ge 2\ell$. Here $\ln x = \ln 3 + \lambda - \ln \lambda$. Put $u = \lambda/3$. A short computation gives

$$ x(\ln x - 1) = \frac{3\ell}{\lambda}\bigl(\lambda + \ln 3 - \ln \lambda - 1\bigr) = 2\ell + \frac{3\ell}{\lambda}\bigl(u - \ln u - 1\bigr) . $$

Since $\ln u \le u - 1$ for $u > 0$, the last term is at least $0$. So $\mathbb{P}(X_j \ge x) \le n^{-2}$ for each $j$. The union bound over the $n$ bins gives $\mathbb{P}(\max_j X_j \ge x) \le n \cdot n^{-2} = \frac{1}{n}$.
:::

The union bound does not need independent events. The loads $X_1, \dots, X_n$ are dependent, since they sum to $n$, but the proof never uses a joint law. It uses only the law $\operatorname{Bin}(n, \frac{1}{n})$ of each load.

The proof is far from tight. The table shows that $1/M!$ is far below $n^{-2}$ at $M = \lceil 3\ln n/\ln \ln n \rceil$. The constant $3$ makes the computation short, and any constant larger than $1$ works for large $n$. With the constant $1$ the statement fails: @sec:bins-poisson shows that the maximum load is at least $\ln n/\ln \ln n$ with high probability.

| $n$ | $3\ln n/\ln \ln n$ | $M$ | $\ln(1/M!)$ | $-2\ln n$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $10.7227$ | $11$ | $-17.50$ | $-13.82$ |
| $10^6$ | $15.7844$ | $16$ | $-30.67$ | $-27.63$ |
| $10^9$ | $20.5096$ | $21$ | $-45.38$ | $-41.45$ |

The leading term $\ln n/\ln \ln n$ is $3.574$, $5.261$ and $6.837$ for these three values of $n$. It grows slowly: at $n = 10^{12}$ it is still only $8.325$. @fig:bins-growth in the overview of this chapter draws it.

::: example ex:bins-max-load-thousand (A thousand balls)
Let $m = n = 1000$. One load has the law $\operatorname{Bin}(1000, \frac{1}{1000})$. Its exact tails are $\mathbb{P}(X_j \ge 4) = 0.0189268$, $\mathbb{P}(X_j \ge 5) = 0.00363688$, $\mathbb{P}(X_j \ge 6) = 0.00058807$ and $\mathbb{P}(X_j \ge 7) = 8.197 \cdot 10^{-5}$. For $M = 4$ the bound @eq:bins-one-load gives $\binom{1000}{4}/1000^4 = 0.0414171$ and $1/4! = 0.0416667$.

The expected number of bins with load at least $4$ is $1000 \cdot 0.0189268 = 18.9$. In the run of @sec:bins-opening there were $17$ such bins, and $3$ bins with load $5$. The expected number of bins with load at least $7$ is $0.082$, so by the union bound the maximum load is at most $6$ with probability at least $0.918$. The threshold of @prop:bins-max-load-upper is $10.72$. The first bound of @eq:bins-one-load gives $\mathbb{P}(X_j \ge 11) \le 2.37 \cdot 10^{-8}$, against the exact $9.59996 \cdot 10^{-9}$.
:::

The same count works for any number $m$ of balls. The load $X_j$ is at least $M$ only if some set of $M$ balls lies in the bin $j$, so for $1 \le M \le m$

$$ \mathbb{P}(X_j \ge M) \le \binom{m}{M} \frac{1}{n^M} \le \frac{1}{M!}\Bigl(\frac{m}{n}\Bigr)^{M} \le \Bigl(\frac{em}{nM}\Bigr)^{M} . $$ {#eq:bins-one-load-m}

For $n \ln n \le m \le 2n \ln n$ balls, @exr:bins-heavy bounds the maximum load with @cor:bins-chernoff-forms.

::: pitfall pit:bins-mean-max (The mean is not the maximum)
The mean load $m/n$ says little about the maximum load when $m/n$ is small. For $m = n$ the mean is $1$ for every $n$, but the maximum load tends to infinity. A system that is sized for the mean load fails at the fullest bin.
:::

::: check chk:bins-max-load

1. Use @eq:bins-one-load to bound the probability that a fixed bin gets at least $3$ of $n$ balls.
2. Why may the proof use the union bound, although the loads are dependent?
3. For $n = 10^6$, what does @prop:bins-max-load-upper say about the maximum load?
:::
