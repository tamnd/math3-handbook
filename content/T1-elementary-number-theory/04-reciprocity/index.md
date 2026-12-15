---
title: Quadratic reciprocity
---

Take the odd primes $p = 7$ and $q = 11$, and draw the lattice points $(x, y)$ with $1 \leq x \leq 3$ and $1 \leq y \leq 5$, as in @fig:rcp-opening. The diagonal from $(0, 0)$ to $(7/2, 11/2)$ passes through no lattice point. It leaves 8 points below and 7 above, 15 in all. This picture decides two questions at once: is 7 a square modulo 11, and is 11 a square modulo 7?

::: figure fig:rcp-opening {fig=t1-rcp-opening width=0.55}
The 15 lattice points of the rectangle $1 \leq x \leq 3$, $1 \leq y \leq 5$ for $p = 7$ and $q = 11$. The diagonal of slope $11/7$ leaves 8 points below (blue) and 7 above (orange). The total $3 \cdot 5 = 15$ is odd, so $\left(\frac{7}{11}\right)$ and $\left(\frac{11}{7}\right)$ differ.
:::

The answer is the law of quadratic reciprocity. For two odd primes $p$ and $q$, the symbols $\left(\frac{p}{q}\right)$ and $\left(\frac{q}{p}\right)$ are equal, unless both primes are $\equiv 3 \pmod 4$, and then they are opposite. Euler found the law from tables, Legendre stated it in the form we use, and Gauss proved it first, in 1796. He called it the fundamental theorem, and he gave eight proofs of it.

This chapter states the law and shows how it computes Legendre symbols, with no square roots and no large powers. We then give two proofs. The first counts lattice points, as in the picture above, with Eisenstein's lemma. The second uses Gauss sums, the sums of the $\pm 1$ of the Legendre symbol weighted by powers of a root of unity, and it works with polynomials modulo $q$. The Jacobi symbol extends the Legendre symbol to odd moduli and computes it like Euclid's algorithm. We end with the primes that divide $n^2 + 1$ and other polynomials, and with Pépin's test for Fermat numbers.

## Goals

After this chapter you can:

- state the law of quadratic reciprocity and its two supplements, and use them to compute Legendre symbols;
- find the primes $p$ for which a given $a$ is a square modulo $p$, as classes of $p$ modulo $4|a|$;
- prove the law by counting lattice points with Eisenstein's lemma;
- compute a quadratic Gauss sum, prove $g^2 = \left(\frac{-1}{p}\right) p$, and prove the law with Gauss sums;
- compute a Jacobi symbol without factoring, and know why it can be 1 for a nonsquare;
- describe the primes that divide the values of $n^2 + 1$, $n^2 - 2$ and $n^2 + n + 1$.

## Prerequisites

From Chapter 3 you need [[quadratic-residue|quadratic residues]], the [[legendre-symbol|Legendre symbol]], [[euler-criterion|Euler's criterion]], [[gauss-lemma-residues|Gauss's lemma]], the values of $\left(\frac{-1}{p}\right)$ and $\left(\frac{2}{p}\right)$ (@thm:qres-supplements) and the sum of @prop:qres-quadratic-sum. From Chapter 1 you need [[unit-mod-n|units]] and [[polynomial-congruence|polynomial congruences]]. From F1 you need [[congruence|congruences]], the [[euclidean-algorithm|Euclidean algorithm]], [[fermat-little-theorem|Fermat's little theorem]] and [[binomial-coefficient|binomial coefficients]]. @sec:rcp-gauss-sums uses the complex roots of unity $e^{2\pi i k/p}$ from school.
