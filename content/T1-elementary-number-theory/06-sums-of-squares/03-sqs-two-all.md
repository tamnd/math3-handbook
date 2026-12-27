---
title: All sums of two squares
---

From the primes we pass to all $n$. The first tool is an identity that multiplies sums of two squares.

::: proposition prop:sqs-brahmagupta (Products of sums of two squares)
For all numbers $a, b, c, d$,
$$
(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2 .
$$
So a product of two sums of two squares is again one.
:::

::: proof
Both sides equal $a^2 c^2 + a^2 d^2 + b^2 c^2 + b^2 d^2$, since the cross terms $-2abcd$ and $+2abcd$ cancel on the right.
:::

::: lean prop:sqs-brahmagupta
:::

This is the **Brahmagupta-Fibonacci identity**. Diophantus used it in his Arithmetica, and Brahmagupta gave a general form for $x^2 - N y^2$ in 628 [@weil1984]. With $c, d$ exchanged it gives a second way, $(ac + bd)^2 + (ad - bc)^2$. For example $5 \cdot 13 = (2^2 + 1^2)(3^2 + 2^2)$ gives $65 = 4^2 + 7^2 = 8^2 + 1^2$.

## The criterion

A prime $q \equiv 3 \pmod 4$ can divide a sum of two squares only in a special way.

::: lemma lem:sqs-divides-both (Primes 3 modulo 4 divide both terms)
Let $q \equiv 3 \pmod 4$ be prime. If $q \mid x^2 + y^2$, then $q \mid x$ and $q \mid y$.
:::

::: proof
Suppose $q \nmid y$, and let $y'$ be an inverse of $y$ modulo $q$. Then $(x y')^2 \equiv -1 \pmod q$, so $-1$ is a square modulo $q$. That is false for $q \equiv 3 \pmod 4$ (@sec:qres-minus-one-two). So $q \mid y$, and then $q \mid x^2$, so $q \mid x$.
:::

::: lean lem:sqs-divides-both
:::

::: theorem thm:sqs-two-squares (Sums of two squares)
A positive integer $n$ is a sum of two squares if and only if every prime $q \equiv 3 \pmod 4$ divides $n$ to an even power.
:::

::: proof
Suppose the condition holds. Then $n = m^2 k$, where $k$ is a product of the prime 2 and of primes $p \equiv 1 \pmod 4$, with $k = 1$ allowed. Each of these primes is a sum of two squares (@thm:sqs-two-squares-prime), so $k$ is one by @prop:sqs-brahmagupta, say $k = x^2 + y^2$. Then $n = (mx)^2 + (my)^2$.

Conversely, we use strong induction on $n$. Let $n = x^2 + y^2$. If no prime $q \equiv 3 \pmod 4$ divides $n$, there is nothing to prove. Otherwise let $q \equiv 3 \pmod 4$ be a prime that divides $n$. By @lem:sqs-divides-both, $q \mid x$ and $q \mid y$. So $q^2 \mid n$, and $n / q^2 = (x/q)^2 + (y/q)^2$ is a smaller sum of two squares. By induction, every prime $q' \equiv 3 \pmod 4$ divides $n/q^2$ to an even power. So it divides $n$ to an even power.
:::

::: lean thm:sqs-two-squares
:::

For example, $245 = 5 \cdot 7^2 = 7^2 (2^2 + 1^2) = 14^2 + 7^2$, while $21 = 3 \cdot 7$ and $63 = 3^2 \cdot 7$ are not sums of two squares.

## Counting the representations

Let $r_2(n)$ be the number of pairs $(x, y)$ of integers with $x^2 + y^2 = n$. Signs and order count, as in @fig:sqs-opening. Let $\chi(d)$ be $0$ for even $d$, $1$ for $d \equiv 1 \pmod 4$, and $-1$ for $d \equiv 3 \pmod 4$. Then $\chi$ is completely multiplicative.

::: proposition prop:sqs-r2 (The number of representations)
For every $n \geq 1$,
$$
r_2(n) = 4 \sum_{d \mid n} \chi(d) .
$$
If $n = 2^c \prod p_j^{e_j} \prod q_k^{f_k}$ with $p_j \equiv 1$ and $q_k \equiv 3 \pmod 4$, this is $4 \prod (e_j + 1)$ when all $f_k$ are even, and $0$ otherwise.
:::

The sum $\sum_{d \mid n} \chi(d)$ is multiplicative by @thm:arf-multiplicative-sum. At a power $p^e$ with $p \equiv 1$ it is $e + 1$, at $2^c$ it is $1$, and at $q^f$ with $q \equiv 3$ it is $1 - 1 + 1 - \dots$, which is $1$ for even $f$ and $0$ for odd $f$. So the two forms agree. The proof that they count the points comes in @sec:sqs-gaussian. For example, the divisors of 65 are $1, 5, 13, 65$, all $\equiv 1 \pmod 4$, so $r_2(65) = 16$. @fig:sqs-r2 shows $r_2(n)$ for $n \leq 100$.

::: figure fig:sqs-r2 {fig=t1-sqs-r2 width=0.95}
The number $r_2(n)$ of points on the circle $x^2 + y^2 = n$ for $n \leq 100$. It is 0 for 57 of these $n$. The largest values, 16, are at $65 = 5 \cdot 13$ and $85 = 5 \cdot 17$ (orange).
:::

On average $r_2(n)$ is $\pi$: the sum $\sum_{n \leq x} r_2(n)$ counts the points of $\mathbb{Z}^2$ in a disc of area $\pi x$, and each point lies in a unit square of its own close to the disc.

::: check chk:sqs-two-all
1. Write $221 = 13 \cdot 17$ as a sum of two squares in two ways with @prop:sqs-brahmagupta.
2. Which of 90, 91 and 92 are sums of two squares?
3. Compute $r_2(50)$ with @prop:sqs-r2, and list the pairs $x \geq y \geq 0$.
:::
