---
title: Real and quaternionic representations, and the Frobenius-Schur indicator
---

Chapter 4 found that $D_4$ and $Q_8$ have the same character table (@prop:ctab-d4-q8). In both, the character $\psi$ of degree $2$ is $2, -2, 0, 0, 0$. For $D_4$ the symmetries of a square give $\psi$ with real matrices. For $Q_8$ no basis does. So the table does not tell which representations are real, but a count of squares does: six elements of $D_4$ have the square $1$, and two of $Q_8$.

::: figure fig:fsi-opening {fig=a8-fsi-opening width=0.95}
Left: $D_4$ acts on a square by real matrices. Right: the eight elements $\pm 1, \pm i, \pm j, \pm k$ of $Q_8$. Both have the character $\psi = (2, -2, 0, 0, 0)$. The elements with square $1$ are marked: six in $D_4$, two in $Q_8$.
:::

The chapter sorts the irreducible representations over $\mathbb{C}$ into three types: real, complex and quaternionic. An invariant bilinear form tells them apart: it is symmetric, absent or alternating. The Frobenius-Schur indicator $\nu(\chi) = \frac{1}{|G|}\sum_g \chi(g^2)$ is $1$, $0$ or $-1$, and it computes the type from the table and the squaring map. The same numbers count square roots in $G$ and give the factors of $\mathbb{R}[G]$.

## Goals

After this chapter you can:

- find the type of an irreducible representation, with invariant forms or with the indicator;
- count the square roots of each element of a group, and the permutations with square $1$;
- count the real classes and the real valued characters of a group;
- write $\mathbb{R}[G]$ as a product of matrix rings over $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{H}$, and compute a Schur index in small cases.

## Prerequisites

You need the dual (@def:rgal-dual), the invariant inner product (@thm:msk-invariant-inner-product), the characters of constructions and of the two squares (@prop:chor-constructions, @prop:chor-sym-alt) and the central idempotents (@thm:chor-central-idempotents). From A2 you need bilinear forms (@def:form-bilinear) and the splitting of $V \otimes V$ (@prop:wedge-tensor-square). @sec:fsi-real-algebra uses A6: @thm:artw-artin-wedderburn, @thm:csa-frobenius and @thm:csa-skolem-noether. @sec:fsi-square-roots also uses @sec:symr-lattice.
