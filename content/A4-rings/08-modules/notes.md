---
title: Notes
---

## History

Dedekind's memoir of 1877 on algebraic integers works with modules as well as ideals [@dedekind1996]. For him a module was a set of complex numbers closed under sums and differences, which is a module over $\mathbb{Z}$ in the language of this chapter. Its first chapter collects auxiliary theorems on these modules, and the later chapters use them to study the ideals of a ring of algebraic integers.

Noether made modules the base of the theory of ideals [@noether1927]. She took a module with a set of operators that act on it, and proved the isomorphism theorems once in that setting. The ideals of a ring are then the submodules of the ring under the ring itself as operators. This is the point of view of @thm:modh-isomorphism-theorems, where the theorems for groups and for rings are special cases.

## Rings that are not commutative

Over a ring $R$ that is not commutative there are two kinds of module. A left module has a product $rm$ with $(rs)m = r(sm)$, and a right module has a product $mr$ with $m(rs) = (mr)s$. The definitions of submodule, quotient, direct sum and free module carry over to each kind, and so do the isomorphism theorems and the splitting lemma, with the same proofs.

Three things change. First, $\operatorname{Hom}_R(M, N)$ is only an abelian group: the map $r\varphi$ need not be a homomorphism, by @pit:modh-noncommutative. Second, the rank of a free module need not be unique: there are rings with $R \cong R^2$ as left modules, and the proof of @thm:modh-rank fails since $R/\mathfrak{m}$ need not be a field. Third, the determinant needs a commutative ring, so the test of @prop:modh-free-matrices for invertible matrices has no direct analogue.

## Where it goes

Chapter 9 proves that a submodule of $R^n$ is free when $R$ is a principal ideal domain, and puts every presentation matrix over such a ring in Smith normal form. This gives the structure theorem for the finitely generated modules over a principal ideal domain. Over $\mathbb{Z}$ it is the structure theorem for abelian groups of A3. Chapter 10 applies it over $F[x]$ to $V_T$, with the presentation $xI - A$ of @prop:modh-operator-presentation, and recovers the rational and Jordan forms of A2. Chapter 11 studies the Noetherian rings, over which every submodule of a finitely generated module is finitely generated. @exr:modh-not-finitely-generated shows that not every ring is Noetherian. A6 Modules studies modules over rings that are not commutative, and A7 Commutative Algebra continues with localization and tensor products.

## Other books

[@dummitfoote2004, Chapter 10] covers the same ground. Section 10.1 defines modules, Section 10.2 homomorphisms and quotients, Section 10.3 generation, direct sums and free modules, and Section 10.4 tensor products. Section 10.5 treats exact sequences and projective, injective and flat modules, and it is the reading for @exr:modh-projective.
