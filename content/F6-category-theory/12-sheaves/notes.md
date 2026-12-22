---
title: Notes
---

## History

Leray introduced sheaves, under the name faisceaux, in his notes of 1946 on the homology of a continuous map, together with spectral sequences [@leray1946]. His sheaves assigned modules to the closed sets of a space. Cartan's seminar moved the definition to open sets, and the étalé space of @sec:shv-etale became a standard way to define a sheaf.

Serre's paper on coherent sheaves brought sheaves into algebraic geometry, with the Zariski topology and sheaves of modules over the sheaf of regular functions [@serre1955]. Godement's book made sheaf theory and its cohomology a standard tool [@godement1958]. The exact sequence of @prop:shv-exponential gives a standard example of the long exact sequences of that cohomology.

## Where it goes

G13 builds schemes from sheaves of rings on spaces, and G7 studies the regular functions on varieties, which form a sheaf. G4 works with the smooth functions on manifolds, which also form a sheaf, and G5 relates locally constant sheaves to covering spaces. The sheaf condition depends only on the covers. Replacing the open sets by the objects of a category with a notion of cover gives sheaves on a site and the toposes of Grothendieck.

The package `sheaf` implements the algorithms of the chapter, and its tests check the counts of @sec:shv-sheaves on the Sierpiński and span spaces. On all $29$ topologies on $3$ points, they check that the sheafification is a sheaf with the same stalks.

## Mathlib

In Mathlib [@mathlib2026] the open sets of a space are `TopologicalSpace.Opens`, a presheaf is a `TopCat.Presheaf`, and a sheaf is a `TopCat.Sheaf`, with the condition `TopCat.Presheaf.IsSheaf`. The equalizer form of @thm:shv-equalizer is `TopCat.Presheaf.isSheaf_iff_isSheafEqualizerProducts`. The gluing form is `TopCat.Presheaf.IsSheafUniqueGluing`, with `TopCat.Sheaf.existsUnique_gluing` and `TopCat.Sheaf.eq_of_locally_eq`.

Stalks and germs are `TopCat.Presheaf.stalk` and `TopCat.Presheaf.germ`, and @prop:shv-germs-equal is `TopCat.Presheaf.section_ext`. @thm:shv-stalks-iso is `TopCat.Presheaf.isIso_iff_stalkFunctor_map_iso` and `TopCat.Presheaf.app_injective_iff_stalkFunctor_map_injective`. The étalé space is `TopCat.Presheaf.EtaleSpace`. The sheafification is `TopCat.Presheaf.sheafify`, built from germs, with `TopCat.Presheaf.toSheafify`, `TopCat.Presheaf.sheafifyStalkIso` and, for sites, `CategoryTheory.sheafificationAdjunction`.

The sheaves of continuous maps of @prop:shv-continuous are `TopCat.sheafToTypes` and `TopCat.continuousLocal`. The skyscraper sheaf is `skyscraperSheaf`. Direct and inverse images are `TopCat.Presheaf.pushforward` and `TopCat.Presheaf.pullback`, with the adjunction `TopCat.Presheaf.pullbackPushforwardAdjunction`. The right Kan extension of @prop:shv-finite is `Topology.IsUpperSet.isSheaf_of_isRightKanExtension`, for the Alexandrov topology of a preorder.

## Other books

[@tennison1975] is a short introduction to presheaves, sheaves, stalks, étalé spaces and sheafification. [@maclanemoerdijk1992, Chapter II] treats sheaves of sets on a space, with the direct and the inverse image, as the first step to toposes.
