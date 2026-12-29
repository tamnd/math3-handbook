---
title: Notes
---

## History

Bauer, Lumsdaine, Shulman and Warren conceived the general idea of higher inductive types in their discussions at the Oberwolfach meeting of 2011. Some special cases appear in earlier work. After that, Brunerie and Licata did much of the general theory. They found ways to put these types in proof assistants and to do homotopy theory with them [@hottbook2013, Chapter 6, Notes]. The same notes give the description of the higher spheres by loop spaces and suspensions mostly to Brunerie and Licata.

The notes of the book give two reasons why a path constructor has a computation rule that is a path and not a judgement. In a model category the equivalence of the homotopies that use path spaces with the homotopies that use cylinders holds only up to homotopy. Also, the proof assistants of 2013 had no higher inductive types built in [@hottbook2013, Chapter 6, Notes]. Lumsdaine and Shulman later gave the general semantics of these types in model categories [@lumsdaineshulman2020].

Shulman gave the first proof in type theory that the loops of the circle are the integers, and Licata later found the encode-decode proof [@hottbook2013, Chapter 8, Notes]. These notes give no year for the first proof, so we give none. Chapter 8 of this volume gives the encode-decode proof.

Brunerie first stated the flattening lemma in general [@hottbook2013, Chapter 6, Notes]. His thesis states and proves it in Section 1.9. It also proves $S^1 * S^1 \simeq S^3$ as Proposition 1.8.8, and uses this equivalence for the Hopf fibration in Proposition 2.5.5 [@brunerie2016]. Coquand, Huber and Mörtberg gave the rules in which the path constructors also compute by a judgement [@coquandhubermortberg2018].

## Where it goes

Chapter 7 adds the truncations. These are higher inductive types too, with a path constructor between every two points in the simplest case. Chapter 7 also proves that joins are connected to a degree, which needs the joins of @sec:hits-joins. Chapter 8 proves that $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$, with the universal cover as a family over $S^1$ of the kind in @sec:hits-flattening. Chapter 9 builds the Hopf fibration over $\Sigma A$ from a family with the fiber $A$ at both poles. Its total space is $A * A$ by the flattening lemma, and @cor:hits-join-circles gives $S^3$ for $A \equiv S^1$. Chapter 10 proves the theorem of Freudenthal about the map $\sigma$ of @sec:hits-suspensions.

The pushouts of this chapter have classical models. @def:spq-adjunction of Volume G1 glues one space to another along a map, and the wedge of @def:spq-wedge is a case of it. @sec:htpy-cylinder of Volume G5 builds the mapping cylinder, the cone and the suspension of a space. @sec:cw-examples of Volume G5 attaches cells, and each step is a pushout. @sec:indt-recursor of Volume F7 gives the recursor of an inductive type with point constructors only. This chapter adds the path constructors to that scheme.

## Other books

[@hottbook2013, Chapter 6] gives higher inductive types in the same informal style as this chapter. It has the circle, the interval, suspensions, pushouts, truncations, quotients and the flattening lemma. Its proof of the flattening lemma uses a coequalizer, where this chapter uses a pushout. [@rijke2025] treats the circle and pushouts in detail, and has many exercises. [@brunerie2016] has joins, the flattening lemma and the Hopf fibration in its first two chapters. [@coquandhubermortberg2018] gives the cubical rules, in which many paths of this chapter become judgements.
