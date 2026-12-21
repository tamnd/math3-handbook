---
title: Characters and the orthogonality relations
---

In Chapter 1 the plane of the triangle gave $S_3$ six matrices, and another basis of the same plane gives six other matrices. @fig:chor-opening shows the two sets. The entries differ, but the two matrices of each element have the same trace, and the six traces are $2, -1, -1, 0, 0, 0$ in both rows. A change of basis keeps traces. Is the list of traces also enough to tell two representations apart?

::: figure fig:chor-opening {fig=a8-chor-opening width=0.95}
The six elements $1, r, r^2, s_1, s_2, s_3$ of $S_3$ acting on the plane of the triangle. The top row gives their matrices in the standard basis, where $r$ is the rotation through $120^\circ$. The bottom row gives their matrices in the basis $v_1, v_2$ of two vertex vectors. Under each pair stands the common trace.
:::

This chapter answers yes, over $\mathbb{C}$. The character of a representation is the function $g \mapsto \operatorname{tr}\rho(g)$. It is constant on conjugacy classes, and it turns direct sums, duals and tensor products into sums, conjugates and products of functions. An inner product on these functions makes the characters of the irreducible representations orthonormal. These orthogonality relations carry the chapter. They give the multiplicity of each irreducible representation, a test for irreducibility, the number of irreducible representations, and the formula $|G| = \sum \chi(1)^2$. Inside the group algebra the same facts appear as central idempotents and central characters. A Go package computes the inner products exactly and splits a character into irreducible ones.

## Goals

After this chapter you can:

- compute a character from matrices, from eigenvalues, or by counting fixed points;
- find the characters of direct sums, duals, tensor products, spaces of maps, and symmetric and exterior squares;
- compute inner products of class functions and use the orthogonality relations;
- split a representation into irreducible ones by its character, and test irreducibility by $\langle \chi, \chi \rangle = 1$;
- count the irreducible representations of a group, and use $|G| = \sum \chi(1)^2$;
- write the central idempotents and the central characters of $\mathbb{C}[G]$, and invert the Fourier transform of a finite group.

## Prerequisites

From Chapter 1 you need representations (@def:rgal-representation), intertwining maps (@def:rgal-intertwining), and the permutation and regular representations (@def:rgal-permutation, @def:rgal-regular). You also need the dual, the tensor product and the identity $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$ (@def:rgal-dual, @def:rgal-tensor, @thm:rgal-hom-invariants). From Chapter 2 you need Maschke's theorem: over $\mathbb{C}$, every representation of a finite group is a direct sum of irreducible ones. From A6 you need [[schur-lemma|Schur's lemma]] and [[isotypic-component|isotypic components]] (Chapter 10), and the structure of $\mathbb{C}[G]$ (Chapter 11). From A3 you need [[conjugacy-class|conjugacy classes]] (Chapter 4) and the classes of $S_n$ (Chapter 6). From A2 you need [[hermitian-inner-product|Hermitian inner products]] (Chapter 8) and [[exterior-power|exterior powers]] (Chapter 12). From A1 you need the [[trace|trace]] and [[diagonalizable|diagonalizable]] matrices.
