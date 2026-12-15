---
title: Solutions
---

::: answer chk:gcl-common-divisors
1. The common divisors of 24 and 36 are 1, 2, 3, 4, 6 and 12. So $\gcd(24, 36) = 12$.
2. 14 and 25 are coprime: their only common divisor is 1. 14 and 21 are not, because 7 divides both.
3. $\tfrac{24}{36} = \tfrac{2}{3}$, dividing by 12. $\tfrac{45}{60} = \tfrac{3}{4}$, dividing by 15.
4. $\gcd(20, 30) = 10$, so the largest tile has side 10.
:::

::: answer chk:gcl-common-multiples
1. 24, 48 and 72. So $\operatorname{lcm}(6, 8) = 24$.
2. $\operatorname{lcm}(9, 12) = 36$ and $\operatorname{lcm}(7, 9) = 63$.
3. $\operatorname{lcm}(8, 12) = 24$, so $\tfrac{3}{8} + \tfrac{5}{12} = \tfrac{9}{24} + \tfrac{10}{24} = \tfrac{19}{24}$.
4. $\operatorname{lcm}(10, 15) = 30$, so after 30 seconds.
:::

::: answer chk:gcl-with-prime-factors
1. The gcd is $2 \times 3^2 = 18$. The lcm is $2^3 \times 3^3 \times 5 = 1080$.
2. $90 = 2 \times 3^2 \times 5$ and $84 = 2^2 \times 3 \times 7$. So $\gcd(90, 84) = 2 \times 3 = 6$ and $\operatorname{lcm}(90, 84) = 2^2 \times 3^2 \times 5 \times 7 = 1260$.
3. $\operatorname{lcm}(a, b) = 960 \div 4 = 240$.
4. A common divisor must divide both numbers, so it cannot use a prime more times than either number has it. The smaller exponent is the most that both allow.
:::

::: answer chk:gcl-euclids-method
1. $\gcd(45, 27) = \gcd(18, 27) = \gcd(18, 9) = \gcd(9, 9) = 9$.
2. $252 = 1 \times 198 + 54$, $198 = 3 \times 54 + 36$, $54 = 1 \times 36 + 18$, $36 = 2 \times 18 + 0$. So $\gcd(252, 198) = 18$.
3. $323 = 1 \times 221 + 102$, $221 = 2 \times 102 + 17$, $102 = 6 \times 17 + 0$. The gcd is 17, so they are not coprime.
4. By @prop:gcl-subtract, the pairs $a, b$ and $a - b, b$ have exactly the same common divisors. So their greatest common divisors are equal.
:::

::: solution exr:gcl-lists
1. 1, 2, 4 and 8. The gcd is 8.
2. 1 and 5. The gcd is 5.
3. Only 1. The gcd is 1.
:::

::: solution exr:gcl-coprime
1. Coprime.
2. Not coprime: 3 divides both.
3. Not coprime: $51 = 3 \times 17$.
4. Coprime: $25 = 5^2$ and $36 = 2^2 \times 3^2$ have no common prime.
:::

::: solution exr:gcl-simplify
1. $\tfrac{3}{4}$, dividing by 6.
2. $\tfrac{5}{7}$, dividing by 7.
3. $\tfrac{2}{3}$, dividing by 24.
:::

::: solution exr:gcl-multiples
1. 15.
2. 18.
3. 30.
4. 16.
:::

::: solution exr:gcl-add
1. $\operatorname{lcm}(6, 8) = 24$: $\tfrac{4}{24} + \tfrac{9}{24} = \tfrac{13}{24}$.
2. $\operatorname{lcm}(6, 10) = 30$: $\tfrac{25}{30} - \tfrac{9}{30} = \tfrac{16}{30} = \tfrac{8}{15}$.
:::

::: solution exr:gcl-primes
$\gcd(a, b) = 2^2 \times 3 \times 5 = 60$ and $\operatorname{lcm}(a, b) = 2^3 \times 3^3 \times 5^2 = 5400$. Check: $a = 600$, $b = 540$, and $60 \times 5400 = 324{,}000 = 600 \times 540$.
:::

::: solution exr:gcl-subtract
$\gcd(56, 21) = \gcd(35, 21) = \gcd(14, 21) = \gcd(14, 7) = \gcd(7, 7) = 7$.
:::

::: solution exr:gcl-tiles
$360 = 2^3 \times 3^2 \times 5$ and $504 = 2^3 \times 3^2 \times 7$, so $\gcd(360, 504) = 2^3 \times 3^2 = 72$. The largest tile has side 72 cm. There are $5 \times 7 = 35$ tiles, because $360 \div 72 = 5$ and $504 \div 72 = 7$.
:::

::: solution exr:gcl-bags
The number of bags must divide 48 and 60. The largest such number is $\gcd(48, 60) = 12$. Each bag has $48 \div 12 = 4$ pencils and $60 \div 12 = 5$ erasers.
:::

::: solution exr:gcl-gears
The marks touch again when the number of teeth that have passed is a multiple of 12 and of 18. The smallest is $\operatorname{lcm}(12, 18) = 36$ teeth. So the small gear makes $36 \div 12 = 3$ turns, and the large gear makes $36 \div 18 = 2$ turns.
:::

::: solution exr:gcl-lights
$6 = 2 \times 3$, $8 = 2^3$ and $10 = 2 \times 5$. The least common multiple takes the larger exponents: $2^3 \times 3 \times 5 = 120$. So after 120 seconds.
:::

::: solution exr:gcl-product
By @prop:gcl-product, $36 \times b = 6 \times 180 = 1080$, so $b = 1080 \div 36 = 30$. Check: $36 = 2^2 \times 3^2$ and $30 = 2 \times 3 \times 5$, so the gcd is $2 \times 3 = 6$ and the lcm is $2^2 \times 3^2 \times 5 = 180$.
:::

::: solution exr:gcl-euclid
1. $1001 = 6 \times 165 + 11$ and $165 = 15 \times 11 + 0$. So the gcd is 11.
2. $299 = 1 \times 247 + 52$, $247 = 4 \times 52 + 39$, $52 = 1 \times 39 + 13$, $39 = 3 \times 13 + 0$. So the gcd is 13.
:::

::: solution exr:gcl-hard-fraction
$391 = 1 \times 323 + 68$, $323 = 4 \times 68 + 51$, $68 = 1 \times 51 + 17$, $51 = 3 \times 17 + 0$. So $\gcd(323, 391) = 17$. Then $323 \div 17 = 19$ and $391 \div 17 = 23$, so the fraction is $\tfrac{19}{23}$.
:::

::: solution exr:gcl-true-false
1. True. A divisor of a number is never larger than the number.
2. False. $\operatorname{lcm}(4, 6) = 12$, but $4 \times 6 = 24$.
3. True. 2 divides both, so their gcd is at least 2.
4. False. The two primes 5 and 5 are equal, and $\gcd(5, 5) = 5$. Two different primes are always coprime.
:::

::: solution exr:gcl-consecutive
By @prop:gcl-subtract, $\gcd(n + 1, n) = \gcd(1, n) = 1$. So $n$ and $n + 1$ are coprime. For example, $\gcd(21, 20) = \gcd(1, 20) = 1$. For coprime numbers the gcd is 1, so by @prop:gcl-product, $\operatorname{lcm}(20, 21) = 20 \times 21 = 420$.
:::

::: solution exr:gcl-errors
1. The gcd uses the smaller exponents: $\gcd(12, 18) = 2 \times 3 = 6$. The number 36 is the lcm.
2. 40 is a common multiple, but not the least: $\operatorname{lcm}(4, 10) = 20$.
3. The gcd is the last remainder that is not 0: $\gcd(30, 12) = 6$.
:::

::: hint exr:gcl-golden
Cut the largest square that fits, and look at the rectangle that is left. Write the sides of each new rectangle.
:::

::: solution exr:gcl-golden
1. From 13 by 8, cut a square of side 8. The rest is 5 by 8. Then the squares have the sides 5, 3, 2, 1 and 1. The list is 8, 5, 3, 2, 1, 1.
2. Each cut replaces the pair of sides $a, b$ by $a - b, b$, and by @prop:gcl-subtract the gcd does not change. The method stops when the rest is a square, of side $s$. Then the gcd of its two sides is $\gcd(s, s) = s$. So $s$ is the gcd of the first two sides.
3. The sides are 13, 8, 5, 3, 2, 1 and 1. They are the list 1, 1, 2, 3, 5, 8, 13 of the box in the notes, read backwards. Each side is the sum of the next two.
:::

::: hint exr:gcl-three
Look at the prime 2 in the three numbers. Its exponents are 1, 2 and 1. Which exponent goes into the gcd, and which into the lcm?
:::

::: solution exr:gcl-three
No. For 2, 4 and 6, $\gcd(2, 4, 6) = 2$ and $\operatorname{lcm}(2, 4, 6) = 12$. Their product is 24, but $2 \times 4 \times 6 = 48$. With exponents: the gcd takes the smallest of the three exponents of each prime, and the lcm the largest. The middle exponent is lost. For 2, the exponents are 1, 2 and 1: the gcd gets 1 and the lcm gets 2, which add to 3, but the product has $1 + 2 + 1 = 4$. The rule of @prop:gcl-product works for two numbers, because the smaller plus the larger of two exponents is their sum.
:::

::: hint exr:gcl-big-lcm
Use @prop:gcl-product: $\operatorname{lcm}(a, b) = (a \times b) \div \gcd(a, b)$. Find the gcd with Euclid's method.
:::

::: solution exr:gcl-big-lcm
By Euclid's method, $\gcd(391, 493) = 17$, as in @ex:gcl-method-euclid. By @prop:gcl-product, $\operatorname{lcm}(391, 493) = (391 \times 493) \div 17$. Divide first to keep the numbers small: $391 \div 17 = 23$, so the lcm is $23 \times 493 = 11{,}339$. Check: $11{,}339 = 391 \times 29$, and $493 = 17 \times 29$.
:::
