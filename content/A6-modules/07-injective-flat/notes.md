---
title: Notes
---

## History

Prüfer studied abelian $p$-groups in 1923, and asked when a countable one is a direct sum of cyclic groups [@prufer1923]. The groups $\mathbb{Z}(p^\infty)$ of @def:injf-prufer-group appear in this work and carry his name. Baer showed in 1940 that the abelian groups that are a direct summand of each group that contains them are the divisible groups [@baer1940]. In the same paper he proved the criterion of @thm:injf-baer for modules over any ring, and he showed that each module lies in an injective module. His proof used transfinite induction, and the shorter proof of @thm:injf-enough-injectives with characters came later. Eckmann and Schopf showed in 1953 that each module lies in a smallest injective module, its injective hull (@exr:injf-eckmannschopf1953) [@eckmannschopf1953].

Serre defined flat modules in 1956 [@serre1956]. He used them to compare the local rings of an algebraic variety over $\mathbb{C}$ with the rings of convergent power series at its points. The rings of fractions of a ring are flat over it, by @prop:injf-localization-exact, and so are these rings of power series. In the same year, Cartan and Eilenberg built homological algebra on projective and injective modules [@cartaneilenberg1956]. Lambek proved the character module test of @prop:injf-lambek over any ring in 1964 [@lambek1964]. Baer's proof that $\mathbb{Z}^{\mathbb{N}}$ is not free [@baer1937] gives a flat group that is not projective, with no denominators.

## Where it goes

A7 builds commutative algebra on the localization of @sec:injf-localization: the local rings $R_{\mathfrak{p}}$, the support of a module, and the local properties of @sec:injf-local. Chapter 9 names the rings with one maximal ideal, such as $\mathbb{Z}_{(p)}$, and studies them. A10 uses @thm:injf-enough-injectives to build injective resolutions, and with them the groups $\operatorname{Ext}$. The groups $\operatorname{Tor}$ measure the failure of $- \otimes N$ to be exact, and they vanish when $N$ is flat.

In Mathlib [@mathlib2026], `Module.Injective` is @def:injf-injective. `Module.Baer` is the condition of @thm:injf-baer, and `Module.Baer.injective` and `Module.Baer.of_injective` give the theorem. `Module.Baer.of_divisible` is the case $R = \mathbb{Z}$ of part 2 of @thm:injf-pid-divisible, and `AddCommGrpCat.injective_of_divisible` is the case of abelian groups. `DivisibleBy` is @def:injf-divisible. `Module.Flat` is @def:injf-flat. `Module.Flat.iff_rTensor_injective` tests flatness on the finitely generated ideals, and `Module.Flat.of_projective` and `Module.Flat.of_free` are @prop:injf-projective-flat. `Module.Flat.iff_characterModule_injective` is @prop:injf-lambek. `Module.Flat.flat_iff_torsion_eq_bot_of_isBezout` gives @thm:injf-flat-torsion-free, since a principal ideal domain is a Bézout domain. `LocalizedModule` and `IsLocalizedModule` are @def:injf-localized-module. `LocalizedModule.equivTensorProduct` is @thm:injf-localization-tensor, and `IsLocalization.flat` is part 2 of @prop:injf-localization-exact. `injective_of_localized_maximal`, `surjective_of_localized_maximal` and `Module.subsingleton_of_localization_maximal` give @thm:injf-local-global, and `Module.flat_of_localized_maximal` says that flatness is local.

## Other books

[@lam1999, Sections 3 and 4] treats injective and flat modules over any ring, with injective hulls and the character module. [@rotman1995, Chapter 10] proves the structure of divisible groups and much more on abelian groups that are not finitely generated. [@dummitfoote2004, Section 10.5] gives Baer's criterion, divisible groups and flat modules with many examples over $\mathbb{Z}$. [@lang2002, Chapter II] treats the localization of rings and modules.
