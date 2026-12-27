---
title: Terms that tend to zero
---

If a series converges, its partial sums settle down, so each new term must change them by less and less. Take the series $\sum 1/2^n$ of the last section: its sum is 1, and the term $a_{10} = 1/1024$ moves $s_9$ to $s_{10}$ by less than $0.001$. The first test for a series asks only this question about the terms.

::: proposition prop:ser-terms-to-zero (The terms of a convergent series tend to zero)
If $\sum_{n=1}^\infty a_n$ converges, then $a_n \to 0$. Equivalently, if $a_n$ does not tend to 0, the series diverges.
:::

::: proof
Let $L$ be the sum. Then $s_n \to L$ and also $s_{n-1} \to L$, since $(s_{n-1})$ is the same sequence shifted by one place. By @thm:limit-algebra, $a_n = s_n - s_{n-1} \to L - L = 0$.
:::

::: lean prop:ser-terms-to-zero
:::

The second form is the useful one. The series $\sum \frac{n}{n + 1}$ diverges, because its terms tend to 1. The series $\sum (-1)^n$ diverges, because its terms do not tend to anything. The geometric series with $|r| \ge 1$ diverges, because $|r^n| \ge 1$; this finishes the proof of @prop:ser-geometric.

The converse is false, and the main example of this chapter shows it. Terms that tend to 0 do not make a series converge.

## The harmonic series

The **harmonic series** is
$$ \sum_{n=1}^{\infty} \frac{1}{n} = 1 + \frac12 + \frac13 + \frac14 + \cdots . $$
Its terms tend to 0. Its partial sums grow slowly: $s_4 = 2.083$, $s_{11} = 3.020$, and only at $n = 12367$ do they pass 10. A computer that adds a million terms gets $s_{10^6} \approx 14.39$. Numbers like these do not show whether the sums stop below some bound. The grouping of @fig:ser-harmonic-blocks, which goes back to Oresme in the fourteenth century, shows that they do not.

::: figure fig:ser-harmonic-blocks {fig=n1-harmonic-blocks width=1}
The terms $1/k$ drawn as bars over $[k - 1, k]$, grouped in blocks $k = 3, 4$, then $k = 5, \dots, 8$, then $k = 9, \dots, 16$. Each block has $2^{j}$ terms, each at least $1/2^{j+1}$, so the shaded area of each block is at least $\tfrac12$.
:::

::: proposition prop:harmonic-diverges (The harmonic series diverges)
The partial sums of the harmonic series satisfy $s_{2^k} \ge 1 + k/2$ for every $k \ge 0$. So $s_n \to \infty$, and $\sum_{n=1}^\infty \frac1n = \infty$.
:::

::: proof
Group the terms after the first in blocks that end at a power of 2:
$$ s_{2^k} = 1 + \frac12 + \Bigl(\frac13 + \frac14\Bigr) + \Bigl(\frac15 + \dots + \frac18\Bigr) + \dots + \Bigl(\frac{1}{2^{k-1} + 1} + \dots + \frac{1}{2^k}\Bigr) . $$
The block that ends at $2^j$ has $2^{j-1}$ terms, and the smallest of them is $1/2^j$. So the block is at least $2^{j-1} \cdot 2^{-j} = \tfrac12$. There are $k$ blocks after the first term (the term $\tfrac12$ is the block for $j = 1$), so $s_{2^k} \ge 1 + k/2$.

The partial sums increase, since all terms are positive. Given any bound $M$, pick $k$ with $1 + k/2 > M$; then $s_n \ge s_{2^k} > M$ for all $n \ge 2^k$. So $s_n \to \infty$.
:::

::: lean prop:harmonic-diverges
:::

The proof gives a lower bound that grows like the number of doublings of $n$. The same grouping from above gives an upper bound: the block that starts at $2^{j-1}$ has $2^{j-1}$ terms, each at most $1/2^{j-1}$, so each such block is at most 1. Together, $s_n$ grows like $\log_2 n$ up to a factor between $\tfrac12$ and 1.

@fig:ser-harmonic-integral gives a sharper comparison. It uses the natural logarithm, which this book defines in Chapter 16; here it serves only as an example.

::: figure fig:ser-harmonic-integral {fig=n1-harmonic-integral width=1}
Rectangles of height $1/k$ over $[k, k + 1]$ for $k = 1, \dots, 8$ lie above the curve $y = 1/x$. So $s_8 \approx 2.718$ is larger than the area under the curve from 1 to 9, which is $\ln 9 \approx 2.197$ (Chapter 16).
:::

::: example ex:ser-harmonic-log (The harmonic series and the logarithm)
The area under $y = 1/x$ from 1 to $n + 1$ is $\ln(n + 1)$, a fact proved in Chapter 16. The rectangles of @fig:ser-harmonic-integral cover this area, so $s_n \ge \ln(n + 1)$. Rectangles of height $1/k$ over $[k - 1, k]$ for $k \ge 2$ lie below the curve, so $s_n - 1 \le \ln n$. Together,
$$ \ln(n + 1) \le s_n \le 1 + \ln n . $$
To pass 100, the partial sums need $\ln n \ge 99$, so more than $e^{99} \approx 10^{43}$ terms. A finer analysis gives about $1.5 \times 10^{43}$ terms. A computer that adds $10^{9}$ terms each second would need about $5 \times 10^{26}$ years.
:::

## The Cauchy criterion for series

To show that a series converges, we often do not know the sum in advance. The Cauchy criterion for sequences (@thm:cauchy-criterion) says that a sequence converges exactly when its terms come close to each other. For partial sums, $s_m - s_n$ is a block of consecutive terms.

::: proposition prop:ser-cauchy (Cauchy criterion for series)
The series $\sum a_n$ converges if and only if for every $\varepsilon > 0$ there is an $N$ such that
$$ |a_{n+1} + a_{n+2} + \dots + a_m| < \varepsilon \quad\text{for all } m > n \ge N . $$
:::

::: proof
The sum in the bars is $s_m - s_n$. So the condition says that $(s_n)$ is a Cauchy sequence (@def:cauchy-sequence), and by @thm:cauchy-criterion this holds exactly when $(s_n)$ converges.
:::

::: lean prop:ser-cauchy
:::

The criterion says that a convergent series has small blocks far out, of any length. The harmonic series fails it: the block from $n + 1$ to $2n$ has $n$ terms, each at least $1/(2n)$, so it is at least $\tfrac12$ for every $n$. This is the proof of @prop:harmonic-diverges in one line. With $m = n + 1$ the criterion gives $|a_{n+1}| < \varepsilon$ for $n \ge N$, which is @prop:ser-terms-to-zero again.

::: pitfall pit:ser-terms-zero-converse
"The terms tend to 0, so the series converges" is the most common error with series. The harmonic series has terms that tend to 0 and partial sums that tend to $\infty$. The test of @prop:ser-terms-to-zero can only prove divergence. When $a_n \to 0$, it says nothing, and another test must decide.
:::

::: check chk:ser-terms-to-zero
1. Which of these series does @prop:ser-terms-to-zero show to diverge: $\sum \frac{n^2}{2n^2 + 1}$, $\sum \frac{1}{\sqrt n}$, $\sum (-1)^n \frac{n}{n + 3}$?
2. Use the grouping in the proof of @prop:harmonic-diverges to find an $n$ with $s_n \ge 6$.
3. Show that the block $\frac{1}{n+1} + \dots + \frac{1}{2n}$ is at most 1 for every $n$.
:::
