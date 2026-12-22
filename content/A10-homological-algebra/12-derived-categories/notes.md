---
title: Notes
---

## History

After his seminar on local cohomology in 1961, Grothendieck wanted a duality theory for all schemes, and the homological algebra for it did not exist. His student Verdier supplied it with derived and triangulated categories in 1963 [@weibel1999]. The full thesis was printed much later [@verdier1996]. Grothendieck wrote notes on duality for a seminar that Hartshorne held at Harvard in 1963 and 1964. The lecture notes of the seminar [@hartshorne1966] became a common first source for derived categories. In the seminar on algebraic geometry of 1966 and 1967 Grothendieck used perfect complexes for a general Riemann-Roch theorem [@weibel1999].

In 1978 Bernstein, Gelfand and Gelfand found that two different abelian categories of graded modules have the same bounded derived category. So the heart is not determined, and this was a surprise [@weibel1999]. The t-structures of @def:dcat-t-structure come from the work of Beilinson, Bernstein and Deligne on perverse sheaves [@beilinsonbernsteindeligne1982].

For a long time most authors used complexes with a bound on one side, because their resolutions were known. In 1988 Spaltenstein resolved the unbounded ones, with K-injective complexes, whose definition he credits to J. Bernstein [@spaltenstein1988]. Bökstedt and Neeman took the mapping telescope from topology and formed it in any triangulated category with countable direct sums, which is our proof of @thm:dcat-unbounded [@bokstedtneeman1993]. They write that they heard of Spaltenstein's work only when their own article was already typed.

## Where it goes

Chapter 13 extends functors to derived categories. It uses @thm:dcat-injectives and @thm:dcat-unbounded to define $\mathbf{R}F$ and $\mathbf{L}F$, and it asks when two rings have the same derived category. The perfect complexes of @thm:dcat-perfect are the tool for that question.

The planned volume G14 (Schemes and Cohomology) uses the derived category of sheaves of modules on a scheme.

Mathlib [@mathlib2026] defines `DerivedCategory` as the localization of the complexes at the quasi-isomorphisms, for any abelian category. It also defines $\operatorname{Ext}$ as a group of morphisms between shifts, so there @thm:dcat-ext is close to the definition. K-injective complexes are the class `CochainComplex.IsKInjective`, and t-structures are `CategoryTheory.Triangulated.TStructure`.

## Other books

[@gelfandmanin2003] has derived categories at its center and treats t-structures with proofs. [@weibel1994] covers the bounded case and the unbounded case for modules in its last chapter. [@kashiwaraschapira2006] works with Grothendieck categories and proves the existence of K-injective resolutions there. [@verdier1996] is still a good place to read the construction in full detail.
