---
title: Ends, coends, profunctors and Day convolution
---

A permutation of four points is a choice of its fixed points and a permutation of the other points that fixes none. Counting both sides gives $24 = 1 \cdot 9 + 4 \cdot 2 + 6 \cdot 1 + 4 \cdot 0 + 1 \cdot 1$, and @fig:cody-species shows the 24 cases. This looks like the rule for a product of two power series. Is there a product of functors behind it?

::: figure fig:cody-species {fig=f14-cody-species width=0.95}
The 24 permutations of four points, sorted by the set of their fixed points. A row holds those with $k$ fixed points, the filled dots. The product at the left is the number of sets of $k$ points times the number of ways to move all other points.
:::

There is one: split the set into two parts and put a structure on each part. Such a monoidal product exists for functors on each small monoidal category. It is called Day convolution. Its formula is a coend, a construction from F6 that glues sets along an action. So we first learn to compute with ends and coends. The last two sections build the Day convolution and show its universal property.

## Goals

After this chapter you can:

- compute a coend of finite sets by gluing, and an end as a set of families;
- prove isomorphisms with Fubini's theorem and the co-Yoneda lemma;
- compose profunctors, and find the adjoint pair of profunctors of a functor;
- split the idempotents of a category in its Karoubi envelope;
- compute a Day convolution, and recognize lax monoidal functors as its monoids;
- extend a monoidal functor to presheaves.

## Prerequisites

From F6 you need the [[yoneda-lemma|Yoneda lemma]] (@thm:yon-lemma), [[coend|coends]] and ends (@def:kan-coend), [[left-kan-extension|left Kan extensions]] and [[adjunction|adjunctions]]. From Chapter 1 you need lax and strong monoidal functors with their equations @eq:mnct-lax-assoc and @eq:mnct-lax-unit, and monoidal transformations (@def:mnct-monoidal-transformation). The proofs do not use the coherence theorem. One example in @sec:cody-universal does (@cor:mlch-diagrams). The modules are those of A6.
