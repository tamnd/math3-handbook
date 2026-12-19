---
title: Tensor, symmetric and exterior algebras
---

A2 built the exterior algebra of a vector space, and Chapter 5 built the tensor product of two modules. This chapter puts all the tensor powers $M \otimes \dots \otimes M$ of a module $M$ over a commutative ring $R$ into one algebra $T(M)$. Its product writes one tensor after another. For $M = R^2$ with the basis $x, y$, the products of $x$ and $y$ are the words in the two letters $x$ and $y$, and $xy \neq yx$. When we make $xy = yx$ we get the polynomial ring $R[x, y]$, the symmetric algebra. When we make $x^2 = 0$ for each $x \in M$ we get the exterior algebra. Its top power gives the determinant over any commutative ring, and with it the Cayley-Hamilton theorem and the Fitting ideals of a module. When we make $x^2$ equal to a number $q(x)$, we get the Clifford algebras, among them $\mathbb{C}$ and the quaternions. @fig:talg-opening shows the first pieces of $T(R^2)$.

::: figure fig:talg-opening {fig=a6-talg-opening width=0.95}
The tensor algebra of $R^2$, with the basis $x, y$. Row $k$ holds the $2^k$ words of length $k$, a basis of $T^k(R^2) = R^2 \otimes \dots \otimes R^2$. The arrows show the product $x \cdot yx = xyx$: it writes one word after the other. The words $xy$ and $yx$ are different, so $T(R^2)$ is not commutative.
:::

## Goals

After this chapter you can:

- build the tensor algebra $T(M)$ and the free algebra on a set of letters, and use their universal property;
- compute in the symmetric algebra $S(M)$ and in the exterior algebra $\Lambda(M)$, also when $M$ is not free;
- give a basis of $\Lambda^k(R^n)$ and the series that count the ranks in $T$, $S$ and $\Lambda$;
- use the determinant over a commutative ring: invertible matrices, the adjugate, the Cayley-Hamilton theorem, and surjective endomorphisms;
- compute the Fitting ideals of a module from a presentation matrix;
- compute in a Clifford algebra, and identify $\mathbb{C}$ and the quaternions as Clifford algebras.

## Prerequisites

From Chapter 5 you need the [[tensor-product-modules|tensor product of modules]] (@def:tnsm-tensor-product, @thm:tnsm-universal, @thm:tnsm-free) and [[algebra-over-ring|algebras over a commutative ring]] (@def:tnsm-algebra, @thm:tnsm-algebra). From A4 you need [[polynomial-ring|polynomial rings]] and their universal property (@prop:pring-universal), [[module-presentation|presentation matrices]] (@def:modh-presentation, @prop:modh-change-presentation), and the minors of a matrix over a principal ideal domain (@prop:snf-minors, @thm:canf-cayley-hamilton). From A2 you need the [[exterior-algebra|exterior algebra]] of a vector space (@def:wedge-exterior-algebra, @thm:wedge-basis), symmetric powers (@def:wedge-symmetric-power) and [[quadratic-form-field|quadratic forms]] (@def:form-quadratic-field). From A1 you need the formula for the determinant (@thm:det-formula) and the adjugate (@def:adjugate, @prop:adjugate).
