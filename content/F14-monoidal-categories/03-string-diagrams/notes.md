---
title: Notes
---

## History

In 1980 Kelly and Laplaza described the free compact closed category on a category [@kellylaplaza1980]. One can draw its morphisms as labelled arcs and loops. In 1991 Joyal and Street proved that pictures are correct for monoidal categories, with curves in the plane and deformations [@joyalstreet1991]. They call these graphs progressive. Delpeuch and Vicary studied the move as a rewriting rule in 2022 [@delpeuchvicary2022]. They also proved a stronger form of the theorem of Joyal and Street, in which the graphs need not stay progressive during the deformation.

## Where it goes

Chapter 4 draws the rules of Hopf algebras in this way. A strand may cross another one in Chapter 5. Chapter 6 bends the strands of objects, and the zigzag equations of @prop:strd-adjunction become the definition of a dual object.

## Mathlib

Mathlib [@mathlib2026] writes a layer with the operators `X ◁ f` and `f ▷ Y`, which put a strand on the left or on the right of $f$. The interchange move for two boxes is the lemma `whisker_exchange`. The file `Tactic/Widget/StringDiagram.lean` shows the picture of a goal beside the proof. We did not find the category $\mathcal{D}(\Sigma)$ or the theorem of Joyal and Street in Mathlib.

## Other books

Selinger's survey [@selinger2010] lists the picture languages for many kinds of monoidal categories. Heunen and Vicary [@heunenvicary2019] and Coecke and Kissinger [@coeckekissinger2017] teach quantum theory by pictures, and they read them from bottom to top.
