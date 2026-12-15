---
title: Solutions
---

::: answer chk:prm-primes-again
1. The primes with $p \times p \le 143$ are 2, 3, 5, 7 and 11, because $13 \times 13 = 169$. And $143 = 11 \times 13$, so 143 is not prime.
2. Yes. Try 2, 3, 5, 7 and 11, because $11 \times 11 = 121$ and $13 \times 13 = 169$. None of them divides 127.
3. The next prime after 7 is 11, and $11 \times 11 = 121$ is larger than 100. So no prime from 11 on is needed, by @prop:prm-test.
4. 51, 55 and 57. (51 $= 3 \times 17$, 55 $= 5 \times 11$, 57 $= 3 \times 19$.)
:::

::: answer chk:prm-factor-trees
1. For example, $72 = 8 \times 9$, $8 = 2 \times 4$, $4 = 2 \times 2$, $9 = 3 \times 3$. So $72 = 2^3 \times 3^2$.
2. $210 = 2 \times 3 \times 5 \times 7$ and $243 = 3^5$.
3. $8 \times 25 = 200$.
4. The end 9 is not prime. Split it: $9 = 3 \times 3$. So $90 = 2 \times 3^2 \times 5$.
:::

::: answer chk:prm-only-one-way
1. For example, $180 = 10 \times 18 = (2 \times 5) \times (2 \times 3 \times 3)$ and $180 = 4 \times 45 = (2 \times 2) \times (3 \times 3 \times 5)$. Both give $2^2 \times 3^2 \times 5$.
2. No. The second number has the prime 7 and the first does not. By @thm:prm-fundamental, two equal numbers have the same primes.
3. 14 $= 2 \times 7$ divides it, because 2 and 7 are in the factorization. 21 $= 3 \times 7$ does not, because 3 is not in it.
4. 16 is not a world prime, because $16 = 4 \times 4$. 28 is not, because $28 = 4 \times 7$.
:::

::: answer chk:prm-using-the-factorization
1. 1, 2, 4, 7, 14 and 28.
2. $(4 + 1) \times (3 + 1) = 20$.
3. Yes, the exponents 6 and 2 are even. It is the square of $2^3 \times 5 = 40$, and $40 \times 40 = 1600$.
4. The exponents of 2 and 5 are odd. Multiply by $2 \times 5 = 10$, to get $2^2 \times 3^2 \times 5^2 = 900 = 30 \times 30$.
:::

::: solution exr:prm-test-list
57 $= 3 \times 19$, 87 $= 3 \times 29$ and 119 $= 7 \times 17$ are composite. 59, 89 and 131 are prime: no prime up to 7 divides 59 or 89, and no prime up to 11 divides 131.
:::

::: solution exr:prm-which-primes
1. 2, 3, 5 and 7, because $7 \times 7 = 49$ and $11 \times 11 = 121$.
2. 2, 3, 5, 7 and 11, because $11 \times 11 = 121$ and $13 \times 13 = 169$.
3. 2, 3, 5, 7, 11, 13, 17 and 19, because $19 \times 19 = 361$ and $23 \times 23 = 529$.
:::

::: solution exr:prm-trees
1. $48 = 6 \times 8 = (2 \times 3) \times (2 \times 2 \times 2) = 2^4 \times 3$.
2. $75 = 3 \times 25 = 3 \times 5^2$.
3. $98 = 2 \times 49 = 2 \times 7^2$.
:::

::: solution exr:prm-ladder
1. $252 \div 2 = 126$, $126 \div 2 = 63$, $63 \div 3 = 21$, $21 \div 3 = 7$. So $252 = 2^2 \times 3^2 \times 7$.
2. $990 \div 2 = 495$, $495 \div 3 = 165$, $165 \div 3 = 55$, $55 \div 5 = 11$. So $990 = 2 \times 3^2 \times 5 \times 11$.
:::

::: solution exr:prm-back
1. 60.
2. 54.
3. 315.
4. 400.
:::

::: solution exr:prm-powers
1. $2^2 \times 3^3 \times 5$.
2. $5^3 \times 7^2$.
:::

::: solution exr:prm-sieve
The multiples of 2, 3, 5, 7, 11 and 13. The next prime is 17, and $17 \times 17 = 289$ is larger than 200. A composite number up to 200 has a prime divisor $p$ with $p \times p \le 200$, by the proof of @prop:prm-test, so it is already crossed out.
:::

::: solution exr:prm-two-trees
$120 = 10 \times 12 = (2 \times 5) \times (2 \times 2 \times 3)$ and $120 = 2 \times 60 = 2 \times (2 \times 30) = 2 \times 2 \times (2 \times 15) = 2 \times 2 \times 2 \times 3 \times 5$. Both trees end with 2, 2, 2, 3 and 5, so $120 = 2^3 \times 3 \times 5$.
:::

::: solution exr:prm-divides
$8 = 2^3$, $25 = 5^2$, $12 = 2^2 \times 3$ and $50 = 2 \times 5^2$ divide $n$. $9 = 3^2$ does not, because $n$ has only one 3. $16 = 2^4$ does not, because $n$ has only three 2s.
:::

::: solution exr:prm-count
1. $5 + 1 = 6$.
2. $3 \times 3 = 9$.
3. $2 \times 2 \times 2 \times 2 = 16$.
4. $100 = 2^2 \times 5^2$, so $3 \times 3 = 9$.
:::

::: solution exr:prm-squares
1. A square: $m = 2^2 \times 3 = 12$.
2. Not a square: the exponents are odd.
3. $196 = 2^2 \times 7^2$ is a square: $m = 2 \times 7 = 14$.
4. $252 = 2^2 \times 3^2 \times 7$ is not a square: the exponent of 7 is 1.
:::

::: solution exr:prm-make-square
1. $12 = 2^2 \times 3$: multiply by 3, to get $36$.
2. $45 = 3^2 \times 5$: multiply by 5, to get $225$.
3. $360 = 2^3 \times 3^2 \times 5$: multiply by $2 \times 5 = 10$, to get $3600 = 60 \times 60$.
:::

::: solution exr:prm-chairs
$96 = 2^5 \times 3$ has $6 \times 2 = 12$ divisors. Leave out 1 row and 96 rows, because each would break a condition. So there are 10 possible numbers of rows: 2, 3, 4, 6, 8, 12, 16, 24, 32 and 48.
:::

::: solution exr:prm-world
1. $22 = 3 \times 7 + 1$ and $55 = 3 \times 18 + 1$.
2. The world numbers larger than 1 and smaller than 55 are 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40, 43, 46, 49 and 52. No two of them multiply to 4, 10, 22 or 55. For example, the only divisors of 55 larger than 1 are 5, 11 and 55, and 5 and 11 are not in the world.
3. $220 = 10 \times 22 = 4 \times 55$, and 220 is in the world, because $220 = 3 \times 73 + 1$.
:::

::: solution exr:prm-six
Only $6k + 1$ and $6k + 5$. The numbers $6k$, $6k + 2$ and $6k + 4$ are even, so they are 2 or composite. The number $6k + 3 = 3 \times (2k + 1)$ is a multiple of 3, so it is 3 or composite.
:::

::: solution exr:prm-errors
1. $51 = 3 \times 17$, so 51 is composite.
2. 9 is not prime. The prime factorization is $2^2 \times 3^2$.
3. The exponents are 3 and 1, so the count is $(3 + 1) \times (1 + 1) = 8$.
4. A prime must be larger than 1. The number 1 has only one divisor, so it is not prime.
:::

::: solution exr:prm-odd-divisors
$360 = 2^3 \times 3^2 \times 5$. An odd divisor has no 2, so it divides $3^2 \times 5 = 45$. The odd divisors are 1, 3, 5, 9, 15 and 45.
:::

::: hint exr:prm-endless
In part 1, each of the primes 2, 3, 5 and 7 divides the product, so it leaves the remainder 1 when it divides the product plus 1. In part 2, use @prop:prm-prime-divisor.
:::

::: solution exr:prm-endless
1. $2 \times 3 \times 5 \times 7 + 1 = 211$. Each of 2, 3, 5 and 7 divides 210, so each leaves the remainder 1 when it divides 211.
2. Multiply all the primes of the list and add 1. Call the result $N$. As in part 1, no prime of the list divides $N$. But $N$ is larger than 1, so it has a prime divisor, by @prop:prm-prime-divisor. That prime is not in the list.
3. No. The reason does not say that $N$ is prime. It says that $N$ has a prime divisor that is not in the list. Here the primes 59 and 509 are not in the list 2, 3, 5, 7, 11, 13.
:::

::: hint exr:prm-twelve
Write 12 as a product of numbers larger than 1 in all ways: 12, $6 \times 2$, $4 \times 3$ and $3 \times 2 \times 2$. Each way gives a form of the factorization, such as $p^2 \times q \times r$.
:::

::: solution exr:prm-twelve
By @prop:prm-count, the exponents plus 1 must multiply to 12. The ways are 12, $6 \times 2$, $4 \times 3$ and $3 \times 2 \times 2$. So the number has one of the forms $p^{11}$, $p^5 \times q$, $p^3 \times q^2$ or $p^2 \times q \times r$. The smallest number of each form puts the largest exponents on the smallest primes: $2^{11} = 2048$, $2^5 \times 3 = 96$, $2^3 \times 3^2 = 72$ and $2^2 \times 3 \times 5 = 60$. The smallest of these is 60. Every number with 12 divisors has one of these forms, so no number smaller than 60 has 12 divisors.
:::

::: hint exr:prm-odd-count
When is $(a + 1) \times (b + 1) \times \dots$ odd? For the pairs: when is a divisor its own partner?
:::

::: solution exr:prm-odd-count
The squares, and only the squares. First reason: the number of divisors is a product of the numbers $a + 1$, one for each exponent $a$. The product is odd exactly when every factor $a + 1$ is odd, so when every exponent is even. By @prop:prm-square, this means that the number is a square. Second reason: the divisors of $n$ come in pairs $d$ and $n \div d$. Each pair has two different divisors, except when $d \times d = n$. So the count is odd exactly when $n$ is a square. The number 1 has one divisor, and it is a square too.
:::
