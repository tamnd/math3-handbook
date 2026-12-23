---
title: Primes in arithmetic progressions
---

Write the numbers on a spiral with eight rays, so that each turn has eight numbers. A ray is then a class modulo 8. In @fig:anpr-opening the primes below 400 are marked. After the prime 2 they are all on the four odd rays.

::: figure fig:anpr-opening {fig=t3-anpr-opening width=0.7}
The primes below 400 on a spiral with eight rays, one ray for each class modulo 8. The marks show the classes 1, 3, 5 and 7: circles, squares, diamonds and triangles. The prime 2 is the only prime on an even ray.
:::

The classes 1, 3, 5 and 7 have 15, 20, 22 and 20 primes below 400. Up to $10^6$ they have 19 552, 19 653, 19 623 and 19 669. Do these four lists go on forever, and do they stay of nearly the same length?

Dirichlet proved in 1837 that no such list ends. His proof moves the question to one point: each character $\chi \ne \chi_0$ of Chapter 4 has a function $L(s, \chi)$, and one must show that $L(1, \chi) \ne 0$. For real characters this needs a new idea, and we prove an explicit lower bound for $L(1, \chi)$.

Then we count. The classes prime to $q$ have the same share of the primes in the limit. But the small differences between them are not random: in our tables classes that contain no squares are ahead most of the time.

## Goals

After this chapter you can:

- say why everything depends on the numbers $L(1, \chi)$;
- prove that $L(1, \chi) \ne 0$ for complex and for real characters;
- prove Dirichlet's theorem with the sum of $\frac{\log p}{p}$ over a class;
- deduce the prime number theorem for a class;
- explain why the squares of primes make some classes fall behind;
- find primes with given Legendre symbols;
- count primes by classes with a sieve.

## Prerequisites

From Chapter 4 you need the orthogonality of characters (@thm:anch-orthogonality), the inequality of Pólya and Vinogradov (@thm:anch-polya-vinogradov) and the first properties of $L(s, \chi)$ (@prop:anch-l-basic, @prop:anch-continuation). Chapter 1 gives partial summation, Landau's lemma (@thm:ands-landau) and the theorems of Mertens (@thm:ands-mertens). Section 5.6 uses the Tauberian theorem of Chapter 3 (@thm:anpt-tauberian). The letter $p$ is always a prime, and $q \ge 1$ is the modulus.
