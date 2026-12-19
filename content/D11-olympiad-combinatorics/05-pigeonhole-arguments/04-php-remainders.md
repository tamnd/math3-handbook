---
title: Remainders and sums
---

Remainders are the most common boxes in olympiad problems. There are exactly $n$ remainders modulo $n$, and two integers in the same box differ by a multiple of $n$. D1 used them to find a block of consecutive terms with a sum divisible by $n$, in any list of $n$ integers (@prop:pig-block-sum). The objects there were the $n + 1$ sums $0, a_1, a_1 + a_2, \dots, a_1 + \dots + a_n$, in $n$ boxes. Two sums with the same remainder differ by a block sum divisible by $n$.

So among any $n$ integers, some nonempty set of them has a sum divisible by $n$. The number of terms in the set is not under control. This section asks for exactly $n$ terms.

## The theorem of Erdős, Ginzburg and Ziv

::: theorem thm:php-egz (Erdős-Ginzburg-Ziv theorem)
Let $n \ge 1$. Among any $2n - 1$ integers, there are $n$ whose sum is divisible by $n$ [@egz1961].
:::

The number $2n - 1$ cannot be lowered. Take $n - 1$ zeros and $n - 1$ ones. A choice of $n$ of these $2n - 2$ numbers takes $k$ ones, with $1 \le k \le n - 1$, and its sum $k$ is not divisible by $n$.

We prove the theorem for $n = 2$, $3$ and $4$. The case $n = 2$ is a pigeonhole step: among three integers, two have the same parity, and their sum is even.

For $n = 3$, take five integers and look at their remainders modulo 3. If the three remainders 0, 1 and 2 all occur, take one integer with each remainder. Their sum has the remainder of $0 + 1 + 2 = 3$, which is 0. Otherwise at most two remainders occur among five integers, so one remainder $r$ occurs at least $\lceil 5/2 \rceil = 3$ times. Three integers with the remainder $r$ have a sum with the remainder of $3r$, which is 0.

The case $n = 4$ needs no new idea. It uses the case $n = 2$ three times and then once more.

::: proof
Take seven integers. Among any three of them, two have an even sum, by the case $n = 2$. Take such a pair from the first three, and set it aside. Five integers remain, so we can take a second pair with an even sum from three of them, and then a third pair from three of the last three. This gives three disjoint pairs, with even sums $2b_1$, $2b_2$ and $2b_3$. By the case $n = 2$ again, two of the numbers $b_1$, $b_2$, $b_3$ have an even sum, say $b_i + b_j = 2c$. Then the four integers of the pairs $i$ and $j$ have the sum $2b_i + 2b_j = 4c$, divisible by 4.
:::

::: lean thm:php-egz
:::

The same steps prove that the theorem for $m$ and for $n$ gives the theorem for $mn$, in @exr:php-egz-product. Take groups of $n$ with sums divisible by $n$, while at least $2n - 1$ integers remain, and then choose $m$ of the groups. So the theorem needs a proof only for primes, and that is the hard part, @exr:php-egz-prime. Erdős, Ginzburg and Ziv proved the prime case with a lemma that counts the remainders of the sums of subsets modulo a prime. Since then many proofs have been found, and one uses the theorem of Chevalley and Warning on polynomials over a finite field.

## Squares and fourth powers

The pairing of the case $n = 4$ also solves a problem from 1985, where the remainders are replaced by the parities of exponents.

::: proposition prop:php-fourth-power (IMO 1985, Problem 4)
Let $M$ be a set of 1985 distinct positive integers, none of which has a prime divisor greater than 26. Then $M$ has four distinct elements whose product is the fourth power of an integer [@imo1985].
:::

The primes at most 26 are $2, 3, 5, 7, 11, 13, 17, 19, 23$, nine primes. So each element of $M$ is $2^{e_1} 3^{e_2} \cdots 23^{e_9}$ for natural numbers $e_1, \dots, e_9$. Its parity vector is the list of the parities of $e_1, \dots, e_9$, a list of nine digits 0 or 1. There are $2^9 = 512$ parity vectors. Two numbers with the same parity vector have a product with even exponents, and that is a square.

::: proof
Among any 513 elements of $M$, two have the same parity vector, and their product is a square. Take such a pair, and set it aside. Repeat while at least 513 elements remain. Before the $k$-th pair we have $1985 - 2(k - 1)$ elements, and this is at least 513 for $k \le 737$. So we get 737 disjoint pairs, and the product of the pair $i$ is $c_i^2$ for a positive integer $c_i$.

Each $c_i$ has no prime divisor greater than 26, so it has a parity vector too. There are 737 numbers $c_i$ and only 512 vectors, so two of them, $c_i$ and $c_j$ with $i \ne j$, have the same vector. Then $c_i c_j = d^2$ for an integer $d$. The four elements of the pairs $i$ and $j$ are distinct, and their product is $c_i^2 c_j^2 = d^4$.
:::

The proof is the case $n = 4$ of @thm:php-egz again, now for vectors of parities instead of integers. A square is a product with all parities 0, and pairs with the same vector play the role of pairs with an even sum. The number 1985 was the year of the olympiad, and it is far more than the proof needs, @chk:php-remainders.

::: check chk:php-remainders
1. Check the claim of the case $n = 3$ on the integers $1, 4, 7, 2, 5$, and find three of them with a sum divisible by 3.
2. How many elements of $M$ does the proof of @prop:php-fourth-power need?
3. Why can the proof not stop after the first step, with 737 pairs whose products are squares?
:::
