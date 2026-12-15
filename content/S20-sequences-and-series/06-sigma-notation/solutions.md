---
title: Solutions
---

## Check yourself

::: answer chk:sig-symbol
1. $8 + 7 + 6 + 5 + 4 = 30$.
2. $\sum_{k=1}^{10} k^3$, since $1000 = 10^3$.
3. $\sum_{k=1}^{6} \frac{1}{3^k}$, since $729 = 3^6$.
4. Yes. Both mean $1 + 8 + 27 + 64 + 125$. The index is a dummy letter.
:::

::: answer chk:sig-counting
1. $30 - 0 + 1 = 31$ terms, and $40 - 15 + 1 = 26$ terms.
2. There are 20 terms, so the sum is $20 \cdot 5 = 100$.
3. Put $k = j + 1$: $\sum_{j=0}^{7} 2^j$.
4. Put $k = j + 4$: $\sum_{j=1}^{16} \frac1j$.
:::

::: answer chk:sig-rules
1. $2 \cdot \frac{30 \cdot 31}{2} - 30 = 900$.
2. $\sum_{k=1}^{40} k - \sum_{k=1}^{20} k = 820 - 210 = 610$.
3. $4 \cdot 12 - 5 + 10 \cdot 1 = 53$.
4. No. The left side is $4 + 9 + 16 + 25 = 54$, and the right side is $30 + 4 = 34$. The square of $k + 1$ is not $k^2 + 1$.
:::

::: answer chk:sig-known
1. $5 \cdot 820 - 80 = 4020$.
2. $\frac{3^8 - 1}{3 - 1} = 3280$.
3. $(2^6 - 1) - 21 = 42$.
4. $n^2 + 4n = 96$ gives $(n - 8)(n + 12) = 0$, so $n = 8$.
:::

::: answer chk:sig-telescoping
1. The sum folds up to $\sqrt{21} - \sqrt{1} = \sqrt{21} - 1 \approx 3.58$.
2. $1 - \frac{1}{10} = \frac{9}{10}$.
3. $\frac{1}{(k + 1)(k + 2)} = \frac{1}{k + 1} - \frac{1}{k + 2}$, so the sum is $\frac12 - \frac{1}{n + 2} = \frac{n}{2(n + 2)}$.
4. Let $F(n) = n^2 + n$. Then $F(0) = 0$ and $F(k) - F(k - 1) = k^2 + k - (k^2 - k) = 2k$.
:::

## Exercises

::: solution exr:sig-expand
(a) $1 + 8 + 27 + 64 + 125 = 225$. (b) $5 + 8 + 11 + 14 + 17 = 55$. (c) $1 + 2 + 4 + 8 + 16 = 31$. (d) $-1 + 2 - 3 + 4 = 2$.
:::

::: solution exr:sig-write
(a) $\sum_{k=1}^{30} 3k$. (b) $\sum_{k=1}^{50} \frac1k$. (c) $\sum_{k=1}^{19} k(k + 1)$. (d) $\sum_{k=1}^{100} \frac{(-1)^{k+1}}{k}$. Other forms are correct too, for example (c) is $\sum_{k=2}^{20} (k - 1)k$.
:::

::: solution exr:sig-count
(a) 40. (b) 41. (c) $25 - 7 + 1 = 19$. (d) $2m - m + 1 = m + 1$.
:::

::: solution exr:sig-const
(a) 60. (b) There are 8 terms, so 32. (c) $n$ terms equal to $n$ give $n^2$. (d) The terms are $n - 1, n - 2, \dots, 0$, so the sum is $\frac{(n - 1)n}{2}$. By the rules, it is also $n^2 - \frac{n(n + 1)}{2}$.
:::

::: solution exr:sig-linear
(a) $4 \cdot 210 - 3 \cdot 20 = 780$. (b) $7 \cdot 30 - 2 \cdot 465 = -720$. (c) $465 - 55 = 410$.
:::

::: solution exr:sig-shift
(a) Put $k = j + 1$: $\sum_{j=0}^{9} j^2 = 285$. (b) Put $k = j + 3$: $\sum_{j=0}^{9} 2^j = 2^{10} - 1 = 1023$.
:::

::: solution exr:sig-tele-basic
By @thm:sig-telescope: (a) $51^2 - 1^2 = 2600$. (b) $2^{31} - 2 = 2\,147\,483\,646$. (c) $1 - \frac{1}{10} = \frac{9}{10}$.
:::

::: solution exr:sig-true-false
(a) True, by @prop:sig-factor. (b) False: the 1 is added $n$ times, so the right side should end with $+n$. With $n = 2$ and $a_1 = a_2 = 0$, the left side is 2 and the right side is 1. (c) False: with $a_1 = a_2 = 1$, the left side is 2 and the right side is 4. (d) True, by a shift. (e) False: the left side is $a_2 + \dots + a_{n+1}$, without $a_1$. The correct rule is $\sum_{k=1}^{n} a_{k+1} = \sum_{k=1}^{n} a_k + a_{n+1} - a_1$.
:::

::: solution exr:sig-from-data
(a) $2 \cdot 50 - 3 \cdot 30 + 20 = 30$. (b) $(a_k + 2)^2 = a_k^2 + 4a_k + 4$, so the sum is $400 + 4 \cdot 50 + 20 \cdot 4 = 680$.
:::

::: solution exr:sig-up-to-2n
$\sum_{k=1}^{n} 2k = 2 \cdot \frac{n(n + 1)}{2} = n(n + 1)$. By the split rule, $\sum_{k=n+1}^{2n} k = \frac{2n(2n + 1)}{2} - \frac{n(n + 1)}{2} = \frac{n(3n + 1)}{2}$. For $n = 3$: $4 + 5 + 6 = 15 = \frac{3 \cdot 10}{2}$.
:::

::: solution exr:sig-alternating
(a) The pairs $(-(2j - 1) + 2j)$ for $j = 1$ to $n$ are each 1, so the sum is $n$. (b) The pairs $(2j - 1)^2 - (2j)^2 = 1 - 4j$ for $j = 1$ to 50 give $50 - 4 \cdot 1275 = -5050$.
:::

::: solution exr:sig-tele-odd
The difference is $\frac12 \cdot \frac{(2k + 1) - (2k - 1)}{(2k - 1)(2k + 1)} = \frac{1}{(2k - 1)(2k + 1)}$. With $b_k = \frac{1}{2k - 1}$ the sum is $\frac12\left(b_1 - b_{n+1}\right) = \frac12\left(1 - \frac{1}{2n + 1}\right) = \frac{n}{2n + 1}$.
:::

::: solution exr:sig-roots
Multiply the top and the bottom by $\sqrt{k + 1} - \sqrt{k}$. The bottom becomes $(k + 1) - k = 1$. So the sum is $\sqrt{100} - \sqrt{1} = 9$.
:::

::: solution exr:sig-factorial
$(k + 1)! - k! = (k + 1)k! - k! = k \cdot k!$. With $b_k = k!$ the sum is $(n + 1)! - 1! = (n + 1)! - 1$. For $n = 3$: $1 + 4 + 18 = 23 = 24 - 1$.
:::

::: solution exr:sig-terms-from-sums
$a_1 = 2$ and $a_2 = 12 - 2 = 10$. For $k \ge 1$, $a_k = k^2(k + 1) - (k - 1)^2 k = 3k^2 - k$. Check with @prop:sig-guess: $F(n) = n^2(n + 1)$ has $F(0) = 0$, and $F(k) - F(k - 1) = 3k^2 - k$ by the same computation.
:::

::: hint exr:sig-tele-three
Put $b_k = \frac{1}{k(k + 1)}$. The answer is $\frac14 - \frac{1}{2(n + 1)(n + 2)}$.
:::

::: hint exr:sig-factorial-fraction
The sums are $\frac12$, $\frac56$, $\frac{23}{24}$. Show that $\frac{k}{(k + 1)!} = \frac{1}{k!} - \frac{1}{(k + 1)!}$.
:::

::: hint exr:sig-k-two-k
$2S = \sum_{k=2}^{n+1} (k - 1)2^k$. In $2S - S$ the terms for $k = 2$ to $n$ give $-\sum_{k=2}^{n} 2^k$.
:::
