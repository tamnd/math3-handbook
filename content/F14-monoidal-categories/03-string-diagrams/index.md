---
title: String diagrams and why they are correct
---

Draw a morphism $f \colon A \to A'$ as a box with a strand $A$ above it and a strand $A'$ below it. Put a second box $g \colon B \to B'$ to the right of $f$. @fig:strd-interchange shows three pictures of this pair.

::: figure fig:strd-interchange {fig=f14-strd-interchange width=0.95}
Two boxes side by side, read from top to bottom. Left: $f$ stands higher, so $f$ comes first. Middle: $g$ comes first. Right: the boxes have the same height, and no order is visible. All three pictures stand for $f \otimes g$.
:::

The left picture is the formula $(1_{A'} \otimes g) \circ (f \otimes 1_B)$, and the middle one is $(f \otimes 1_{B'}) \circ (1_A \otimes g)$. By the interchange law both are equal to $f \otimes g$. Many steps in a long calculation only change brackets, units and the order of the parts. A picture does not show them, so these steps disappear.

Is a drawing a proof? This chapter answers with a theorem. A picture is recorded as a list of layers, and one move on such lists stands for the interchange law. @sec:strd-value proves that each picture has exactly one value, once the brackets of the source and the target are chosen, and that the move finds all equations that hold in general. After this, a chain of pictures is a proof, and the rest of the volume writes many proofs in this way.

## Goals

After this chapter you can:

- write a picture as a list of layers, and draw the picture of a formula;
- decide by words whether two neighbouring layers can be exchanged;
- prove that the diagrams modulo the move form the free strict monoidal category on their boxes;
- compute the value of a picture in a monoidal category that is not strict;
- prove equations by a chain of pictures, for example the monad laws of an adjunction.

## Prerequisites

You need [[monoidal-category|monoidal categories]] (@def:mcc-monoidal), strict [[monoidal-functor|monoidal functors]] (@def:mcc-monoidal-functor) and [[monoid-object|monoid objects]] (@def:mcc-monoid-object) from F6. From Chapter 1 you need the scalars (@cor:mnct-scalars) and their two actions (@prop:mnct-two-actions), and from Chapter 2 bracketed words (@def:mlch-word) and the [[coherence-theorem|coherence theorem]] (@thm:mlch-coherence). @sec:strd-functors uses [[adjunction|adjunctions]] (@def:adj-adjunction) and [[monad|monads]] (@def:mnd-monad).
