---
title: Solutions
---

## Check yourself

::: answer chk:seq-sequences
1. $-\tfrac12, \tfrac23, -\tfrac34, \tfrac45, -\tfrac56$.
2. $c_2 = 4 - 4 + 2 = 2$. The rule sends 2 to 2, so the sequence is constant: $c_3 = c_{10} = 2$.
3. For example $0, 1, 0, 1, \dots$ and $0, 1, 1, 1, \dots$.
:::

::: answer chk:seq-limit-definition
1. $\lvert a_n - 2 \rvert = 1/(n + 1)$, and $1/(n + 1) < 0.02$ means $n + 1 > 50$. So $N = 50$.
2. $\lvert (n - 1)/(2n) - \tfrac12 \rvert = 1/(2n)$. Given $\varepsilon > 0$, take $N > 1/(2\varepsilon)$; then $1/(2n) < \varepsilon$ for $n \ge N$.
3. There is an $\varepsilon > 0$ such that for every $N$ there is an $n \ge N$ with $\lvert a_n \rvert \ge \varepsilon$. For $a_n = 1 + 1/n$ take $\varepsilon = 1$: every term has $\lvert a_n \rvert > 1$.
:::

::: answer chk:seq-unique-bounded
1. The definition of a limit speaks only about $\varepsilon > 0$. The choice $\varepsilon = \lvert L - M \rvert / 2$ is allowed because $L \ne M$ makes it positive.
2. $\lvert a_n - \tfrac12 \rvert = 21/(2(2n - 1))$, which is less than 1 for $n \ge 6$. For $n \ge 6$ we get $\lvert a_n \rvert < \tfrac32$. The first five terms are $11, 4, 2.6, 2, 1.67$, so $M = 11$ works.
3. For example $0, 1, 2, 0, 1, 2, \dots$.
:::

::: answer chk:seq-limit-algebra
1. $\tfrac25$ and $0$.
2. $(4 + 1)/(2 + 1) = \tfrac53$. Part 3 gives $a_n^2 \to 4$, part 1 gives the limits of the top and the bottom, and part 4 gives the quotient, since the bottom tends to $3 \ne 0$.
3. $a_n = b_n = (-1)^n$. Both diverge, and $a_n b_n = 1$.
:::

::: answer chk:seq-limits-order
1. $0 \le a \le \tfrac12$, by @prop:limit-preserves-le applied twice.
2. $(n - 1)/(n + 1) \le a_n \le (n + 1)/(n + 1) = 1$, and both bounds tend to 1. So the limit is 1.
3. For example $a_n = 0$ and $b_n = 1/n$.
:::

::: answer chk:seq-standard-limits
1. $(2^n + 3^n)/4^n = (1/2)^n + (3/4)^n \to 0$. Divide by $5^n$: $(1 + n/5^n)/(1 - n/5^n) \to 1$, by @prop:seq-power-over-exp.
2. $0.9 = 1/(1 + h)$ with $h = 1/9$, so $0.9^n < 1/(nh) = 9/n$. This is less than $0.01$ for $n > 900$, so $N = 901$ works. The smallest $N$ is 44.
3. For $n = 10$: $n^3 = 1000$ and $1.5^{10} \approx 57.7$. For $n = 30$: $n^3 = 27000$ and $1.5^{30} \approx 191751$. The power $1.5^n$ takes the lead at $n = 24$ and keeps it.
:::

::: answer chk:seq-infinity
1. For $n \ge 11$ we have $n - 10 \ge 1$, so $n^2 - 10n = n(n - 10) \ge n$. Given $M$, take $N > \max(11, M)$.
2. $a_n = n + (-1)^n$ and $b_n = n$. Then $a_n - b_n = (-1)^n$.
3. The terms are $1, 0, -3, 0, 5, 0, -7, \dots$. The sequence is unbounded, but it does not tend to infinity: it has infinitely many terms equal to 0.
:::

## Exercises

::: solution exr:seq-rational-limits
1. $(3 - 1/n)/(2 + 5/n^2) \to \tfrac32$.
2. $(1/n + 1/n^2)/(1 + 1/n^2) \to 0$.
3. $(2 - 1/\sqrt{n})/(1 + 3/n) \to 2$.
4. $(1/n - 2)^3/(1 + 1/n^2) \to (-2)^3 = -8$.
:::

::: solution exr:seq-epsilon-proofs
1. $\lvert a_n - 2 \rvert = 3/n$. Given $\varepsilon$, take $N > 3/\varepsilon$. For $\varepsilon = 0.01$ we need $n > 300$, so the smallest $N$ is 301.
2. $\lvert a_n - 1 \rvert = 2/(n^2 + 1) < 2/n$. Given $\varepsilon$, take $N > 2/\varepsilon$. For $\varepsilon = 0.01$ we need $n^2 + 1 > 200$. Since $14^2 + 1 = 197$ and $15^2 + 1 = 226$, the smallest $N$ is 15.
3. $0 < 1/(n + \sqrt{n}) < 1/n$, so $N > 1/\varepsilon$ works. For $\varepsilon = 0.01$ we need $n + \sqrt{n} > 100$. Since $90 + \sqrt{90} \approx 99.5$ and $91 + \sqrt{91} \approx 100.5$, the smallest $N$ is 91.
:::

::: solution exr:seq-negation
1. There is an $\varepsilon > 0$ such that for every $N$ there is an $n \ge N$ with $\lvert a_n - L \rvert \ge \varepsilon$.
2. Take $\varepsilon = 0.05$. For $n \ge 20$ we have $1/n \le 0.05$, so $\lvert 1/n - 0.1 \rvert = 0.1 - 1/n \ge 0.05$. Given any $N$, the index $n = \max(N, 20)$ is at least $N$ and has $\lvert a_n - 0.1 \rvert \ge \varepsilon$.
3. Take $\varepsilon = 0.01$. Every term has $\lvert 5 - 5.01 \rvert = 0.01 \ge \varepsilon$.
:::

::: solution exr:seq-standard-limits
1. $0.99^n n^5 = n^5/(100/99)^n \to 0$ by @prop:seq-power-over-exp with $r = 100/99$.
2. $\sqrt[n]{5} \to 1$ by @prop:seq-root-of-constant, and $\sqrt[n]{n^2} = (\sqrt[n]{n})^2 \to 1$ by @prop:seq-nth-root-n and @thm:limit-algebra.
3. $n^3/3^n + (2/3)^n \to 0 + 0 = 0$.
4. $(1 + n/2^n)/(1 - n/2^n) \to 1$, since $n/2^n \to 0$.
:::

::: solution exr:seq-cesaro
1. Let $\varepsilon > 0$, and take $K$ with $\lvert a_k - L \rvert < \varepsilon/2$ for $k > K$. Let $C = \lvert a_1 - L \rvert + \dots + \lvert a_K - L \rvert$. For $n > K$,
$$ \lvert s_n - L \rvert \le \frac{1}{n} \sum_{k=1}^{K} \lvert a_k - L \rvert + \frac{1}{n} \sum_{k=K+1}^{n} \lvert a_k - L \rvert < \frac{C}{n} + \frac{n - K}{n} \cdot \frac{\varepsilon}{2} . $$
The second term is less than $\varepsilon/2$. The first is less than $\varepsilon/2$ for $n > 2C/\varepsilon$. So $N > \max(K, 2C/\varepsilon)$ works.
2. The partial sums of $(-1)^n$ are $-1, 0, -1, 0, \dots$, so $s_n$ is $0$ or $-1/n$. Thus $s_n \to 0$, while $(-1)^n$ diverges.
:::

::: solution exr:seq-abs-limit
1. Given $\varepsilon$, take the $N$ for $a_n \to L$. Then $\big\lvert \lvert a_n \rvert - \lvert L \rvert \big\rvert \le \lvert a_n - L \rvert < \varepsilon$ for $n \ge N$.
2. $\lvert (-1)^n \rvert = 1 \to 1$, but $(-1)^n$ diverges.
3. $\lvert a_n - 0 \rvert = \big\lvert \lvert a_n \rvert - 0 \big\rvert$, so the two statements say the same thing.
:::

::: solution exr:seq-root-limit
Let $a > 0$. Then
$$ \lvert \sqrt{a_n} - \sqrt{a} \rvert = \frac{\lvert a_n - a \rvert}{\sqrt{a_n} + \sqrt{a}} \le \frac{\lvert a_n - a \rvert}{\sqrt{a}} . $$
Given $\varepsilon$, take $N$ with $\lvert a_n - a \rvert < \varepsilon \sqrt{a}$ for $n \ge N$. Let $a = 0$. Given $\varepsilon$, take $N$ with $a_n < \varepsilon^2$ for $n \ge N$. Then $0 \le \sqrt{a_n} < \varepsilon$.
:::

::: solution exr:seq-sqrt-difference
1. $\sqrt{n + 1} - \sqrt{n} = 1/(\sqrt{n + 1} + \sqrt{n}) < 1/(2\sqrt{n})$, which tends to 0.
2. For $n = 100$ the term is $\sqrt{10100} - 100 \approx 0.49876$. In general
$$ \sqrt{n^2 + n} - n = \frac{n}{\sqrt{n^2 + n} + n} = \frac{1}{\sqrt{1 + 1/n} + 1} \to \frac{1}{2} , $$
by @exr:seq-root-limit and @thm:limit-algebra.
3. In both parts each term tends to infinity, and the difference can have any limit. The form $\infty - \infty$ is indeterminate (@sec:seq-infinity).
:::

::: solution exr:seq-squeeze-roots
1. $3^n \le 2^n + 3^n \le 2 \cdot 3^n$, so $3 \le \sqrt[n]{2^n + 3^n} \le 3 \sqrt[n]{2} \to 3$.
2. For $n \ge 1$, $n^2 \le n^2 + 5 \le 6 n^2$. So $1 \le \sqrt[n]{n^2 + 5} \le \sqrt[n]{6} \, (\sqrt[n]{n})^2 \to 1$.
3. $5$, $3.0752$ and $3.0000$.
:::

::: solution exr:seq-index-compute
1. $\lvert d_n - 1 \rvert = 10/n^2 < \varepsilon$ means $n^2 > 10/\varepsilon$. For $\varepsilon = 1/10$: $n^2 > 100$, so $N = 11$. For $1/100$: $n^2 > 1000$, and $31^2 = 961$, $32^2 = 1024$, so $N = 32$. For $1/1000$: $n^2 > 10000$, so $N = 101$.
2. The test `TestIndexExercise` in `examples/N1/limits/index_test.go` defines $d_n$ as `wobble` and gets 11, 32 and 101.
3. It returns 21, that is `max` plus 1, because $d_{20} = 1.025$ is outside the band. The program looked at 20 terms only. All terms from $n = 101$ on lie in the band, so the result says nothing against convergence.
:::

::: solution exr:seq-even-odd
Let $\varepsilon > 0$. Take $K_1$ with $\lvert a_{2k} - L \rvert < \varepsilon$ for $k \ge K_1$, and $K_2$ with $\lvert a_{2k+1} - L \rvert < \varepsilon$ for $k \ge K_2$. Let $N = \max(2K_1, 2K_2 + 1)$. If $n \ge N$ is even, $n = 2k$ with $k \ge K_1$; if $n \ge N$ is odd, $n = 2k + 1$ with $k \ge K_2$. In both cases $\lvert a_n - L \rvert < \varepsilon$. For the example take $(-1)^n$: the even terms tend to 1 and the odd terms to $-1$.
:::

::: solution exr:seq-infinity-rules
1. For $n \ge 6$ we have $3n \le n^2/2$, so $n^2 - 3n \ge n^2/2$, and $n + 1 \le 2n$. Then $(n^2 - 3n)/(n + 1) \ge (n^2/2)/(2n) = n/4$. Given $M$, take $N > \max(6, 4M)$.
2. $n^2/2^n \to 0$ and $n^2/2^n > 0$, so $2^n/n^2 \to \infty$ by part 2 of @prop:seq-reciprocal-infinity.
3. With $b_n = n$: $a_n = \sqrt{n}$ gives $a_n/b_n \to 0$, $a_n = 5n$ gives 5, and $a_n = n^2$ gives $\infty$.
:::

::: hint exr:seq-nth-root-amgm
The product of the $n$ numbers is $n$ and their sum is $2\sqrt{n} + n - 2$. So $\sqrt[n]{n} \le 1 + (2\sqrt{n} - 2)/n < 1 + 2/\sqrt{n}$. At $n = 100$ this bound is $1.2$, while $1 + \sqrt{2/99} \approx 1.142$: the binomial bound is better, since $\sqrt{2} < 2$.
:::

::: hint exr:seq-golden-ratio
The terms are $1, 2, \tfrac32, \tfrac53, \tfrac85, \tfrac{13}{8}$, quotients of Fibonacci numbers. For part 3 compute $a_{n+1} - \varphi = 1/a_n - 1/\varphi = (\varphi - a_n)/(a_n \varphi)$ and use $a_n \varphi \ge \varphi$. Then use induction and $\lvert a_1 - \varphi \rvert < 1$, and finish with @prop:geometric-sequence-limit.
:::

::: hint exr:seq-ratio-limit
Pick $r$ with $q < r < 1$. From some $N$ on, $a_{n+1} < r a_n$, so $a_n \le a_N r^{n-N}$ for $n \ge N$. The ratios of $n^5/2^n$ tend to $\tfrac12$ and those of $10^n/n!$ are $10/(n + 1) \to 0$, so both limits are 0. For $1/n$ and $n$ the ratios tend to 1, and the limits are 0 and $\infty$.
:::

::: hint exr:seq-root-ratio
For $0 < \varepsilon < q$, from some $N$ on, $(q - \varepsilon) a_n < a_{n+1} < (q + \varepsilon) a_n$. So $C_1 (q - \varepsilon)^n \le a_n \le C_2 (q + \varepsilon)^n$ with constants $C_1, C_2 > 0$. Take $n$-th roots and use $\sqrt[n]{C} \to 1$. The ratios of $\binom{2n}{n}$ are $(2n + 2)(2n + 1)/(n + 1)^2 \to 4$, so the limit is 4.
:::

::: hint exr:seq-sine-iteration
From $a_2 = \sin a_1$ on, the terms lie in $(0, 1]$ and decrease. Chapter 3 proves that such a sequence converges, and its limit $a$ satisfies $\sin a = a$, so $a = 0$. Then show that $1/a_{n+1}^2 - 1/a_n^2 \to \tfrac13$, and apply @exr:seq-cesaro to these differences: $1/(n a_n^2) \to \tfrac13$.
:::
