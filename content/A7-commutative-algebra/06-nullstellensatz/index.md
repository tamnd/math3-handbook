---
title: Hilbert's Nullstellensatz
---

The equation $x^2 + y^2 + 1 = 0$ has no real solution, since the left side is at least $1$ at every real point. Yet the polynomial $x^2 + y^2 + 1$ generates a proper ideal of $\mathbb{R}[x, y]$, so no algebra with real coefficients turns the equation into $1 = 0$. Over the complex numbers the same equation has a whole curve of solutions (@fig:nlst-opening). When does a system of polynomial equations have a solution, and how can the ideal of the polynomials tell?

::: figure fig:nlst-opening {fig=a7-nlst-opening width=0.85}
The solutions of $x^2 + y^2 + 1 = 0$. The real plane, on the left, contains none. On the right is a slice of $\mathbb{C}^2$, the points $(s, it)$ with $s$ and $t$ real. There the equation reads $t^2 - s^2 = 1$, a hyperbola through $(0, i)$ and $(0, -i)$.
:::

The answer of this chapter is Hilbert's Nullstellensatz, the theorem of zeros. Over an algebraically closed field, a system $f_1 = \dots = f_m = 0$ has no solution only when some combination $g_1 f_1 + \dots + g_m f_m$ equals $1$. A polynomial that vanishes at every solution has a power in the ideal. So the varieties of A4 and the radical ideals of a polynomial ring are two descriptions of the same objects. The proof rests on a fact about fields, Zariski's lemma. The same methods give the dimension of a variety, and the finite residue fields of $\mathbb{Z}[x_1, \dots, x_n]$.

## Goals

After this chapter you can:

- prove Zariski's lemma, and find the residue fields of an affine algebra;
- list the maximal ideals of $k[x_1, \dots, x_n]$ over an algebraically closed field $k$, and of $\mathbb{R}[x, y]$;
- state and prove the weak and the strong form of the Nullstellensatz, and use the Rabinowitsch trick;
- translate between radical ideals and affine varieties, prime ideals and irreducible varieties, maximal ideals and points;
- find a Noether normalization of an affine algebra by a change of variables, and explain why a projection may fail to be finite;
- compute the dimension of an affine domain as a transcendence degree;
- decide whether a ring is a Jacobson ring, and describe the maximal ideals of $\mathbb{Z}[x]$ and their finite residue fields;
- search for a certificate $1 = g_1 f_1 + \dots + g_m f_m$ by linear algebra, and say how large its degree can be.

## Prerequisites

From A4 you need [[multivariate-polynomial-ring|polynomial rings in several variables]] (Chapter 5) and [[affine-variety|affine varieties]] with the [[hilbert-basis-theorem|Hilbert basis theorem]] (Chapter 11). From A5 you need the [[algebraically-closed-field|algebraic closure]], [[algebraically-independent|algebraic independence]] and the [[transcendence-degree|transcendence degree]] (Chapter 11). From this book you need the [[prime-spectrum|spectrum]] and the [[krull-dimension|Krull dimension]] (Chapter 1), localization at the powers of one element (Chapter 2), and [[finite-algebra|finite algebras]] over a field (Chapter 3). Chapter 5 is used in every section, mainly [[integral-extension|integral extensions]], fields in an integral extension, lying over and going down.
