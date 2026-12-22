---
title: Notes
---

## History

Serre's paper of 1956 defines flat modules, to compare the local rings of an algebraic variety over $\mathbb{C}$ with rings of convergent power series [@serre1956]. He tested flatness on ideals. In an annex he proved that a Noetherian local ring and its completion form what he called a flat couple, our faithfully flat map. Grothendieck's *Éléments de géométrie algébrique* treat flatness for modules and for maps of schemes. The local criterion of @exr:flt-local-criterion is in the preliminary chapter of the third part [@grothendieck1961, Chapter 0, Section 10.2]. The fourth part has going down for flat morphisms and the dimension formula [@grothendieck1965, Section 2.3 and Section 6.1]. Lazard's paper of 1969 proves that flat modules are the direct limits of finitely generated free modules [@lazard1969].

## Where it goes

Volume A10 on homological algebra defines the modules $\operatorname{Tor}$, which measure how far a module is from being flat. Schemes in G13 use flat and faithfully flat maps, going down and @thm:flt-hilbert-polynomial.

In Mathlib [@mathlib2026] a flat module is `Module.Flat`, and a flat ring map is `RingHom.Flat`. Free and projective modules are flat by `Module.Flat.of_free` and `Module.Flat.of_projective`. @thm:flt-ideal-criterion is `Module.Flat.iff_rTensor_injective` for finitely generated ideals, `Module.Flat.iff_rTensor_injective'` for all ideals and `Module.Flat.iff_lTensor_injective` for the other side. The step through the character module is `Module.Flat.iff_characterModule_baer`, or `Module.Flat.iff_characterModule_injective`. @prop:flt-dedekind is `IsDedekindDomain.flat_iff_torsion_eq_bot`, and @prop:flt-pid follows from `Module.Flat.flat_iff_torsion_eq_bot_of_isBezout`. A trivial relation is `Module.IsTrivialRelation`, and @thm:flt-equational is `Module.Flat.iff_forall_isTrivialRelation`. Part 2 of @exr:flt-equational is `Module.Flat.exists_factorization_of_finitePresentation`. @prop:flt-local is `Module.flat_of_isLocalized_maximal`, with `Module.Flat.of_isLocalizedModule`, and a localization is flat by `IsLocalization.flat`. @thm:flt-local-free is `Module.free_of_flat_of_isLocalRing`, for finitely generated modules as here. In @prop:flt-projective, `Module.Flat.projective_of_finitePresentation` goes from flat to projective, and `Module.projective_of_localization_maximal` from the maximal ideals to $A$. @prop:flt-base-change is `Module.Flat.baseChange` and `Module.Flat.trans`.

A faithfully flat module is `Module.FaithfullyFlat`, with the tests `Module.FaithfullyFlat.iff_flat_and_proper_ideal`, `Module.FaithfullyFlat.iff_flat_and_rTensor_faithful` and `Module.FaithfullyFlat.lTensor_reflects_exact`. @thm:flt-faithful is `PrimeSpectrum.comap_surjective_of_faithfullyFlat` with the converse `Module.FaithfullyFlat.of_comap_surjective`. @cor:flt-local-faithful is `Module.FaithfullyFlat.of_flat_of_isLocalHom`, and @eq:flt-contract is `Ideal.comap_map_eq_self_of_faithfullyFlat`. @thm:flt-going-down is `Algebra.HasGoingDown.of_flat`. The dimension formula in the form @eq:flt-height, for every map with going down, is `Ideal.height_eq_height_add_of_liesOver_of_hasGoingDown`. Part 1 of @prop:flt-completion is `AdicCompletion.flat_of_isNoetherian`.

## Other books

The second chapter of [@matsumura1980] is on flatness. [@matsumura1986] has a chapter "Flatness revisited". The local criterion is also in the chapter "Flat Families" of [@eisenbud1995]. For geometry, [@mumford1999, Section III.10] is on flat and smooth morphisms, and [@hartshorne1977, Section III.9] on flat morphisms, with @thm:flt-hilbert-polynomial.
