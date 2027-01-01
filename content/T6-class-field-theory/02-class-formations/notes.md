---
title: Notes
---

## History

Cocycles of degree $2$ appear implicitly in class field theory from the 1920s on. Milne says that Nakayama, Hochschild and Tate made systematic use of cohomology in the 1950s [@milne2020, Chapter V, Section 3, Notes]. Hochschild and Nakayama showed how cohomology can replace the arguments with Brauer groups [@hochschildnakayama1952] [@milne2020, Introduction, Notes].

Tate published his theorem in 1952 [@tate1952]. Milne's proof of it in his Chapter II follows Tate's original proof. Milne says that no account of the Tate groups was in print then. So Tate proved the theorem only in the degrees $r \geq 0$, and he promised the negative degrees and the Artin map for later [@milne2020, Chapter II, Section 4, Notes]. Section 2.3 gives the theorem in all degrees, since Chapter 1 builds the Tate groups in all degrees.

In 1951 and 1952 Artin and Tate gave a seminar at Princeton. Milne describes its treatment of class field theory as purely algebraic and cohomological, and he calls the seminar influential [@milne2020, Chapter V, Section 3, Notes]. Its notes appeared later as a book [@artintate2009]. Section 2.4 states the axioms with one invariant map for each normal layer.

The theme of @exr:clfm-periodic has its own history [@hambleton2014, Section 2]. In the 1940s P. A. Smith showed that a finite group that acts freely by homeomorphisms on a sphere has no subgroup $C_p \times C_p$. The book of Cartan and Eilenberg shows that the finite groups with this property are exactly the groups with periodic cohomology. In the late 1950s Milnor found a second condition on the subgroups of order $2p$ [@milnor1957].

## Where it goes

The chapter on the cohomology of local fields proves the two axioms of @def:clfm-formation for the multiplicative groups of the finite extensions of a local field. The chapter on local class field theory then applies @thm:clfm-reciprocity and @thm:clfm-functorial to them. There the test of signs of @ex:clfm-zhat-rec becomes the rule that the reciprocity map sends a uniformizer to the Frobenius on the unramified extensions.

The chapters on the cohomology of ideles and on Artin reciprocity prove the axioms for the idele class groups of number fields. The global reciprocity map is then a reciprocity map of a class formation. The chapter on the existence theorem and the Hilbert class field uses the norm limitation theorem and @prop:clfm-lattice. It derives the principal ideal theorem from the transfer rule, part 3 of @thm:clfm-functorial. As @exr:clfm-zp shows, the axioms do not give the existence theorem, so that chapter needs more input.

We found no cup product on the Tate groups of Mathlib and no class formation in it [@mathlib2026]. The results of this chapter have no Lean counterpart for this reason.

## Other books

[@milne2020, Chapter II, Section 3] proves Tate's theorem with the same hypotheses on all subgroups. [@milne2020, Chapter III, Sections 2 and 3] builds the invariant map and the local Artin map for local fields. There the invariant is one map on the union of the groups $H^2(L/K)$, and the character formula of @prop:clfm-character-formula appears for local fields.
