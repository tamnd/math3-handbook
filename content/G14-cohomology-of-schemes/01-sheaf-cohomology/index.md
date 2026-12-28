---
title: Derived functor cohomology of sheaves
---

Take two points on the projective line over a field $k$, and choose a value in $k$ at each of them. Is there a function on the whole line with these two values? The only functions on the whole line are the constants. So the answer is yes only when the two values are equal. The pairs of values form the plane $k^2$, and the functions reach only its diagonal (@fig:shfc-missing). One dimension is missing.

::: figure fig:shfc-missing {fig=g14-shfc-missing width=0.95}
Left: the projective line with the two points $0$ and $\infty$, and a value at each. Right: the plane of all pairs $(a, b)$ of values. The functions on the whole line give the pairs with $a = b$. A pair that is not on the diagonal, such as $(1, 0)$, comes from no function.
:::

Nothing is wrong near any point: each pair of values comes from functions on small open sets. The obstacle is in the passage from small open sets to the whole space. Sheaf cohomology is the tool that measures this obstacle. It puts the missing dimension into a group $H^1$, and this group depends only on the sheaf of the functions that vanish at the two points.

A10 built the groups $H^i(X, \mathcal{F})$ for every sheaf of abelian groups on every space. This chapter prepares them for schemes. How do they work for sheaves of modules? How much can you compute from an exact sequence? In which degrees can the groups be nonzero? And what does an element of $H^1$ look like?

## Goals

After this chapter you can:

- write the exact sequence that belongs to a question on sections, and name the group that decides it;
- use injective, flasque and Godement resolutions for sheaves of modules on a ringed space;
- reduce a sheaf with a filtration to its layers, and a scheme with nilpotent functions to its reduced part;
- move cohomology through a filtered colimit on a Noetherian space;
- prove that a Noetherian space of dimension $n$ has no cohomology in the degrees above $n$;
- read a class in $H^1$ as a torsor, as an extension or as a line bundle;
- compare the cohomology of a source and of a target with higher direct images.

## Prerequisites

From A10 you need the derived functors, the cohomology of sheaves and the Mayer-Vietoris sequences (Chapter 4), and injective resolutions (Chapter 3). You also need filtered colimits of complexes (@prop:lexh-filtered), the functors Ext (Chapter 5) and the Leray spectral sequence with its low corner (@thm:grss-leray, @prop:grss-edges). From F6 you need sheaves, stalks and direct images (Chapter 12).

From G13 you need sheaves of modules (@def:qcoh-module, @prop:qcoh-abelian), quasi-coherent sheaves (@thm:qcoh-affine), closed subschemes and their ideals (@thm:qcoh-closed), the sheaves $\mathcal{O}(d)$ on projective space (@thm:qcoh-sections) and the Picard group (@def:lbd-picard, @prop:lbd-transition). From A7 you need irreducible and Noetherian spaces and their dimension (Chapter 1). One example uses that a smooth cubic curve has no function with one simple pole and no other pole (@cor:cdiv-one-pole). The exercises use projective modules, injective modules and the lifting of idempotents (A6, Chapters 3, 7 and 12), and that finitely presented flat modules are projective (@prop:flt-projective).
