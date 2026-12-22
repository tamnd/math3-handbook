---
title: The saddle point bound
---

The series $e^z$ has no singularity at all, and the methods of @sec:acf-poles say nothing about $1/n!$. A simple inequality still gives good bounds, for all series with nonnegative coefficients and for all $n$.

::: theorem thm:acf-saddle-bound (The saddle point bound)
Let $a_n \ge 0$ for all $n$, and let $A(r) = \sum a_k r^k$ converge for $0 < r < R$. Then for each $n$ and each $r$ with $0 < r < R$,
$$ a_n \le \frac{A(r)}{r^n} . $$ {#eq:acf-saddle-bound}
:::

::: proof
All terms of $A(r)$ are nonnegative, so one of them is at most the sum: $a_n r^n \le A(r)$.
:::

::: lean thm:acf-saddle-bound
:::

The bound holds for every $r$, and the best one minimizes $A(r)/r^n$, or its logarithm $\log A(r) - n \log r$. At the minimum the derivative is 0, which gives the equation
$$ a(r) = n , \qquad\text{where}\quad a(r) = \frac{r A'(r)}{A(r)} . $$ {#eq:acf-saddle-equation}

::: definition def:acf-saddle-point (Saddle point)
Let $a_n \ge 0$, and let $A$ have at least two nonzero coefficients. The [saddle point]{.idx} of $A(r)/r^n$ is the solution $r = r_n$ of @eq:acf-saddle-equation in $(0, R)$, when it exists. The bound $a_n \le A(r_n)/r_n^n$ is the **saddle point bound**.
:::

::: lean def:acf-saddle-point
:::

The name comes from the complex plane, where $r_n$ is a saddle point of $\lvert A(z) / z^n \rvert$: @sec:acf-saddle-point shows the surface. The solution is unique when it exists. Write $p_k = a_k r^k / A(r)$: these numbers are nonnegative with the sum 1, and $a(r) = \sum k \, p_k$ is the mean of $k$ for these weights. Its derivative satisfies
$$ b(r) = r \, a'(r) = \sum_k k^2 p_k - \Bigl( \sum_k k \, p_k \Bigr)^2 , $$ {#eq:acf-saddle-variance}
the variance of $k$, which is positive when two of the $a_k$ are nonzero. So $a(r)$ increases, and the equation $a(r) = n$ has at most one solution. The function $b(r)$ returns in @sec:acf-saddle-point.

::: example ex:acf-factorial-bound (The factorial)
For $A(r) = e^r$, the bound says $1/n! \le e^r / r^n$ for all $r > 0$. Here $a(r) = r$, the saddle point is $r = n$, and the best bound is $n! \ge (n/e)^n$. @fig:acf-saddle-bound shows $e^r / r^5$ with its minimum $e^5/5^5 \approx 0.0475$ at $r = 5$, against $1/5! \approx 0.0083$. The bound is too large by the factor $5.70$, and in general by a factor close to $\sqrt{2\pi n}$, by Stirling's formula. Without the minimum the bound is much worse: $r = 1$ gives $1/n! \le e$.
:::

::: figure fig:acf-saddle-bound {fig=d2-acf-saddle-bound width=0.9}
The bound $e^r / r^5$ for $1/5! = 1/120$ as a function of $r$, on a logarithmic scale. Each $r > 0$ gives an upper bound, and the best one is at the saddle point $r = 5$, coloured. The dashed line is the true value $1/120$.
:::

The saddle point bound needs no singularity, so it applies to the exponential generating functions of fast growing counts.

::: proposition prop:acf-bell-bound (A bound for the Bell numbers) {lean="none: needs the Bell series `exp(e^x - 1)`, not in Mathlib"}
Let $r_n$ be the positive solution of $r e^r = n$. Then
$$ B_n \le n! \, \frac{e^{e^{r_n} - 1}}{r_n^n} = n! \, \frac{e^{n/r_n - 1}}{r_n^n} . $$
In particular $B_n / n!$ has the growth rate 0.
:::

::: proof
By @eq:lbl-bell-egf, $\sum B_n r^n / n! = e^{e^r - 1}$, with nonnegative coefficients. Here $a(r) = r e^r$, so the saddle point solves $r e^r = n$, and then $e^r = n/r$. @thm:acf-saddle-bound gives the bound. Since the bound $B_n/n! \le e^{e^r - 1} r^{-n}$ holds for each fixed $r > 0$, the growth rate of $B_n / n!$ is at most $1/r$ for every $r$, so it is 0.
:::

For $n = 10$, $r_{10} \approx 1.7455$, and the bound is about $13.5$ times $B_{10} = 115975$. For $n = 100$ it is about $52.7$ times $B_{100}$. The ratio is close to $\sqrt{2\pi n (1 + r_n)}$, which grows like $\sqrt{n \log n}$, and @sec:acf-saddle-point removes it.

## The partition numbers

The generating function of the partitions, $P(x) = \prod_{m \ge 1} 1/(1 - x^m)$ of @eq:ptid-euler-product, converges for $0 \le r < 1$ and has nonnegative coefficients. Its logarithm is a sum of simple terms:
$$ \log P(r) = \sum_{m \ge 1} \log \frac{1}{1 - r^m} = \sum_{m \ge 1} \sum_{k \ge 1} \frac{r^{mk}}{k} = \sum_{k \ge 1} \frac{1}{k} \, \frac{r^k}{1 - r^k} . $$ {#eq:acf-log-partitions}
The double sum has nonnegative terms, so the order of summation does not matter.

::: proposition prop:acf-partition-bound (An upper bound for partitions) {lean="none: needs the bound of `log` of the Euler product by `ζ(2)`, long"}
For all $n \ge 1$,
$$ p(n) \le e^{\pi \sqrt{2n/3}} . $$
:::

::: proof
For $0 < r < 1$ and $k \ge 1$, $1 - r^k = (1 - r)(1 + r + \dots + r^{k-1}) \ge (1 - r) \, k \, r^{k-1}$, since each of the $k$ terms is at least $r^{k-1}$. So $r^k / (1 - r^k) \le r / \bigl(k (1 - r)\bigr)$, and @eq:acf-log-partitions gives
$$ \log P(r) \le \frac{r}{1 - r} \sum_{k \ge 1} \frac{1}{k^2} = \frac{\pi^2}{6} \, \frac{r}{1 - r} , $$
by Euler's sum $\sum 1/k^2 = \pi^2/6$. Put $r = e^{-t}$ with $t > 0$. Then $r/(1 - r) = 1/(e^t - 1) \le 1/t$, so $\log P(e^{-t}) \le \pi^2 / (6t)$. By @thm:acf-saddle-bound,
$$ \log p(n) \le \log P(e^{-t}) + n t \le \frac{\pi^2}{6t} + n t . $$
The right side is smallest at $t = \pi / \sqrt{6n}$, where both terms equal $\pi \sqrt{n/6}$, and their sum is $2\pi\sqrt{n/6} = \pi \sqrt{2n/3}$.
:::

The proof does not use the exact saddle point of $P(r)/r^n$, but the saddle point of the simpler bound $e^{\pi^2/(6t) + nt}$. For $n = 100$ the bound is $e^{25.65} \approx 1.4 \cdot 10^{11}$, against $p(100) = 190{,}569{,}292$. The exponent is right: @sec:acf-partitions shows that $\log p(n) \sim \pi \sqrt{2n/3}$, so the bound loses only a factor that grows more slowly than any $e^{\varepsilon \sqrt n}$.

::: check chk:acf-saddle-bound
1. Find the saddle point bound for the coefficient of $x^n$ in $(1 + x)^{2n}$, and compare it with $\binom{2n}{n}$ for $n = 5$.
2. For $A(r) = 1/(1 - r)$, what are $a(r)$ and the saddle point? What does the bound give?
3. Find $r_n$ for the Bell numbers with $n = 3$ to two digits, and the bound for $B_3 = 5$.
:::
