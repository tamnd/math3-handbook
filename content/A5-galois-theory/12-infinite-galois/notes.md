---
title: Notes
---

## History

Steinitz [@steinitz1910] built the algebraic closure of every field in 1910, and described the algebraic extensions of $\mathbb{F}_p$ by the numbers now named after him (@exr:igal-steinitz). For infinite extensions the fundamental theorem fails as stated, since too many subgroups have the same fixed field. Krull [@krull1928] repaired it in 1928. He gave the Galois group the topology of @def:igal-krull and proved that the closed subgroups correspond to the intermediate fields.

The $p$-adic integers are older. Hensel introduced them around 1897 to study numbers modulo all powers of $p$ at once. The profinite completion $\widehat{\mathbb{Z}}$ and the general notion of a profinite group came later, with the Galois cohomology of the 1950s. Kronecker [@kronecker1853] stated in 1853 that the abelian extensions of $\mathbb{Q}$ lie in cyclotomic fields, and Weber [@weber1886] published a proof in 1886. In the language of this chapter, $\operatorname{Gal}(\mathbb{Q}^{\mathrm{ab}}/\mathbb{Q}) \cong \widehat{\mathbb{Z}}^\times$.

## Where it goes

T2 Algebraic Number Theory studies the absolute Galois group of a number field through its Frobenius elements, Chebotarev's theorem and class field theory, which describes its abelian quotient. T4 Elliptic Curves lets $G_{\mathbb{Q}}$ act on the points of finite order of an elliptic curve, a homomorphism to $\operatorname{GL}_2(\mathbb{Z}_\ell)$. The $p$-adic integers come back in N3 as the closed unit ball of $\mathbb{Q}_p$.

The package `profinite` checks the numbers of the chapter: the family `Odd`, the powers found by `Match`, the counts `CountIrreducible` and the orders `FrobOrder` and `Order`. In Mathlib [@mathlib2026], `krullTopology` is the topology of @def:igal-krull, and `krullTopology_t2` says that it separates points. `InfiniteGalois.IntermediateFieldEquivClosedSubgroup` is @thm:igal-fundamental for every Galois extension. Its two halves are `InfiniteGalois.fixedField_fixingSubgroup` and `InfiniteGalois.fixingSubgroup_fixedField`. `InfiniteGalois.isOpen_iff_finite` is part 3, and `InfiniteGalois.normal_iff_isGalois` is part 4. `InfiniteGalois.mulEquivToLimit` is @thm:igal-galois-limit, and `InfiniteGalois.profiniteGalGrp` makes the Galois group a `ProfiniteGrp`. `Field.absoluteGaloisGroup` is $\operatorname{Aut}(\overline{K}/K)$, isomorphic to $G_K$ by restriction, and `PadicInt` is $\mathbb{Z}_p$.

## Other books

[@dummitfoote2004, Section 14.9] treats infinite Galois groups and the Krull topology, with $\overline{\mathbb{F}}_p$ and the cyclotomic towers as examples. Neukirch [@neukirch1999, Chapter IV, Section 1] states the fundamental theorem for infinite extensions and uses it for class field theory. Ribes and Zalesskii [@ribeszalesskii2010] is the reference on profinite groups, their closed subgroups and their presentations.
