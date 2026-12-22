---
title: Notes
---

## History

The parts of this chapter are older than its main theorem. Schur studied the group $H_2(G, \mathbb{Z})$ of a finite group in 1904, in the form of factor sets for projective representations [@schur1904]. In 1942 Hopf looked at the second homology group of a space. He asked which part of it the fundamental group determines, and he found @eq:grss-hopf [@hopf1942a]. The homology of a group had no definition at that time. The search for one, which should also give the higher groups, led to group cohomology [@weibel1999].

In 1946 Leray announced sheaves and his spectral sequence for a continuous map in a series of notes, of which [@leray1946] is the first. Two years later Lyndon published his study of the cohomology of a group extension [@lyndon1948]. Hochschild and Serre gave the theorem on a normal subgroup the form of a spectral sequence [@hochschildserre1953]. Cartan and Eilenberg resolved a whole complex in their book, and they called the result hyperhomology [@cartaneilenberg1956]. Grothendieck proved in 1957 that all these spectral sequences come from one theorem on the composite of two functors [@grothendieck1957]. In the same paper he showed that sheaves have enough injectives, so that the theorem applies to spaces.

Evens used the spectral sequence of a central subgroup to prove that the cohomology ring of a finite group is finitely generated [@evens1961]. @exr:grss-evens follows his way.

## Where it goes

In Chapter 13 the theorem gets a short form. The derived functor $\mathbf{R}F$ of a complex is again a complex, and the theorem says that $\mathbf{R}(GF)$ is the composite of $\mathbf{R}G$ and $\mathbf{R}F$. The spectral sequence is what remains of this statement when one takes cohomology.

The planned volume T6 (Class Field Theory) uses the inflation-restriction sequence for towers of number fields. The planned volume G14 (Schemes and Cohomology) uses @cor:grss-leray-cover for covers by affine open sets, where the condition holds. The planned volume G10 (Homotopy Theory) treats the spectral sequence of a fibration. For a fibration it plays the role that @eq:grss-lhs has for a group.

Mathlib [@mathlib2026] has the inflation-restriction sequence in degree $1$ as `groupCohomology.H1InfRes`, with the proof that it is exact. It has the Čech complex of a family of objects in a category as `cechComplexFunctor`. A comment in its file on group cohomology names the spectral sequence of a normal subgroup as work to do. We did not find the theorem of Grothendieck there.

## Other books

[@weibel1994] treats hyperderived functors, the theorem of Grothendieck and the spectral sequence of a normal subgroup in three sections, with many exercises. [@brown1982] has a chapter on spectral sequences for groups that act on spaces, which contain the one of a normal subgroup. [@godement1958] is the classical source for the comparison of Čech cohomology with sheaf cohomology.
