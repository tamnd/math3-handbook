---
title: The ratio and root tests
---

The geometric series is the model of a convergent series: each term is a fixed fraction $r$ of the one before. Many series behave like this only in the long run. Take $a_n = n/2^n$. Its terms are $\tfrac12, \tfrac24, \tfrac38, \tfrac4{16}, \tfrac5{32}, \dots$, and the ratio of neighbours is
$$ \frac{a_{n+1}}{a_n} = \frac{n + 1}{2^{n+1}} \cdot \frac{2^n}{n} = \frac{n + 1}{2n} , $$
which is $1$, $0.75$, $0.667$, $0.625$, $0.6$ for $n = 1, \dots, 5$ and tends to $\tfrac12$. From $n = 2$ on the ratio is at most $\tfrac34$, so each term is at most $\tfrac34$ of the one before, and the terms lie below a geometric series with ratio $\tfrac34$. So the series converges. The ratio test makes this argument once for all series.

::: theorem thm:ratio-test (Ratio test)
Let $a_n > 0$ for all $n$, and let $\dfrac{a_{n+1}}{a_n} \to q$, where $q$ is a real number or $\infty$.

1. If $q < 1$, the series $\sum a_n$ converges.
2. If $q > 1$ or $q = \infty$, the series $\sum a_n$ diverges.
3. If $q = 1$, the test does not decide.
:::

::: proof
1. Pick a number $r$ with $q < r < 1$, for example $r = (q + 1)/2$. Since the ratios tend to $q$, there is an $N$ with $a_{n+1}/a_n < r$ for all $n \ge N$. Then $a_{N+1} < r a_N$, $a_{N+2} < r^2 a_N$, and by induction $a_{N+k} < r^k a_N$ for $k \ge 1$. The series $\sum_k a_N r^k$ is geometric with $0 < r < 1$, so it converges, and @thm:comparison-test with @prop:ser-tail shows that $\sum a_n$ converges.
2. If $q > 1$, there is an $N$ with $a_{n+1}/a_n > 1$ for $n \ge N$. Then $a_n \ge a_N > 0$ for all $n \ge N$, so the terms do not tend to 0, and the series diverges by @prop:ser-terms-to-zero. The case $q = \infty$ is the same.
3. For $a_n = 1/n$ and for $a_n = 1/n^2$ the ratios $n/(n + 1)$ and $n^2/(n + 1)^2$ both tend to 1. The first series diverges and the second converges.
:::

::: lean thm:ratio-test
:::

@fig:ser-ratio-cases shows the three cases. The test is at its best when the terms contain factorials or powers $c^n$, because then the ratio cancels most of the expression.

::: figure fig:ser-ratio-cases {fig=n1-ratio-test-cases width=1}
The ratios $a_{n+1}/a_n$ against the level 1 (dashed). (a) $a_n = n/2^n$: the ratios tend to $\tfrac12$, and the series converges. (b) $a_n = 1/n$ and $a_n = 1/n^2$: both ratios tend to 1 from below, yet the first series diverges and the second converges. (c) $a_n = 2^n/n^2$: the ratios tend to 2, and the terms grow.
:::

::: example ex:ser-ratio (Factorials and powers)
1. For $a_n = \frac{2^n}{n!}$, $\frac{a_{n+1}}{a_n} = \frac{2}{n + 1} \to 0$, so $\sum \frac{2^n}{n!}$ converges. The same holds for $\sum \frac{c^n}{n!}$ with any $c > 0$. In particular $c^n/n! \to 0$ by @prop:ser-terms-to-zero: the factorial grows faster than any power $c^n$.
2. For $a_n = \frac{n!}{n^n}$,
$$ \frac{a_{n+1}}{a_n} = \frac{(n + 1)!}{(n + 1)^{n+1}} \cdot \frac{n^n}{n!} = \frac{n^n}{(n + 1)^n} = \frac{1}{(1 + 1/n)^n} . $$
By @prop:e-limit-exists the denominator tends to the number $e \approx 2.718$, so the ratio tends to $1/e < 1$, and $\sum \frac{n!}{n^n}$ converges.
3. For $a_n = \frac{n^{10}}{3^n}$ the ratio is $\tfrac13 (1 + \tfrac1n)^{10} \to \tfrac13$. The power $n^{10}$ does not matter: $\sum n^{10}/3^n$ converges.
:::

::: example ex:ser-ratio-fails (Where the ratio test is silent)
For every $p$-series, $\frac{a_{n+1}}{a_n} = \bigl(\frac{n}{n + 1}\bigr)^p \to 1$. So the ratio test cannot tell $\sum 1/n$ from $\sum 1/n^2$. For terms that are rational functions of $n$, as $\frac{n + 1}{n^3 - 2}$, the ratio always tends to 1, and limit comparison with a $p$-series (@prop:ser-limit-comparison) is the right tool.
:::

## The root test

The second test compares the size of $a_n$ with $r^n$ directly, through the $n$-th root.

::: proposition prop:ser-root-test (Root test)
Let $a_n \ge 0$ for all $n$, and let $\sqrt[n]{a_n} \to q$. If $q < 1$, the series $\sum a_n$ converges. If $q > 1$, it diverges. If $q = 1$, the test does not decide.
:::

::: proof
If $q < 1$, pick $r$ with $q < r < 1$. For $n \ge N$ we have $\sqrt[n]{a_n} < r$, so $a_n < r^n$, and the series converges by comparison with the geometric series. If $q > 1$, then $\sqrt[n]{a_n} > 1$ and so $a_n > 1$ for $n \ge N$, and the terms do not tend to 0. For $q = 1$ the $p$-series again give both answers: $\sqrt[n]{n} \to 1$ (@exr:ser-nth-root-n), so the roots of $1/n$ and of $1/n^2$ both tend to 1.
:::

::: lean prop:ser-root-test
:::

::: example ex:ser-root ($n$-th powers)
For $a_n = \bigl(\frac{n}{2n + 1}\bigr)^n$ the root is $\frac{n}{2n + 1} \to \tfrac12$, so the series converges. For $a_n = \bigl(1 - \frac1n\bigr)^{n^2}$ the root is $(1 - \frac1n)^n$, which tends to $1/e$ (Chapter 16), so this series converges too.
:::

The root test decides in every case where the ratio test decides, and in some more (@exr:ser-root-stronger). The ratio test is often easier to compute.

## Sums with a guaranteed error

A test says whether a series converges. To compute the sum we also need to know how far a partial sum can be from it. The proof of the ratio test gives this. Suppose that $a_{k+1} \le q\,a_k$ for all $k \ge m$, with $0 < q < 1$. For $n \ge m$, the tail after $n$ satisfies
$$ 0 \le L - s_n = a_{n+1} + a_{n+2} + \dots \le a_{n+1}(1 + q + q^2 + \cdots) = \frac{a_{n+1}}{1 - q} . $$ {#eq:ser-ratio-tail}
So we add terms until the bound $a_{n+1}/(1 - q)$ falls below the tolerance that we want.

::: algorithm alg:series-sum (Sum with a ratio bound)
1. input: terms $a_k > 0$, a number $q < 1$ and an index $m$ with $a_{k+1} \le q\,a_k$ for all $k \ge m$, and a tolerance $\tau > 0$
2. set $s = 0$
3. for $n = 1, 2, 3, \dots$
4. | add $a_n$ to $s$
5. | if $n \ge m$ and $a_{n+1}/(1 - q) \le \tau$, return $s$ and the bound $a_{n+1}/(1 - q)$
:::

The loop stops, because the terms tend to 0. By @eq:ser-ratio-tail the sum $L$ satisfies $s \le L \le s + \tau$. The Go function `RatioSum` is this algorithm.

```go file=examples/N1/series/series.go region=ratio
for n = 1; ; n++ {
    s += a(n)
    if n < m {
        continue
    }
    if bound = a(n+1) / (1 - q); bound <= tol {
        return s, bound, n
    }
}
```

::: example ex:ser-e-digits (Computing $e$)
In Chapter 16 we show that $e = \sum_{k=0}^\infty \frac{1}{k!}$. Write the terms as $a_k = 1/(k - 1)!$ for $k \ge 1$. Then $a_{k+1}/a_k = 1/k \le \tfrac12$ for $k \ge 2$, so $q = \tfrac12$ and $m = 2$. The function returns these values:

| tolerance | $n$ | partial sum $s$ | bound $a_{n+1}/(1 - q)$ | true error $e - s$ |
|---|---|---|---|---|
| $10^{-2}$ | 6 | 2.716666666667 | $2.8 \times 10^{-3}$ | $1.6 \times 10^{-3}$ |
| $10^{-4}$ | 8 | 2.718253968254 | $5.0 \times 10^{-5}$ | $2.8 \times 10^{-5}$ |
| $10^{-6}$ | 10 | 2.718281525573 | $5.5 \times 10^{-7}$ | $3.0 \times 10^{-7}$ |
| $10^{-10}$ | 14 | 2.718281828447 | $2.3 \times 10^{-11}$ | $1.2 \times 10^{-11}$ |

Fourteen terms give ten correct decimals. The true error is about half the bound, because the ratios $1/k$ are much smaller than $q = \tfrac12$ for large $k$. A smaller $q$, valid from a larger $m$, gives a sharper bound.
:::

::: pitfall pit:ser-ratio-below-one
The ratio test needs the limit $q$ to be less than 1, not only each ratio. For $a_n = 1/n$ every ratio $n/(n + 1)$ is less than 1, but the ratios come as close to 1 as we like, and the series diverges. The argument needs a fixed $r < 1$ that bounds the ratios from some index on.
:::

::: check chk:ser-ratio-root
1. Apply the ratio test to $\sum \frac{n^2}{2^n}$, $\sum \frac{3^n}{n!}$ and $\sum \frac{n!}{2^n}$.
2. Apply the root test to $\sum \bigl(\frac{2n}{3n + 1}\bigr)^n$.
3. For $\sum \frac{1}{2^n}$ with $q = \tfrac12$ and $m = 1$, after how many terms does @alg:series-sum stop with $\tau = 10^{-3}$?
:::
