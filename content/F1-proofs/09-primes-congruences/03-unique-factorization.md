---
title: The fundamental theorem of arithmetic
---

Break 360 into factors, and break each factor again, until only primes are left. One person writes $360 = 2 \cdot 180$ and goes on from there. Another starts with $360 = 12 \cdot 30$. @fig:factor-tree-360 shows both ways. The trees look different, but at the bottom both have the same primes: three 2s, two 3s and one 5.

::: figure fig:factor-tree-360 {fig=f1-factor-tree-360 width=0.9}
Two factor trees of 360. Each number splits into two factors, until the leaves are primes, in colour. (a) Splitting off the least prime each time. (b) Starting with $360 = 12 \cdot 30$. Both trees end with the leaves $2, 2, 2, 3, 3, 5$, so $360 = 2^3 \cdot 3^2 \cdot 5$.
:::

## Existence and uniqueness

A **prime factorization** of $n$ is a way to write $n = p_1 p_2 \cdots p_k$ with primes $p_1 \leq p_2 \leq \dots \leq p_k$. We sort the primes so that the order of the factors does not count as a difference.

::: theorem thm:fundamental-theorem-arithmetic (The fundamental theorem of arithmetic)
Each natural number $n \geq 2$ has exactly one prime factorization. That is, $n = p_1 \cdots p_k$ for primes $p_1 \leq \dots \leq p_k$, and if also $n = q_1 \cdots q_l$ for primes $q_1 \leq \dots \leq q_l$, then $k = l$ and $p_i = q_i$ for each $i$.
:::

::: proof
Existence is @prop:ind-prime-product: $n$ is a product of primes, and we sort them.

We prove uniqueness by strong induction on $n$. Let $n \geq 2$, and assume that each $m$ with $2 \leq m < n$ has only one prime factorization. Let $n = p_1 \cdots p_k = q_1 \cdots q_l$ be two prime factorizations.

The prime $p_1$ divides $n = q_1 \cdots q_l$, so $p_1 = q_j$ for some $j$ (@cor:pc-euclid-many). In the same way $q_1 = p_i$ for some $i$. Then $p_1 = q_j \geq q_1$ and $q_1 = p_i \geq p_1$, so $p_1 = q_1$.

If $k = 1$, then $n = p_1$ is prime, and $q_2 \cdots q_l = n / q_1 = 1$. A product of one or more primes is at least 2, so $l = 1$. In the same way $l = 1$ gives $k = 1$. Now let $k, l \geq 2$, and cancel $p_1 = q_1$:
$$ m = p_2 \cdots p_k = q_2 \cdots q_l . $$
Here $2 \leq m < n$, so by the induction hypothesis the two factorizations of $m$ are the same: $k - 1 = l - 1$, and $p_i = q_i$ for $i \geq 2$.
:::

::: lean thm:fundamental-theorem-arithmetic
:::

This is the **fundamental theorem of arithmetic**. Chapter 7 proved the existence half by strong induction, and the same method proves the uniqueness half. The new ingredient is Euclid's lemma, and through it Bézout's identity. We write the factorization with powers, as $n = p_1^{a_1} p_2^{a_2} \cdots p_r^{a_r}$ with different primes $p_1 < \dots < p_r$ and exponents $a_i \geq 1$. For example $360 = 2^3 \cdot 3^2 \cdot 5$ and $1001 = 7 \cdot 11 \cdot 13$.

## What the factorization tells

::: example ex:pc-divisors-of-12 (The divisors of 12)
The number $12 = 2^2 \cdot 3$ has the divisors 1, 2, 3, 4, 6 and 12. Write each one with the primes of 12: $1 = 2^0 3^0$, $2 = 2^1 3^0$, $4 = 2^2 3^0$, $3 = 2^0 3^1$, $6 = 2^1 3^1$ and $12 = 2^2 3^1$. The exponent of 2 runs through 0, 1, 2, and the exponent of 3 through 0, 1. So there are $3 \cdot 2 = 6$ divisors.
:::

::: proposition prop:pc-divisors (Divisors from the factorization)
Let $n = p_1^{a_1} \cdots p_r^{a_r}$. A positive integer $d$ divides $n$ if and only if $d = p_1^{b_1} \cdots p_r^{b_r}$ with $0 \leq b_i \leq a_i$ for each $i$.
:::

::: proof
If $d$ has this form, then $n = d \cdot p_1^{a_1 - b_1} \cdots p_r^{a_r - b_r}$, so $d \mid n$. Conversely, let $n = de$. Put the prime factorizations of $d$ and $e$ side by side. Together they form a prime factorization of $n$, and by uniqueness it is the factorization of $n$. So each prime of $d$ is one of $p_1, \dots, p_r$, and it occurs in $d$ at most as often as in $n$.
:::

::: lean prop:pc-divisors
:::

The proposition turns questions about divisors into questions about exponents. For example $360 = 2^3 \cdot 3^2 \cdot 5$ has $4 \cdot 3 \cdot 2 = 24$ positive divisors, and $60 = 2^2 \cdot 3 \cdot 5$ has 12, the points of @fig:divisor-lattice-60. A common divisor of $a$ and $b$ has, for each prime, an exponent at most the smaller of the two exponents. So the gcd takes the smaller exponent of each prime, and the lcm the larger:
$$ 360 = 2^3 \cdot 3^2 \cdot 5, \quad 84 = 2^2 \cdot 3 \cdot 7, \quad \gcd = 2^2 \cdot 3 = 12, \quad \operatorname{lcm} = 2^3 \cdot 3^2 \cdot 5 \cdot 7 = 2520 . $$
Since $\min(x, y) + \max(x, y) = x + y$, this gives a second proof of $\gcd(a, b) \operatorname{lcm}(a, b) = ab$ (@prop:gcd-times-lcm). For large numbers Euclid's algorithm is still the better way: it needs no factorization, and nobody knows a fast way to factor large numbers. @sec:rsa uses this fact.

The theorem also gives a short proof that $\sqrt{2}$ is irrational (@thm:no-rational-square-two). If $a^2 = 2b^2$ for positive integers $a$ and $b$, count the factors 2 on both sides. In $a^2$ the exponent of 2 is twice the exponent in $a$, so it is even. In $2b^2$ it is odd. By uniqueness the two exponents are equal, which is a contradiction.

::: pitfall pit:pc-uniqueness-not-free
Do not think that uniqueness is obvious, so that only existence needs a proof. Here is a number system where it fails. Work only with the even numbers $2, 4, 6, \dots$, and call an even number "E-prime" if it is not a product of two even numbers. Then 2, 6, 10 and 30 are E-prime, and
$$ 60 = 2 \cdot 30 = 6 \cdot 10 $$
are two different factorizations into E-primes. What breaks is Euclid's lemma: the E-prime 6 divides $2 \cdot 30$, but neither 2 nor 30 is 6 times an even number. Uniqueness in $\mathbb{N}$ depends on Bézout's identity.
:::

::: check chk:pc-fta
1. Find the prime factorizations of 1001, 720 and 2024.
2. How many positive divisors does 720 have?
3. Find the gcd and the lcm of $2^3 \cdot 3^2 \cdot 5$ and $2 \cdot 3^4 \cdot 7$.
4. In the uniqueness proof, why must $k = 1$ and $l = 1$ come together?
:::
