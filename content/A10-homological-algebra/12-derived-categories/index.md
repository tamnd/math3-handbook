---
title: Derived categories
---

An abelian group is hard to handle when multiplication by $2$ is neither onto nor injective. So we replaced it by complexes. The group $\mathbb{Z}/2$ has a resolution by free groups, another one with an extra summand, and an injective one (@fig:dcat-opening). Each of them answers questions that the group itself does not answer, and all of them have the same cohomology. In which category are these four complexes the same object?

::: figure fig:dcat-opening {fig=a10-dcat-opening width=0.95}
The group $\mathbb{Z}/2$ and three of its resolutions, each with its degrees. The arrows are quasi-isomorphisms. None of the four complexes is isomorphic to its neighbor in the category of complexes, and only the two on the left are homotopy equivalent.
:::

The homotopy category is not large enough. A quasi-isomorphism need not have an inverse there, since there may be no morphism back at all. The *derived category* adds these inverses. Its objects are the complexes, and a morphism from $X$ to $Y$ is a pair of arrows $X \leftarrow W \to Y$, of which the first one is a quasi-isomorphism. Chapter 11 has built the machine that makes a category of such pairs. This chapter applies it to the acyclic complexes.

In the result an object and its resolutions are isomorphic. The groups $\operatorname{Ext}^n(A, B)$ are groups of morphisms, their product is composition, and a short exact sequence is a triangle. The price is that a morphism is no longer a map, and that cohomology does not see every morphism. A large part of the chapter shows how one computes in spite of this.

## Goals

After this chapter you can:

- say what a morphism of the derived category is, and decide when two of them are equal;
- find $\operatorname{Ext}^n(A, B)$ as a group of morphisms, and write down the morphism of an extension with its sign;
- compute morphisms with complexes of injective or projective objects, also for complexes without bounds;
- decide in examples whether a complex is the sum of its shifted cohomology objects;
- describe a heart of a derived category, and recognize the perfect complexes.

## Prerequisites

You need complexes, truncations and the Hom complex from Chapter 1, and the cone from Chapter 2. From Chapter 3 you need the resolution of a complex, and from Chapter 5 the groups $\operatorname{Ext}^n$ and the classes of extensions. Chapter 11 is used in every section, above all the quotient of Verdier and homotopy colimits.
