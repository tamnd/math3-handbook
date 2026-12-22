---
title: The spectrum of a ring
---

The polynomial $t^2(t - 1)$ is a function on a line. It is zero at $1$, it is zero twice at $0$, and at $2$ it has the value $4$. The number $90 = 2 \cdot 3^2 \cdot 5$ behaves in the same way, if you let the prime numbers be the points. It is zero at $2$ and at $5$, it is zero twice at $3$, and at $7$ it has the value $6$, its remainder (@fig:aff-opening). So on which space is the number $90$ a function?

::: figure fig:aff-opening {fig=g13-aff-opening width=0.95}
The number $90$ as a function on the prime numbers. The value at $p$ is the class of $90$ modulo $p$, and the order of the zero at $p$ is the exponent of $p$ in $90$. Between the primes there are no points, so the curve is only a drawing. It crosses the line at $2$ and $5$, and it touches the line at $3$.
:::

The space is $\operatorname{Spec}\mathbb{Z}$, and the same construction works for each commutative ring $A$. In A7 the spectrum $\operatorname{Spec} A$ was a topological space. We now add its functions. On the set $D(f)$ where $f$ has no zero, the functions are the fractions $a/f^n$. The main step is to show that such fractions glue. This makes $\operatorname{Spec} A$ a locally ringed space, and spaces of this form are the affine schemes.

Then nothing is lost. The ring can be found again as the ring of the functions on the space, and the maps between affine schemes are the ring homomorphisms in the opposite direction. This is the dictionary of G7 between affine varieties and their rings, but now for all commutative rings: for $\mathbb{Z}$, for $\mathbb{R}[x]$, and for rings with nilpotent elements. At the end of the chapter, a function on the line over $\mathbb{Z}$ has a curve as its set of zeros, and you will find the points of this curve over each small prime.

## Goals

After this chapter you can:

- list the points of $\operatorname{Spec} A$ for the rings $\mathbb{Z}$, $\mathbb{R}[x]$, $\mathbb{Z}[x]$ and $\mathbb{Z}/n$, with their residue fields, and find the values of a function;
- prove that fractions which agree on overlaps glue, and find the glued element with a relation $1 = \sum c_i f_i$;
- describe all morphisms from a locally ringed space to an affine scheme by ring homomorphisms;
- tell two closed subschemes with the same points apart, and compute an intersection by the sum of two ideals;
- find the fibre of a map of spectra, with its ring;
- show that the plane without the origin is not an affine scheme.

## Prerequisites

From this book you need Chapter 1: sheaves on a basis, locally ringed spaces, the set $X_f$ where a function is invertible, and gluing of morphisms.

From A7 you need Chapters 1 and 2: the spectrum with its topology, and [[ring-localization|localization]]. From A6 you need the [[tensor-product-algebras|tensor product]] of algebras, and from F6 the [[equivalence-of-categories|equivalence of categories]]. @sec:g13-recall lists these facts with their labels. Section 2.7 uses that a finite-dimensional algebra over a field is a product of [[local-ring|local rings]].
