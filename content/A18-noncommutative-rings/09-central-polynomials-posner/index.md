---
title: Central polynomials and Posner's theorem
---

The square of a commutator of $2 \times 2$ matrices is a scalar matrix, and it is not always $0$. A polynomial with this property is a central polynomial. We build one for each size $n$, the Formanek polynomial $G_n$ of degree $n^2$, with integer coefficients that work over every field. With it we prove Rowen's theorem: in a semiprime algebra with a polynomial identity, every nonzero ideal contains a nonzero central element. Posner's theorem follows: a prime algebra with an identity has a ring of central fractions that is a central simple algebra of dimension $n^2$ over its center. The number $n$ is the PI-degree. As an example, two or more generic $n \times n$ matrices generate a domain of PI-degree $n$. @fig:cpol-opening shows values of $[x, y]$ and of its square.

::: figure fig:cpol-opening {fig=a18-cpol-opening width=0.9}
Values in $M_2(\mathbb{Q})$. The dots on the line are values of $[x, y]^2$. They are $-8 I$ for the matrices $a, b$ of @fig:plyi-opening, $-I$ for $x = E_{11}$ and $y = E_{12} + E_{21}$, $0$ for $x = E_{11}$ and $y = E_{12}$, and $I$ for $x = E_{12}$ and $y = E_{21}$. The squares off the line are values of $[x, y]$: $E_{12}$ and $E_{12} - E_{21}$. An arrow goes from each of them to its square.
:::

## Goals

After this chapter you can:

- test a polynomial on all matrix rings at once with generic matrices;
- define the Formanek polynomial $G_n$ and prove that its values on $M_n(C)$ are scalar matrices;
- prove that $G_n$ vanishes on smaller matrix rings and is not an identity of $M_n(k)$;
- prove Amitsur's theorem that $J(R[t]) = N[t]$ for a nil ideal $N$ of $R$;
- prove Rowen's theorem on ideals of semiprime PI-algebras and Posner's theorem on prime PI-algebras;
- compute the PI-degree of an algebra that is free of finite rank over its center;
- show that the ring of generic matrices is a domain, and find its PI-degree.

## Prerequisites

From Chapter 8 you need polynomial identities, the [[standard-identity|standard polynomials]], linearization and extension of scalars (@def:plyi-identity, @prop:plyi-linearization, @prop:plyi-extension, @prop:plyi-standard). You also need the staircase (@prop:plyi-staircase), the theorem of Amitsur and Levitzki (@thm:plyi-amitsur-levitzki) and [[kaplansky-pi-theorem|Kaplansky's theorem]] (@thm:plyi-kaplansky). You need [[prime-ring|prime]] and [[semiprime-ring|semiprime rings]] (@prop:prsr-first-examples), [[primitive-ring|primitive rings]] and primitive ideals (@def:prmt-primitive, @prop:prmt-basic, @prop:prmt-radical), [[ring-of-fractions|rings of left fractions]] (@def:oreq-left-fractions, @thm:oreq-localization) and [[goldie-ring|Goldie's theorem]] (@thm:gold-goldie). You need the [[jacobson-radical|Jacobson radical]] and Nakayama's lemma (A6, @thm:jrad-characterizations, @thm:jrad-nakayama), [[central-simple-algebra|central simple algebras]] (A6, @def:csa-central-simple, @prop:csa-dimension-square) and tensor products of free modules (A6, @thm:tnsm-free). You need [[polynomial-ring|polynomial rings]] and their roots (A4, @prop:pring-universal, @thm:pring-roots), fields with a root (A4, @cor:rquo-root-exists) and [[companion-matrix|companion matrices]] (A2, @def:rcf-companion, @thm:rcf-cyclic-companion).
