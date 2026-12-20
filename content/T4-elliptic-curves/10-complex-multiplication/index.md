---
title: A first look at complex multiplication
---

The square lattice $\mathbb{Z}[i]$ is carried to itself by multiplication with $i$, a quarter turn. The triangular lattice $\mathbb{Z}[\omega]$, with $\omega = (-1 + \sqrt{-3})/2$, is carried to itself by $\omega$, a third of a turn (@fig:cmul-opening). A typical lattice has no such symmetry.

::: figure fig:cmul-opening {fig=t4-cmul-opening width=0.95}
Left: the 21 points of $\mathbb{Z}[i]$ in the disc $|z| \le 2.3$, and the quarter turn $z \mapsto iz$ that maps the point $2 + i$ to $-1 + 2i$. Right: the 19 points of $\mathbb{Z}[\omega]$ in the same disc, and the turn $z \mapsto \omega z$ by $120$ degrees that maps $2$ to $2\omega$.
:::

By Chapter 8 these two lattices are the curves $y^2 = x^3 - x$ and $y^2 = x^3 + 1$ over $\mathbb{C}$, and the rotations are endomorphisms outside $\mathbb{Z}$. Curves with such extra endomorphisms are the curves with complex multiplication. Their lattices are $\mathbb{Z} + \mathbb{Z}\tau$ with $\tau$ a root of a quadratic equation, and their endomorphism rings are orders in imaginary quadratic fields.

Gauss's class number $h(D)$, defined by binary quadratic forms, counts the lattices with a given order. The values $j(\tau)$ are algebraic integers of degree $h(D)$, and they are rational exactly for 13 orders. One of them explains why $e^{\pi\sqrt{163}}$ is within $10^{-12}$ of an integer. Over $\mathbb{F}_p$, complex multiplication proves Gauss's formula for the number of points of $y^2 = x^3 - x$.

## Goals

After this chapter you can:

- find the endomorphism ring of a lattice, and decide whether a curve over $\mathbb{C}$ has complex multiplication;
- compute the discriminant and the conductor of an order in an imaginary quadratic field;
- reduce a positive definite binary quadratic form, list the reduced forms of a discriminant, and find the class number;
- compute $j(\tau)$ for imaginary quadratic $\tau$ by the $q$-series, and the Hilbert class polynomial of a small discriminant;
- count the points of $y^2 = x^3 - x$ and $y^2 = x^3 + 1$ over $\mathbb{F}_p$ from a factorization of $p$.

## Prerequisites

From Chapter 2 you need the [[j-invariant-weierstrass|j-invariant]] (@def:glaw-j-invariant) and @thm:glaw-j-classifies. From Chapter 6 you need the [[frobenius-endomorphism|Frobenius endomorphism]] (@def:ecff-frobenius), its [[trace-of-frobenius|trace]] (@def:ecff-trace), Hasse's bound (@thm:ecff-hasse) and [[supersingular-curve|supersingular curves]] (@def:ecff-supersingular). From Chapter 8 you need [[homothetic-lattices|homothetic lattices]] (@def:ctor-homothetic), @thm:ctor-j-agree and the maps between tori (@thm:ctor-maps). From Chapter 9 you need the [[curve-endomorphism-ring|endomorphism ring]] (@def:isog-endomorphism-ring) and its classification (@thm:isog-endomorphism-classification).

From N5, Chapter 13 you need the [[modular-group|modular group]] (@def:ell-modular-group), its fundamental domain (@prop:ell-fundamental-domain) and the [[j-invariant|modular j-invariant]] (@def:ell-j-invariant). From A4 you need [[quadratic-integer-ring|quadratic integer rings]] (@def:idom-quadratic-ring) and [[ideal|ideals]] (@def:rng-ideal). From T1 you need the [[gaussian-integer|Gaussian integers]] (@def:sqs-gaussian-integer) and the count of sums of two squares (@prop:sqs-r2). From A1 you need [[quadratic-form|quadratic forms]].
