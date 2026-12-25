---
title: Notes
---

## History

Euler solved the equation $x^3 = 1$ in his Elements of Algebra of 1770 [@euler1984]. He divided $x^3 - 1$ by $x - 1$ and solved the quadratic equation $x^2 + x + 1 = 0$. In his notation the two new roots are $\frac{-1 + \sqrt{-3}}{2}$ and $\frac{-1 - \sqrt{-3}}{2}$. In this book we write them as $-\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$, because of @pit:uni-root-sign. Euler then noted that every number has three cube roots.

The link between the roots of unity and the regular polygons gave the first new construction of a regular polygon since the Greeks. Gauss found, before he left Göttingen in 1798, that the regular polygon with 17 sides can be drawn with a ruler and a compass. He put the method in Section VII of his Disquisitiones Arithmeticae of 1801 [@oconnor1996b]. Gauss also stated for which numbers of sides the construction is possible, and the list does not contain 7 or 9 [@stillwell2010].

## Where it goes

Chapter 11 starts from the factors of $z^n - 1$. Every polynomial with complex coefficients splits into factors of the form $z - c$, and the $n$-th roots of unity are the roots of one example. The sums of @sec:sums-and-products are a first case of the formulas of Viète that join the roots of a polynomial to its coefficients.

The sum rule @prop:uni-power-sums is the base of the discrete Fourier transform of N8 Fourier Analysis. That transform writes a list of $n$ numbers as a combination of the lists $1, \omega^k, \omega^{2k}, \dots$, and it is the method by which computers handle sound and pictures. The polynomial whose roots are the primitive $n$-th roots of unity has integer coefficients. The algebra volumes study it, and they prove the statement of Gauss on regular polygons.

In the Lean library of this book the $n$-th roots of unity form the group `rootsOfUnity n` of units of the complex numbers, and a primitive one satisfies `IsPrimitiveRoot`. The number $\omega$ of @eq:uni-omega is a primitive root by `Complex.isPrimitiveRoot_exp`.

## Other books

Andreescu and Andrica [@andreescu2005] have a full chapter on roots of unity, with many problems from competitions. Needham [@needham2023] draws the roots of unity and the polygons as turns of the plane. Rusczyk [@rusczyk2009] uses roots of unity to solve problems of geometry and of counting. Stillwell [@stillwell2010] tells the history of the constructions of regular polygons.
