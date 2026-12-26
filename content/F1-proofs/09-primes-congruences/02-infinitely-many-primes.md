---
title: There are infinitely many primes
---

The primes thin out as the numbers grow. There are 25 primes up to 100, then 21 between 100 and 200, and only 14 between 900 and 1000. Up to 10000 there are 1229 primes, about one number in eight. Do the primes stop somewhere, so that from some point on each number is composite? Euclid answered this question about 2300 years ago, and his proof is still the one that each mathematician learns first.

## Euclid's theorem

The statement "there are infinitely many primes" talks about an infinite set. Euclid put it in a form that talks only about finite lists: no finite list holds all the primes.

::: theorem thm:infinitely-many-primes (Euclid's theorem)
There are infinitely many primes. More precisely, for each finite list $p_1, \dots, p_k$ of primes there is a prime that is not on the list.
:::

::: lean thm:infinitely-many-primes
:::

Before the proof, try the idea on a list. Take the list 2, 3, 5. Multiply and add 1: $N = 2 \cdot 3 \cdot 5 + 1 = 31$. On division by 2, 3 or 5 the number 31 leaves the remainder 1, so none of them divides it. But 31 has a prime divisor, here 31 itself, and that prime is not on the list.

::: proof
Let $N = p_1 p_2 \cdots p_k + 1$. Then $N \geq 2$, so $N$ has a prime divisor $q$ (@ex:ind-prime-divisor). Suppose that $q$ is on the list, say $q = p_i$. Then $q$ divides the product $p_1 \cdots p_k$, and it divides $N$, so it divides the difference $N - p_1 \cdots p_k = 1$. No prime divides 1. So $q$ is not on the list.
:::

The proof is a construction: from each list it builds a new prime. The new prime need not be $N$ itself. For the list 2, 3, 5, 7, 11, 13, the number $N = 30031 = 59 \cdot 509$ is composite, and the proof gives the new primes 59 and 509.

::: example ex:pc-factorial-plus-one (A second form of the proof)
Here is a variant that you will meet in Lean in @exr:pc-lean-euclid. For each natural number $n$ there is a prime $p > n$. Let $p$ be a prime divisor of $n! + 1$, which exists since $n! + 1 \geq 2$. If $p \leq n$, then $p$ is one of the factors of $n! = 1 \cdot 2 \cdots n$, so $p \mid n!$, and then $p \mid (n! + 1) - n! = 1$. This is impossible, so $p > n$. For $n = 4$: $4! + 1 = 25 = 5 \cdot 5$, and $5 > 4$.
:::

## Gaps between primes

Infinitely many primes does not mean that primes come often. The next proposition finds stretches of the number line with no primes at all.

::: proposition prop:pc-prime-gaps (Long gaps)
For each $n \geq 2$, the $n - 1$ consecutive numbers $n! + 2, n! + 3, \dots, n! + n$ are all composite.
:::

::: proof
Let $2 \leq k \leq n$. Then $k \mid n!$ and $k \mid k$, so $k \mid n! + k$. Since $2 \leq k < n! + k$, the number $n! + k$ is composite.
:::

::: lean prop:pc-prime-gaps
:::

For $n = 5$ the proposition gives the composite numbers 122, 123, 124 and 125. Shorter runs come much earlier: 24, 25, 26, 27 and 28 are five composite numbers in a row. The proposition gives a run of each length, but not the first one.

How many primes are there up to $x$? Gauss guessed from tables that the number is about $x / \ln x$, and this guess, the prime number theorem, was proved in 1896. For $x = 10000$ the formula gives about 1086, against the true 1229. The proof needs analysis, and it is far beyond this chapter. The notes at the end of the chapter give a reference.

::: pitfall pit:pc-euclid-number-prime
The proof of @thm:infinitely-many-primes does not say that $p_1 \cdots p_k + 1$ is prime. Some of these numbers are prime: 3, 7, 31, 211 and 2311 are. But $30031 = 59 \cdot 509$ is not. The proof says only that each prime divisor of the number is new. A proof that claims "$N$ is prime, because no $p_i$ divides it" is wrong, since $N$ can have prime divisors that are not on the list.
:::

::: check chk:pc-infinite
1. Apply the proof to the list 2, 7. Which new primes does it give?
2. Where does the proof use that $N \geq 2$?
3. Use @prop:pc-prime-gaps to find six composite numbers in a row.
:::
