---
title: Representations of SU(2) and SO(3)
---

A solid body is stretched a little. At each point the change of shape is a quadratic form in the three coordinates,
$$ Q = ax^2 + by^2 + cz^2 + 2dyz + 2ezx + 2fxy , $$
with six coefficients. If you turn the axes, all six numbers change. But they do not mix in an arbitrary way. The sum $a + b + c$ stays the same, and to first order it measures the change of volume. The rest of the form, $Q - \frac13(a + b + c)(x^2 + y^2 + z^2)$, has five free coefficients, and these mix only among themselves (@fig:sutw-opening).

::: figure fig:sutw-opening {fig=g12-sutw-opening width=1.0}
The ellipsoid $\frac32x^2 + y^2 + \frac12z^2 = 1$ and the two parts of its quadratic form. The first part is $x^2 + y^2 + z^2$, which no rotation changes. The second part is $\frac12(x^2 - z^2)$ with the trace $0$. On the shaded part of the sphere it is positive.
:::

So six numbers split into one and five. Can the five split again? Section 6.1 shows that they cannot. Then we ask the general question. Rotations act on a vector space, for example on cubic forms or on functions on a sphere. Into which smallest pieces does the space split?

Section 6.3 lists all irreducible representations of $SU(2)$ and $SO(3)$: there is one for each dimension, or for each odd dimension. Section 6.4 finds the pieces of a representation from one function, its character. Then we split tensor products and the functions on the sphere, and we compute the matrices. The Link section restricts the representations to the finite groups of A8.

## Goals

After this chapter you can:

- compute a character, and read from it the irreducible parts;
- split a tensor product;
- split a polynomial on $\mathbb{R}^3$ into harmonic parts;
- compute the matrix of a rotation in each irreducible representation;
- decide if a representation is of real, complex or quaternionic type.

## Prerequisites

Chapters 1, 2 and 5. From G4 Chapter 12: the map $SU(2) \to SO(3)$. From A9 Chapter 2: the irreducible modules of $\mathfrak{sl}_2$. From N3 Chapter 14: the Stone-Weierstrass theorem.
