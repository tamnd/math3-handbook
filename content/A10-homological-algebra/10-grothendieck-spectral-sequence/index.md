---
title: The Grothendieck spectral sequence
---

Many problems are solved in two steps. To find the elements that a group fixes, one may first take the elements that a normal subgroup fixes, and then let the quotient group act on them (@fig:grss-opening). To find the global sections of a sheaf on $X$, one may first push it forward along a map $X \to Y$, and then take global sections on $Y$. In each case a left exact functor is the composite of two others. What do the derived functors of the two steps say about the derived functors of the composite?

::: figure fig:grss-opening {fig=a10-grss-opening width=0.95}
Functions on six points on which $S_3$ acts freely and transitively. Left: any function has six values. Middle: the subgroup $C_3$ turns each triangle, so an invariant function has one value on each triangle. Right: the quotient $C_2$ exchanges the two triangles, and an invariant function is constant.
:::

The answer is a spectral sequence. Its second page has the derived functors of the second step, applied to those of the first step, and its limit has the derived functors of the composite. Grothendieck found it in 1957, and it is the main tool of this volume for a computation with derived functors. Under different names it was known before for groups and for maps of spaces. This chapter proves the theorem once, and then reads off its cases. They are group cohomology from a normal subgroup, Hopf's formula for the second homology of a group, the spectral sequence of Leray for a continuous map, and the comparison of Čech cohomology with sheaf cohomology.

## Goals

After this chapter you can:

- resolve a complex by a double complex of injective objects, and write down the two spectral sequences that belong to it;
- state and prove the theorem on the derived functors of a composite, and use its edges and its five terms;
- compute the cohomology of a group from a normal subgroup and the quotient, and describe the first differential for an extension;
- derive Hopf's formula, and find $H_2(G, \mathbb{Z})$ from a presentation of $G$;
- compute the cohomology of a sheaf from an open cover or from a continuous map.

## Prerequisites

You need the horseshoe lemma and the injective resolution of a complex from Chapter 3, acyclic objects and sheaf cohomology from Chapter 4, group cohomology from Chapter 6, and the vocabulary of Chapter 8. From Chapter 9 you need the two spectral sequences of a double complex. The last section uses Galois extensions and the Brauer group, as Chapter 6 did.
