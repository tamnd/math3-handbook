---
title: Series with nonnegative terms
---

Does $\sum 1/n^2 = 1 + \tfrac14 + \tfrac19 + \cdots$ converge? Its terms tend to 0, but so do those of the harmonic series. The partial sums are $s_{10} = 1.5498$, $s_{100} = 1.6350$, $s_{1000} = 1.6439$. They grow, but by less each time, and they seem to stay below 2. To prove that they do, compare each term with a term of the telescoping series of @ex:ser-telescoping. For $k \ge 2$,
$$ \frac{1}{k^2} < \frac{1}{k(k - 1)} = \frac{1}{k - 1} - \frac1k , $$
so
$$ s_n < 1 + \Bigl(1 - \frac12\Bigr) + \Bigl(\frac12 - \frac13\Bigr) + \dots + \Bigl(\frac1{n-1} - \frac1n\Bigr) = 2 - \frac1n < 2 . $$
The partial sums increase and stay below 2. By @thm:monotone-convergence they converge. Euler found in 1734 that the sum is $\pi^2/6 \approx 1.6449$; we do not need the value to know that the sum exists.

This argument works for every series with terms $a_n \ge 0$, and this section turns it into tests.

::: proposition prop:ser-nonneg-bounded (Nonnegative series)
Let $a_n \ge 0$ for all $n$. Then $\sum a_n$ converges if and only if its partial sums are bounded above. If they are not bounded, $\sum a_n = \infty$.
:::

::: proof
Since $s_{n+1} = s_n + a_{n+1} \ge s_n$, the partial sums increase. An increasing sequence that is bounded above converges, by @thm:monotone-convergence. A convergent sequence is bounded (@prop:convergent-bounded), which gives the converse. If the partial sums are not bounded, then for each $M$ some $s_N$ is larger than $M$, and so are all $s_n$ with $n \ge N$; so $s_n \to \infty$.
:::

::: lean prop:ser-nonneg-bounded
:::

So for a series with nonnegative terms there are only two cases: a finite sum, or the sum $\infty$. The sums cannot oscillate as those of $1 - 1 + 1 - \cdots$ do.

## Comparison

::: theorem thm:comparison-test (Comparison test)
Let $0 \le a_n \le b_n$ for all $n \ge N$.

1. If $\sum b_n$ converges, then $\sum a_n$ converges, and $\sum_{n=N}^\infty a_n \le \sum_{n=N}^\infty b_n$.
2. If $\sum a_n$ diverges, then $\sum b_n$ diverges.
:::

::: proof
By @prop:ser-tail we may drop the terms before $N$ and assume $N = 1$. The partial sums satisfy $a_1 + \dots + a_n \le b_1 + \dots + b_n \le B$, where $B = \sum b_n$, because each term of the increasing sequence of partial sums of $\sum b_n$ is at most its limit. So the partial sums of $\sum a_n$ are bounded by $B$, and $\sum a_n$ converges by @prop:ser-nonneg-bounded. Its sum is at most $B$ by @prop:limit-preserves-le. Part 2 is part 1 read backward: if $\sum b_n$ converged, $\sum a_n$ would converge.
:::

::: lean thm:comparison-test
:::

To use the test, guess the size of $a_n$ for large $n$ and compare with a series that you know. The geometric series, the harmonic series and $\sum 1/n^2$ are the first ones to try.

::: example ex:ser-comparison (Three comparisons)
1. $\sum \frac{1}{2^n + n}$ converges, since $\frac{1}{2^n + n} \le \frac{1}{2^n}$.
2. $\sum \frac{1}{\sqrt n}$ diverges, since $\sqrt n \le n$ gives $\frac{1}{\sqrt n} \ge \frac1n$.
3. $\sum \frac{1}{n!}$ converges, since $n! = 1 \cdot 2 \cdots n \ge 2^{n-1}$ gives $\frac{1}{n!} \le \frac{1}{2^{n-1}}$. Its sum, with the term $\frac{1}{0!} = 1$ added in front, is the number $e$ of @def:euler-number. This is shown in Chapter 16.
:::

::: example ex:ser-comparison-wrong (A comparison that decides nothing)
From $\frac{1}{n^2} \le \frac1n$ and the divergence of $\sum \frac1n$ we learn nothing about $\sum \frac{1}{n^2}$. A series below a divergent series may converge or diverge. In the same way, a series above a convergent one may do either. The inequality must point the right way.
:::

Often the terms are complicated, but behave like a simpler sequence for large $n$. Then the exact inequality is tedious to find, and a limit does the work.

::: proposition prop:ser-limit-comparison (Limit comparison test)
Let $a_n > 0$ and $b_n > 0$, and let $a_n / b_n \to c$ with $0 < c < \infty$. Then $\sum a_n$ and $\sum b_n$ both converge or both diverge.
:::

::: proof
Take $\varepsilon = c/2$ in the definition of the limit. There is an $N$ with $|a_n/b_n - c| < c/2$, so $\tfrac{c}{2} b_n < a_n < \tfrac{3c}{2} b_n$, for $n \ge N$. If $\sum b_n$ converges, so does $\sum \tfrac{3c}{2} b_n$ (@prop:ser-linear), and the right inequality with @thm:comparison-test shows that $\sum a_n$ converges. If $\sum a_n$ converges, the left inequality shows in the same way that $\sum b_n$ converges.
:::

::: lean prop:ser-limit-comparison
:::

::: example ex:ser-limit-comparison (Leading terms decide)
For $a_n = \frac{2n + 1}{n^3 + n}$, take $b_n = \frac{1}{n^2}$. Then $\frac{a_n}{b_n} = \frac{2n^3 + n^2}{n^3 + n} \to 2$, and $\sum a_n$ converges because $\sum \frac{1}{n^2}$ does. For $a_n = \frac{1}{2n - 1}$, take $b_n = \frac1n$; the ratio tends to $\tfrac12$, so $1 + \tfrac13 + \tfrac15 + \cdots$ diverges with the harmonic series.
:::

## Condensation and the p-series

The grouping that proved @prop:harmonic-diverges works for every decreasing sequence. @fig:ser-condensation draws it for $a_k = k^{-3/2}$.

::: figure fig:ser-condensation {fig=n1-condensation width=1}
The bars $a_k = 1/k^{3/2}$ over $[k, k + 1]$, in blocks $2^j \le k < 2^{j+1}$ of length $1, 2, 4, 8$. The first bar of each block is the highest, so the block lies under the dashed rectangle of width $2^j$ and height $a_{2^j}$, which has area $2^j a_{2^j}$.
:::

::: proposition prop:ser-condensation (Cauchy condensation test)
Let $(a_n)$ be decreasing with $a_n \ge 0$. Then $\sum_{n=1}^\infty a_n$ converges if and only if $\sum_{j=0}^\infty 2^j a_{2^j}$ converges.
:::

::: proof
Let $s_n$ be the partial sums of $\sum a_n$, and $t_k = \sum_{j=0}^{k} 2^j a_{2^j}$. The block of indices $2^j \le n < 2^{j+1}$ has $2^j$ terms, each at most $a_{2^j}$, as in the figure. Adding the blocks for $j = 0, \dots, k$ gives
$$ s_{2^{k+1} - 1} \le t_k . $$
The block $2^{j-1} < n \le 2^j$ has $2^{j-1}$ terms, each at least $a_{2^j}$. Adding these blocks for $j = 1, \dots, k$ gives
$$ s_{2^k} \ge a_1 + \sum_{j=1}^{k} 2^{j-1} a_{2^j} \ge \frac12 t_k . $$
If $(t_k)$ is bounded, the first inequality bounds $s_n$ for $n \le 2^{k+1} - 1$, and so for all $n$. If $(s_n)$ is bounded, the second inequality bounds $(t_k)$. By @prop:ser-nonneg-bounded both series converge or both diverge.
:::

::: lean prop:ser-condensation
:::

The condensed series $\sum 2^j a_{2^j}$ samples only the terms at powers of 2, but each sample counts $2^j$ times. For $a_n = 1/n$ it is $\sum 1$, which diverges: this is the harmonic series again. For $a_n = 1/n^p$ it is a geometric series.

::: proposition prop:p-series (The p-series)
Let $p$ be a rational number. The series $\sum_{n=1}^\infty \frac{1}{n^p}$ converges if $p > 1$ and diverges if $p \le 1$.
:::

::: proof
If $p \le 0$, then $1/n^p = n^{-p} \ge 1$, so the terms do not tend to 0 and the series diverges by @prop:ser-terms-to-zero. Let $p > 0$. Then $n^p$ increases with $n$, so $a_n = 1/n^p$ decreases, and condensation applies. The condensed series is
$$ \sum_{j=0}^\infty 2^j \frac{1}{(2^j)^p} = \sum_{j=0}^\infty \bigl(2^{1-p}\bigr)^j , $$
a geometric series with the ratio $r = 2^{1-p}$. It converges exactly when $r < 1$, that is, when $1 - p < 0$. By @prop:ser-condensation the $p$-series converges exactly when $p > 1$.
:::

::: lean prop:p-series
:::

The proposition asks for rational $p$ only because powers $x^p$ with real exponents come in Chapter 16. The proof does not change for real $p$. @fig:ser-p-series-map shows the three cases that matter most.

::: figure fig:ser-p-series-map {fig=n1-p-series-map width=1}
(a) Partial sums of $\sum 1/k^p$ for $p = \tfrac12, 1, 2$ up to $n = 40$, with $s_{40} \approx 11.27$, $4.279$ and $1.620$. For $p = 2$ they level off below 2; for $p = 1$ and $p = \tfrac12$ they grow without bound. (b) The line of exponents: divergence for $p \le 1$, convergence for $p > 1$.
:::

The boundary case $p = 1$ belongs to divergence. So the $p$-series give a scale: a series whose terms are of the size $1/n^{1.01}$ converges, while one whose terms are of the size $1/n$ diverges. Most comparisons in practice are with a $p$-series or a geometric series.

::: pitfall pit:ser-comparison-signs
The comparison tests need terms with $a_n \ge 0$, or at least from some index on. For terms of both signs they can fail. The terms $(-1)^n$ satisfy $(-1)^n \le \frac{1}{n^2}$, and $\sum \frac{1}{n^2}$ converges, but $\sum (-1)^n$ diverges. For series with terms of both signs, compare $|a_n|$ instead (@sec:series-absolute).
:::

::: check chk:ser-nonnegative
1. Decide with a comparison: $\sum \frac{1}{n^2 + 5}$, $\sum \frac{n}{n^2 + 1}$, $\sum \frac{1}{3^n - 2}$.
2. Find the condensed series of $\sum \frac{1}{n^{3/2}}$ and its sum.
3. For which rational $p$ does $\sum \frac{n}{n^{p} + 1}$ converge?
:::
