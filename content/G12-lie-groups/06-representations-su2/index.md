---
title: Representations of SU(2) and SO(3)
---

A solid body is stretched a little. At each point the change of shape is a quadratic form in the three coordinates,
$$ Q = ax^2 + by^2 + cz^2 + 2dyz + 2ezx + 2fxy , $$
with six coefficients. If you turn the axes, all six numbers change. But they do not mix in an arbitrary way. The sum $a + b + c$ stays the same, and to first order it measures the change of volume. The rest of the form, $Q - \frac13(a + b + c)(x^2 + y^2 + z^2)$, has five free coefficients, and these mix only among themselves (@fig:sutw-opening).

::: figure fig:sutw-opening {fig=g12-sutw-opening width=1.0}
The ellipsoid $\frac32x^2 + y^2 + \frac12z^2 = 1$ and the two parts of its quadratic form. The first part is $x^2 + y^2 + z^2$, which no rotation changes. The second part is $\frac12(x^2 - z^2)$ with the trace $0$. On the shaded part of the sphere it is positive.
:::

So six numbers split into one and five. Can the five split again? Section 6.1 shows that they cannot. Then we ask the general question. A group of rotations acts on a vector space, for example on quadratic forms, on cubic forms or on functions on a sphere. Into which smallest pieces does the space split, and how do we find them?

Section 6.2 fixes the language of representations and characters. Section 6.3 lists all irreducible representations of $SU(2)$ and $SO(3)$: there is one for each dimension, or for each odd dimension. Section 6.4 finds the pieces of a representation from one function, its character. Section 6.5 splits tensor products, and Section 6.6 splits the functions on the sphere. Sections 6.7 and 6.9 compute the matrices. Section 6.8 decides which representations have a real form. The Link section restricts the representations to the finite groups of A8.

## Goals

After this chapter you can:

- decide which representation of $SU(2)$ or $SO(3)$ is irreducible, and name it;
- compute a character, and read from it the irreducible parts;
- split a tensor product, and write down the maps onto its parts;
- write a polynomial on $\mathbb{R}^3$ as a sum of harmonic polynomials times powers of $x^2 + y^2 + z^2$;
- compute the matrix of a rotation in each irreducible representation;
- decide if a representation is of real, complex or quaternionic type.

## Prerequisites

From Chapters 1 and 2: the differential of a homomorphism and the exponential map. From Chapter 5: averages over a compact group. From G4 Chapter 12: the map $SU(2) \to SO(3)$. From A9 Chapter 2: the irreducible modules of $\mathfrak{sl}_2$. From N3 Chapter 14: the Stone-Weierstrass theorem. From A2: the tensor product.
