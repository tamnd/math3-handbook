---
title: Quadratic residues and the Legendre symbol
---

Square the numbers $1, 2, \dots, 12$ modulo 13. The results are $1, 4, 9, 3, 12, 10, 10, 12, 3, 9, 4, 1$. Only six classes appear, 1, 3, 4, 9, 10 and 12, and each appears twice, since $x$ and $13 - x$ have the same square. @fig:qres-opening draws the squaring map as arrows. The six classes that are hit are the quadratic residues modulo 13, and the six that are missed are the nonresidues.

::: figure fig:qres-opening {fig=t1-qres-opening width=0.5}
The squares modulo 13. An arrow goes from each $x$ on the outer circle to $x^2 \bmod 13$ on the inner circle. The six residues 1, 3, 4, 9, 10 and 12 (orange) receive two arrows each, and the other six classes receive none.
:::

Which classes are squares modulo a prime $p$? A table of squares answers this for one $p$ at a time, with $p$ multiplications. This chapter gives better answers. Euler's criterion decides whether $a$ is a square with one power, $a^{(p-1)/2}$, and the Legendre symbol writes the answer as $\pm 1$. We then find the primes for which $-1$ and $2$ are squares, with Gauss's lemma. With these facts we prove that there are infinitely many primes in some progressions.

Knowing that a square root exists is not the same as finding it. For $p \equiv 3 \pmod 4$ one power gives it, and for other primes the Tonelli-Shanks algorithm does. We then solve quadratic congruences modulo any $n$, and we end with sums of Legendre symbols. They count the points on a circle modulo $p$ and bound the least nonresidue. Chapter 4 continues with the law of quadratic reciprocity, which relates the questions "is $p$ a square modulo $q$?" and "is $q$ a square modulo $p$?".

## Goals

After this chapter you can:

- list the quadratic residues modulo a prime, and use the rules for their products;
- compute a Legendre symbol with Euler's criterion and with Gauss's lemma;
- decide for which primes $-1$, $2$ and $-2$ are squares, and use this to find infinitely many primes in a progression;
- compute a square root modulo a prime with the Tonelli-Shanks algorithm;
- count the solutions of a quadratic congruence modulo any $n$;
- evaluate simple sums of Legendre symbols, and bound the least nonresidue.

## Prerequisites

From Chapter 1 you need [[unit-mod-n|units modulo n]], [[lagrange-root-bound|Lagrange's bound on the roots]] of a polynomial congruence, [[wilson-theorem|Wilson's theorem]], [[hensel-lifting|Hensel lifting]], the root count of @prop:zn-root-count and [[modular-exponentiation|repeated squaring]]. From Chapter 2 you need [[multiplicative-order|orders]], [[primitive-root|primitive roots]] and the units modulo $2^k$ (@prop:ord-two-power). From F1, Chapter 9, you need [[fermat-little-theorem|Fermat's little theorem]] and the [[chinese-remainder-theorem|Chinese remainder theorem]].
