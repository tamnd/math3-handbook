---
title: With prime factors
---

Lists of divisors and multiples work for small numbers. For $\gcd(360, 84)$, the lists are long. [[factorization-into-primes|Prime factorizations]] give a faster way. Write $360 = 2^3 \times 3^2 \times 5$ and $84 = 2^2 \times 3 \times 7$. By Chapter 7, a common divisor can use only the primes of both numbers, and each prime at most as many times as in each number. So the greatest common divisor takes the common primes, each as many times as it can: $2^2 \times 3 = 12$.

@fig:gcl-primes puts the primes in two circles. The common primes are in the overlap. Their product is the greatest common divisor. The product of all the numbers in the picture is the least common multiple: $2^3 \times 3^2 \times 5 \times 7 = 2520$.

::: figure fig:gcl-primes {fig=s10-gcl-primes width=0.55}
The primes of $360 = 2^3 \times 3^2 \times 5$ and of $84 = 2^2 \times 3 \times 7$. The overlap holds the common primes 2, 2 and 3. Their product is $\gcd(360, 84) = 12$. The product of all the primes in the picture is $\operatorname{lcm}(360, 84) = 2520$.
:::

::: proposition prop:gcl-exponents (The gcd and the lcm from the exponents)
Write the prime factorizations of $a$ and $b$. Then:

1. $\gcd(a, b)$ is the product of the primes in both factorizations, each with the smaller of its two exponents;
2. $\operatorname{lcm}(a, b)$ is the product of the primes in either factorization, each with the larger of its two exponents.

A prime that is missing from one factorization has the exponent 0 there.
:::

::: proof
By Chapter 7, $d$ divides $a$ exactly when each prime is in $d$ at most as many times as in $a$. So $d$ divides both $a$ and $b$ when each exponent of $d$ is at most the smaller of the exponents in $a$ and $b$. The largest such $d$ uses exactly the smaller exponent for each prime. In the same way, $a$ and $b$ both divide $m$ when each exponent of $m$ is at least the larger of the two. The smallest such $m$ uses exactly the larger exponent.
:::

::: proposition prop:gcl-product (The gcd times the lcm)
For all numbers $a$ and $b$, $\gcd(a, b) \times \operatorname{lcm}(a, b) = a \times b$.
:::

::: proof
Look at one prime. Say that it has the exponent $i$ in $a$ and $j$ in $b$. In $\gcd(a, b)$ it has the smaller of $i$ and $j$, and in $\operatorname{lcm}(a, b)$ the larger. The smaller plus the larger is $i + j$. So the prime has the exponent $i + j$ on both sides of the equation. This is true for every prime, so the two sides are equal.
:::

::: example ex:gcl-exponents (Using the exponents)
1. $12 = 2^2 \times 3$ and $18 = 2 \times 3^2$. Then $\gcd(12, 18) = 2 \times 3 = 6$ and $\operatorname{lcm}(12, 18) = 2^2 \times 3^2 = 36$. Check: $6 \times 36 = 216 = 12 \times 18$.
2. $\gcd(360, 84) = 12$ and $\operatorname{lcm}(360, 84) = 2520$. Check: $12 \times 2520 = 30{,}240 = 360 \times 84$.
3. $45 = 3^2 \times 5$ and $28 = 2^2 \times 7$ have no common prime, so $\gcd(45, 28) = 1$ and $\operatorname{lcm}(45, 28) = 45 \times 28 = 1260$.
:::

::: example ex:gcl-exponents-non (A non-example)
Ben finds $\gcd(12, 18)$ with the larger exponents: $2^2 \times 3^2 = 36$. But 36 does not divide 12, so it cannot be a common divisor. The larger exponents give the least common multiple. The greatest common divisor uses the smaller exponents.
:::

## A method with prime factors

::: example ex:gcl-method-primes (The gcd and the lcm of 120 and 252)
Find $\gcd(120, 252)$ and $\operatorname{lcm}(120, 252)$.

Step 1. Write the prime factorizations: $120 = 2^3 \times 3 \times 5$ and $252 = 2^2 \times 3^2 \times 7$.

Step 2. Make a table of the exponents. For 2: 3 and 2. For 3: 1 and 2. For 5: 1 and 0. For 7: 0 and 1.

Step 3. Take the smaller exponents for the gcd: $2^2 \times 3 = 12$.

Step 4. Take the larger exponents for the lcm: $2^3 \times 3^2 \times 5 \times 7 = 2520$.

Step 5. Check with @prop:gcl-product: $12 \times 2520 = 30{,}240$ and $120 \times 252 = 30{,}240$.
:::

::: pitfall pit:gcl-missing-prime (Do not drop a prime from the lcm)
A prime that is in only one of the numbers is not in the gcd, but it is in the lcm. In the example above, 5 and 7 are each in only one number. They must be in the lcm, or the lcm would not be a multiple of both numbers.
:::

::: check chk:gcl-with-prime-factors
1. Find $\gcd(2^3 \times 3^2, 2 \times 3^3 \times 5)$ and the lcm of the same two numbers.
2. Use prime factors to find $\gcd(90, 84)$ and $\operatorname{lcm}(90, 84)$.
3. $\gcd(a, b) = 4$ and $a \times b = 960$. Find $\operatorname{lcm}(a, b)$.
4. Why does the gcd use the smaller exponent and not the larger one?
:::
