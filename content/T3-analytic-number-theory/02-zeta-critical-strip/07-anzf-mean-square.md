---
title: Mean values to the right of the critical line
---

We have a bound for the largest size of $\zeta(\sigma + it)$, and it is probably not sharp. The usual size is easier to find. The table has the mean of $|\zeta(\sigma + it)|^2$ over $1 \le t \le T$.

| $\sigma$ | $T = 10$ | $T = 100$ | $T = 1000$ | $\zeta(2\sigma)$ |
|---|---|---|---|---|
| $2$ | $0.988$ | $1.073$ | $1.082$ | $1.0823$ |
| $1$ | $0.965$ | $1.508$ | $1.623$ | $1.6449$ |
| $\frac34$ | $0.963$ | $1.954$ | $2.384$ | $2.6124$ |
| $\frac12$ | $0.971$ | $2.974$ | $5.216$ | none |

In the first three rows the mean tends to $\zeta(2\sigma)$, and more slowly for small $\sigma$. In the last row it grows. Where does $\zeta(2\sigma) = \sum n^{-2\sigma}$ come from? It is a sum of squares. The waves $n^{-it}$ of different $n$ behave like orthogonal vectors, and Pythagoras' theorem gives the sum of the squares of the coefficients.

::: proposition prop:anzf-mean-dirichlet (Mean square of a Dirichlet series)
Let $\sum_n |a_n| n^{-\sigma} < \infty$, and let $F(t) = \sum_n a_n n^{-\sigma - it}$. Then
$$ \lim_{T \to \infty} \frac1T \int_1^T |F(t)|^2 \, dt = \sum_{n = 1}^\infty |a_n|^2 n^{-2\sigma} . $$ {#eq:anzf-mean-dirichlet}
:::

::: proof
The double series $F(t) \overline{F(t)} = \sum_{m, n} a_m \overline{a_n} (mn)^{-\sigma} \big( \frac nm \big)^{it}$ converges absolutely and uniformly in $t$, so we may integrate it term by term. For $m = n$ the mean of the wave tends to $1$. For $m \neq n$ the integral of $(\frac nm)^{it}$ is at most $\frac{2}{|\log(n/m)|}$, so the mean tends to $0$. All means are at most $1$ in absolute value. By the M-test in the variable $T$ the limit can be taken term by term.
:::

This proves the first row, and all $\sigma > 1$. For $\sigma \le 1$ the series does not converge absolutely. We take the finite sum of @lem:anzf-approximation instead and count the terms with $m \neq n$.

::: lemma lem:anzf-off-diagonal (Terms off the diagonal)
Let $\frac12 < \sigma \le 1$ and $X \ge 2$. Then
$$ D(X) = \sum_{1 \le m < n \le X} \frac{1}{(mn)^\sigma \log(n/m)} = O\big( X^{2 - 2\sigma} \log^2 X \big) $$
with an absolute constant.
:::

::: proof
*Terms with $m < \frac n2$.* Here $\log\frac nm > \log 2$. For $n \le X$ we have $n^{-\sigma} = n^{1 - \sigma} \cdot \frac1n \le \frac{X^{1 - \sigma}}{n}$. So these terms add at most
$$ \frac{1}{\log 2} \Big( \sum_{n \le X} \frac{1}{n^\sigma} \Big)^2 \le \frac{X^{2 - 2\sigma}}{\log 2} (1 + \log X)^2 . $$

*Terms with $\frac n2 \le m < n$.* Put $m = n - r$ with $1 \le r \le \frac n2$. Then $\log\frac nm = -\log(1 - \frac rn) \ge \frac rn$, and $m^{-\sigma} \le 2 n^{-\sigma}$. So these terms add at most
$$ \sum_{n \le X} \frac{2}{n^{2\sigma}} \sum_{r \le n} \frac nr \le 2 (1 + \log X) \sum_{n \le X} \frac{n^{2 - 2\sigma}}{n} \le 2 X^{2 - 2\sigma} (1 + \log X)^2 . $$
:::

::: theorem thm:anzf-mean-square (Mean square to the right of the critical line)
For each fixed $\sigma > \frac12$,
$$ \lim_{T \to \infty} \frac1T \int_1^T |\zeta(\sigma + it)|^2 \, dt = \zeta(2\sigma) . $$ {#eq:anzf-mean-square}
:::

::: proof
Let $\frac12 < \sigma \le 1$. All constants may depend on $\sigma$. We compute the integral over $[T, 2T]$ for $T \ge 2$ and then add such intervals.

*One interval.* For $T \le t \le 2T$ use @lem:anzf-approximation with $x = T$. The term $\frac{T^{1 - s}}{s - 1}$ has the size at most $\frac{T^{1 - \sigma}}{T}$. So $\zeta(\sigma + it) = P(t) + E(t)$ with
$$ P(t) = \sum_{n \le T} n^{-\sigma - it} , \qquad E(t) = O(T^{-\sigma}) . $$
Multiply out $|P|^2 = P \overline{P}$ and integrate. The terms with $m = n$ give $T \sum_{n \le T} n^{-2\sigma} = T \zeta(2\sigma) + O(T^{2 - 2\sigma})$. The terms with $m \neq n$ give at most $4 D(T)$, since each integral of $(\frac nm)^{it}$ is at most $\frac{2}{\log(n/m)}$ for $m < n$. By @lem:anzf-off-diagonal and $2 - 2\sigma < 1$,
$$ \int_T^{2T} |P(t)|^2 \, dt = T \zeta(2\sigma) + O\big( T^{2 - 2\sigma} \log^2 T \big) = T \zeta(2\sigma) + o(T) . $$
Moreover $\int_T^{2T} |E|^2 = O(T^{1 - 2\sigma})$. By the inequality of Cauchy and Schwarz the mixed terms are at most $2 \big( \int |P|^2 \int |E|^2 \big)^{1/2} = O(T^{1 - \sigma})$. So $\int_T^{2T} |\zeta(\sigma + it)|^2 \, dt = T \zeta(2\sigma) + o(T)$.

*All intervals.* Let $\varepsilon > 0$, and choose $U_0$ such that the error for $[U, 2U]$ is at most $\varepsilon U$ for $U \ge U_0$. Cut $[1, T]$ into $[\frac T2, T], [\frac T4, \frac T2], \dots$ as long as the left end $U$ is at least $U_0$. The lengths add to $T + O_\varepsilon(1)$, the errors add to at most $\varepsilon T$, and the rest of the integral is $O_\varepsilon(1)$. So the mean differs from $\zeta(2\sigma)$ by at most $2\varepsilon$ for large $T$. For $\sigma > 1$ use @prop:anzf-mean-dirichlet with $a_n = 1$.
:::

So large values are rare. The set of $t \in [1, T]$ with $|\zeta(\sigma + it)| \ge V$ has a length of at most $\big( \zeta(2\sigma) + o(1) \big) \frac{T}{V^2}$. For $\sigma = \frac12$ the proof breaks in two places: $\sum n^{-2\sigma}$ grows like $\log T$, and the bound for $D(T)$ is larger than $T$. Section 10.6 proves with a finer tool that the integral over $[1, T]$ is asymptotic to $T \log T$.

::: check chk:anzf-mean-square
1. What is the mean of $|\zeta(2 + it)|^2$ for large $T$, in terms of $\pi$?
2. In the proof, why is $x = T$ large enough for all $t \le 2T$?
3. Which $a_n$ in @prop:anzf-mean-dirichlet give the mean of $1/|\zeta(2 + it)|^2$?
:::
