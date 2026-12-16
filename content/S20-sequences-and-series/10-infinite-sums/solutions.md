---
title: Solutions
---

## Check yourself

::: answer chk:inf-zeno
1. $\frac12, \frac34, \frac78, \frac{15}{16}, \frac{31}{32}$.
2. We need $2^n > 10\,000$. Since $2^{13} = 8192$ and $2^{14} = 16\,384$, the gap is less than $0.0001$ from $n = 14$ on.
3. The stages take $2$ s, $0.2$ s and $0.02$ s. By @thm:gsm-sum the first $n$ stages take $\frac{20}{9}\left(1 - \frac1{10^n}\right)$ s, which settle near $\frac{20}{9}$ s. Check: $10t = 20 + t$ gives $t = \frac{20}{9} \approx 2.22$ s.
4. $2, 0, 2, 0, 2, 0$. They jump between 2 and 0 and do not settle.
:::

::: answer chk:inf-partial-sums
1. $\frac12, \frac23, \frac34, \frac45$.
2. We need $\frac1{n + 1} < 0.001$, so $n + 1 > 1000$. The smallest choice is $N = 1000$.
3. It is $5$ times Zeno's series, so the sum is $5 \cdot 1 = 5$.
4. $0.7 + 0.07 + 0.007 + \dots$ With $a = 0.7$ and $r = 0.1$, $S_n = \frac79\left(1 - \frac1{10^n}\right)$. The gap $\frac{7}{9 \cdot 10^n}$ is less than $\frac1{10^n}$, so the sum is $\frac79$.
:::

::: answer chk:inf-without-bound
1. $S_n = 2n$. For every number $M$, $S_n > M$ when $n > \frac M2$, so the partial sums pass every number.
2. By @thm:gau-sum, $S_n = \frac{n(3n + 7)}{2}$. Since $S_{24} = 948$ and $S_{25} = 1025$, they are more than 1000 from $n = 25$ on.
3. With $m = 11$, $H_{2048} \ge 1 + \frac{11}{2} = 6.5 > 6$. (In fact $H_n > 6$ already from $n = 227$.)
4. No. Terms that settle near 0 do not give a sum: the harmonic series is divergent by @thm:inf-harmonic.
:::

::: answer chk:inf-no-sum
1. $2, -1, 1, -2, 0, -3$. Since $S_{2m} = -m$, the partial sums go below every number, so the series has no sum. The terms also fail @thm:inf-term-test.
2. $\frac{2k}{k + 3} = 2 - \frac6{k + 3}$, and these terms settle near 2, not near 0. So the series is divergent.
3. No. Terms that settle near 0 do not prove a sum (@pit:inf-converse). The series does have a sum, but the reason is @ex:inf-squares.
4. $1 + (-1 + 1) + (-1 + 1) + \dots$ keeps the partial sums $S_1, S_3, S_5, \dots$, which are all 1.
:::

::: answer chk:inf-compare
1. $\frac1{k^3} \le \frac1{k^2}$, so each partial sum is at most the partial sum of $\sum \frac1{k^2}$, which is less than 2. By @thm:inf-bounded the series has a sum.
2. Yes. $\frac1{10^k + k} < \frac1{10^k}$, and $\sum \frac1{10^k} = 0.111\dots = \frac19$. Part 1 of @thm:inf-compare gives a sum.
3. No. $\frac2k \ge \frac1k$, and the harmonic series is divergent, so part 2 of @thm:inf-compare applies.
4. $s_4 = \frac{65}{24} \approx 2.7083$, and $\frac{65}{24} < e \le \frac{65}{24} + \frac1{96} = \frac{87}{32} = 2.71875$.
:::

## Exercises

::: solution exr:inf-first-sums
(a) $0.1, 0.11, 0.111, 0.1111$: they seem to settle near $0.111\dots = \frac19$. (b) $1, 3, 6, 10$: they grow. (c) $1, -1, 2, -2$: they jump and move further apart. Only (a) seems to settle.
:::

::: solution exr:inf-tolerance
We need $2^N > \frac1\varepsilon$. For $\varepsilon = 0.1$: $2^N > 10$, so $N = 4$. For $\varepsilon = 0.01$: $2^N > 100$, so $N = 7$. For $\varepsilon = 0.0001$: $2^N > 10\,000$, so $N = 14$.
:::

::: solution exr:inf-decimals
$0.5 + 0.05 + \dots$ has $S_n = \frac59\left(1 - \frac1{10^n}\right)$, so $0.555\dots = \frac59$. $0.12 + 0.0012 + \dots$ has $a = 0.12$ and $r = 0.01$, so $S_n = \frac{0.12}{0.99}\left(1 - \frac1{100^n}\right)$ and $0.1212\dots = \frac{12}{99} = \frac4{33}$.
:::

::: solution exr:inf-use-rules
(a) $7 \cdot 1 = 7$. (b) $4 \cdot 1 = 4$. (c) $1 - 1 = 0$, with the factor $c = -1$ for the second series.
:::

::: solution exr:inf-which-test
(a) The terms $1 + \frac1k$ settle near 1, so the series is divergent. (b) $|a_k| = 3$ for every $k$, so the series is divergent. (c) The terms settle near 0, so the test says nothing. The series is in fact divergent, since its partial sums are $H_{n+5} - H_5$.
:::

::: solution exr:inf-down
The terms are $a_k = 13 - 3k$, so $a_k \le -2$ for $k \ge 5$. For $n \ge 5$, $S_n \le S_4 - 2(n - 4) = 22 - 2(n - 4)$, and this goes below every number. So the series is divergent, by the remark after @prop:inf-beyond. The terms also fail @thm:inf-term-test.
:::

::: solution exr:inf-hare
The stages take $\frac{72}{8} = 9$ s, then $\frac{7.2}{8} = 0.9$ s, then $0.09$ s. By @thm:gsm-sum the first $n$ stages take $10\left(1 - \frac1{10^n}\right)$ s, so the total time is $10$ s. Check: $8t = 72 + 0.8t$ gives $7.2t = 72$, so $t = 10$.
:::

::: solution exr:inf-odd-pairs
$\left|\frac{n}{2n + 1} - \frac12\right| = \frac1{2(2n + 1)}$, which is less than $\varepsilon$ when $2n + 1 > \frac1{2\varepsilon}$. So the sum is $\frac12$. For $\varepsilon = 0.01$ we need $2n + 1 > 50$, so $N = 25$.
:::

::: solution exr:inf-gap-two
$\frac1k - \frac1{k + 2} = \frac{(k + 2) - k}{k(k + 2)} = \frac2{k(k + 2)}$. Most terms cancel, and $S_n = 1 + \frac12 - \frac1{n + 1} - \frac1{n + 2}$. The gap to $\frac32$ is less than $\frac2{n + 1}$, so the sum is $\frac32$.
:::

::: solution exr:inf-three-factors
$\frac1{k(k + 1)} - \frac1{(k + 1)(k + 2)} = \frac{(k + 2) - k}{k(k + 1)(k + 2)} = \frac2{k(k + 1)(k + 2)}$. With $b_k = \frac1{k(k + 1)}$, @thm:sig-telescope gives $S_n = \frac12\left(\frac12 - \frac1{(n + 1)(n + 2)}\right)$. The sum is $\frac14$.
:::

::: solution exr:inf-upper
Base case: $H_1 = 1 \le 1$. Step: $H_{2^{m+2} - 1}$ adds to $H_{2^{m+1} - 1}$ the $2^{m+1}$ terms from $\frac1{2^{m+1}}$ to $\frac1{2^{m+2} - 1}$. Each is at most $\frac1{2^{m+1}}$, so they add at most 1, and $H_{2^{m+2} - 1} \le m + 2$. Since $2^m \le 2^{m+1} - 1$ and the partial sums increase, $H_{2^m} \le H_{2^{m+1} - 1} \le m + 1$.
:::

::: solution exr:inf-doubling
Tom assumes that the series has a sum $S$. By @thm:gsm-sum its partial sums are $2^n - 1$, and they grow beyond every number. By @prop:inf-beyond the series is divergent, so there is no number $S$ to compute with.
:::

::: solution exr:inf-odd-harmonic
If $\sum \frac1{2k}$ had a sum $A$, then by @prop:inf-rules $\sum \frac1k = \sum 2 \cdot \frac1{2k}$ would have the sum $2A$. This contradicts @thm:inf-harmonic, so $\sum \frac1{2k}$ is divergent. Since $\frac1{2k - 1} \ge \frac1{2k}$, part 2 of @thm:inf-compare shows that $1 + \frac13 + \frac15 + \dots$ is divergent.
:::

::: solution exr:inf-decide
(a) Yes: $\frac1{k \cdot 2^k} \le \frac1{2^k}$, and the sum is at most 1. (b) No: $2k + 1 \le 3k$, so $\frac1{2k + 1} \ge \frac13 \cdot \frac1k$, and $\sum \frac13 \cdot \frac1k$ is divergent as in @exr:inf-odd-harmonic. (c) No: $k^2 + 1 \le 2k^2$, so $\frac{k}{k^2 + 1} \ge \frac1{2k}$. (d) No: the terms settle near 1, not 0.
:::

::: hint exr:inf-root-sum
Each of the $n$ terms is at least $\frac1{\sqrt n}$, so the sum is at least $n \cdot \frac1{\sqrt n} = \sqrt n$. For a number $M > 0$, $\sqrt n > M$ when $n > M^2$. Then use @prop:inf-beyond.
:::

::: hint exr:inf-five-thirds
The right side is $\frac1{k^2 - \frac14}$, which is more than $\frac1{k^2}$. The sum of the right side from $k = 2$ to $n$ telescopes to $\frac23 - \frac1{n + \frac12} < \frac23$. So $S_n < 1 + \frac23 = \frac53 \approx 1.667$, and indeed $\frac{\pi^2}{6} \approx 1.645 < \frac53$.
:::

::: hint exr:inf-squares-of-terms
By @thm:inf-term-test there is a $K$ such that $a_k < 1$ for $k \ge K$, and then $a_k^2 \le a_k$. So every partial sum of $\sum a_k^2$ is at most $a_1^2 + \dots + a_{K-1}^2 + S$, where $S$ is the sum of $\sum a_k$. Use the first step of the proof of @thm:inf-compare and then @thm:inf-bounded.
:::
