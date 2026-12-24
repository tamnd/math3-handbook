---
title: Solutions
---

## Check yourself

::: answer chk:dac-pattern
1. Level $j$ has $2^j$ nodes of size $n/2^j$, so its sum is $2^j (n/2^j)^2 = n^2/2^j$. The sums halve from level to level, so the root dominates and $T(n) = \Theta(n^2)$.
2. $4^k = n^2$ leaves, one for each path of $k$ choices among 4 children.
3. $L = 3$ and $R = 1, 2$, which has no inversion. The merge moves 1 while 3 waits and 2 while 3 waits, so the count is 2.
:::

::: answer chk:dac-closest-pair
1. A sort of the strip in each call costs $\Theta(n \log n)$ steps, and $T(n) = 2T(n/2) + \Theta(n \log n)$ gives $\Theta(n \log^2 n)$. The merge of two sorted halves costs only $O(n)$.
2. The order by $x$ is $(0, 0), (1, 0), (3, 0), (3, 1)$, so $m = 2$ and $x_m = 3$. Then $\delta_L = 1$, $\delta_R = 1$ and $\delta = 1$. The strip $|x - 3| < 1$ holds $(3, 0)$ and $(3, 1)$, at the distance 1, so $\delta = 1$.
3. No, if they come from the same half: points of $P_L$ are at least $\delta_L \ge \delta$ apart, and points of $P_R$ at least $\delta_R \ge \delta$ apart.
:::

::: answer chk:dac-akra-bazzi
1. $4 \cdot 2^{-p} = 1$ gives $p = 2$. $2 \cdot 2^{-p} = 1$ gives $p = 1$.
2. Yes: for $bx \le u \le x$ and large $x$, $u^2 \log u$ lies between $b^2 x^2 \cdot \frac12 \log x$ and $x^2 \log x$. No: $g(x/2)/g(x) = e^{-2 \ln 2 \ln x + (\ln 2)^2}$ tends to 0, with $\log = \ln$.
3. Neither: $\frac12 + \frac13 + \frac16 = 1$, so $p = 1$, and $T(x) = \Theta(x \log x)$.
:::

::: answer chk:dac-akra-examples
1. $2 \cdot 4^{-p} = 1$ gives $p = \frac12$, and $\int_1^x u^{1/2} u^{-3/2} \, du = \ln x$. So $T(x) = \Theta(\sqrt{x} \log x)$.
2. $\varphi(1) = \frac78 < 1$, so $p < 1$, and $T(x) = \Theta(x)$ as in @ex:dac-median-recurrence.
3. $p = 1$ and $\int_1^x u \ln u / u^2 \, du = \frac12 (\ln x)^2$. So $T(x) = \Theta(x \log^2 x)$.
:::

::: answer chk:dac-karatsuba
1. $z_2 = 1 \cdot 3 = 3$, $z_0 = 2 \cdot 4 = 8$ and $z_1 = 3 \cdot 7 = 21$. The middle term is $21 - 8 - 3 = 10$, and $3 \cdot 100 + 10 \cdot 10 + 8 = 408$.
2. $3^6 = 729$ with $s = 1$. With $s = 8$ there are $3^3 = 27$ calls of size 8 with 64 products each, so 1,728.
3. The coefficients stay exact and the sums keep the length $n - h$. A carry first would give sums with an extra digit, and the middle term would need care.
:::

::: answer chk:dac-point-value
1. $2 + 2(3 + 2(-1 + 2 \cdot 4)) = 36$, with 3 multiplications and 3 additions.
2. $1 - 3x + 2x^2$.
3. The product has degree 6, so 7 points.
:::

::: answer chk:dac-fft
1. $(10, -2 - 2i, -2, -2 + 2i)$.
2. $a_0, a_8, a_4, a_{12}, a_2, a_{10}, a_6, a_{14}, a_1, a_9, a_5, a_{13}, a_3, a_{11}, a_7, a_{15}$.
3. $\frac{1024}{2} \cdot 10 = 5120$ multiplications, against about $1024^2 = 1048576$ by the definition.
:::

## Exercises

::: solution exr:dac-tree-draw
Level $j$ has $3^j$ nodes of size $n/4^j$, with the sum $(\frac34)^j n$: the levels give $n$, $\frac34 n$ and $\frac{9}{16} n$. The sums fall geometrically, so the root dominates and $T(n) = \Theta(n)$. The sum of all levels is less than $4n$ plus the leaves, and there are $3^k = n^{\log_4 3}$ leaves, fewer than $n$.
:::

::: solution exr:dac-exponents
1. $z + 2z^2 = 1$ gives $z = \frac12$ and $p = 1$. The integral is $\ln x$, so $T(x) = \Theta(x \log x)$.
2. $4z + z^2 = 1$ gives $z = \sqrt5 - 2 \approx 0.236$ and $p = -\log_2(\sqrt5 - 2) \approx 2.083$. Since $p > 1$, the integral is bounded, and $T(x) = \Theta(x^p)$.
3. $2z + 8z^2 = 1$ gives $z = \frac14$ and $p = 2$. The integral is $\ln x$, so $T(x) = \Theta(x^2 \log x)$.
:::

::: solution exr:dac-karatsuba-hand
With $x_1 = 12$, $x_0 = 34$, $y_1 = 56$ and $y_0 = 78$: $z_2 = 672$, $z_0 = 2652$ and $z_1 = 46 \cdot 134 = 6164$. The middle term is $6164 - 2652 - 672 = 2840$, and $672 \cdot 10^4 + 2840 \cdot 10^2 + 2652 = 7006652 = 1234 \cdot 5678$.
:::

::: solution exr:dac-transform-4
By the definition $y_k = 2 - i^k + i^{3k}$, which gives $(2, 2 - 2i, 2, 2 + 2i)$. By halves: the even part $(2, 0)$ has the transform $e = (2, 2)$ with the root $-1$, and the odd part $(-1, 1)$ has $d = (0, -2)$. Then $y_0 = e_0 + d_0 = 2$, $y_2 = e_0 - d_0 = 2$, $y_1 = e_1 + i d_1 = 2 - 2i$ and $y_3 = e_1 - i d_1 = 2 + 2i$.
:::

::: solution exr:dac-count-run
The four merges of pairs count 1, 1, 1 and 1. The merge of $3, 6$ with $1, 8$ counts 2, and the merge of $2, 5$ with $4, 7$ counts 1. The last merge of $1, 3, 6, 8$ with $2, 4, 5, 7$ counts $3 + 2 + 2 + 1 = 8$. The total is 15, and a count of all 28 pairs gives 15 too.
:::

::: solution exr:dac-n-log-n
Here $p = 1$ and $\int_1^x u \ln u / u^2 \, du = \frac12 (\ln x)^2$, so $T(x) = \Theta(x \log^2 x)$. In the tree, level $j < k$ has $2^j$ nodes of size $n/2^j$ and the sum $n \ln(n/2^j) = n (k - j) \ln 2$. Over $j = 0, \dots, k - 1$ this gives $n \ln 2 \cdot k(k+1)/2$, and the leaves add $\Theta(n)$. So $T(n) = \Theta(n \log^2 n)$.
:::

::: solution exr:dac-closest-line
Let $x_i < x_l < x_j$. Then $x_j - x_i > x_l - x_i$, so a pair that is not neighbouring is never the only closest pair. Sort in $O(n \log n)$ steps and test the $n - 1$ neighbours. In the strip, the points of $P_L$ lie in $(x_m - \delta, x_m]$, a half-open interval of length $\delta$. Two points in it are less than $\delta$ apart, so at most one point of $P_L$ is there, and the same holds for $P_R$. So the strip holds at most two points.
:::

::: solution exr:dac-inverse-4
$a_j = \frac14 \cdot 4 \cdot i^{-j} = i^{-j}$, so $a = (1, -i, -1, i)$. Check: $y_k = \sum_j i^{j(k-1)}$, which is 4 for $k = 1$ and 0 otherwise.
:::

::: solution exr:dac-product-values
At $0, 1, -1, 2, -2, 3, -3$ the values of $A$ are $1, 2, 0, 9, -7, 28, -26$, and those of $B$ are $-1, 0, -2, 7, -9, 26, -28$. The products are $-1, 0, 0, 63, 63, 728, 728$, and these are the values of $x^6 - 1$. By @prop:dac-interpolation with 7 points, exactly one polynomial of degree less than 7 has these values.
:::

::: solution exr:dac-akra-power
For $c \ne p$, $J_i(x) = \int_{b_i x}^x u^{c-p-1} \, du = x^{c-p} (1 - b_i^{c-p})/(c - p)$. So $E(x) = x^p \sum_i a_i b_i^p J_i(x) = x^c \sum_i a_i (b_i^p - b_i^c)/(c - p)$, which is $d x^c$ with $d = (1 - \sum_i a_i b_i^c)/(c - p)$. Since $\varphi$ decreases, $\varphi(c) < 1$ when $c > p$ and $\varphi(c) > 1$ when $c < p$. So the numerator and the denominator have the same sign, and $d > 0$. For $c = p$, $J_i(x) = \ln(1/b_i)$ and $d = \sum_i a_i b_i^p \ln(1/b_i) > 0$. Now $d_1 = d_2 = d$ holds for all $x > x_0$, and the induction of the proof works with $C \ge 1/d$ and $c \le 1/d$.
:::

::: solution exr:dac-seven-points
1. Let $\delta^*$ be the value of $\delta$ after line 4. If $s_j$ comes more than seven places after $s_i$, then $y(s_j) \ge y(s_i) + \delta^*$ by @prop:dac-strip. So $|s_i - s_j| \ge \delta^*$, and the pair cannot lower $\delta$ below $\delta^*$. The proof of @thm:dac-closest-pair then goes through.
2. If all points have $x = x_m$, the split by value puts all of them into one part, and the call never ends. The split by position always gives parts of sizes $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$. The proof only needs $x \le x_m$ in $P_L$ and $x \ge x_m$ in $P_R$, and this holds for the split by position.
:::

::: solution exr:dac-toom-3
Let $c = c_0 + c_1 t + \dots + c_4 t^4$, with the products $P_0 = c(0)$, $P_1 = c(1)$, $P_{-1} = c(-1)$, $P_2 = c(2)$ and $P_\infty = a_2 b_2 = c_4$. Then $c_0 = P_0$ and $c_2 = (P_1 + P_{-1})/2 - c_0 - c_4$. Let $S = (P_1 - P_{-1})/2 = c_1 + c_3$ and $R = P_2 - c_0 - 4c_2 - 16c_4 = 2c_1 + 8c_3$. Then $c_3 = (R - 2S)/6$ and $c_1 = S - c_3$, and all these divisions are exact. The values $a(1)$, $a(-1)$ and $a(2)$ have $n/3 + O(1)$ digits, so $T(n) = 5T(n/3 + O(1)) + O(n)$. The exponent is $p = \log_3 5 > 1$, and $T(n) = \Theta(n^{\log_3 5})$.
:::

::: solution exr:dac-padding
1. $N$ is the least power of 2 with $N \ge 2n - 1$, so $N/2 < 2n - 1$ and $N < 4n$. The three transforms take $O(N \log N) = O(n \log n)$ operations.
2. $A(x) = A_0(x^3) + x A_1(x^3) + x^2 A_2(x^3)$, where $A_r$ has the coefficients with index $r$ modulo 3. Now $\omega^3$ is a primitive $(n/3)$-th root of unity, and $y_k = A_0(\omega^{3k}) + \omega^k A_1(\omega^{3k}) + \omega^{2k} A_2(\omega^{3k})$. The three values repeat with period $n/3$ in $k$, so they come from three transforms of length $n/3$. So $T(n) = 3T(n/3) + O(n) = O(n \log n)$.
3. The values $A(e^{2\pi i k/N})$ at the $N$-th roots of unity, which are not the values at the $n$-th roots.
:::

::: solution exr:dac-real-transform
$y_{n-k} = \sum_j a_j \omega^{-jk} = \overline{\sum_j a_j \omega^{jk}} = \overline{y_k}$, since the $a_j$ are real and $\overline{\omega} = \omega^{-1}$. Let $A_k$ and $B_k$ be the transforms of $a$ and $b$, so $Y_k = A_k + i B_k$. Then $\overline{Y_{n-k}} = \overline{A_{n-k}} - i \overline{B_{n-k}} = A_k - i B_k$, with the index $n - k$ taken modulo $n$. So $A_k = (Y_k + \overline{Y_{n-k}})/2$ and $B_k = (Y_k - \overline{Y_{n-k}})/(2i)$.
:::

::: solution exr:dac-akra-sum
For an integer $j \ge 1$ and $j \le u \le j + 1$, the polynomial growth with $b = \frac12$ gives $g(u) = \Theta(g(j))$ for large $j$, and $u^{-p-1} = \Theta(j^{-p-1})$. So $\int_j^{j+1} g(u) u^{-p-1} \, du = \Theta(g(j) j^{-p-1})$. Sum over $j$: the sum and the integral differ by a constant from the first terms and by $O(g(x) x^{-p-1})$ from the last ones. Both are $O(1 + \int_{x/2}^x g(u) u^{-p-1} \, du)$, so the two forms have the same order. For $T(x) = T(x/2) + T(x/3) + x^2$, $\varphi(0) = 2$ and $\varphi(1) = \frac56$, so $0 < p < 1$, and $p \approx 0.788$. Both $\int_1^x u^{1-p} \, du$ and $\sum_{u < x} u^{1-p}$ are $\Theta(x^{2-p})$, so $T(x) = \Theta(x^2)$.
:::

::: solution exr:dac-gauss-split
With $\omega^n = 1$, $\omega^{jk} = \omega^{j_1 k_2} \omega_1^{j_1 k_1} \omega_2^{j_2 k_2}$, where $\omega_1 = \omega^{r_2}$ and $\omega_2 = \omega^{r_1}$ are primitive roots of the orders $r_1$ and $r_2$. So
$$
y_{k_2 + r_2 k_1} = \sum_{j_1 < r_1} \omega_1^{j_1 k_1} \Bigl( \omega^{j_1 k_2} \sum_{j_2 < r_2} a_{j_1 + r_1 j_2} \omega_2^{j_2 k_2} \Bigr) .
$$
The inner sums are $r_1$ transforms of length $r_2$, the factors $\omega^{j_1 k_2}$ are $n$ products, and the outer sums are $r_2$ transforms of length $r_1$. By the definitions this makes $r_1 r_2^2 + n + r_2 r_1^2 = n(r_1 + r_2 + 1)$ multiplications. For $n = 12 = 3 \cdot 4$ that is 96, against 144.
:::

::: solution exr:dac-binary-carry
$(x_0 + x_1)(y_0 + y_1) = \alpha\beta 2^{2h} + (\alpha v + \beta u) 2^h + uv$, where $y_0 + y_1 = \beta 2^h + v$. The product $uv$ is one product of numbers of $h$ bits. The terms $\alpha v$ and $\beta u$ are 0 or a copy, and the shifts and the additions take $O(h)$ bit operations. The middle term $z_1 - z_0 - z_2 = x_0 y_1 + x_1 y_0$ is not negative, so the subtractions stay in the natural numbers. So $T(n) = 3T(n/2) + O(n)$ bit operations for $n = 2^k$, and $T(n) = O(n^{\log_2 3})$ by @thm:master-theorem. Other $n$ are padded to the next power of 2.
:::

::: solution exr:dac-crossover
On one core of a shared server, with $s = 32$, the school method won at 128 digits and Karatsuba's method won from 256 digits. It took about 76 microseconds against about 110 at $n = 256$, and 12 to 14 milliseconds against 24 to 26 at $n = 4096$. With $s = 1$, Karatsuba's method was still about 4 times slower at $n = 4096$. The ratio fell from about 7 at $n = 512$ to 3.8 at $n = 4096$, so by this trend $s = 1$ would win only beyond about $10^5$ digits. Each call allocates slices and makes additions, and with $s = 1$ most of the $3^k$ calls work on one or two digits, where this overhead costs far more than one product. The numbers differ between machines.
:::
