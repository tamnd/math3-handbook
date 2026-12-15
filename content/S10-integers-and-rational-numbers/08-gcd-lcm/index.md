---
title: Greatest common divisor and least common multiple
---

A floor is 18 units long and 12 units wide. You want to cover it with equal square tiles, and you do not want to cut any tile. Which tiles are possible, and which is the largest? A tile of side 4 fits the width 12, but not the length 18, as @fig:gcl-opening shows. The side of a tile must divide 18 and also divide 12. The numbers that divide both are 1, 2, 3 and 6. So the largest tile has side 6, and 6 tiles cover the floor.

::: figure fig:gcl-opening {fig=s10-gcl-opening width=0.9}
Left: tiles of side 6 cover the floor of 18 by 12 with no cutting. Right: tiles of side 4 fit the width but not the length, and a strip is left over.
:::

Here is a second question. Bus A leaves the station every 4 minutes, and bus B every 6 minutes. Both leave at 08:00. When do they next leave together? The times of bus A are 4, 8, 12, 16, ... minutes after 08:00, and the times of bus B are 6, 12, 18, ... minutes after 08:00. The first time in both lists is 12. So they next leave together at 08:12.

The first question asks for the largest number that divides two numbers. The second asks for the smallest number that both numbers divide. This chapter gives these numbers names, shows three ways to find them, and uses them for fractions.

::: note {for=teachers}
The chapter defines the greatest common divisor and the least common multiple from lists, so that the meaning is clear before any method. Then it finds them from prime factorizations (Chapter 7), and last by Euclid's method of subtraction and remainders. Euclid's method is the one that computers use, and it needs no factorization. The link $\gcd(a, b) \times \operatorname{lcm}(a, b) = a \times b$ comes with a reason from the exponents. Common errors are to mix the two ideas, to think that the least common multiple is always the product, and to think that "coprime" means "both prime". The chapter works with whole numbers. The same ideas for negative numbers wait for later books.
:::

## Goals

After this chapter you can:

- find the common divisors and the greatest common divisor of two numbers, and decide whether two numbers are coprime;
- put a fraction in simplest form with the greatest common divisor;
- find the common multiples and the least common multiple of two numbers, and use it for common denominators;
- find the greatest common divisor and the least common multiple from prime factorizations, and use $\gcd(a, b) \times \operatorname{lcm}(a, b) = a \times b$;
- find the greatest common divisor of two numbers by Euclid's method.

## Before you start

You need [[factorization-into-primes|prime factorizations]] from Chapter 7. You also need divisors, multiples, division with remainder, and equal fractions from the earlier books. In this chapter, "number" means a whole number larger than 0, unless the text says otherwise.
