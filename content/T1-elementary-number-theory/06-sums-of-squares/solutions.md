---
title: Solutions
---

## Check yourself

::: answer chk:sqs-two-primes
1. $29 = 5^2 + 2^2$, $37 = 6^2 + 1^2$ and $41 = 5^2 + 4^2$.
2. $x = 1$ and $y = 4$ work, since $4 \cdot 1 = 4$. Then $1^2 + 4^2 = 17$.
3. Thue's lemma still holds, but no $a$ has $a^2 \equiv -1 \pmod p$, so nothing forces $p \mid x^2 + y^2$.
:::

::: answer chk:sqs-two-all
1. With $13 = 3^2 + 2^2$ and $17 = 4^2 + 1^2$, the identity gives $(12 - 2)^2 + (3 + 8)^2 = 10^2 + 11^2$ and $(12 + 2)^2 + (3 - 8)^2 = 14^2 + 5^2$.
2. $90 = 2 \cdot 3^2 \cdot 5 = 9^2 + 3^2$ is one. $91 = 7 \cdot 13$ and $92 = 2^2 \cdot 23$ are not, since 7 and 23 appear to the first power.
3. $50 = 2 \cdot 5^2$, so $r_2(50) = 4 \cdot 3 = 12$. The pairs are $(7, 1)$, with 8 signed and ordered forms, and $(5, 5)$, with 4.
:::

::: answer chk:sqs-gaussian
1. $N(3 + 4i) = 25$, and $3 + 4i = (2 + i)^2$, where $2 + i$ has prime norm 5.
2. $2 = -i (1 + i)^2$ and $13 = (3 + 2i)(3 - 2i)$ are not Gaussian primes. 3 and 7 are, since they are $\equiv 3 \pmod 4$.
3. $(7 + 5i)/(2 + i) = (19 + 3i)/5 = 3.8 + 0.6i$, so $\kappa = 4 + i$, and $\rho = 7 + 5i - (4 + i)(2 + i) = -i$, of norm $1 \leq 5/2$.
:::

::: answer chk:sqs-four
1. $15 = 3^2 + 2^2 + 1^2 + 1^2$, $23 = 3^2 + 3^2 + 2^2 + 1^2$ and $30 = 5^2 + 2^2 + 1^2 + 0^2$.
2. $x = 1$, $y = 3$ give $1 + 9 + 1 = 11$.
3. $r_4(3) = 8(1 + 3) = 32$. The quadruples are $(\pm 1, \pm 1, \pm 1, 0)$ with the 0 in one of four places, and $4 \cdot 8 = 32$.
:::

## Exercises

::: solution exr:sqs-write
$97 = 9^2 + 4^2$, $221 = 14^2 + 5^2 = 11^2 + 10^2$ and $1000 = 30^2 + 10^2 = 26^2 + 18^2$. For four squares, $31 = 5^2 + 2^2 + 1^2 + 1^2$ and $60 = 7^2 + 3^2 + 1^2 + 1^2$.
:::

::: solution exr:sqs-criterion
$98 = 2 \cdot 7^2 = 7^2 + 7^2$ is one. $99 = 3^2 \cdot 11$ is not, since $11 \equiv 3$ appears once. $125 = 5^3 = 11^2 + 2^2 = 10^2 + 5^2$ is one. $147 = 3 \cdot 7^2$ and $1001 = 7 \cdot 11 \cdot 13$ are not.
:::

::: solution exr:sqs-factor
$2 = -i (1 + i)^2$, $5 = (2 + i)(2 - i)$, $13 = (3 + 2i)(3 - 2i)$, and $65 = (2 + i)(2 - i)(3 + 2i)(3 - 2i)$. An element of norm 65 takes one factor of norm 5 and one of norm 13. Up to units and conjugation, $(2 + i)(3 + 2i) = 4 + 7i$ and $(2 + i)(3 - 2i) = 8 - i$. So $65 = 7^2 + 4^2 = 8^2 + 1^2$, and there is no other way.
:::

::: solution exr:sqs-r2-325
$325 = 5^2 \cdot 13$, so $r_2(325) = 4 \cdot 3 \cdot 2 = 24$. The representations are $18^2 + 1^2$, $17^2 + 6^2$ and $15^2 + 10^2$. Each has $x > y > 0$, so it gives 8 signed and ordered pairs, and $3 \cdot 8 = 24$.
:::

::: solution exr:sqs-gcd
The first division gives $5 + 12i = (3 + i)(3 + 4i) - 3i$. The second gives $3 + 4i = (-1 + i)(-3i) + i$, and then $-3i = -3 \cdot i$ with remainder 0. So the gcd is $i$, a unit, and the two numbers are coprime. This agrees with the factorizations: $3 + 2i$ and $2 + i$ have the different norms 13 and 5, so they are not associates, and the two numbers have no common Gaussian prime.
:::

::: solution exr:sqs-rational
Write $n = (a/c)^2 + (b/c)^2$ with integers $a, b$ and $c \geq 1$. Then $n c^2 = a^2 + b^2$. By @thm:sqs-two-squares, each prime $q \equiv 3 \pmod 4$ divides $a^2 + b^2$ to an even power. It divides $c^2$ to an even power too, so it divides $n$ to an even power. By the same theorem, $n$ is a sum of two squares of integers.
:::

::: solution exr:sqs-hypotenuse
Write $p = x^2 + y^2$. Then $p^2 = (x^2 - y^2)^2 + (2xy)^2$, and both terms are nonzero, since $p$ is odd and prime, so $x \neq \pm y$ and $xy \neq 0$. For $13 = 3^2 + 2^2$ the triangle is $5, 12, 13$. For $29 = 5^2 + 2^2$ it is $21, 20, 29$. For 7, a triangle would give $49 = a^2 + b^2$ with $a, b > 0$. By @lem:sqs-divides-both, $7 \mid a$ and $7 \mid b$, so one of them is 0. So there is none.
:::

::: solution exr:sqs-uniqueness
For $p = 2$ the claim is clear, so let $p$ be odd. First proof: $a + bi$ and $c + di$ have prime norm $p$, so they are Gaussian primes. From $(a + bi)(a - bi) = (c + di)(c - di)$ and unique factorization, $c + di$ is a unit times $a + bi$ or $a - bi$. Multiplying by $\pm 1$ and $\pm i$ only changes signs and swaps the two parts, so $\{c^2, d^2\} = \{a^2, b^2\}$.

Second proof: modulo $p$ we have $b^2 \equiv -a^2$ and $d^2 \equiv -c^2$, so $(ac + bd)(ac - bd) = a^2 c^2 - b^2 d^2 \equiv a^2 c^2 - a^2 c^2 = 0$. By the identity of @prop:sqs-brahmagupta, $p^2 = (ac + bd)^2 + (ad - bc)^2 = (ac - bd)^2 + (ad + bc)^2$. Suppose $p \mid ac + bd$. Since $|ac + bd| \leq p$, either $ac + bd = \pm p$ and $ad = bc$, or $ac + bd = 0$. The vectors $(a, b)$ and $(c, d)$ have the same length, so in the first case $(c, d) = \pm (a, b)$, and in the second $(c, d) = \pm (-b, a)$. The case $p \mid ac - bd$ is the same with $d$ replaced by $-d$. So $p$ has the 8 representations $(\pm a, \pm b)$ and $(\pm b, \pm a)$, and no others; they are distinct since $a \neq \pm b$ and $ab \neq 0$.
:::

::: solution exr:sqs-x2-2y2
If $p = x^2 + 2y^2$ is odd, then $x$ is odd and $x^2 \equiv 1 \pmod 8$, while $2y^2$ is $0$ or $2$ modulo 8. So $p \equiv 1$ or $3 \pmod 8$. Conversely, for these $p$ the supplementary laws give $\left(\frac{-2}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{2}{p}\right) = 1$. Choose $a$ with $a^2 \equiv -2$, and apply Thue's lemma: $ax \equiv y$ with $0 < |x|, |y| < \sqrt p$. Then $y^2 + 2x^2 \equiv (a^2 + 2) x^2 \equiv 0 \pmod p$ and $0 < y^2 + 2x^2 < 3p$. If it equals $p$, we are done. If it equals $2p$, then $y$ is even, $y = 2y'$, and $p = x^2 + 2y'^2$.
:::

::: solution exr:sqs-sqrt-minus-5
The norm is multiplicative, as for $\mathbb{Z}[i]$. The norms are $N(2) = 4$, $N(3) = 9$ and $N(1 \pm \sqrt{-5}) = 6$. A divisor that is not $\pm 1$ and not $\pm$ the number itself would have norm 2 or 3. But $a^2 + 5b^2 = 2$ or $3$ has no solution, since $b = 0$ is forced and 2, 3 are not squares. The number 2 is not $\pm (1 \pm \sqrt{-5})$, so the two factorizations of 6 are different. Division with remainder fails: for $\alpha = 1 + \sqrt{-5}$ and $\beta = 2$, the four nearest candidates $\kappa = 0, 1, \sqrt{-5}, 1 + \sqrt{-5}$ all give a remainder of norm 6, more than $N(2) = 4$. The rectangle of side 1 and $\sqrt 5$ is too long for the rounding step.
:::

::: solution exr:sqs-descent
We prove more: for each $k \geq 1$, a solution of $x^2 + y^2 + z^2 = 2^k xyz$ has $x, y, z$ all even. The right side is even, so an even number of $x, y, z$ are odd. If two are odd, the left side is $2 \pmod 4$, while the right side is divisible by $2^{k+1} \geq 4$, since the third number is even. So all three are even, and $(x/2, y/2, z/2)$ solves the equation with $2^{k+1}$. By induction, $2^m$ divides $x, y, z$ for every $m$, so $x = y = z = 0$.
:::

::: solution exr:sqs-zagier
Write $s' = \iota(s) = (x', y', z')$. In the first case, $x' = x + 2z > 2z = 2y'$, so $s'$ is in the third case. In the third case, $x' = x - 2y < x - 2y + z = y' - z'$, so $s'$ is in the first case. In the second case, $x' = 2y - x < 2y = 2y'$ and $y' - z' = 2y - x - z < x'$, so $s'$ is in the second case. Now apply the formulas twice. From the first case, $\iota(s') = (x' - 2y', x' - y' + z', y') = (x, y, z)$. From the third, $\iota(s') = (x' + 2z', z', y' - x' - z') = (x, y, z)$. From the second, $\iota(s') = (2y - (2y - x), y, (2y - x) - y + (x - y + z)) = (x, y, z)$.

For $p = 29$, $S = \{(1, 1, 7), (1, 7, 1), (3, 1, 5), (3, 5, 1), (5, 1, 1)\}$. The swap fixes $(5, 1, 1)$, and $29 = 5^2 + 2^2$.
:::

::: solution exr:sqs-liouville
Since $(a + b)^4 + (a - b)^4 = 2a^4 + 12 a^2 b^2 + 2b^4$, the right side is $6 \sum a_i^4 + 12 \sum_{i < j} a_i^2 a_j^2$, because each $a_i$ lies in three pairs. This is $6 (\sum a_i^2)^2$. So if $m$ is a sum of four squares, then $6m^2$ is a sum of 12 fourth powers. Now write $n = 6N + r$ with $0 \leq r \leq 5$ and $N = m_1^2 + m_2^2 + m_3^2 + m_4^2$ by @thm:sqs-four-squares. Each $m_i$ is again a sum of four squares, so $6N = \sum 6 m_i^2$ is a sum of 48 fourth powers, and $r$ is a sum of $r$ copies of $1^4$. In total at most 53.
:::

::: solution exr:sqs-count
Both methods find 216,341 sums of two squares up to $10^6$. The criterion needs the smallest prime factor of each $n$, from a sieve, and then the exponents of the primes $\equiv 3 \pmod 4$. The test `TestCount` of the package `squares` does the first count. Since $10^6 / \sqrt{\log 10^6} \approx 269{,}040$, the ratio is about $0.80$. So the sums of two squares thin out a little faster than $x$, by about the factor $1/\sqrt{\log x}$.
:::
