---
title: Minkowski's geometry of numbers
---

An ideal of $\mathcal{O}_K$ may have no generator. How near to a generator can we come? In @fig:geon-opening the elements of an ideal of $\mathbb{Z}[\sqrt{-5}]$ are dots in the plane, one dot for each parallelogram of a fixed area. A disc around $0$ that is large enough must contain a dot other than $0$. How large the disc must be depends only on the area. So one constant is good for all ideals of the ring.

::: figure fig:geon-opening {fig=t2-geon-opening width=0.8}
The ideal $\mathfrak{a} = (7, 3 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$ in the complex plane. The shaded cell has the area $7\sqrt5$. The smallest disc around $0$ that contains another element has the radius $\sqrt{14} = 3.74\ldots$. The dashed circle of radius $4.46\ldots$ is where the argument of this chapter guarantees an element.
:::

This chapter turns the drawing into a theorem for every number field. The tool is Minkowski's theorem. A convex symmetric body with enough volume contains a point of a lattice other than $0$. We first prove it for lattices in $\mathbb{R}^n$, with no number field in sight, and test it on sums of squares. Then all embeddings of a field together make its ideals into lattices. The volume of a cell is the square root of the discriminant, up to a power of $2$. The results are a small element in each ideal, a ramified prime in every field except $\mathbb{Q}$, and the theorem that only finitely many fields have a given discriminant.

## Goals

After this chapter you can:

- decide whether a group of vectors is a lattice, and compute covolumes from a basis or from an index;
- prove Blichfeldt's lemma and Minkowski's theorem, and say which hypotheses are needed;
- choose a lattice and a convex set to prove a statement about integers;
- draw the lattice of an ideal with the canonical embedding, and compute its covolume;
- compute the Minkowski bound of a field, and find a shortest element of an ideal in an imaginary quadratic field;
- prove that $\lvert d_K \rvert > 1$ for $K \neq \mathbb{Q}$, and that finitely many fields have a bounded discriminant.

## Prerequisites

From Chapters 1 and 2 of this volume you need the embeddings, the signature and the [[integral-basis|integral bases]] of a number field, and the discriminant $d_K$ as the square of a determinant. From Chapters 3 and 4 you need the [[norm-of-ideal|norm of an ideal]] and the fact that the ramified primes are the divisors of $d_K$. From N2 you need [[jordan-measurable|Jordan measurable]] sets with their volume and iterated integrals (Chapter 10), and linear changes of variables, polar coordinates and the volume of the ball (Chapter 11). From A3 you need the index of a subgroup of $\mathbb{Z}^n$ as a determinant (Chapter 8).

The first half of the chapter, through @sec:geon-first-uses, uses no number fields. In the second half $n$ is the degree $[K : \mathbb{Q}]$, and $r_1$ and $r_2$ are the numbers of the signature.
