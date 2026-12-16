---
title: Modules and their homomorphisms
---

Three structures of the earlier volumes look alike. A vector space over a field $F$ has a sum and a product by the elements of $F$. An abelian group has a sum, and an integer $n$ acts on it by $na = a + \dots + a$. A linear operator $T$ on a space $V$ makes $V$ a space on which every polynomial $f$ acts, by $f \cdot v = f(T) v$. In each case an abelian group is acted on by a commutative ring: the field $F$, the ring $\mathbb{Z}$ or the ring $F[x]$. @fig:modh-opening shows the three side by side.

::: figure fig:modh-opening {fig=a4-modh-opening width=0.95}
One idea in three forms. Left: the plane $\mathbb{R}^2$ as a module over $\mathbb{R}$, with a vector $v$ and its multiple $2v$. Middle: the group $\mathbb{Z}/6$ as a module over $\mathbb{Z}$, where $2$ acts by doubling. Right: the plane as a module over $\mathbb{R}[x]$, where $x$ acts by the rotation $T$ through a right angle.
:::

A module over a commutative ring $R$ is an abelian group with a product by the elements of $R$ that obeys the rules of a vector space. The theory of modules proves a statement once and gets it for vector spaces, for abelian groups and for operators. The isomorphism theorems of A2, A3 and Chapter 2 become one theorem. The Smith form of A2 for matrices over $F[x]$ and the Smith form of A3 for matrices over $\mathbb{Z}$ become one algorithm in Chapter 9.

The chapter builds the language. It defines modules, submodules, quotients and homomorphisms, and proves the isomorphism theorems. It studies direct sums, free modules and the rank, exact sequences and when they split, and torsion. It ends with presentations: a module given by generators and relations, as a matrix. A Go package finds the order of a module over $\mathbb{Z}$ from its matrix.

## Goals

After this chapter you can:

- recognize vector spaces, abelian groups, ideals, quotient rings and the module $V_T$ of an operator as modules;
- test a subset for a submodule and a map for a homomorphism, and form quotient modules;
- prove and use the isomorphism theorems for modules;
- compute $\operatorname{Hom}_R(M, N)$ in small cases, such as $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/m, \mathbb{Z}/n) \cong \mathbb{Z}/\gcd(m, n)$;
- tell an internal direct sum from an external one, and decide whether a submodule is a direct summand;
- work with free modules and bases, prove that the rank is well defined, and show that $\mathbb{Q}$ is not free over $\mathbb{Z}$;
- decide whether a short exact sequence splits;
- find the torsion submodule of a module over a domain;
- write a module by generators and relations, and compute the order of a module over $\mathbb{Z}$ from its matrix.

## Prerequisites

From Chapters 1 and 2 you need [[commutative-ring|commutative rings]], [[ideal|ideals]], [[ring-homomorphism|ring homomorphisms]], [[quotient-ring|quotient rings]], [[maximal-ideal|maximal ideals]] and the fact that a nonzero ring has a maximal ideal. From Chapter 3 you need [[integral-domain|domains]]. From A1 you need [[vector-space|vector spaces]], [[linear-map|linear maps]], [[basis|bases]], [[dimension|dimension]], [[matrix|matrices]] and [[determinant|determinants]]. From A2 you need [[quotient-space|quotient spaces]], [[exact-sequence|exact sequences]] (Chapter 2) and the [[module-of-operator|module of an operator]] (Chapter 7). From A3 you need [[abelian-group|abelian groups]], [[quotient-group|quotient groups]], the isomorphism theorems for groups (Chapter 3), and [[free-abelian-group|free abelian groups]] and the [[torsion-subgroup|torsion subgroup]] (Chapter 8).
