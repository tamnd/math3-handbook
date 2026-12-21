---
title: Notes
---

## History

Lie studied groups of transformations through their infinitesimal transformations, the vector fields that a Lie algebra now describes. The first volume of his treatise with Engel appeared in 1888 [@lie1888]. Lie called a group integrable when it has a chain of subgroups that makes the matching differential equations solvable by quadratures. These groups are the solvable ones of this chapter. Lie showed that such a group of complex transformations can be put in triangular form, the content of @thm:nsol-lie and @cor:nsol-triangular. He also found that the Lie algebras of vector fields on the line have dimension at most $3$, the result of @exr:nsol-vector-fields [@hawkins2000].

Killing began his classification of the simple Lie algebras over $\mathbb{C}$ in 1888 [@killing1888]. He worked with the largest solvable ideal of an algebra, the start of the radical and of the semisimple algebras of @sec:nsol-semisimple. Engel sketched a proof in a letter to Killing in July 1890, and his student Umlauf published a full proof in his dissertation of 1891 [@hawkins2000]. Hawkins describes how the work of Lie, Engel and Killing led to the structure theory of Cartan.

Jacobson put Engel's theorem in its general form, for weakly closed sets of nilpotent maps [@jacobson1962, Chapter II]. @exr:nsol-weakly-closed follows his proof. His book also proves Levi's theorem.

## Where it goes

Chapter 4 gives Cartan's criteria, which test solvability and semisimplicity with the trace form $\operatorname{tr}(xy)$. One of them says that, in characteristic $0$, $L$ is semisimple exactly when its Killing form is nondegenerate, and the proof uses @prop:nsol-no-abelian. Chapter 5 shows that each semisimple algebra is a direct sum of simple ideals, proves Weyl's theorem on complete reducibility and comes back to Levi's theorem. Chapter 6 builds Cartan subalgebras. They are nilpotent subalgebras, so Engel's theorem and the weight spaces of Lie's theorem enter there.

In Mathlib [@mathlib2026] the derived series is `LieAlgebra.derivedSeries`, and a solvable algebra is `LieAlgebra.IsSolvable`, with the length of its series `LieAlgebra.derivedLength`. The radical is `LieAlgebra.radical`. The lower central series is `LieModule.lowerCentralSeries`, and nilpotent algebras and modules are `LieRing.IsNilpotent` and `LieModule.IsNilpotent`, with the length `LieModule.nilpotencyLength`. @lem:nsol-ad-of-nilpotent is `LieAlgebra.isNilpotent_ad_of_isNilpotent`. @thm:nsol-engel is `LieAlgebra.isNilpotent_iff_forall` and `LieModule.isNilpotent_iff_forall`, and Mathlib calls an algebra in which the theorem holds `LieAlgebra.IsEngelian`. @thm:nsol-lie is `LieModule.exists_nontrivial_weightSpace_of_isSolvable`. Semisimple algebras are `LieAlgebra.IsSemisimple`, and algebras with radical $0$ are `LieAlgebra.HasTrivialRadical`. @prop:nsol-no-abelian is `LieAlgebra.hasTrivialRadical_iff_no_abelian_ideals`. The example of @prop:nsol-char-p and the list of @prop:nsol-dim-three are not yet in Mathlib.

## Other books

[@humphreys1972, Chapter I] treats solvable and nilpotent algebras and proves the theorems of Engel and Lie in Sections 3 and 4, with the same induction as this chapter. [@erdmannwildon2006] classifies the algebras of small dimension in Chapter 3, treats solvable and nilpotent algebras in Chapter 4, and proves the theorems of Engel and Lie in Chapter 6. [@jacobson1962, Chapter II] treats the same results over any field, with Engel's theorem for weakly closed sets.
