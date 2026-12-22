---
title: Projective and injective resolutions
---

Describe the group $\mathbb{Z}/2$ by free modules: choose generators, then generators of the relations between them, then generators of the relations between the relations, and so on. Over the ring $\mathbb{Z}$ this ends after one step. Over the ring $\mathbb{Z}/4$ it never ends, and over the group ring of a group with two elements it never ends either. @fig:resl-three-rings shows the three descriptions. Each step makes choices. What part of the result does not depend on the choices?

::: figure fig:resl-three-rings {fig=a10-resl-three-rings width=0.95}
The module $\mathbb{Z}/2$ over three rings. Each row is exact, and all terms before $\mathbb{Z}/2$ are free. The numbers are the ranks. The last two rows never end on the left, with $R = \mathbb{Z}[C_2]$.
:::

This chapter replaces an object of an abelian category by a complex of projective objects on the left, or of injective objects on the right. The main theorem says that the complex is unique up to homotopy. So every additive functor gives an answer that depends on the object and not on the choices, and Chapter 4 builds derived functors on this fact.

## Goals

After this chapter you can:

- write resolutions of a module and of a sheaf;
- lift a morphism to resolutions, and find a homotopy between two lifts;
- resolve the middle term of a short exact sequence from resolutions of the ends;
- prove that a category has enough injective objects from an adjunction;
- replace a complex that is bounded below by a complex of injective objects;
- compute the projective dimension of a module from one resolution;
- find the injective hull and the minimal injective resolution of a module.

## Prerequisites

From Chapter 1 you need the [[homotopy-of-complexes|homotopies]] (@def:chcx-homotopy), the [[quasi-isomorphism|quasi-isomorphisms]] and the chase with covers (@prop:chcx-covers), and from Chapter 2 the long exact sequence and the cone. A6 has the [[projective-module|projective]] and [[injective-module|injective modules]] (@def:proj-projective, @def:injf-injective), the first [[projective-resolution|resolutions]] (@def:proj-resolution) and Baer's criterion (@thm:injf-baer). F6 has [[abelian-category|abelian categories]], adjoint functors, and [[sheaf|sheaves]] with their [[stalk|stalks]] (@def:shv-sheaf, @def:shv-stalk).
