---
title: Notes
---

## History

Limits came to category theory from topology. Eilenberg and Steenrod built the Čech homology of a space as an inverse limit of the homology groups of the nerves of its finite open covers. They also gave the inverse and the direct limits of groups and of spaces a systematic treatment [@eilenbergsteenrod1952]. These were limits of towers and of directed systems, the shapes of @sec:lim-general and @sec:lim-filtered. The $p$-adic integers, as the inverse limit of the rings $\mathbb{Z}/p^n$, are an older example of the same idea.

Kan defined limits and colimits of functors from an arbitrary small category, in the paper that introduced adjoint functors [@kan1958]. He described the limit as a right adjoint of the diagonal functor, as in @exr:lim-kan, and the colimit as its left adjoint. Products, equalizers, pullbacks and their duals became special cases of one notion, and @thm:lim-products-equalizers became a general statement. Mac Lane's book fixed the language of cones, limits and complete categories that this chapter uses, and it proves that filtered colimits of sets commute with finite limits [@maclane1998].

## Where it goes

Chapter 6 defines adjoint functors, and proves that a right adjoint preserves limits and a left adjoint preserves colimits. This explains why the forgetful functor of @prop:lim-grp-creates preserves limits, and it explains the failures of @sec:lim-preservation. Chapter 7 uses complete categories to build adjoints: the adjoint functor theorems need limits, and Freyd's theorem shows that a small complete category is a preorder. Chapter 9 studies kernels and cokernels in abelian categories, where a finite product is also a coproduct, as in @sec:lim-products. Chapter 12 defines a sheaf by an equalizer condition and its stalks by the filtered colimits of @sec:lim-filtered. G5 computes the fundamental group of a union of two open sets as a pushout of groups, the amalgamated free product of @ex:lim-pushouts.

The package `finlim` computes limits and colimits of finite diagrams of finite sets, by a search for the compatible families and by union-find. It checks the universal property of a cone by brute force, and its tests check @thm:lim-products-equalizers and @thm:lim-filtered-commute on small examples.

In Mathlib [@mathlib2026] a cone over `F : J ⥤ C` is `CategoryTheory.Limits.Cone F`, and a cocone is `Cocone F`. A proof that a cone is a limit is a term of `IsLimit c`, and `IsLimit.uniqueUpToIso` is @thm:lim-unique. The class `HasLimit F` says that a limit exists, and then `limit F` is a chosen one. The special shapes have their own names: `prod X Y` and `coprod X Y`, `equalizer f g` and `coequalizer f g`, `pullback f g` and `pushout f g`. The predicate `IsPullback` states that a square is a pullback, and `IsPullback.paste_horiz` is one half of @prop:lim-pasting. A terminal object is `IsTerminal T`, with the morphisms `IsTerminal.from` and the uniqueness `IsTerminal.hom_ext`. A complete category has `HasLimits C`, and `has_limits_of_hasEqualizers_and_products` is @thm:lim-products-equalizers. Preservation and creation are the classes `PreservesLimit K F` and `CreatesLimit K F`, and `CreatesLimit` extends the reflection of limits, as in @def:lim-preserves. A filtered category is `IsFiltered J`, and @thm:lim-filtered-commute is the instance `colimitLimitToLimitColimit_isIso`. For spaces, `TopCat.limitCone` builds the limit of @thm:lim-top, and `TopCat.limit_topology` and `TopCat.colimit_topology` identify the topologies as the initial and the final ones.

## Other books

[@maclane1998, Chapter III] defines limits and colimits and proves that products and equalizers give all limits, and Chapter IX treats filtered colimits and their commutation with finite limits. [@riehl2016, Chapter 3] covers limits, colimits, preservation and creation with many examples, and discusses the convenient categories of spaces of @exr:lim-compactly-generated. [@leinster2014, Chapter 5] is an elementary account, with the same examples in sets, groups and spaces.
