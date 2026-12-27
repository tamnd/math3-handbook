---
title: Orders as a tool
---

Many problems ask which primes divide $a^n - 1$ or $a^n + 1$. The order answers this. Recall that if $p \nmid a$, the order $d$ of $a$ modulo $p$ is the least $d \geq 1$ with $a^d \equiv 1 \pmod p$ (@def:ord-order). By @prop:ord-divides, $p \mid a^n - 1$ exactly when $d \mid n$, and by Fermat's theorem $d \mid p - 1$.

::: proposition prop:oly-order-divides (Common exponents)
Let $p$ be a prime and $a$ an integer.

1. If $p \mid a^m - 1$ and $p \mid a^n - 1$, then $p \mid a^{\gcd(m, n)} - 1$.
2. If $p \mid a^n - 1$ and no prime factor of $n$ is smaller than $p$, then $p \mid a - 1$.
:::

::: proof
Here $p \nmid a$. Let $d$ be the order of $a$ modulo $p$. In part 1, $d$ divides $m$ and $n$, so it divides $\gcd(m, n)$, and $a^{\gcd(m, n)} \equiv 1$. In part 2, $d$ divides $n$ and $p - 1$. Every prime factor of $d$ is then smaller than $p$ and divides $n$, and there is no such prime. So $d = 1$.
:::

::: lean prop:oly-order-divides
:::

Part 2 with $p$ the least prime factor of $n$ is the form that problems use most. Here is the first example.

::: proposition prop:oly-n-divides-2n (No $n > 1$ divides $2^n - 1$)
If $n \geq 1$ and $n \mid 2^n - 1$, then $n = 1$.
:::

::: proof
Suppose $n > 1$, and let $p$ be the least prime factor of $n$. Then $p \mid 2^n - 1$, so $p$ is odd. Part 2 of @prop:oly-order-divides gives $p \mid 2 - 1 = 1$, which is false.
:::

::: lean prop:oly-n-divides-2n
:::

The same proof shows that if $n > 1$ divides $a^n - 1$, then the least prime factor of $n$ divides $a - 1$.

## Prime factors of $a^n + 1$

If $p$ is an odd prime with $p \mid a^n + 1$, then $p \mid a^{2n} - 1$ but $p \nmid a^n - 1$. So the order $d$ divides $2n$ and does not divide $n$, which means that $d$ contains the full power of 2 in $2n$. For example, a prime $p \mid 2^{2^k} + 1$ has order $2^{k+1}$, so $p \equiv 1 \pmod{2^{k+1}}$. The prime factors of $F_5 = 2^{32} + 1$ are thus $\equiv 1 \pmod{64}$, and the least of them is $641 = 64 \cdot 10 + 1$.

Problem 3 of the olympiad of 1990 asks for all $n > 1$ with $n^2 \mid 2^n + 1$ [@imo1990]. Orders give the first step. Here $n$ is odd, since $2^n + 1$ is odd. Let $p$ be the least prime factor of $n$. The order $d$ of 2 modulo $p$ divides $2n$ and $p - 1$. Every prime factor of $\gcd(2n, p - 1)$ is less than $p$ and divides $2n$, so it is 2, and $p - 1$ is even while $n$ is odd, so $\gcd(2n, p - 1) = 2$. Then $d \mid 2$, so $p \mid 2^2 - 1 = 3$, and $p = 3$. The next section finds the power of 3, and @exr:oly-imo1990 ends the proof: the only answer is $n = 3$.

@fig:oly-orders shows the orders of 2 modulo the primes below 200. They divide $p - 1$, so each point lies on a line $d = (p - 1)/j$.

::: figure fig:oly-orders {fig=t1-oly-orders width=0.8}
The order of 2 modulo each odd prime $p < 200$. For 22 of the 45 primes the order is $p - 1$, so 2 is a primitive root, and the point lies on the solid line. The other points lie on the dashed lines $(p - 1)/2$ and $(p - 1)/3$ or lower. The orders 3, 5, 9 and 7 of the primes 7, 31, 73 and 127 are small, since these primes divide $2^3 - 1$, $2^5 - 1$, $2^9 - 1$ and $2^7 - 1$.
:::

::: check chk:oly-orders
1. Find the order of 3 modulo 7, and use it to find all $n$ with $7 \mid 3^n - 1$.
2. Show that every prime factor $p$ of $2^7 - 1$ has $p \equiv 1 \pmod 7$.
3. Show that every odd prime factor of $3^{16} + 1$ is $\equiv 1 \pmod{32}$.
:::
