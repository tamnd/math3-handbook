---
title: Notes
---

## History

Projective modules appeared in number theory before they had a name. Steinitz studied the finitely generated modules over the ring of integers of a number field in 1911 [@steinitz1911]. He showed that each such module without torsion is a direct sum of ideals, and that $I \oplus J \cong R \oplus IJ$, which is @thm:proj-steinitz. So the ideal classes measure how far these modules are from free.

Free resolutions are older still. Hilbert's paper of 1890 on the theory of algebraic forms [@hilbert1890] proved the basis theorem and the syzygy theorem. The latter says that the relations among the generators of a module over a polynomial ring have relations of their own, and the chain stops after at most $n$ steps for $n$ variables.

Cartan and Eilenberg named projective modules in *Homological Algebra* [@cartaneilenberg1956], with the lifting property as the definition, and built derived functors on projective resolutions. Kaplansky proved in 1958 that projective modules over a local ring are free, also without the condition of finite generation [@kaplansky1958]; @exr:proj-kaplansky is the finitely generated case.

Serre asked in 1955 whether every finitely generated projective module over $k[x_1, \dots, x_n]$ is free [@serre1955]. Quillen and Suslin answered yes in 1976, independently and with different proofs [@quillen1976; @suslin1976]. @thm:proj-quillen-suslin states their theorem.

## Where it goes

Chapter 6 shows that $\operatorname{Hom}(P, -)$ keeps exact sequences exact exactly when $P$ is projective, and Chapter 7 shows that projective modules are flat: tensoring with them, as in Chapter 5, keeps injections. Chapter 12 proves Nakayama's lemma over any ring, the tool of @exr:proj-kaplansky. A7 proves @thm:proj-steinitz for every Dedekind domain, where the ideals of @sec:proj-ideal live, and T2 uses it for rings of integers. A10 defines the Ext and Tor functors by projective resolutions, proves @thm:proj-syzygy, and measures a module by the shortest length of such a resolution, its projective dimension.

In Mathlib [@mathlib2026], `Module.Projective R P` is the class of projective modules. Its definition asks for a section of the map from the free module on $P$, which is form 2 of @thm:proj-equivalent for one sequence, and `Module.projective_lifting_property` gives the lifting property of @def:proj-projective. `Module.Projective.of_free` is the instance that makes free modules projective, `Module.Projective.of_split` says that a direct summand of a projective module is projective, and `Module.Projective.iff_split` is form 3. Over a principal ideal domain, the instance `Module.free_of_finite_type_torsion_free'` makes a finitely generated module without torsion free, which contains @thm:proj-pid-free.

## Other books

[@lam1999, Chapter 1, Section 2] treats projective modules with many examples, among them the ideals of Dedekind domains. [@andersonfuller1992, Chapter 5] gives the dual basis lemma of @exr:proj-dual-basis. [@cartaneilenberg1956, Chapters I and V] gives projective modules and resolutions in the setting of homological algebra.
