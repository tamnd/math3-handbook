---
title: Notes
---

## History

Maschke proved in 1899 that a finite group of linear substitutions with complex coefficients that leaves a subspace fixed also leaves a complement fixed [@maschke1899]. His paper of 1898 proved a special case of this [@maschke1898]. Schur gave in 1905 a new foundation for the characters of finite groups [@schur1905]. Its first step is the lemma of @thm:ssm-schur, stated for matrices: a matrix that intertwines two irreducible representations is $0$ or invertible.

Wedderburn studied algebras of finite dimension over any field in 1908 [@wedderburn1908]. He proved that an algebra with no nilpotent ideal is a product of matrix algebras over division algebras, which is the converse of @prop:ssm-matrix-ring for algebras. Noether recast the theory in 1929 in the language of modules [@noether1929]. A representation became a module over the group algebra, and complete reducibility became the semisimplicity of @thm:ssm-equivalent.

## Where it goes

Chapter 11 proves the Artin-Wedderburn theorem: a semisimple ring is a finite product of matrix rings over division rings. Chapter 12 introduces the Jacobson radical, which measures how far a ring is from semisimple. A8 proves Maschke's theorem for every finite group, and it decomposes the representations over $\mathbb{C}$ with the help of characters. Then @prop:ssm-schur-closed is the main step in the proof of the orthogonality of characters.

In Mathlib [@mathlib2026], `IsSimpleModule` is @def:ssm-simple-module, and `IsSemisimpleModule` is @def:ssm-semisimple-module in the form of complements, part 3 of @thm:ssm-equivalent. `sSup_simples_eq_top_iff_isSemisimpleModule` is the equivalence with part 1, and `isSemisimpleModule_of_isSemisimpleModule_submodule` shows that a sum of semisimple submodules is semisimple. `LinearMap.bijective_or_eq_zero` and `LinearMap.bijective_of_ne_zero` are @thm:ssm-schur, and the instance `Module.End.instDivisionRing` makes $\operatorname{End}_R(S)$ a division ring. `Module.End.IsSemisimple` is a semisimple operator, defined as a semisimple module over the polynomial ring. `Module.End.IsSemisimple.minpoly_squarefree` and `Module.End.isSemisimple_of_squarefree_aeval_eq_zero` give the two directions of @thm:ssm-operator. `isotypicComponent` is @def:ssm-isotypic. `IsSemisimpleRing` is @def:ssm-semisimple-ring, `IsSemisimpleRing.isSemisimpleModule` and `Module.projective_of_isSemisimpleRing` give part 2 and part 3 of @thm:ssm-ring-modules, and `MonoidAlgebra.Submodule.exists_isCompl` is Maschke's theorem. The file `Mathlib/RepresentationTheory/Maschke.lean` also gives the instances `IsSemisimpleModule k[G] V` and `IsSemisimpleRing k[G]` under `[NeZero (Nat.card G : k)]`. They give the "if" half of part 1 and part 2 of @thm:ssm-cyclic-group. Only the converse of part 1 and the decomposition over $\mathbb{Q}$ of part 3 are new.

## Other books

[@lam2001] treats semisimple modules and rings with Schur's lemma, and it proves Maschke's theorem as (6.1) in Section 6. [@andersonfuller1992] treats semisimple modules, the socle and the isotypic components.
