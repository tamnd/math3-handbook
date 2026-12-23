---
title: Notes
---

## History

Lie studied groups of transformations through their infinitesimal transformations, the vector fields that a Lie algebra now describes. The first volume of his treatise with Engel appeared in 1888 [@lie1888]. Lie called a group integrable when it has a chain of subgroups that makes the matching differential equations solvable by quadratures. These groups are the solvable ones of this chapter. Lie showed that such a group of complex transformations can be put in triangular form, the content of @thm:nsol-lie and @cor:nsol-triangular. He also found that the Lie algebras of vector fields on the line have dimension at most $3$, the result of @exr:nsol-vector-fields [@hawkins2000].

Killing began his classification of the simple Lie algebras over $\mathbb{C}$ in 1888 [@killing1888]. He worked with the largest solvable ideal of an algebra, the start of the radical and of the semisimple algebras of @sec:nsol-semisimple. Engel sketched a proof of @thm:nsol-engel in a letter to Killing in July 1890, and his student Umlauf published a full proof in his dissertation of 1891 [@hawkins2000].

Jacobson put Engel's theorem in its general form, for weakly closed sets of nilpotent maps [@jacobson1962, Chapter II]. @exr:nsol-weakly-closed follows his proof.

## Where it goes

Chapter 4 gives Cartan's criteria, which test solvability and semisimplicity with the trace form $\operatorname{tr}(xy)$. One of them says that, in characteristic $0$, $L$ is semisimple exactly when its Killing form is nondegenerate, and the proof uses @prop:nsol-no-abelian. Chapter 4 also shows that each semisimple algebra is a direct sum of simple ideals. Chapter 5 proves Weyl's theorem on complete reducibility and comes back to Levi's theorem. Chapter 6 builds Cartan subalgebras. They are nilpotent subalgebras, so Engel's theorem and the weight spaces of Lie's theorem enter there.

In Mathlib [@mathlib2026] the two series are `LieAlgebra.derivedSeries` and `LieModule.lowerCentralSeries`. Solvable and nilpotent algebras are `LieAlgebra.IsSolvable` and `LieRing.IsNilpotent`, and the radical is `LieAlgebra.radical`. @lem:nsol-ad-of-nilpotent is `LieAlgebra.isNilpotent_ad_of_isNilpotent`, and @thm:nsol-engel is `LieAlgebra.isNilpotent_iff_forall`. @thm:nsol-lie is `LieModule.exists_nontrivial_weightSpace_of_isSolvable`. Semisimple algebras in the sense of this chapter are `LieAlgebra.HasTrivialRadical`, while `LieAlgebra.IsSemisimple` is the form of Chapter 4, a sum of simple ideals. Also @prop:nsol-no-abelian is `LieAlgebra.hasTrivialRadical_iff_no_abelian_ideals`. @prop:nsol-char-p and @prop:nsol-dim-three are not yet in Mathlib.

## Other books

[@humphreys1972, Chapters I and II] treats solvable and nilpotent algebras and proves the theorems of Engel and Lie in Sections 3 and 4, with the same induction as this chapter. [@erdmannwildon2006] classifies the algebras of small dimension in Chapter 3, treats solvable and nilpotent algebras in Chapter 4, and proves the theorems of Engel and Lie in Chapter 6. [@jacobson1962, Chapter II] treats the same results over any field, with Engel's theorem for weakly closed sets.
