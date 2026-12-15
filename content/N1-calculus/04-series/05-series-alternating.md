---
title: Alternating series
---

The harmonic series diverges. Change the sign of every second term and look at the partial sums of
$$ 1 - \frac12 + \frac13 - \frac14 + \frac15 - \cdots . $$
They are $s_1 = 1$, $s_2 = 0.5$, $s_3 = 0.833$, $s_4 = 0.583$, $s_5 = 0.783$, $s_6 = 0.617$. Each step goes in the other direction, and each step is shorter than the one before, because the terms $1/n$ decrease. So the sums swing back and forth in a narrowing band, as in @fig:ser-alternating-zigzag. The odd sums come down, the even sums go up, and each even sum lies below each odd sum. They close in on one number, which turns out to be $\ln 2 \approx 0.6931$ (Chapter 16 proves this).

::: figure fig:ser-alternating-zigzag {fig=n1-alternating-zigzag width=1}
The partial sums $s_n$ of $1 - \tfrac12 + \tfrac13 - \cdots$ for $n \le 16$. Odd sums (full dots) decrease, even sums (hollow dots) increase, and the sum $L = \ln 2$ (dashed; Chapter 16) lies between any two neighbours. The brace shows $|L - s_6| \le a_7 = \tfrac17$.
:::

A series of the form $\sum_{n=1}^\infty (-1)^{n+1} a_n = a_1 - a_2 + a_3 - \cdots$ with $a_n \ge 0$ for all $n$ is an **alternating series**. Its terms change sign at each step.

::: theorem thm:alternating-series-test (Alternating series test)
Let $(a_n)$ be a decreasing sequence with $a_n \to 0$. Then the alternating series $\sum_{n=1}^\infty (-1)^{n+1} a_n$ converges. Its sum $L$ lies between any two consecutive partial sums, and
$$ |L - s_n| \le a_{n+1} \quad\text{for every } n \ge 1 . $$ {#eq:ser-alternating-bound}
:::

::: proof
Look at the even partial sums. Since $s_{2k+2} = s_{2k} + (a_{2k+1} - a_{2k+2})$ and $a_{2k+1} \ge a_{2k+2}$, they increase. The odd ones satisfy $s_{2k+1} = s_{2k-1} - (a_{2k} - a_{2k+1})$, so they decrease. Also $s_{2k} = s_{2k-1} - a_{2k} \le s_{2k-1}$. So for all $k$,
$$ s_2 \le s_4 \le \dots \le s_{2k} \le s_{2k+1} \le \dots \le s_3 \le s_1 . $$
The even sums increase and are bounded above by $s_1$, so they have a limit $L_e$ by @thm:monotone-convergence. The odd sums decrease and are bounded below by $s_2$, so they have a limit $L_o$. Since $s_{2k+1} - s_{2k} = a_{2k+1} \to 0$, we get $L_o = L_e$; call it $L$. A sequence whose even and odd terms tend to the same limit $L$ tends to $L$, since for a given $\varepsilon$ we can take the larger of the two indices $N$. So the series converges to $L$.

The even sums increase to $L$ and the odd sums decrease to $L$, so $s_{2k} \le L \le s_{2k+1}$ and $s_{2k+2} \le L \le s_{2k+1}$ for every $k$. So $L$ lies between $s_n$ and $s_{n+1}$ for every $n$, and $|L - s_n| \le |s_{n+1} - s_n| = a_{n+1}$.
:::

::: lean thm:alternating-series-test
:::

The bound @eq:ser-alternating-bound is the practical part of the theorem: the error after $n$ terms is at most the first term left out. Also, $L - s_n$ has the sign of the first term left out, $(-1)^{n} a_{n+1}$.

::: example ex:ser-alternating (Alternating series and their errors)
1. $1 - \frac12 + \frac13 - \cdots$ converges by the test. To be sure of the sum within $10^{-3}$, we need $a_{n+1} = \frac{1}{n + 1} \le 10^{-3}$, so $n = 999$ terms.
2. $1 - \frac14 + \frac19 - \frac1{16} + \cdots$ converges by the test; here even the series of sizes $\sum 1/n^2$ converges. For an error of at most $10^{-6}$ we need $\frac{1}{(n+1)^2} \le 10^{-6}$, so $n = 999$. Its sum is $\pi^2/12$.
3. $\sum (-1)^{n+1} \frac{1}{\sqrt n}$ converges, although $\sum \frac{1}{\sqrt n}$ diverges.
4. $1 - \frac{1}{3!} + \frac{1}{5!} - \cdots$ converges fast: four terms give an error at most $\frac{1}{9!} < 3 \times 10^{-6}$. In Chapter 16 this sum is $\sin 1 \approx 0.841471$.
:::

## A program with a stopping rule

The bound gives a stopping rule. Add terms with alternating signs until the next term is at most the tolerance; then the partial sum is within the tolerance of the sum. The Go function `AlternatingSum` does this.

```go file=examples/N1/series/series.go region=alternating
sign := 1.0
for n = 1; ; n++ {
    s += sign * a(n)
    sign = -sign
    if bound = a(n + 1); bound <= tol {
        return s, bound, n
    }
}
```

For the alternating harmonic series it returns these values. The true error is about half the bound, because $L$ lies near the middle of the last step.

| tolerance | $n$ | partial sum $s_n$ | bound $a_{n+1}$ | true error $\lvert \ln 2 - s_n \rvert$ |
|---|---|---|---|---|
| $10^{-1}$ | 9 | 0.745635 | $1.0 \times 10^{-1}$ | $5.2 \times 10^{-2}$ |
| $10^{-2}$ | 99 | 0.698172 | $1.0 \times 10^{-2}$ | $5.0 \times 10^{-3}$ |
| $10^{-3}$ | 999 | 0.693647 | $1.0 \times 10^{-3}$ | $5.0 \times 10^{-4}$ |
| $10^{-4}$ | 9999 | 0.693197 | $1.0 \times 10^{-4}$ | $5.0 \times 10^{-5}$ |

Each new decimal costs ten times as many terms. Compare this with the 14 terms for ten decimals of $e$ in @ex:ser-e-digits: a series whose terms shrink like $1/n$ converges slowly, and one whose terms shrink like $1/n!$ converges fast.

::: example ex:ser-alternating-not-decreasing (Terms that alternate but do not decrease)
Let the terms be $1, -1, \tfrac12, -\tfrac14, \tfrac13, -\tfrac19, \tfrac14, -\tfrac1{16}, \dots$, so that the positive terms are $\tfrac1k$ and the negative ones are $-\tfrac1{k^2}$. The signs alternate and the terms tend to 0, but their sizes do not decrease. The partial sum after $2k$ terms is
$$ \Bigl(1 + \frac12 + \dots + \frac1k\Bigr) - \Bigl(1 + \frac14 + \dots + \frac1{k^2}\Bigr) \ge \Bigl(1 + \frac12 + \dots + \frac1k\Bigr) - 2 , $$
which tends to $\infty$. So the series diverges. The test needs the terms to decrease.
:::

::: pitfall pit:ser-alternating-check-decrease
Before you use @thm:alternating-series-test, check both conditions: $a_n \to 0$ and $a_n \ge a_{n+1}$. It is enough that the terms decrease from some index on, by @prop:ser-tail, but then the error bound holds only from that index. The bound $|L - s_n| \le a_{n+1}$ also needs the decrease; without it, it can be false.
:::

::: check chk:ser-alternating
1. Does $\sum (-1)^{n+1} \frac{n}{n^2 + 1}$ converge? Do the terms decrease?
2. How many terms of $1 - \frac12 + \frac13 - \cdots$ does the bound ask for an error at most $5 \times 10^{-3}$? Is $s_n$ then above or below $\ln 2$?
3. Is $\sum (-1)^n \frac{n + 1}{n}$ an alternating series? Does it converge?
:::
