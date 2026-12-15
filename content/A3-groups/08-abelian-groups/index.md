---
title: Finitely generated abelian groups
---

Mark the points of the plane with integer coordinates, and label each point $(x, y)$ with the number $x + 2y$ modulo 5, as in @fig:fab-opening. The points labelled $0$ form a smaller grid $L$, spanned by $(3, 1)$ and $(1, 2)$, and every other label repeats along $L$. The shaded parallelogram of $(3, 1)$ and $(1, 2)$ holds exactly one point with each label. The labels form the group $\mathbb{Z}/5$, the quotient $\mathbb{Z}^2 / L$, and its order $5$ is the area of the parallelogram, the determinant $3 \cdot 2 - 1 \cdot 1$.

::: figure fig:fab-opening {fig=a3-fab-opening width=0.8}
The point $(x, y)$ of $\mathbb{Z}^2$ is labelled $x + 2y \bmod 5$. The large dots, labelled $0$, form the sublattice $L$ spanned by $(3, 1)$ and $(1, 2)$, drawn as arrows. The shaded parallelogram holds one point of each label, and its area is $\det = 5$.
:::

Every finitely generated abelian group arises in this way, as a grid $\mathbb{Z}^n$ modulo a smaller grid of relations. This chapter finds all of them. Row and column operations with integers, which are Euclid's algorithm in matrix form, bring the relations to a diagonal form, the Smith form. From it we read off the group as a product of cyclic groups $\mathbb{Z}^s \times \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ with each $d_i$ dividing the next. The Chinese remainder theorem splits the factors further into cyclic groups of prime power order. Counting elements shows that both lists are determined by the group. As an application we find the structure of the groups $U(n)$ of units modulo $n$, and we decide for which $n$ they are cyclic.

## Goals

After this chapter you can:

- write an abelian group additively, and describe a finitely generated one by generators and relations;
- find the torsion subgroup of an abelian group;
- decide whether a list of vectors is a basis of $\mathbb{Z}^n$, and explain why the rank is well defined;
- compute the Smith form of a matrix of integers, with its transforming matrices, and check it with the minors;
- read off a finitely generated abelian group from a relation matrix, and find the index of a sublattice;
- convert between invariant factors and elementary divisors, and list the abelian groups of a given order;
- find the structure of $U(n)$ and its exponent, and decide whether it is cyclic.

## Prerequisites

From F1 you need division with remainder (@thm:division-algorithm), the [[greatest-common-divisor|greatest common divisor]] and Bézout's identity (@thm:bezout), unique factorization (@thm:fundamental-theorem-arithmetic) and Euler's function (@def:euler-phi). From A1 you need [[elementary-matrix|elementary matrices]] (@def:elementary-matrix), [[determinant|determinants]] (@def:determinant) and the adjugate (@prop:adjugate). From Chapters 1 to 7 you need [[cyclic-group|cyclic groups]], [[quotient-group|quotient groups]] and the first isomorphism theorem, and the Chinese remainder theorem in the form $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ (@thm:sdp-crt).
