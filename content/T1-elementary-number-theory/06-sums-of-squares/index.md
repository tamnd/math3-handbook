---
title: Sums of two and of four squares
---

Which numbers are sums of two squares? The number 5 is $2^2 + 1^2$, and 25 is both $5^2 + 0^2$ and $4^2 + 3^2$. The number 3 is not a sum of two squares, and neither is 21. Each way to write $n = x^2 + y^2$ is a point with integer coordinates on the circle of radius $\sqrt n$, as in @fig:sqs-opening.

::: figure fig:sqs-opening {fig=t1-sqs-opening width=0.95}
The points with integer coordinates on the circles $x^2 + y^2 = n$ for $n = 5$, $25$ and $65$. Signs and order count, so $5 = (\pm 2)^2 + (\pm 1)^2 = (\pm 1)^2 + (\pm 2)^2$ gives 8 points.
:::

Fermat found the answer for primes in 1640: an odd prime is a sum of two squares exactly when it leaves the remainder 1 on division by 4. This chapter proves his claim twice, once with the pigeonhole principle and once with a single involution. Then it finds all sums of two squares, counts the points on each circle with the Gaussian integers $a + bi$, and proves Lagrange's theorem that every positive integer is a sum of four squares. It ends with three squares and with Waring's problem for cubes and higher powers.

## Goals

After this chapter you can:

- decide whether $n$ is a sum of two squares from its factorization, and count the ways;
- write a prime $p \equiv 1 \pmod 4$ as $x^2 + y^2$ fast, from a square root of $-1$ modulo $p$;
- divide with remainder in $\mathbb{Z}[i]$, run Euclid's algorithm there, and list the Gaussian primes;
- prove that every positive integer is a sum of four squares, and that $4^a(8b + 7)$ is not a sum of three;
- state Waring's problem and the values $g(2) = 4$, $g(3) = 9$ and $g(4) = 19$.

## Prerequisites

From F1 you need [[prime|primes]], [[congruence|congruences]], [[euclid-lemma|Euclid's lemma]] and its proof by [[bezout-identity|Bézout's identity]], the [[fundamental-theorem-of-arithmetic|fundamental theorem of arithmetic]], and the [[pigeonhole-principle|pigeonhole principle]] (@cor:card-pigeonhole). From Chapter 3 you need that $-1$ is a square modulo an odd prime $p$ exactly when $p \equiv 1 \pmod 4$ (@sec:qres-minus-one-two), and Euler's criterion (@thm:qres-euler-criterion). @sec:sqs-gaussian uses complex numbers $a + bi$ and their absolute value from school.
