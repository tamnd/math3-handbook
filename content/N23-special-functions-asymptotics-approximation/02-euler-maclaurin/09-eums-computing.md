---
title: Computing with the formula
---

## A bound for complex arguments

@thm:eums-zeta has two free numbers, $N$ and $m$. For real $s > 0$ the error lies between 0 and the next term. For complex $s$ the function $x^{-s}$ is not real, and we need a bound of another kind. Let
$$ T_j(s) = \frac{B_{2j}}{(2j)!} (s)_{2j-1} N^{-s-2j+1} , \qquad Z_m(s) = \sum_{n=1}^{N-1} \frac{1}{n^s} + \frac{N^{-s}}{2} + \frac{N^{1-s}}{s - 1} + \sum_{j=1}^{m} T_j(s) . $$ {#eq:eums-zeta-approximation}

::: proposition prop:eums-zeta-error (An error bound for the zeta function) {lean="none: Mathlib has no Euler-Maclaurin formula with a remainder of order m"}
Let $N \ge 1$ and $m \ge 0$ be integers, and let $s = \sigma + it$ with $\sigma > -2m - 1$ and $s \ne 1$. Then
$$ |\zeta(s) - Z_m(s)| \le \frac{|s + 2m + 1|}{\sigma + 2m + 1} \, |T_{m+1}(s)| . $$ {#eq:eums-zeta-error}
:::

::: proof
Let $M = m + 1$ and $p = s + 2M$, so $\operatorname{Re} p = \sigma + 2M > 1$. We use @thm:eums-zeta with $M$ in place of $m$, and we write its last correction as an integral. Since $\int_N^\infty x^{-p} \, dx = \frac{N^{1-p}}{p - 1}$ and $(s)_{2M} = (s)_{2M-1} (p - 1)$,
$$ \zeta(s) - Z_m(s) = \frac{(s)_{2M}}{(2M)!} \int_N^\infty \big( B_{2M} - \tilde B_{2M}(x) \big) x^{-p} \, dx . $$
The bracket does not change its sign (@lem:eums-sign), so the absolute value of the integral is at most
$$ \Big| \int_N^\infty \big( B_{2M} - \tilde B_{2M}(x) \big) x^{-\operatorname{Re} p} \, dx \Big| = \Big| \frac{B_{2M} N^{1 - \operatorname{Re} p}}{\operatorname{Re} p - 1} - \int_N^\infty \tilde B_{2M}(x) \, x^{-\operatorname{Re} p} \, dx \Big| . $$
Two integrations by parts, with $\tilde B_{2M+1}(N) = 0$, turn the last integral into a negative multiple of $\int_N^\infty (B_{2M+2} - \tilde B_{2M+2}(x)) x^{-\operatorname{Re} p - 2} \, dx$. By @lem:eums-sign the last integral then has the sign opposite to that of $B_{2M+2}$, which is the sign of $B_{2M}$. The bracket has the sign of $B_{2M}$ too. So the integral makes the first fraction smaller without a change of its sign, and the difference is at most $\frac{|B_{2M}| N^{1 - \operatorname{Re} p}}{\operatorname{Re} p - 1}$ in absolute value. We multiply by $\frac{|(s)_{2M}|}{(2M)!}$ and use $(s)_{2M} = (s)_{2M-1} (s + 2m + 1)$.
:::

For real $s$ the factor is 1. On the critical line and for $m$ at least about $|t|$ it is not much larger than 1. For small $m$ it can be large, up to about $|t|/(\sigma + 1)$.

Which $N$ and $m$ are good? The quotient of two consecutive terms satisfies
$$ \Big| \frac{T_{j+1}(s)}{T_j(s)} \Big| = \frac{\zeta(2j + 2)}{\zeta(2j)} \cdot \frac{|s + 2j - 1| \, |s + 2j|}{(2\pi N)^2} \le \Big( \frac{|s| + 2j}{2\pi N} \Big)^2 , $$ {#eq:eums-zeta-quotient}
by @eq:eums-bernoulli-size and because $\zeta(x)$ decreases for $x > 1$. So the absolute values of the terms decrease as long as $|s| + 2j \le 2\pi N$. If $|s| + 2j \le \pi N$, each term is in absolute value at most a quarter of the one before it.

::: algorithm alg:eums-zeta (Zeta with a stopping rule)
Input: a number $s = \sigma + it$ with $\sigma > 0$ and $s \ne 1$, a tolerance $\varepsilon > 0$, and a largest number $J$ of corrections. Output: an approximation of $\zeta(s)$ and a bound for its error, apart from rounding.

1. Let $N$ be the smallest integer with $\pi N \ge |s| + 2J$.
2. Compute $Z_0(s)$, and let $m = 0$ and $T = T_1(s) = \frac{s}{12} N^{-s-1}$.
3. Let $E = \frac{|s + 2m + 1|}{\sigma + 2m + 1} |T|$. If $E \le \varepsilon$, stop. The result is $Z_m(s)$ with the bound $E$.
4. If $m = J$, replace $N$ by $2N$ and go to step 2.
5. Add $T$ to the sum, increase $m$ by 1, find $T_{m+1}(s)$ from $T_m(s)$ by the quotient, and go to step 3.
:::

The algorithm stops, because for fixed $J$ the bound with $m = J$ tends to 0 as $N \to \infty$. The number of additions is about $|t|/\pi$ for large $|t|$. In the Go package `examples/N23/eulermac` the central loop has this form.

```go file=examples/N23/eulermac/zeta.go region=loop
for m := 0; m <= J; m++ {
    k := float64(2*m + 1)
    bound := cmplx.Abs(s+complex(k, 0)) / (real(s) + k) * cmplx.Abs(t)
    if bound <= eps {
        return z, bound
    }
    z += t
    t *= ratio(s, N, m) // from T_{m+1} to T_{m+2}
}
```

::: example ex:eums-zeta-half (Zeta at one half)
Take $s = \frac12$ and $N = 10$. The series $\sum n^{-1/2}$ diverges, but the formula needs only nine of its terms.

| $m$ | $Z_m(\frac12)$ | Error | Bound |
| --- | --- | --- | --- |
| 0 | $-1.461671304053$ | $1.3 \cdot 10^{-3}$ | $1.3 \cdot 10^{-3}$ |
| 1 | $-1.460353688361$ | $-8.2 \cdot 10^{-7}$ | $8.2 \cdot 10^{-7}$ |
| 2 | $-1.460354511871$ | $3.1 \cdot 10^{-9}$ | $3.1 \cdot 10^{-9}$ |
| 3 | $-1.460354508782$ | $-2.7 \cdot 10^{-11}$ | $2.8 \cdot 10^{-11}$ |
| 4 | $-1.460354508810$ | $4.3 \cdot 10^{-13}$ | $4.4 \cdot 10^{-13}$ |
| 5 | $-1.460354508810$ | $-1.1 \cdot 10^{-14}$ | $1.1 \cdot 10^{-14}$ |

So $\zeta(\frac12) = -1.4603545088$ to ten decimals.
:::

::: example ex:eums-square-roots (A sum of one hundred square roots)
Let $s = -\frac12$. @eq:eums-zeta with $N = 100$ and $m = 1$ gives
$$ \sum_{k=1}^{100} \sqrt k = \frac23 \cdot 100^{3/2} + \frac12 \cdot 100^{1/2} + \zeta \Big( -\frac12 \Big) + \frac{1}{24} \cdot 100^{-1/2} + E , \qquad |E| \le \frac{1}{1920} \cdot 100^{-5/2} . $$
The bound is $|T_2(-\frac12)|$ from @prop:eums-zeta-error. With $\zeta(-\frac12) = -0.207886224977$ the four parts have the sum $671.4629471084$, and $|E| \le 5.3 \cdot 10^{-9}$. The true value is $671.4629471031$. The four operations replace one hundred square roots, and for a million square roots they are still four, with a smaller error.
:::

::: pitfall pit:eums-more-terms (More corrections with the same first part)
For a fixed $N$ more corrections do not always make the result better. For $\zeta(\frac12)$ with $N = 2$ the error is $5.4 \cdot 10^{-7}$ after six corrections. After 15 corrections it is $2.3 \cdot 10^{-3}$, and after 20 it is 50. For $\zeta(\frac12 + 30 i)$ with $N = 4$ the terms hardly decrease at first and then they grow, because $|s| > 2\pi N = 25.1$, and no $m$ gives one correct digit. To get more digits, increase $N$ together with $m$. A program must look at the size of the terms and not add a fixed number of them.
:::

@fig:eums-zeta shows the same effect on the critical line. With four corrections, each of the three approximations follows $|\zeta(\frac12 + it)|$ up to a height of a little more than $5N$, and then it leaves the curve.

::: figure fig:eums-zeta {fig=n23-eums-zeta width=1}
The function $|\zeta(\frac12 + it)|$ for $0 \le t \le 30$ (solid), and the approximations $|Z_4(\frac12 + it)|$ with $N = 2$, $N = 4$ and $N = 6$. The first two differ from the curve by more than $0.1$ from $t = 11.1$ and $t = 23.7$ on. The third one differs from the curve by less than $0.03$ up to $t = 30$. The zeros in the picture are at $t = 14.13$, $21.02$ and $25.01$.
:::

::: check chk:eums-computing
1. For $s = \frac12 + 100i$ and $J = 10$, which $N$ does @alg:eums-zeta choose first?
2. Why is $\sigma > 0$ in the algorithm, and what must change for $\sigma = -3.5$?
3. Which method would you use for $\zeta(20)$ to 12 decimals?
:::
