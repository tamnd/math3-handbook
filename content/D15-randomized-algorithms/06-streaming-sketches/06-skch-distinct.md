---
title: Counting distinct items
---

A **distinct elements estimator** estimates $F_0$, the number of items that occur in the stream. Repeated items must not count twice, and a list of the items seen so far takes too much memory. The idea is to hash each item to a random number in $(0, 1)$. Copies of an item get the same number, so the stream gives $m = F_0$ random numbers. When $m$ is large, the smallest of them are close to $0$, and their size reveals $m$.

In this section the hash function is fully random: the values $h(1), \dots, h(n)$ are independent and uniform on $(0, 1)$. This is an idealization. A real program stores a seed of fixed length, as in @sec:skch-ams. At the end of the section we say what remains true with pairwise independent values.

::: definition def:skch-kmv (The $k$ minimum values sketch) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $k \ge 2$ and let $h : [n] \to (0, 1)$ be a hash function. The $k$ minimum values sketch keeps the $k$ smallest distinct values among $h(a_1), \dots, h(a_j)$, after each item $a_j$. At the end, if it holds fewer than $k$ values, it reports their number. Otherwise it reports $(k - 1)/V_{(k)}$, where $V_{(k)}$ is the largest value it holds.
:::

An update compares $h(a_j)$ with the stored values. While fewer than $k$ values are stored, a new value is added. After that, a new value that is smaller than the largest stored one replaces it. The sketch holds $k$ numbers. If $m < k$, it holds all the $m$ values, so it reports $m$ exactly. With probability $1$ the values of distinct items are distinct, so we may ignore ties.

::: example ex:skch-kmv (Forty items)
Let a stream contain $40$ distinct items, and let $h$ be the function `SplitMix` of the chapter code with the key $6$, mapped into $(0, 1)$. The ten smallest values are $0.012$, $0.034$, $0.056$, $0.121$, $0.122$, $0.143$, $0.153$, $0.199$, $0.203$ and $0.205$. For $k = 8$ the sketch holds the first eight, with $V_{(8)} = 0.1988$, and it reports $7/0.1988 = 35.21$. @fig:skch-kmv shows the values. Forty uniform values have about $40x$ values below $x$, so the eighth is near $8/40 = 0.2$.
:::

::: figure fig:skch-kmv {fig=d15-skch-kmv width=0.85}
The hash values of the $40$ items of @ex:skch-kmv, as dots on the interval $(0, 1)$. The $8$ smallest are filled, and the line marks $V_{(8)} = 0.1988$. The estimate is $7/V_{(8)} = 35.21$, against the true value $40$.
:::

The law of $V_{(k)}$ is a beta law (@def:beta-law). The proof is a telescoping sum.

::: proposition prop:skch-kmv-mean (The $k$-th smallest value) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $U_1, \dots, U_m$ be independent and uniform on $(0, 1)$, let $1 \le k \le m$, and let $V_{(k)}$ be the $k$-th smallest of them. Then $V_{(k)} \sim \operatorname{Beta}(k, m - k + 1)$. If $k \ge 2$, then $\mathbb{E}[(k - 1)/V_{(k)}] = m$. If $k \ge 3$, then
$$
\mathrm{Var}\Bigl(\frac{k-1}{V_{(k)}}\Bigr) = \frac{m(m - k + 1)}{k - 2}
    \le \frac{m^2}{k - 2} .
$$
:::

::: proof
Let $0 < x < 1$. We have $V_{(k)} \le x$ exactly when at least $k$ of the $m$ values are at most $x$. The number of such values has the binomial law with the parameters $m$ and $x$, so
$$
\mathbb{P}(V_{(k)} \le x) = \sum_{j=k}^{m} \binom{m}{j} x^j (1-x)^{m-j} .
$$
Differentiate term by term, and use $j\binom{m}{j} = m\binom{m-1}{j-1}$ and $(m - j)\binom{m}{j} = m\binom{m-1}{j}$. With $b_j = \binom{m-1}{j} x^j (1-x)^{m-1-j}$ for $0 \le j \le m - 1$ and $b_m = 0$, the derivative is
$$
\sum_{j=k}^{m} m\,(b_{j-1} - b_j) = m\,(b_{k-1} - b_m)
    = m\binom{m-1}{k-1} x^{k-1} (1-x)^{m-k} .
$$
By part 3 of @prop:cl-beta-function, $m\binom{m-1}{k-1} = 1/\mathrm{B}(k, m - k + 1)$. So $V_{(k)}$ has the density of $\operatorname{Beta}(k, m - k + 1)$.

Let $\beta = m - k + 1$, and note that $k - 1 + \beta = m$. For $k \ge 2$, the expected value of $1/V_{(k)}$ is the integral of the density divided by $x$, by @thm:lotus. Part 2 of @prop:cl-beta-function with $\alpha = k - 1$ then gives
$$
\mathbb{E}\Bigl[\frac{1}{V_{(k)}}\Bigr]
    = \frac{\mathrm{B}(k - 1, \beta)}{\mathrm{B}(k, \beta)}
    = \frac{m}{k - 1} .
$$
For $k \ge 3$, the same step with $\alpha = k - 2$ gives $\mathbb{E}[V_{(k)}^{-2}] = \frac{m}{k-1} \cdot \frac{m-1}{k-2}$. Hence
$$
\mathrm{Var}\Bigl(\frac{k-1}{V_{(k)}}\Bigr)
    = \frac{(k-1)m(m-1)}{k-2} - m^2
    = \frac{m(m - k + 1)}{k - 2} .
$$
:::

::: theorem thm:skch-kmv (Distinct items with fully random hashing) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $0 < \varepsilon < 1$ and $0 < \delta < 1$. Let $k = \lceil 4/\varepsilon^2 \rceil + 2$, and let $g$ be the least odd integer with $g \ge 8\ln(1/\delta)$. Run $g$ copies of the sketch of @def:skch-kmv with independent fully random hash functions, and let $Y$ be the median of their reports. Then
$$
\mathbb{P}\bigl(|Y - F_0| > \varepsilon F_0\bigr) \le \delta .
$$
:::

::: proof
Let $m = F_0$. If $m < k$, each copy reports $m$, and $Y = m$. Let $m \ge k$. The $m$ distinct items have independent uniform values, and the other values do not matter, so @prop:skch-kmv-mean applies to each copy. Its report has the mean $m$ and a variance of at most $m^2/(k-2) \le \varepsilon^2 m^2/4$. By Chebyshev's inequality (@thm:chebyshev-inequality), a copy is off by more than $\varepsilon m$ with probability at most $1/4$. The copies are independent, so @prop:bins-median-trick with $\theta = m$ and $2k' + 1 = g$ gives the bound $e^{-g/8} \le \delta$.
:::

## With fewer random bits

A fully random function on $[n]$ cannot be stored in small memory. Suppose now only that the values $h(i)$ are uniform on $(0, 1)$ and pairwise independent. Then the beta law need not hold, and $(k - 1)/V_{(k)}$ need not have the mean $m$. A count of values below a threshold still works, by the second moment.

For $0 < t < 1$ let $X_t$ be the number of distinct items $i$ with $h(i) \le t$. It is a sum of $m$ pairwise independent indicators with mean $t$. So $\mathbb{E}X_t = mt$, and by @prop:indep-variance-pairwise, $\mathrm{Var}X_t = mt(1-t) \le mt$. Consider the report $k/V_{(k)}$. We use it in place of $(k-1)/V_{(k)}$ because it makes the thresholds $t_1$ and $t_2$ simple; the report $(k-1)/V_{(k)}$ gives the same bound with $k - 1$ in place of $k$. Let $t_1 = k/((1+\varepsilon)m)$. Then $k/V_{(k)} \ge (1 + \varepsilon)m$ means $V_{(k)} \le t_1$, that is $X_{t_1} \ge k = (1+\varepsilon)\mathbb{E}X_{t_1}$. By @eq:smm-concentration of @thm:smm-second-moment,
$$
\mathbb{P}\Bigl(\frac{k}{V_{(k)}} \ge (1+\varepsilon)m\Bigr)
    \le \frac{\mathrm{Var}X_{t_1}}{\varepsilon^2(\mathbb{E}X_{t_1})^2}
    \le \frac{1}{\varepsilon^2 m t_1}
    = \frac{1+\varepsilon}{\varepsilon^2 k} .
$$
In the same way, with $t_2 = k/((1-\varepsilon)m)$, the report is at most $(1 - \varepsilon)m$ only if $X_{t_2} < k$, which has probability at most $(1-\varepsilon)/(\varepsilon^2 k)$. If $t_2 \ge 1$, it has probability $0$. So the report is off by a factor outside $(1 - \varepsilon, 1 + \varepsilon)$ with probability at most $2/(\varepsilon^2 k)$. This is at most $1/4$ for $k \ge 8/\varepsilon^2$, and the median trick finishes as before.

So pairwise independence costs a factor of about $2$ in $k$ and the exact mean, but not the form of the bound. Pairwise independent values on a grid of $M$ points in $(0, 1)$ come from the linear polynomials of @prop:hash-polynomial, over a field with $M \ge n$ elements, such as $\mathbb{F}_p$ for a prime $p = M$. Their seed has $2\lceil \log_2 M \rceil$ bits. We do not analyze the rounding to such a grid here.

::: check chk:skch-distinct

1. A copy of the sketch with $k = 8$ holds values whose largest is $0.01$. What does it report?
2. Why does the sketch report $F_0$ exactly when $F_0 < k$?
3. Which step of the proof of @thm:skch-kmv needs the hash values to be fully random?
:::
