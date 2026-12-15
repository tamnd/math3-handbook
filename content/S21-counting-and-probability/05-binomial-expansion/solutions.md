---
title: Solutions
---

## Check yourself

::: answer chk:bnt-expand
1. $(a + b)^5 = a^5 + 5a^4 b + 10a^3 b^2 + 10a^2 b^3 + 5ab^4 + b^5$.
2. $baaa$, $abaa$, $aaba$ and $aaab$. There are 4, so the coefficient is 4.
3. $2^6 = 64$ products. The product $a^3 b^3$ comes from the strings with three letters b, and there are $\binom{6}{3} = 20$ of them.
4. No. $(x + 2)^2 = x^2 + 4x + 4$, and this is equal to $x^2 + 4$ only when $4x = 0$, so only for $x = 0$.
:::

::: answer chk:bnt-theorem
1. $(x + 1)^6 = x^6 + 6x^5 + 15x^4 + 20x^3 + 15x^2 + 6x + 1$.
2. $(x - 2)^3 = x^3 - 6x^2 + 12x - 8$ and $(3 + y)^4 = 81 + 108y + 54y^2 + 12y^3 + y^4$.
3. The term $a \cdot 3ab^2$ from $a(a + b)^3$ and the term $b \cdot 3a^2 b$ from $b(a + b)^3$. Together they give $6a^2 b^2$, as Pascal's rule $\binom{4}{2} = \binom{3}{2} + \binom{3}{1}$ says.
4. For $x = 1$: $(-1)^3 = -1$ and $1 - 6 + 12 - 8 = -1$. For $y = 1$: $4^4 = 256$ and $81 + 108 + 54 + 12 + 1 = 256$.
:::

::: answer chk:bnt-terms
1. The term with $x^3$ in $(x + 3)^6$ has $k = 3$: $\binom{6}{3} \cdot 3^3 = 20 \cdot 27 = 540$. The term with $x^2$ in $(1 - 2x)^7$ has $k = 2$: $\binom{7}{2}(-2)^2 = 21 \cdot 4 = 84$.
2. The fifth term has $k = 4$: $\binom{9}{4} a^5 (-b)^4 = 126a^5 b^4$.
3. The general term is $\binom{6}{k} x^{6-k} \left(\frac{2}{x}\right)^k = \binom{6}{k} 2^k x^{6 - 2k}$. There is no $x$ for $k = 3$, and the term is $20 \cdot 8 = 160$.
4. $1.01^6 \approx 1 + 6 \cdot 0.01 + 15 \cdot 0.0001 = 1.0615$. The next term is $20 \cdot 0.000001 = 0.00002$, so the fourth decimal place is right.
5. $1$, $1 \cdot \frac{8}{1} = 8$, $8 \cdot \frac{7}{2} = 28$, $28 \cdot \frac{6}{3} = 56$, $56 \cdot \frac{5}{4} = 70$, and by symmetry 56, 28, 8, 1.
:::

::: answer chk:bnt-sums
1. $2^7 = 128$, and the sum over the even $k$ is half of it, $2^6 = 64$, by @prop:bnt-alternating.
2. $1 \cdot 3 + 2 \cdot 3 + 3 \cdot 1 = 12$ and $3 \cdot 2^2 = 12$.
3. $(100 + 1)^3 = 100^3 + 3 \cdot 100^2 + 3 \cdot 100 + 1 = 1\,000\,000 + 30\,000 + 300 + 1 = 1\,030\,301$.
4. With $x = 0.1$ and $n = 20$: $1.1^{20} \ge 1 + 20 \cdot 0.1 = 3$.
:::

## Exercises

::: solution exr:bnt-expand
(a) $x^4 + 4x^3 + 6x^2 + 4x + 1$. (b) $x^4 - 8x^3 + 24x^2 - 32x + 16$. (c) $32 + 80y + 80y^2 + 40y^3 + 10y^4 + y^5$. Test: with $x = 1$ and $y = 1$ the sums are $2^4 = 16$, $(-1)^4 = 1$ and $3^5 = 243$.
:::

::: solution exr:bnt-six
Row 6 is 1, 6, 15, 20, 15, 6, 1. So $(a + b)^6 = a^6 + 6a^5 b + 15a^4 b^2 + 20a^3 b^3 + 15a^2 b^4 + 6ab^5 + b^6$, and $(a - b)^6 = a^6 - 6a^5 b + 15a^4 b^2 - 20a^3 b^3 + 15a^2 b^4 - 6ab^5 + b^6$.
:::

::: solution exr:bnt-coefficients
(a) The power of $x$ is $7 - k = 4$ for $k = 3$, so the coefficient is $\binom{7}{3} 3^3 = 35 \cdot 27 = 945$. (b) $\binom{6}{2}(-2)^2 = 15 \cdot 4 = 60$.
:::

::: solution exr:bnt-third
The third term has $k = 2$: $\binom{10}{2} x^8 (-2)^2 = 45 \cdot 4x^8 = 180x^8$.
:::

::: solution exr:bnt-estimate-two
$1.01^8 \approx 1 + 8 \cdot 0.01 + 28 \cdot 0.0001 + 56 \cdot 0.000001 = 1.082856$, so $1.01^8 \approx 1.0829$. Next, $0.98^5 = (1 - 0.02)^5 \approx 1 - 5 \cdot 0.02 + 10 \cdot 0.0004 - 10 \cdot 0.000008 = 0.90392$, so $0.98^5 \approx 0.9039$. A calculator gives $1.0828567\dots$ and $0.9039208\dots$.
:::

::: solution exr:bnt-hundred-one
$101^4 = (100 + 1)^4 = 100^4 + 4 \cdot 100^3 + 6 \cdot 100^2 + 4 \cdot 100 + 1 = 104\,060\,401$. Also $1001^3 = 1000^3 + 3 \cdot 1000^2 + 3 \cdot 1000 + 1 = 1\,003\,003\,001$.
:::

::: solution exr:bnt-no-x
(a) The general term is $\binom{8}{k} x^{8-k} x^{-k} = \binom{8}{k} x^{8 - 2k}$. There is no $x$ for $k = 4$, and the term is $\binom{8}{4} = 70$. (b) The general term is $\binom{6}{k} (2x)^{6-k} (-x^{-2})^k = (-1)^k \binom{6}{k} 2^{6-k} x^{6 - 3k}$. There is no $x$ for $k = 2$, and the term is $15 \cdot 16 = 240$.
:::

::: solution exr:bnt-plus-minus
In $(a - b)^4$ the terms with $b$ and $b^3$ change sign, so they cancel in the sum: $(a + b)^4 + (a - b)^4 = 2a^4 + 12a^2 b^2 + 2b^4$. With $a = \sqrt{2}$ and $b = 1$: $2 \cdot 4 + 12 \cdot 2 + 2 = 34$.
:::

::: solution exr:bnt-find-n
(a) $\binom{n}{2} = \frac{n(n - 1)}{2} = 45$ gives $n(n - 1) = 90 = 10 \cdot 9$, so $n = 10$. (b) The coefficient of $x$ is $\binom{n}{1} \cdot 2 = 2n = 24$, so $n = 12$. The coefficient of $x^2$ is $\binom{12}{2} \cdot 4 = 66 \cdot 4 = 264$.
:::

::: solution exr:bnt-middle
There are 11 terms, and the middle one is the sixth, with $k = 5$: $\binom{10}{5} x^5 \left(-\frac{1}{x}\right)^5 = -252$.
:::

::: solution exr:bnt-largest
By @prop:bnt-rise with $n = 15$, which is odd, the two middle coefficients $\binom{15}{7}$ and $\binom{15}{8}$ are the largest. Their value is $\binom{15}{7} = \frac{15 \cdot 14 \cdot 13 \cdot 12 \cdot 11 \cdot 10 \cdot 9}{7!} = 6435$.
:::

::: solution exr:bnt-three
Put $a = 1$ and $b = 2$ in the binomial theorem: $3^n = (1 + 2)^n = \sum_{k=0}^{n} \binom{n}{k} 2^k$. For the count: each student gets one of 3 badges, so there are $3^n$ ways. Count them again by the set of students with a red or a blue badge. If this set has $k$ students, there are $\binom{n}{k}$ ways to choose it, and then $2^k$ ways to give each of them red or blue. The other students get white. Adding over $k$ gives the left side.
:::

::: solution exr:bnt-odd-committee
By @prop:bnt-alternating, half of the $2^{10}$ subsets have an odd number of elements, so there are $2^9 = 512$ committees.
:::

::: hint exr:bnt-two-chairs
Count the ways to form a committee and to name a chair and a secretary, two different members of the committee.
:::

::: solution exr:bnt-two-chairs
A club has $n$ members. Count the ways to choose a committee with a chair and a secretary, who are two different members of the committee. A committee with $k$ members has $k$ choices of a chair and then $k - 1$ choices of a secretary, so the count is $\sum_{k=2}^{n} k(k - 1) \binom{n}{k}$. In the other order: choose the chair in $n$ ways and the secretary in $n - 1$ ways, and then each of the other $n - 2$ members joins or not, in $2^{n-2}$ ways. So the count is also $n(n - 1) 2^{n-2}$.
:::

::: hint exr:bnt-thousand
All terms of $(1 + 0.01)^{1000}$ are positive. Add the first six of them.
:::

::: solution exr:bnt-thousand
Yes. All the terms of $(1 + 0.01)^{1000}$ are positive, so $1.01^{1000}$ is greater than the sum of its first six terms:
$$ 1 + 1000 \cdot 0.01 + \binom{1000}{2} 0.01^2 + \binom{1000}{3} 0.01^3 + \binom{1000}{4} 0.01^4 + \binom{1000}{5} 0.01^5. $$
The terms are $1$, $10$, $49.95$, about $166.2$, about $414.2$ and about $825.0$. Their sum is more than 1400. In fact $1.01^{1000} \approx 20\,959$.
:::

::: hint exr:bnt-divisible
Write $6 = 5 + 1$ and $9 = 8 + 1$.
:::

::: solution exr:bnt-divisible
$6^n = (1 + 5)^n = 1 + \binom{n}{1} 5 + \binom{n}{2} 5^2 + \dots + 5^n$. So $6^n - 1$ is a sum of terms that each contain the factor 5, and it is divisible by 5. In the same way $9^n - 1 = \binom{n}{1} 8 + \binom{n}{2} 8^2 + \dots + 8^n$ is divisible by 8.
:::

::: hint exr:bnt-last-digits
Write $11 = 10 + 1$ and $9 = 10 - 1$. Which terms are multiples of 100?
:::

::: solution exr:bnt-last-digits
$11^{10} = (1 + 10)^{10} = 1 + 10 \cdot 10 + \binom{10}{2} 10^2 + \dots$, and all terms from the third on are multiples of 100. So $11^{10}$ is $1 + 100$ plus a multiple of 100, and its last two digits are 01. Next, $9^{10} = (-1 + 10)^{10} = 1 - 10 \cdot 10 + \binom{10}{2} 10^2 - \dots$, which is 1 plus a multiple of 100. So its last two digits are also 01. A calculator confirms: $11^{10} = 25\,937\,424\,601$ and $9^{10} = 3\,486\,784\,401$.
:::

::: hint exr:bnt-vandermonde
A term with $x^r$ on the left comes from $x^k$ in the first bracket and $x^{r-k}$ in the second. For the last part, use $m = n = r$ and the symmetry of the binomial coefficients.
:::

::: solution exr:bnt-vandermonde
By @cor:bnt-special, $(1 + x)^m (1 + x)^n = \left(\sum_{k} \binom{m}{k} x^k\right) \left(\sum_{j} \binom{n}{j} x^j\right)$. A product $x^k \cdot x^j$ is $x^r$ when $j = r - k$, so the coefficient of $x^r$ on the left is $\sum_{k=0}^{r} \binom{m}{k} \binom{n}{r - k}$. On the right it is $\binom{m + n}{r}$. Two polynomials that are equal for all $x$ have the same coefficients, so the two numbers are equal.

For the count, choose $r$ people from $m$ women and $n$ men. There are $\binom{m + n}{r}$ ways. Sort the committees by the number $k$ of women: there are $\binom{m}{k}$ ways to choose the women and $\binom{n}{r - k}$ ways to choose the men. Adding over $k$ gives the left side.

With $m = n = r$ and $\binom{n}{n - k} = \binom{n}{k}$, the formula becomes $\sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$.
:::

::: hint exr:bnt-root-three
Expand both powers. What happens to the terms with an odd power of $\sqrt{3}$?
:::

::: solution exr:bnt-root-three
By the binomial theorem, $\left(2 + \sqrt{3}\right)^n = \sum_k \binom{n}{k} 2^{n-k} \sqrt{3}^{\,k}$ and $\left(2 - \sqrt{3}\right)^n = \sum_k \binom{n}{k} 2^{n-k} \left(-\sqrt{3}\right)^k$. In the sum of the two, the terms with an odd $k$ cancel, and the terms with an even $k$ appear twice. For an even $k$, $\sqrt{3}^{\,k} = 3^{k/2}$ is a whole number. So the sum is 2 times a whole number, which is an even whole number $S_n$.

Since $0 < 2 - \sqrt{3} < 1$, the number $\left(2 - \sqrt{3}\right)^n$ is between 0 and 1, and it gets small fast. So $\left(2 + \sqrt{3}\right)^n = S_n - \left(2 - \sqrt{3}\right)^n$ is a little less than the whole number $S_n$. For $n = 5$, the terms with $k = 0, 2, 4$ give $S_5 = 2\left(32 + 10 \cdot 8 \cdot 3 + 5 \cdot 2 \cdot 9\right) = 2 \cdot 362 = 724$. So $\left(2 + \sqrt{3}\right)^5 \approx 723.9986$, a little less than 724.
:::
