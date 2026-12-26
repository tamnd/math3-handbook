---
title: Perfect numbers
---

The Greeks called a number perfect when it is the sum of its proper divisors, the divisors other than itself. So $6 = 1 + 2 + 3$ and $28 = 1 + 2 + 4 + 7 + 14$ are perfect. With $\sigma$, the condition reads $\sigma(n) - n = n$.

::: definition def:arf-perfect (Perfect number)
A positive integer $n$ is perfect if $\sigma(n) = 2n$. It is abundant if $\sigma(n) > 2n$, and deficient if $\sigma(n) < 2n$.
:::

::: lean def:arf-perfect
:::

Such an $n$ is a **perfect number**. Every prime is deficient, since $\sigma(p) = p + 1$, and so is every prime power. @fig:arf-sigma-ratio shows the ratio $\sigma(n)/n$ for $n \leq 200$. Only 6 and 28 lie on the line of the perfect numbers. Most numbers lie below it, and the abundant ones above it are all even in this range.

::: figure fig:arf-sigma-ratio {fig=t1-arf-sigma-ratio width=0.95}
The ratio $\sigma(n)/n$ for $n \leq 200$. The perfect numbers 6 and 28 lie on the dashed line at height 2. The 46 abundant numbers (orange) lie above it, the least being 12; all of them are even. The primes form the lowest band, at $1 + 1/p$.
:::

The least odd abundant number is $945 = 3^3 \cdot 5 \cdot 7$, with $\sigma(945) = 40 \cdot 6 \cdot 8 = 1920$. The ratio $\sigma(n)/n = \sum_{d \mid n} 1/d$ is not bounded: for $n = k!$ it is at least $1 + \frac12 + \dots + \frac1k$, which grows without bound.

## Euclid and Euler

The last proposition of Book IX of Euclid's Elements, written around 300 BC, gives a rule for perfect numbers [@joyce1996ix36]. In our words: if $2^p - 1$ is prime, then $2^{p-1}(2^p - 1)$ is perfect. Some two thousand years later, Euler proved that every even perfect number arises in this way [@euler1849].

::: theorem thm:arf-euclid-euler (Euclid and Euler)
An even number $n$ is perfect if and only if $n = 2^{p-1}(2^p - 1)$ with $2^p - 1$ prime.
:::

::: proof
Let $q = 2^p - 1$ be prime and $n = 2^{p-1} q$. Since $\sigma$ is multiplicative and $q$ is odd,
$$
\sigma(n) = \sigma(2^{p-1}) \sigma(q) = (2^p - 1)(q + 1) = q \cdot 2^p = 2n .
$$
Conversely, let $n$ be even and perfect. Write $n = 2^{k-1} m$ with $k \geq 2$ and $m$ odd. Then
$$
2^k m = 2n = \sigma(n) = \sigma(2^{k-1}) \sigma(m) = (2^k - 1) \sigma(m) .
$$
The odd number $2^k - 1$ divides $2^k m$ and is coprime to $2^k$, so it divides $m$. Write $m = (2^k - 1) c$. Then the equation gives $\sigma(m) = 2^k c = m + c$. Since $k \geq 2$, we have $c < m$, so $m$ and $c$ are two distinct divisors of $m$ whose sum is already $\sigma(m)$. Hence $m$ has no other divisor. A number with exactly two divisors is a prime and its divisors are 1 and itself, so $c = 1$ and $m = 2^k - 1$ is prime. So $n = 2^{k-1}(2^k - 1)$, and $k$ is prime by the next proposition.
:::

The numbers $2^p - 1$ are named after Marin Mersenne, a French friar of the 17th century who studied them. A **Mersenne number** is a number $M_k = 2^k - 1$, and a **Mersenne prime** is a Mersenne number that is prime.

::: proposition prop:arf-mersenne-prime-exponent (The exponent of a Mersenne prime)
If $2^k - 1$ is prime, then $k$ is prime.
:::

::: proof
Let $k = ab$ with $1 < a < k$. Since $x - 1$ divides $x^b - 1$, the number $2^a - 1$ divides $(2^a)^b - 1 = 2^k - 1$. Moreover $1 < 2^a - 1 < 2^k - 1$, so $2^k - 1$ is composite.
:::

::: lean prop:arf-mersenne-prime-exponent
:::

The converse is false: $2^{11} - 1 = 2047 = 23 \cdot 89$. So the even perfect numbers correspond one to one to the Mersenne primes. @fig:arf-perfect-history lists the first eight.

::: figure fig:arf-perfect-history {fig=t1-arf-perfect-history width=0.95}
The first eight Mersenne primes $2^p - 1$ and their perfect numbers $2^{p-1}(2^p - 1)$. The first four perfect numbers were known in antiquity. The last column gives the year each Mersenne prime was found, after the list of GIMPS [@gimps].
:::

Large Mersenne numbers have a fast test of primality, due to Lucas and Lehmer, which Chapter 11 proves. Since 1996 the Great Internet Mersenne Prime Search (GIMPS) has run it on many computers. In 2024 it found the 52nd known Mersenne prime, $2^{136279841} - 1$, with 41,024,320 digits [@gimps]. It was then the largest known prime. Nobody knows whether there are infinitely many Mersenne primes.

## Odd perfect numbers and amicable pairs

No odd perfect number is known, and nobody has proved that none exists. @exr:arf-odd-perfect shows that an odd perfect number has at least three distinct prime factors, and much more is known. The question is one of the oldest open problems in mathematics.

A related question goes back to the Pythagoreans. Two distinct numbers $m$ and $n$ form an amicable pair if each is the sum of the proper divisors of the other, that is, if $\sigma(m) - m = n$ and $\sigma(n) - n = m$. The least pair is $(220, 284)$:
$$
220 = 2^2 \cdot 5 \cdot 11, \quad \sigma(220) = 7 \cdot 6 \cdot 12 = 504 = 220 + 284; \qquad 284 = 2^2 \cdot 71, \quad \sigma(284) = 7 \cdot 72 = 504 .
$$
@exr:arf-amicable gives a rule of Thābit ibn Qurra that produces this pair and others. Euler's paper [@euler1849] found many more pairs.

::: check chk:arf-perfect
1. Check that $496$ and $8128$ are perfect with @prop:arf-tau-sigma-formulas.
2. Find a factor of $2^{15} - 1$ and of $2^{21} - 1$ without a computer.
3. Is $n = 2^{k-1} m$ with $m$ odd perfect when $m$ is a power of 3? Use the proof of @thm:arf-euclid-euler.
:::
