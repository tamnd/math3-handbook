---
title: Tensor, symmetric and exterior algebras
---

This chapter puts all the tensor powers $M \otimes \dots \otimes M$ of a module $M$ into one algebra $T(M)$, whose product writes one tensor after another. For $M = R^2$ with the basis $x, y$, the products are the words in $x$ and $y$, and $xy \neq yx$ (@fig:talg-opening). Make $xy = yx$, and we get the polynomial ring $R[x, y]$. Make $x^2 = 0$, and we get the exterior algebra, which gives the determinant and the Fitting ideals over any commutative ring. Make $x^2 = q(x)$, and we get the Clifford algebras, among them $\mathbb{C}$ and the quaternions.

::: figure fig:talg-opening {fig=a6-talg-opening width=0.95}
The tensor algebra of $R^2$. Row $k$ holds the $2^k$ words of length $k$, a basis of $T^k(R^2)$. The arrows show the product $x \cdot yx = xyx$.
:::

## Goals

After this chapter you can:

- use the universal property of the tensor algebra and of the free algebra;
- compute in $S(M)$ and $\Lambda(M)$, also when $M$ is not free;
- use the determinant over a commutative ring: the adjugate, Cayley-Hamilton, and surjective endomorphisms;
- compute Fitting ideals from a presentation matrix;
- compute in a Clifford algebra.

## Prerequisites

You need the [[tensor-product-modules|tensor product of modules]] and [[algebra-over-ring|algebras]] (@def:tnsm-tensor-product, @def:tnsm-algebra), [[polynomial-ring|polynomial rings]] (@prop:pring-universal), [[module-presentation|presentation matrices]] (@def:modh-presentation), the [[exterior-algebra|exterior algebra]] of a vector space (@thm:wedge-basis), [[quadratic-form-field|quadratic forms]], and the determinant and adjugate of A1 (@prop:adjugate).
