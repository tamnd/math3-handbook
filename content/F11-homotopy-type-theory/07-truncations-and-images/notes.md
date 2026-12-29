---
title: Notes
---

## History

Constable introduced the propositional truncation in 1983, in the extensional type theory of NuPRL, as an application of subset types and quotient types. NuPRL called it "squashing" [@hottbook2013, Chapter 3, Notes]. In 2004 Awodey and Bauer gave rules that characterize it directly, still in extensional type theory, and called the result bracket types [@awodeybauer2004]. They also treated it as a modal operator [@hottbook2013, Chapter 7, Notes].

In homotopy type theory Voevodsky first constructed the truncation by an impredicative quantification, over all propositions of a universe. Lumsdaine later constructed it as a higher inductive type [@hottbook2013, Chapter 3, Notes]. The general idea of higher inductive types came from discussions between Bauer, Lumsdaine, Shulman and Warren at the Oberwolfach meeting of 2011. The description of the truncation as a higher inductive type is due to Lumsdaine. The construction with hubs and spokes is due to Lumsdaine and Shulman [@hottbook2013, Chapter 6, Notes]. Voevodsky proposed the set quotient by equivalence classes for type theory, a construction that needs univalence for propositions. The 2013 book also builds the set quotient as a higher inductive type [@hottbook2013, Chapter 6, Notes]. @sec:trnc-quotients builds it from a coequalizer and a truncation.

Homotopy $n$-types and $n$-connected spaces are old notions of classical homotopy theory. Voevodsky saw that the $n$-types can be defined by recursion, starting from contractibility. The factorization into an $n$-connected map and an $n$-truncated map was emphasized by Rezk, Lurie and others in higher topos theory [@hottbook2013, Chapter 7, Notes]. The same notes say that the indexing of connected maps is off by one from the classical indexing, as the table in @sec:trnc-connected shows.

Kraus, Escardó, Coquand and Altenkirch studied when a map out of $\lVert A \rVert$ exists, and proved their fixed point lemma [@krausescardocoquandaltenkirch2017]. The second proof of that lemma in their paper is due to Sattler, and @exr:trnc-weakly-constant follows it. Rijke built the image of a map as a colimit of joins, and from it the truncations [@rijke2017]. Rijke, Shulman and Spitters put the truncations into the general theory of modalities [@rijkeshulmanspitters2020].

## Where it goes

Chapter 8 defines the homotopy groups $\pi_k(A, a) := \lVert \Omega^k(A, a) \rVert_0$. It uses @cor:trnc-loops and @cor:trnc-homotopy-groups, proves that an $n$-connected type has trivial $\pi_k$ for $k \le n$, and needs the word "merely" of @sec:trnc-propositional in an exercise on families over the circle. Chapter 9 builds the universal cover as the family $a \mapsto \lVert a_0 = a \rVert_0$, uses set quotients for coverings, and proves that an $n$-connected map gives isomorphisms on $\pi_k$ for $k \le n$. Chapter 10 proves the theorem of Freudenthal. It uses @thm:trnc-connected-induction, part 2 of @lem:trnc-precompose and @cor:trnc-spheres, and it shows that the bound of @cor:trnc-spheres is exact for all $n$.

The chapter has classical models in other volumes. @def:zfc-choice of Volume F3 states the axiom of choice for sets in set theory, and @def:trnc-ac is its form in this volume. @def:sfq-quotient-type of Volume F4 gives the quotient types of Lean, and @thm:sfq-lift gives their universal property, which part 2 of @prop:trnc-quotient-induction matches. @thm:lkern-diaconescu of Volume F7 proves the theorem of Diaconescu in the type theory of Lean, and @exr:trnc-diaconescu proves it with univalent foundations. Volume F1, in its chapter on relations, equivalence and order, treats equivalence relations and the partition into classes, which @sec:trnc-quotients builds for types.

## Other books

[@hottbook2013, Chapters 3 and 7] has the propositional truncation, logic, the $n$-truncations, connected maps and the image factorization, in the same informal style as this chapter. Its Section 6.10 builds set quotients, and its Section 7.6 proves the factorization. [@rijke2025] treats the propositional truncation, the image and the set quotients with many exercises, and it uses the join construction of [@rijke2017]. [@rijkeshulmanspitters2020] gives the general theory of modalities, with the truncations and the $n$-connected maps as the first example. [@krausescardocoquandaltenkirch2017] studies weakly constant maps and the ways out of a truncation.
