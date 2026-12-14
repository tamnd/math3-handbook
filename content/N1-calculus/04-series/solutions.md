---
title: Solutions
---

## Check yourself

::: answer chk:ser-partial-sums
1. $s_1 = -\tfrac13$, $s_2 = -\tfrac29$, $s_3 = -\tfrac{7}{27}$, $s_4 = -\tfrac{20}{81}$. The series is $-\tfrac13$ times the geometric series with $r = -\tfrac13$, so its sum is $-\tfrac13 \cdot \frac{1}{1 + 1/3} = -\tfrac14$.
2. $0.\overline{7} = \tfrac{7}{10} \cdot \frac{1}{1 - 1/10} = \tfrac79$. $0.1\overline{2} = \tfrac{1}{10} + \tfrac{2}{100} \cdot \frac{1}{1 - 1/10} = \tfrac{1}{10} + \tfrac{2}{90} = \tfrac{11}{90}$.
3. $a_1 = s_1 = 1$. For $n \ge 2$, $a_n = s_n - s_{n-1} = \frac{2}{n - 1} - \frac{2}{n} = \frac{2}{n(n - 1)}$. The sum is $\lim s_n = 3$.
:::

::: answer chk:ser-terms-to-zero
1. The first: its terms tend to $\tfrac12$. The third: its terms are close to $1$ and $-1$ in turn, so they do not tend to 0. For $\sum 1/\sqrt n$ the terms tend to 0 and the proposition says nothing (the series diverges by @ex:ser-comparison).
2. $s_{2^k} \ge 1 + k/2 \ge 6$ for $k = 10$, so $n = 1024$ works.
3. The block has $n$ terms, each at most $\frac{1}{n + 1} < \frac1n$, so it is less than 1.
:::

::: answer chk:ser-nonnegative
1. $\frac{1}{n^2 + 5} \le \frac{1}{n^2}$: converges. $\frac{n}{n^2 + 1} \ge \frac{n}{2n^2} = \frac{1}{2n}$: diverges. $3^n - 2 \ge 3^{n-1}$ for $n \ge 1$, so $\frac{1}{3^n - 2} \le \frac{1}{3^{n-1}}$: converges.
2. $\sum_{j \ge 0} 2^j \cdot 2^{-3j/2} = \sum_{j \ge 0} (2^{-1/2})^j = \frac{1}{1 - 1/\sqrt2} = 2 + \sqrt 2$.
3. For $p > 0$ the ratio of $\frac{n}{n^p + 1}$ to $\frac{1}{n^{p-1}}$ is $\frac{n^p}{n^p + 1} \to 1$, so the series behaves like the $p$-series with exponent $p - 1$ and converges exactly when $p > 2$. For $p \le 0$ the terms do not tend to 0.
:::

::: answer chk:ser-ratio-root
1. $\frac{(n + 1)^2/2^{n+1}}{n^2/2^n} = \frac12 (1 + \frac1n)^2 \to \tfrac12$: converges. $\frac{3}{n + 1} \to 0$: converges. $\frac{n + 1}{2} \to \infty$: diverges.
2. $\frac{2n}{3n + 1} \to \tfrac23 < 1$: converges.
3. The bound is $\frac{1/2^{n+1}}{1/2} = \frac{1}{2^n}$, which is at most $10^{-3}$ first for $n = 10$.
:::

::: answer chk:ser-alternating
1. Yes. The terms decrease: $\frac{n + 1}{(n + 1)^2 + 1} \le \frac{n}{n^2 + 1}$ is the same as $(n + 1)(n^2 + 1) \le n(n^2 + 2n + 2)$, that is, $1 \le n^2 + n$. They tend to 0, so the test applies.
2. We need $\frac{1}{n + 1} \le 5 \times 10^{-3}$, so $n = 199$. Since $n$ is odd, $s_{199}$ is above $\ln 2$: the odd sums decrease to the sum.
3. Yes, the signs alternate. But the sizes $\frac{n + 1}{n}$ tend to 1, so the series diverges by @prop:ser-terms-to-zero.
:::

::: answer chk:ser-absolute
1. $\sum \frac{(-1)^n}{n^{3/2}}$ converges absolutely ($p = \tfrac32$). $\sum \frac{(-1)^n}{2n + 1}$ converges conditionally: the alternating test applies, and $\sum \frac{1}{2n + 1}$ diverges by limit comparison with $\sum \frac1n$. $\sum \frac{(-1)^n n}{n + 1}$ diverges, since its terms do not tend to 0.
2. The groups of three are $(1, -\tfrac12, -\tfrac14)$, $(\tfrac13, -\tfrac16, -\tfrac18)$, $(\tfrac15, -\tfrac1{10}, -\tfrac1{12})$, and place 10 is the first term of the fourth group, $\tfrac17$.
3. No. The series converges absolutely, so every rearrangement has its sum, by @prop:ser-rearrange-absolute. That sum lies between $s_1 = -1$ and $s_2 = -\tfrac34$ by @thm:alternating-series-test, so it is not 5.
:::

::: answer chk:ser-cauchy-product
1. $c_0 = a_0 b_0$, $c_1 = a_0 b_1 + a_1 b_0$, $c_2 = a_0 b_2 + a_1 b_1 + a_2 b_0$, $c_3 = a_0 b_3 + a_1 b_2 + a_2 b_1 + a_3 b_0$.
2. $c_n = \sum_{k=0}^n x^k (-x)^{n-k} = x^n \sum_{k=0}^n (-1)^{n-k}$, which is $x^n$ for even $n$ and 0 for odd $n$. So the product is $1 + x^2 + x^4 + \cdots = \frac{1}{1 - x^2}$, which equals $\frac{1}{1 - x} \cdot \frac{1}{1 + x}$.
3. The products with $i, j \le 4$ and $i + j \ge 5$: the square has 25 points and the triangle has 15, so there are 10.
:::

## Exercises

::: solution exr:ser-first-partial-sums
$s_1 = 0.75$, $s_2 = 0.9375$, $s_3 = 0.984375$, $s_4 = 0.99609375$. By @prop:ser-geometric, $s_n = \frac34 \cdot \frac{1 - (1/4)^n}{1 - 1/4} = 1 - \frac{1}{4^n}$, and the sum is 1. $s_n > 0.999$ means $4^n > 1000$, so $n \ge 5$.
:::

::: solution exr:ser-decide-basic
1. Diverges: the terms tend to $\tfrac13$ (@prop:ser-terms-to-zero).
2. Converges: $\frac{1}{n^2 + n + 1} \le \frac{1}{n^2}$ (@thm:comparison-test).
3. Converges: geometric with $r = \tfrac12$; the sum is 5.
4. Diverges: the $p$-series with $p = \tfrac13 \le 1$ (@prop:p-series).
5. Converges: $\frac{n + 1}{n^3} \big/ \frac{1}{n^2} = \frac{n + 1}{n} \to 1$, so limit comparison with $\sum \frac1{n^2}$.
:::

::: solution exr:ser-ratio-basic
$\frac{(n + 1)^3 / 3^{n+1}}{n^3 / 3^n} = \frac13 \bigl(1 + \frac1n\bigr)^3 \to \tfrac13$: converges. $\frac{4^{n+1}/(n + 1)!}{4^n/n!} = \frac{4}{n + 1} \to 0$: converges. $\frac{(n + 1)!/10^{n+1}}{n!/10^n} = \frac{n + 1}{10} \to \infty$: diverges. The test decides all three.
:::

::: solution exr:ser-alternating-basic
The terms $a_n = \frac{1}{2n - 1}$ decrease and tend to 0, so the series converges by @thm:alternating-series-test. The error after $n$ terms is at most $\frac{1}{2n + 1}$, which is at most $10^{-2}$ when $2n + 1 \ge 100$, that is, $n \ge 50$. So 50 terms are enough.
:::

::: solution exr:ser-abs-cond
1. Conditionally: the alternating test applies, and $\sum \frac{1}{\sqrt n}$ diverges.
2. Absolutely: $\sum \frac{1}{n^3}$ converges.
3. Conditionally. The sizes $\frac{n}{n^2 + 1}$ decrease (@chk:ser-alternating) and tend to 0, and $\sum \frac{n}{n^2 + 1}$ diverges by limit comparison with $\sum \frac1n$.
4. Diverges: $\frac{2^n}{n^2} \to \infty$ (the ratio is $2\bigl(\frac{n}{n + 1}\bigr)^2 \to 2$), so the terms do not tend to 0.
:::

::: solution exr:ser-telescoping-two
$\frac{1}{n(n + 2)} = \frac12\bigl(\frac1n - \frac1{n + 2}\bigr)$, so $A = \tfrac12$ and $B = -\tfrac12$. In the partial sum each $-\frac{1}{k}$ with $k \ge 3$ cancels the term $+\frac1k$ two places earlier, and
$$ s_n = \frac12\Bigl(1 + \frac12 - \frac{1}{n + 1} - \frac{1}{n + 2}\Bigr) \to \frac34 . $$
:::

::: solution exr:ser-nth-root-n
Since $n \ge 1$, $\sqrt[n]{n} \ge 1$, so $h_n \ge 0$. All terms of the binomial expansion are nonnegative, so for $n \ge 2$
$$ n = (1 + h_n)^n \ge \binom{n}{2} h_n^2 = \frac{n(n - 1)}{2} h_n^2 . $$
So $h_n^2 \le \frac{2}{n - 1}$. Given $\varepsilon > 0$, take $N > 1 + 2/\varepsilon^2$; for $n \ge N$ we get $h_n^2 < \varepsilon^2$, so $0 \le h_n < \varepsilon$. So $h_n \to 0$ and $\sqrt[n]{n} \to 1$.
:::

::: solution exr:ser-limit-comparison
1. Diverges. The series telescopes: $s_n = \sqrt{n + 1} - 1 \to \infty$.
2. Converges. $\sqrt{n + 1} - \sqrt n = \frac{1}{\sqrt{n + 1} + \sqrt n} \le \frac{1}{2\sqrt n}$, so the terms are at most $\frac{1}{2n^{3/2}}$, and $p = \tfrac32 > 1$.
3. Diverges. $\frac{1}{n^{1 + 1/n}} \big/ \frac1n = \frac{1}{\sqrt[n]{n}} \to 1$ by @exr:ser-nth-root-n, so limit comparison with the harmonic series applies. The exponents $1 + 1/n$ are larger than 1, but they come too close to 1.
:::

::: solution exr:ser-condensation-log
The terms $a_n = \frac{1}{n \ln n}$ for $n \ge 2$ are positive and decrease, since $n \ln n$ increases. Condensation needs a series from $n = 1$; put $a_1 = a_2$, which changes neither convergence (@prop:ser-tail) nor the decrease. The condensed terms are $2^k a_{2^k} = \frac{2^k}{2^k \cdot k \ln 2} = \frac{1}{\ln 2} \cdot \frac1k$ for $k \ge 1$, a multiple of the harmonic series, which diverges. For $a_n = \frac{1}{n (\ln n)^2}$ the condensed terms are $\frac{1}{(\ln 2)^2} \cdot \frac{1}{k^2}$, and $\sum \frac{1}{k^2}$ converges. So the first series diverges and the second converges.
:::

::: solution exr:ser-brackets
The partial sums of $\sum b_k$ are $B_k = b_1 + \dots + b_k = s_{n_k}$. So $(B_k)$ is a subsequence (@def:subsequence) of $(s_n)$, and a subsequence of a convergent sequence has the same limit. So $B_k \to L$. The converse fails: $(1 - 1) + (1 - 1) + \cdots$ has all terms 0 and the sum 0, but $1 - 1 + 1 - \cdots$ diverges (@ex:ser-grandi).
:::

::: solution exr:ser-error-compute
1. The terms are $a(k) = \frac{1}{2k - 1}$, and the program stops at the first $n$ with $\frac{1}{2n + 1} \le$ tol.

| tolerance | $n$ | $s_n$ | bound | true error |
|---|---|---|---|---|
| $10^{-2}$ | 50 | 0.78039866 | $9.9 \times 10^{-3}$ | $5.0 \times 10^{-3}$ |
| $10^{-4}$ | 5000 | 0.78534816 | $1.0 \times 10^{-4}$ | $5.0 \times 10^{-5}$ |
| $10^{-6}$ | 500000 | 0.78539766 | $1.0 \times 10^{-6}$ | $5.0 \times 10^{-7}$ |

As for $\ln 2$, the true error is about half the bound, and each new decimal costs ten times as many terms.

2. For $a_n = \frac{1}{n^2 2^n}$, $\frac{a_{n+1}}{a_n} = \frac12 \bigl(\frac{n}{n + 1}\bigr)^2 \le \frac12$ for every $n \ge 1$, so $q = \tfrac12$ and $m = 1$ are valid. The program stops at $n = 24$ with $s = 0.582240526376$ and the bound $9.5 \times 10^{-11}$. (The sum is $0.5822405264650\ldots$, so the true error is $8.9 \times 10^{-11}$; here the bound is sharp, because the ratios are close to $\tfrac12$.)
:::

::: solution exr:ser-mertens-check
$c_n = \sum_{k=0}^n \frac{(-1)^k}{k + 1} \cdot \frac{1}{2^{n-k}}$. The first terms are $c_0 = 1$, $c_1 = 0$, $c_2 = \tfrac13$, $c_3 = -\tfrac1{12}$. A program gives $C_{10} = 1.413832$, $C_{100} = 1.389568$ and $C_{1000} = 1.386627$, which come close to $2 \ln 2 = 1.386294$. The terms $c_n$ shrink only like a constant times $\frac1n$ (for instance $c_{1000} \approx 0.00067$), so the convergence is slow. @thm:cauchy-product does not apply, since $\sum a_n$ converges only conditionally. Mertens's theorem (@rem:ser-mertens) applies, since $\sum b_n$ converges absolutely.
:::

::: hint exr:ser-root-stronger
1. $\frac{a_{n+1}}{a_n} = 2^{-1 - 2(-1)^n}$, which is $\tfrac18$ for even $n$ and $2$ for odd $n$. The root is $2^{-1 + (-1)^n/n}$. The series converges, for example by comparison with $\sum 2 \cdot 2^{-n}$. 2. For $0 < \varepsilon < q$ there is an $N$ with $q - \varepsilon < a_{k+1}/a_k < q + \varepsilon$ for $k \ge N$, so $a_N (q - \varepsilon)^{n-N} < a_n < a_N (q + \varepsilon)^{n-N}$ for $n > N$. Take $n$-th roots, and use that $\sqrt[n]{c} \to 1$ for every $c > 0$.
:::

::: hint exr:ser-rearrange-infinity
Take positive terms $1, \tfrac13, \tfrac15, \dots$ until the sum passes 1, then one negative term, then positive terms until the sum passes 2, then the next negative term, and so on. Each stage ends because $\sum \frac{1}{2k - 1} = \infty$. After the sum has passed $k$, it never falls below $k - \tfrac12$.
:::

::: hint exr:ser-pos-neg-parts
$0 \le a_n^{\pm} \le |a_n|$ gives one direction by comparison, and $|a_n| = a_n^+ + a_n^-$ gives the other. For the last part, $a_n^+ = a_n + a_n^-$ and $a_n^- = a_n^+ - a_n$; if one of the two series converged, so would the other, and then $\sum |a_n|$ would converge.
:::

::: hint exr:ser-sqrt-terms
For real $x, y$, $xy \le \frac12 (x^2 + y^2)$, since $(x - y)^2 \ge 0$. Apply it with $x = \sqrt{a_n}$ and $y = \frac1n$. For the example, take $a_n = \frac{1}{n^2}$.
:::

::: hint exr:ser-n-an
For the block of the terms from $\lfloor n/2 \rfloor + 1$ to $n$, use that each term is at least $a_n$, so the block is at least $\frac{n}{2} a_n$. By @prop:ser-cauchy the block tends to 0. For the example, let $a_n = \frac1n$ when $n$ is a square and $a_n = \frac{1}{n^2}$ otherwise.
:::

::: hint exr:ser-primes
1. At most $N/p$ of the numbers $1, \dots, N$ are multiples of $p$, so at most $\sum_{i > k} N/p_i < N/2$ of them have a big prime factor. 2. The number $m \le \sqrt N$ has at most $\sqrt N$ choices, and $r$ is fixed by which of the $k$ small primes it contains, so $2^k$ choices. 3. Take $N = 2^{2k + 2}$. Then $2^k \sqrt N = N/2$, and parts 1 and 2 count fewer than $N$ numbers in all, but every number from 1 to $N$ is counted.
:::
