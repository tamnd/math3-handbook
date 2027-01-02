---
title: Notes
---

## History

Frobenius found the division algebras over $\mathbb{R}$, Wedderburn proved that a finite division ring is commutative, and Hasse determined the Brauer group of a nonarchimedean local field [@milne2020, Chapter IV, Section 4, Notes]. Milne says that the calculation of Section 7, with a maximal unramified subfield in each division algebra, is in essence Hasse's original proof, which came before cohomology [@milne2020, Chapter IV, Section 4, Notes]. In 1932 Albert, Brauer, Hasse and Noether showed that every division algebra over a number field is cyclic, and they found the Brauer group of a number field [@milne2020, Introduction]. Chapter 11 returns to that theorem.

Cocycles of degree $2$ were used in class field theory from the 1920s, first as factor sets of algebras. Nakayama, Hochschild and Tate used group cohomology in a systematic way in the 1950s, and in their seminar of 1951 and 1952 Artin and Tate gave a purely cohomological account of class field theory [@milne2020, Chapter V, Notes]. The proof in Sections 3 to 5, with the units of an unramified extension, the Herbrand quotient and an induction on a solvable group, follows this cohomological account as Milne gives it [@milne2020, Chapter III, Sections 1 and 2].

## Where it goes

Chapter 4 applies the theorem of Tate to the class formation of @thm:lgco-formation. The cup product with the fundamental class $u_{L/K}$ gives the reciprocity isomorphism $\operatorname{Gal}(L/K)^{\mathrm{ab}} \cong K^\times/N(L^\times)$, and the rules of @prop:lgco-res and @prop:lgco-cor become the rules of the reciprocity map for extensions and norms. Chapter 7 builds the ideles of a global field from the fields of this chapter. Chapter 11 proves that a class in the Brauer group of a number field has only finitely many nonzero local invariants, and that their sum is $0$. @exr:lgco-hamilton-places checks this for the quaternions of Hamilton. The Kummer theory of Section 2 returns three times. Chapter 4 uses it for the norm group of the largest abelian extension of exponent $n$, and Chapter 7 for the second inequality over number fields. In Chapter 12 the groups $H^1(K, \mu_n) \cong K^\times/K^{\times n}$ and $H^2(K, \mu_n) \cong \frac1n\mathbb{Z}/\mathbb{Z}$ come from @prop:lgco-kummer-theory and @thm:lgco-brauer.

Mathlib has central simple algebras and the set of their Brauer classes as `BrauerGroup` [@mathlib2026]. We found no group law on this set, no relation to $H^2$ and no local invariant. Mathlib proves the Galois correspondence of @thm:lgco-krull for every Galois extension as `InfiniteGalois.IntermediateFieldEquivClosedSubgroup`, it has the absolute Galois group as `Field.absoluteGaloisGroup`, and it has Hilbert's theorem 90 in the form of @exr:lgco-lean. We found no Tate cohomology of the units of a local field.

## Other books

[@milne2020, Chapter III] computes the cohomology of the units and the local invariant with the same steps as Sections 3 to 5. [@milne2020, Chapter IV] has the central simple algebras and the local Brauer group of Sections 2 and 7. [@serre1979, Chapter XII, Section 1] takes a complete field with a perfect residue field. It shows that each class of the Brauer group is split by a finite unramified extension, so that the Brauer group is the $H^2$ of the maximal unramified extension. @exr:lgco-perfect-residue starts from this result.
