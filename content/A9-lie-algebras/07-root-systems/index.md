---
title: Root systems
---

Take a finite set of vectors in the plane, and let each vector have a mirror: the line through $0$ orthogonal to it. Suppose that each mirror sends the set to itself, and that it moves every vector of the set by an integer multiple of the vector to which it belongs. Suppose also that the set is not contained in one line, and that a line through $0$ contains at most two of the vectors. How many such sets are there? There are four, up to linear maps that keep these integers (@fig:rsys-opening).

::: figure fig:rsys-opening {fig=a9-rsys-opening width=1}
The four root systems of rank $2$: (a) $A_1 \times A_1$ with $4$ roots, (b) $A_2$ with $6$, (c) $B_2$ with $8$, (d) $G_2$ with $12$. In (c) and (d) the long roots are drawn in ink. All other roots are drawn in color.
:::

Chapter 6 found such sets inside semisimple Lie algebras. This chapter forgets the algebras and studies the sets of vectors by plane and Euclidean geometry. We allow any dimension. We find that a few of the vectors, the simple roots, determine all the others. At the end we return to the algebras: a semisimple algebra is simple exactly when its set of roots does not split into two orthogonal parts.

## Goals

After this chapter you can:

- check the axioms of a root system for a given set of vectors;
- find the angle and the ratio of the lengths of two roots from two integers;
- prove that there are exactly four root systems of rank $2$;
- find the positive roots and the simple roots that belong to a vector, and prove that the simple roots form a base;
- match bases with Weyl chambers;
- build all positive roots from the simple roots, and compute their heights;
- split a root system into irreducible parts, and decide whether a semisimple Lie algebra is simple from its roots;
- write down the root systems $A_n$, $B_n$, $C_n$ and $D_n$ with a base for each.

## Prerequisites

From Chapter 6 you need the [[lie-algebra-root|roots]] of a semisimple algebra, the coroots, the Euclidean space of the roots (@thm:rtsp-euclidean) and the table of @prop:rtsp-classical-roots. Section 7.8 uses the ideals of a semisimple algebra from Chapter 4. From A1 you need [[inner-product|inner products]] and [[householder-reflection|Householder reflections]] (Chapter 10). From F1 you need [[equivalence-relation|equivalence relations]] and [[hasse-diagram|Hasse diagrams]] (Chapter 6). The proofs in Sections 7.3 to 7.7 use no Lie algebra.

## Conventions

A Euclidean space is a real vector space $E$ of finite dimension with an inner product $(\,\cdot\,, \cdot\,)$, and we take $E \neq 0$. The length of $v \in E$ is $\sqrt{(v, v)}$. In $\mathbb{R}^n$ we use the standard inner product, and $\varepsilon_1, \dots, \varepsilon_n$ is the standard basis. For $v \in E$ and a nonzero $\alpha \in E$ we write
$$ \langle v, \alpha \rangle = \frac{2(v, \alpha)}{(\alpha, \alpha)} . $$ {#eq:rsys-pairing}
This is the symbol of Chapter 6. It is linear in the first place and not in the second. It does not change when we multiply the inner product by a positive number.
