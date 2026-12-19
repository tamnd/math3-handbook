---
title: Notes
---

## History

Frobenius introduced induced characters in 1898, and he proved the reciprocity law of @prop:hadj-frobenius-reciprocity in the language of characters [@frobenius1898]. In 1910 he found the dimension of the space of matrices that commute with a given matrix, from its elementary divisors [@frobenius1910]. This is the count of @eq:hadj-commutant and @exr:hadj-frobenius1910. Eilenberg and Mac Lane defined functors and natural transformations in 1945, to say why the map $V \to V^{**}$ is natural and $V \cong V^*$ is not [@eilenbergmaclane1945]. Their examples included character groups. For a finite group $A$, the character group is the group $\operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$ of @exr:hadj-pontryagin. Kan defined adjoint functors in 1958, with the tensor product and Hom of abelian groups as the first example [@kan1958]. After his paper, results such as @thm:hadj-scalars and Frobenius reciprocity became cases of one idea.

## Where it goes

Chapter 7 studies the modules that make these functors exact: $P$ is projective when $\operatorname{Hom}(P, -)$ is exact, $E$ is injective when $\operatorname{Hom}(-, E)$ is exact, and $N$ is flat when $- \otimes N$ is exact. The adjunction links the last two: $\operatorname{Hom}(N, \mathbb{Q}/\mathbb{Z})$ is injective exactly when $N$ is flat. A8 uses induced modules and Frobenius reciprocity to build the characters of a finite group from those of its subgroups. The groups $\operatorname{Ext}$ of homological algebra measure the failure of $\operatorname{Hom}$ to be exact.

In Mathlib [@mathlib2026], `Module.Dual R M` is the dual module of @def:hadj-dual-module, `Module.Dual.eval` is the map $\mathrm{ev}$, and `Module.evalEquiv` is the isomorphism of part 2 of @prop:hadj-double-dual. `dualTensorHom` is the map $\theta$ of @thm:hadj-dual-tensor, and `dualTensorHomEquiv` is the isomorphism for finitely generated projective $M$. For commutative $R$, `TensorProduct.lift.equiv`, `TensorProduct.curry` and `TensorProduct.uncurry` give @thm:hadj-adjunction. `ModuleCat.extendRestrictScalarsAdj` is @thm:hadj-scalars for commutative rings, and `Rep.indResAdjunction` is @prop:hadj-frobenius-reciprocity. `LinearMap.exact_lcomp_of_exact_of_surjective` is part of @thm:hadj-left-exact. @thm:hadj-commuting-dimension is not in Mathlib.

## Other books

[@dummitfoote2004, Section 10.5] treats Hom, left exactness and projective modules with many examples over $\mathbb{Z}$. [@lang2002, Chapter XVI] gives the tensor-Hom adjunction over a commutative ring, and [@lang2002, Chapter III] the dual module. [@lam1999, Sections 2 and 3] studies projective and injective modules, with the exactness of Hom as the main tool.
