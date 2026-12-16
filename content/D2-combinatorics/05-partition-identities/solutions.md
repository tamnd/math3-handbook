---
title: Solutions
---

## Check yourself

::: answer chk:ptid-generating-functions
1. Since $\lambda_3 = 3 \ge 3$ and $\lambda_4 = 3 < 4$, the Durfee square has side 3. To its right are $6 - 3$ and $4 - 3$ cells, the partition $3 + 1$. Below it are the parts $3 + 1$.
2. The term $d = 1$ is $q/(1 - q)^2$, with the coefficient 5 at $q^5$. The term $d = 2$ is $q^4/(q)_2^2$, and $1/(q)_2^2 = 1 + 2q + \dots$ gives 2. The sum is $7 = p(5)$.
3. The parts are $1, 4, 7, \dots$, so the series is $\prod_{n \ge 0} 1/(1 - q^{3n+1}) = 1/(q; q^3)_\infty$.
:::

::: answer chk:ptid-bijections
1. The part 3 occurs $4 = 2^2$ times and becomes 12, so $G_2$ gives $12 + 1$. The part 2 occurs $4 = 1 + 1 \cdot 3$ times, so $G_3$ gives $6 + 2$.
2. Here $\ell = 3$, $m_1 = 1$ and $\ell_3 = 3$, so $d_1 = 4$ and $d_2 = 3$. The rest is $1 + 1$, which gives $d_3 = 2$. The image $4 + 3 + 2$ has one run, and $3 + 3 + 3$ has one different part.
3. Here $S(\lambda^-) = 3$, so $\lambda^- = 1 + 1 + 1$ has 3 parts. Then $m_1 = 4 - 3 = 1$, and $\lambda$ has $5 - 4 - 1 = 0$ parts 1. So $\lambda = 3 + 3 + 3 + 3$.
:::

::: answer chk:ptid-pentagonal
1. With the signs: $0 (+)$, $1, 2 (-)$, $5, 7 (+)$, $12, 15 (-)$, $22, 26 (+)$, $35, 40 (-)$.
2. For $9 + 8 + 7 + 2$, $s = 2 \le t = 3$, so move A gives $10 + 9 + 7$. There $s = 7 > t = 2$, and move B gives $9 + 8 + 7 + 2$ back.
3. $22 = 4 \cdot 11/2$ with $k = 4$, so the fixed point is $7 + 6 + 5 + 4$, with the sign $(-1)^4 = +1$.
:::

::: answer chk:ptid-recurrence
1. $p(13) = p(12) + p(11) - p(8) - p(6) + p(1) = 77 + 56 - 22 - 11 + 1 = 101$.
2. The positive generalized pentagonal numbers up to 100 are $k(3k \mp 1)/2$ for $k = 1, \dots, 8$, the last being $100 = 8 \cdot 25/2$. So there are 16 terms.
3. $\sigma(13) = \sigma(12) + \sigma(11) - \sigma(8) - \sigma(6) + \sigma(1) = 28 + 12 - 15 - 12 + 1 = 14 = 1 + 13$.
:::

::: answer chk:ptid-triple-product
1. Here $a = 2$, $b = 1$ and $k = 1$. Then $\alpha = (3 - 2, 1 - 1) = (1)$ and $\beta = (0)$. The rectangle is one row of 2 cells, and $\alpha' = (1)$ goes below: $\lambda = 2 + 1$. The weight is $4 = 3 + 1 \cdot 2/2$.
2. $f(1) = 2$, $f(2) = -1$ and $f(3) = -3$, so $b = 2$ and $a = 1$. Then $\beta = (2, 0)$, $B = \{3, 0\}$, and $\alpha$ is empty, $A = \{1\}$. Check: $1 + 3 + 0 = 4 = |\lambda| + 0$.
3. $(q; q)_\infty / (-q; q)_\infty = 1 - 2q + 2q^4 + \dots$, with zero coefficients at $q^2$ and $q^3$, as @eq:ptid-gauss says.
:::

::: answer chk:ptid-rogers-ramanujan
1. Parts that differ by at least 2: $10$, $9 + 1$, $8 + 2$, $7 + 3$, $6 + 4$, $6 + 3 + 1$. Parts in $\{1, 4, 6, 9\}$: $9 + 1$, $6 + 4$, $6 + 1 + 1 + 1 + 1$, $4 + 4 + 1 + 1$, $4$ with six parts 1, and ten parts 1. Six of each.
2. Parts at least 2 that differ by at least 2: $10$, $8 + 2$, $7 + 3$, $6 + 4$. Parts in $\{2, 3, 7, 8\}$: $8 + 2$, $7 + 3$, $3 + 3 + 2 + 2$, $2 + 2 + 2 + 2 + 2$. Four of each.
3. The term $k = 1$ gives 1, the term $k = 2$ gives the 3 partitions of 5 into parts at most 2, and the term $k = 3$ gives 1. The sum is 5.
:::

## Exercises

::: solution exr:ptid-partitions-of-seven
1. Distinct parts: $7$, $6 + 1$, $5 + 2$, $4 + 3$, $4 + 2 + 1$. Odd parts: $7$, $5 + 1 + 1$, $3 + 3 + 1$, $3 + 1 + 1 + 1 + 1$, and seven parts 1.
2. $G_2$ sends them to $7$, $5 + 2$, $6 + 1$, $4 + 3$, $4 + 2 + 1$. Sylvester's map sends them to $4 + 3$, $5 + 2$, $4 + 2 + 1$, $6 + 1$, $7$. They agree on $5 + 1 + 1$.
3. The images $4 + 3$, $5 + 2$, $4 + 2 + 1$, $6 + 1$, $7$ have $1, 2, 2, 2, 1$ runs, and the partitions have $1, 2, 2, 2, 1$ different parts.
:::

::: solution exr:ptid-small-numbers
1. $p(0), \dots, p(15) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77, 101, 135, 176$.
2. `Numbers(15)` gives the same list.
3. The value $p(m)$ has one term for each positive generalized pentagonal number up to $m$. For $m = 1, \dots, 15$ these numbers of terms are $1, 2, 2, 2, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 6$, with the sum 54. So part 1 needs $54 - 15 = 39$ additions and subtractions. @alg:partition-numbers makes $15 + 14 + \dots + 1 = 120$ additions.
:::

::: solution exr:ptid-durfee-small
1. The sides are 2, 4, 1 and 2.
2. The partitions with $d = 2$ are a square of 4 cells, a partition $\alpha$ with at most 2 parts and a partition $\beta$ with parts at most 2, with $|\alpha| + |\beta| = 5$. A number $m$ has $\lfloor m/2 \rfloor + 1$ partitions of each kind, so the count is $\sum_{m=0}^{5} c_m c_{5-m}$ with $c = 1, 1, 2, 2, 3, 3$, which is $3 + 3 + 4 + 4 + 3 + 3 = 20$.
:::

::: solution exr:ptid-at-most-k
1. By conjugation, count the partitions with parts at most 2. Such a partition is fixed by its number $j$ of parts 2, with $0 \le j \le \lfloor n/2 \rfloor$.
2. $p_{\le 3}(0), \dots, p_{\le 3}(12) = 1, 1, 2, 3, 4, 5, 7, 8, 10, 12, 14, 16, 19$.
3. The values $(n + 3)^2/12$ are $0.75, 1.33, 2.08, 3, 4.08, 5.33, 6.75, 8.33, 10.08, 12, 14.08, 16.33, 18.75$, and the nearest integers are the values of part 2.
:::

::: solution exr:ptid-twice
1. This is @prop:ptid-k-regular with $k = 3$.
2. No part occurs more than twice: $6$, $5 + 1$, $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$, $2 + 2 + 1 + 1$. No part divisible by 3: $5 + 1$, $4 + 2$, $4 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$, and six parts 1. The map $G_3$ fixes the first, second, third and fifth, and sends $2 + 2 + 2 \mapsto 6$, $2 + 1 + 1 + 1 + 1 \mapsto 3 + 2 + 1$ and six parts 1 to $3 + 3$.
3. $\prod_{j \ge 1} (1 + q^j + q^{2j}) = (q^3; q^3)_\infty / (q; q)_\infty$.
:::

::: solution exr:ptid-franklin-twelve
1. $12$, $11 + 1$, $10 + 2$, $9 + 3$, $9 + 2 + 1$, $8 + 4$, $8 + 3 + 1$, $7 + 5$, $7 + 4 + 1$, $7 + 3 + 2$, $6 + 5 + 1$, $6 + 4 + 2$, $6 + 3 + 2 + 1$, $5 + 4 + 3$, $5 + 4 + 2 + 1$.
2. The pairs are $12 \leftrightarrow 11 + 1$, $10 + 2 \leftrightarrow 9 + 2 + 1$, $9 + 3 \leftrightarrow 8 + 3 + 1$, $8 + 4 \leftrightarrow 7 + 4 + 1$, $7 + 5 \leftrightarrow 6 + 5 + 1$, $7 + 3 + 2 \leftrightarrow 6 + 3 + 2 + 1$ and $6 + 4 + 2 \leftrightarrow 5 + 4 + 2 + 1$. The fixed point is $5 + 4 + 3$.
3. The fixed point has 3 parts and the sign $-1$. Since $12 = 3 \cdot 8/2$ with $k = 3$, the coefficient of $q^{12}$ is $(-1)^3 = -1$.
:::

::: solution exr:ptid-sigma-small
1. Write $[n]$ for a term $\sigma(0)$, which is read as $n$. Then $\sigma(1) = [1] = 1$, $\sigma(2) = \sigma(1) + [2] = 3$, $\sigma(3) = 3 + 1 = 4$, $\sigma(4) = 4 + 3 = 7$, $\sigma(5) = 7 + 4 - [5] = 6$, $\sigma(6) = 6 + 7 - 1 = 12$, $\sigma(7) = 12 + 6 - 3 - [7] = 8$, $\sigma(8) = 8 + 12 - 4 - 1 = 15$, $\sigma(9) = 15 + 8 - 7 - 3 = 13$, $\sigma(10) = 13 + 15 - 6 - 4 = 18$.
2. For example, the divisors of 10 are $1, 2, 5, 10$, with the sum 18.
3. The program follows @alg:ptid-euler-recurrence with $\sigma$ in place of $p$. A term with $g = m$ adds $\pm m$.
:::

::: solution exr:ptid-pentagonal-dots
1. For $n = k(3k - 1)/2$, $24n + 1 = 36k^2 - 12k + 1 = (6k - 1)^2$. Conversely, if $24n + 1 = m^2$, then $m$ is prime to 6, so $m \equiv \pm 1 \pmod 6$. Write $m = 6k - 1$ or $m = -(6k - 1)$ with $k$ an integer, and solve for $n$.
2. $24 \cdot 70 + 1 = 41^2$ with $41 = 6 \cdot 7 - 1$, so $70$ has $k = 7$. $24 \cdot 80 + 1 = 1921$ is not a square. $24 \cdot 100 + 1 = 49^2$ with $-49 = 6 \cdot (-8) - 1$, so $100$ has $k = -8$.
3. The pentagon with index $k$ shares two sides with the one before. Its three new sides have $k$ dots each, with two corners shared, so it adds $3k - 2$ dots.
:::

::: hint exr:ptid-franklin-full
1. The $t$ largest parts form a run, and the next part is at least 2 below the end of the run. So they stay distinct when each loses one cell. If $t < r$, the base $s$ does not change and $t < s$. If $t = r$, the base becomes $s - 1$, and $t < s - 1$ because the case $s = t + 1$ is excluded. The $t$ shortened parts still form a run, so the slope is at least $t$.
2. The base of $\mu$ is $t$, its slope is at least $t$, and $\mu$ has $r + 1 > t$ parts. So move A applies. It removes the part $t$ and adds 1 to each of the $t$ largest parts.
3. Combine with the proof of the case of move A in the text, and then repeat the proof of @thm:ptid-pentagonal.
:::

::: hint exr:ptid-gauss
1. Follow the proof of @cor:ptid-gauss-identities, and justify the substitutions as in the proof of @thm:ptid-triple-product.
2. Write the product as $(q; q)_\infty (q; q^2)_\infty$. The coefficient of $q^n$ counts the pairs $(\lambda, \mu)$ with $\lambda$ in distinct parts, $\mu$ in distinct odd parts and $|\lambda| + |\mu| = n$, with the sign $(-1)^{\ell(\lambda) + \ell(\mu)}$.
3. The left side is $2 \prod (1 - q^{2n})(1 + q^{2n})^2$, since the factor $1 + q^0$ is 2. The right side is $2 \sum_{k \ge 0} q^{k(k+1)}$. Then use $(q^2; q^2)_\infty (-q^2; q^2)_\infty = (q^4; q^4)_\infty$ and $(-q^2; q^2)_\infty = 1/(q^2; q^4)_\infty$.
:::

::: hint exr:ptid-sylvester-bijection
1. If $r = 1$, take $d_1$ parts 1. Otherwise build $\lambda^-$ from $(d_3, \dots, d_r)$, with $\ell^-$ parts, and put $m_1 = d_2 - \ell^-$ and $d_1 - d_2 - 1$ parts 1. Show that $m_1 \ge 1$ and that $2m_1 + 1 \ge \lambda^-_1 + 2$, by $d_2 - d_3 \ge 1$.
2. Part 1 gives the inverse of $S$, so $S$ is a bijection without any count.
3. By @thm:ptid-sylvester, these are the partitions with one different part, the partitions $j$ times $2m + 1$.
:::

::: hint exr:ptid-self-conjugate
1. The pieces to the right of the square and below it are conjugate. The right piece is any partition with at most $d$ parts, and the two pieces together have twice its size.
2. Peeling the symmetric hooks gives distinct odd parts. The series of the partitions into distinct odd parts is $\prod_{j \ge 1} (1 + q^{2j - 1})$.
3. The counts for $n = 0, \dots, 12$ are $1, 1, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3$.
:::

::: hint exr:ptid-durfee-rectangle
1. The cells to the right of the rectangle form a partition with at most $b$ parts, and the cells below it have parts at most $b + k$.
2. Wright's $b$ satisfies $\lambda_b \ge b + k$ and $\lambda_{b+1} < b + 1 + k$, which says that the rectangle with $b$ rows fits and the one with $b + 1$ rows does not.
3. Both sides give $1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42$.
:::

::: hint exr:ptid-no-part-one
1. Remove the factor $1 - q$ from $(q; q)_\infty$.
2. Multiply @eq:ptid-pentagonal by $1/(1 - q) = 1 + q + q^2 + \dots$, so $c_n$ is the sum of the signs of the generalized pentagonal numbers up to $n$. The signs come in pairs $+, -, -, +, +, \dots$.
3. Move B adds the part $t$, which is 1 exactly when $t = 1$. So these are the partitions with $s > t = 1$, that is, with $\lambda_1 - \lambda_2 \ge 2$ or one part, except the fixed point $2$.
:::

::: hint exr:ptid-wright-proof
1. Use that $f(r) = \lambda_r - r$ decreases strictly, as in the proof of @lem:ptid-wright.
2. For $k = 0$ the rectangle is the Durfee square. The row $i \le d$ has $d + \beta_i$ cells, so $d + \beta_i - i = B_i$ cells lie to the right of $(i, i)$. The same holds for columns with $\alpha$.
3. The factor $1 + x^{-1} q^0$ vanishes, and on the right the terms $k$ and $-1 - k$ cancel.
:::

::: hint exr:ptid-sudler
1. The factors give two sets $A$ and $B$ of odd positive numbers, with the weight $x^{|A| - |B|} q^{\Sigma A + \Sigma B}$.
2. Map $A$ to $\{(a + 1)/2\}$ and $B$ to $\{(b - 1)/2\}$, apply @lem:ptid-wright, and double the parts of the result.
3. See [@sudler1966].
:::

::: hint exr:ptid-rogers
1. $F(x) - F(xq) = \sum_{k \ge 1} x^k q^{k^2} (1 - q^k)/(q)_k$, and $(1 - q^k)/(q)_k = 1/(q)_{k-1}$. Put $k = j + 1$.
2. Put $x = 1$. The series $q F(q^2)$ counts the partitions whose parts differ by at least 2 and that contain the part 1. Remove the part 1, and the rest has parts at least 3 that differ by at least 2.
3. At $n = 500$ the counts are $11484904926075$ and $7147613403419$, and the largest number in the computation is below $2^{63}$, so 64 bits suffice.
:::

::: hint exr:ptid-macmahon-mod-six
1. The factor for the part $j$ is $1 + q^{2j} + q^{3j} + \dots = (1 - q^j + q^{2j})/(1 - q^j)$, and $1 - q^j + q^{2j} = (1 + q^{3j})/(1 + q^j)$. Simplify the product with $(q; q)_\infty (-q; q)_\infty = (q^2; q^2)_\infty$ and $(-q^3; q^3)_\infty = (q^6; q^6)_\infty / (q^3; q^3)_\infty$.
2. The counts for $n = 0, \dots, 12$ are $1, 0, 1, 1, 2, 1, 4, 2, 6, 5, 9, 7, 16$.
3. See [@pak2006].
:::
