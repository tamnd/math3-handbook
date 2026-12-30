---
title: Notes
---

## History

Formulas for $\cos n\theta$ and $\sin n\theta$ are older than complex numbers in the plane. In 1593 the Flemish mathematician Adriaan van Roomen, from Leuven, set a challenge: an equation of degree 45. François Viète saw that the equation came from writing $\sin 45\theta$ in terms of $\sin\theta$, and he solved it with this relation. He published the solution in 1595 [@oconnor2000a]. @exr:moivre-viete shows the idea for $\sin 5\theta$.

Abraham de Moivre was a French mathematician who lived in London. He gave a related formula in a paper of 1707, and the formula of @thm:moivre-formula appears in a paper of 1722 [@oconnor2004m]. He did not have the picture of Chapter 8: the geometric view of the complex numbers came only in 1797.

Leonhard Euler wrote $e^{ix} = \cos x + i\sin x$ in his book Introductio in analysin infinitorum of 1748 [@nahin2010].

## Where it goes

Chapter 10 solves $z^n = w$. De Moivre's formula shows that the solutions are $n$ points on a circle, at the corners of a regular polygon. Chapter 11 uses the powers $z^n$ on a large circle to prove that each polynomial has a root.

The sums of @thm:moivre-cos-sum are the first examples of Fourier sums, which write a periodic signal as a sum of cosines and sines. With $e^{i\theta}$ these sums become geometric series. In calculus, the formulas of @ex:moivre-cos-cubed help to integrate powers of $\cos\theta$, and the function $e^{(a + bi)t}$ with $a < 0$ describes a vibration that slowly dies out.

In Mathlib, De Moivre's formula is `Complex.cos_add_sin_mul_I_pow`. The definition of the complex exponential uses a power series, and `Complex.exp_mul_I` is @eq:moivre-euler.

## Other books

Needham [@needham2023, Chapter 1] uses $e^{i\theta}$ from the start, and explains it with the velocity of @rem:moivre-derivative. Andreescu and Andrica [@andreescu2005] have many problems on powers, multiple angles and sums of cosines. Nahin [@nahin2010] tells the history of De Moivre's formula and of Euler's formula, and gives many applications. Stillwell [@stillwell2010] places these formulas in the history of algebra and trigonometry.
