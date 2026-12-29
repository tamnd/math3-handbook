---
title: Notes
---

## History

Voevodsky saw that type theory can define contractible types, propositions and sets with all higher paths handled at once. He also saw that recursion from contractibility defines the whole ladder of levels [@hottbook2013, Chapter 3, Notes]. He counted the levels from $0$. He began his Coq library in February 2010. In it, h-level $0$ means contractible, h-level $1$ means a proposition and h-level $2$ means a set. So his numbers are ours plus $2$ [@voevodsky2015]. F7 keeps his count. The numbering from $-2$ comes from homotopy theory, where a homotopy $n$-type is an old notion [@hottbook2013, Chapter 7, Notes].

Hedberg proved in 1998 that a type with decidable equality has unique identity proofs [@hedberg1998]. The HoTT book proves the theorem through a reflexive relation that implies equality, the route of @thm:ntyp-relation-set [@hottbook2013, Section 7.2].

Escardó observed that the form of excluded middle for all types contradicts univalence. The proof of @thm:ntyp-no-naive-negation by the exchange of $\mathbf{2}$ is due to Coquand [@hottbook2013, Chapter 3, Notes]. Voevodsky proposed resizing rules of the kind that $\mathrm{PR}_i$ states, and the HoTT book relates them to the axiom of reducibility of Russell and Whitehead [@hottbook2013, Chapter 3, Notes].

## Where it goes

Chapter 7 builds the truncations, which send a type to a proposition, a set or an $n$-type in a universal way. Then "there is" can mean a truncated $\Sigma$-type, and the logic of propositions gets "or" and "there exists" without data. Chapter 7 also shows that the axiom of choice for all types contradicts univalence, as @sec:ntyp-logic did for double negation. The circle of Chapter 6 is the first type that is not a set and is built without a universe, and Chapter 8 shows that it has level $1$.

@thm:ntyp-type-of-types gives a bound, and Kraus and Sattler showed that it is sharp for each $n \ge 0$, in the universe $\mathcal{U}_n$. In a paper of 2015 they proved that the universe $\mathcal{U}_n$ in a tower of univalent universes is not an $n$-type. They also proved that the type of $n$-types in $\mathcal{U}_n$ is an $(n+1)$-type that is not an $n$-type [@kraussattler2015]. Their proof needs no higher inductive types.

The equivalence $(X, u) = (Y, v) \simeq (X \simeq Y)$ of @thm:ntyp-type-of-types is the simplest case of the structure identity principle of Chapter 11. Coquand and Danielsson proved early forms of it for algebraic structures on sets, such as monoids, and for posets [@coquanddanielsson2013]. @ex:ntyp-groups is an example of the same kind.

## Other books

The HoTT book treats propositions, sets and the logic of this chapter in Sections 3.1 to 3.5, and $n$-types with Hedberg's theorem in Sections 7.1 and 7.2 [@hottbook2013]. Its order is the reverse of ours: it states the double negation result before it proves Hedberg's theorem. Rijke [@rijke2025] gives a slower account of propositions, sets and the higher levels, with many exercises.
