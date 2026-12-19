---
title: Limits and colimits
---

The earlier volumes built many objects by one recipe. The product of two groups, the product of two spaces and the intersection of two subsets are each the best object with maps to the pieces. The disjoint union of sets, the quotient of a group by a normal subgroup and the wedge of two circles are each the best object with maps from the pieces. @fig:lim-pushout draws the last one: two circles and one point, glued into a figure eight.

::: figure fig:lim-pushout {fig=f6-lim-pushout width=0.7}
The wedge of two circles as a pushout of spaces. A point goes to the base point of each circle, and the pushout glues the two circles at that point, which gives the figure eight $S^1 \vee S^1$. The program models each circle as a cycle graph with $n$ vertices and $n$ edges. It glues the vertex sets by union-find. For $n = 3, \dots, 12$ it checks that there are $2n - 1$ vertices, that the glued vertex has degree $4$, and that the number of vertices minus the number of edges is $-1$.
:::

This chapter gives the recipe one name. A diagram in a category is a functor from a small category, its shape. A limit of the diagram is the universal object with a compatible family of morphisms to it, and a colimit is the universal object with a compatible family of morphisms from it. With the shape of two objects and no arrows, the limit is the product and the colimit is the coproduct. With two parallel arrows, they are the equalizer and the coequalizer. With two arrows into one object, the limit is the pullback, and with two arrows out of one object, the colimit is the pushout.

By Chapter 4, a limit is a representation of the functor of cones, so it is unique up to exactly one isomorphism that respects the projections. Every limit is an equalizer of two maps between products, so a category with products and equalizers has all limits. Sets, groups, rings, modules and spaces have all limits and all colimits. Fields and many other categories do not.

The last sections ask which functors keep limits. The functor $\operatorname{Hom}(X, -)$ keeps all of them, and the forgetful functor from groups to sets keeps limits but not coproducts. Colimits over filtered shapes, such as the union of a chain, behave well in sets: they commute with finite limits. A Go package `finlim` computes limits and colimits of finite diagrams of finite sets, and checks universal properties by testing all cones.

## Goals

After this chapter you can:

- find the terminal and initial objects, the products and the coproducts in sets, groups, abelian groups, rings, vector spaces, spaces and posets;
- compute equalizers, coequalizers, pullbacks and pushouts, and use the pasting lemma for pullbacks;
- define a limit and a colimit of a diagram, prove that a limit is unique up to a unique isomorphism, and compute limits of sets as compatible families;
- build every limit from products and equalizers, and decide whether a category is complete;
- decide whether a functor preserves, reflects or creates a limit, and compute limits in a functor category at each object;
- compute filtered colimits of sets, and prove that in sets they commute with finite limits;
- compute limits and colimits of finite diagrams of finite sets with a program, and test a cone for the universal property.

## Prerequisites

From Chapter 1 you need [[category|categories]], [[monomorphism|monomorphisms]], the category of a [[preorder|preorder]], the [[opposite-category|opposite category]], the duality principle and [[discrete-category|discrete categories]]. From Chapter 2 you need [[functor|functors]], [[forgetful-functor|forgetful functors]], [[hom-functor|hom-functors]], [[natural-transformation|natural transformations]] and the [[functor-category|functor category]]. From Chapter 4 you need [[representable-functor|representable functors]], [[universal-element|universal elements]] and the uniqueness of a representation. From A3 you need [[direct-product|direct products]] (A3, Chapter 7), [[quotient-group|quotient groups]] (A3, Chapter 3) and [[group-presentation|presentations]] (A3, Chapter 11). From A4 you need the [[product-ring|product of rings]] (A4, Chapter 7). From G1 you need the [[subspace-topology|subspace]], [[product-topology|product]] and [[quotient-topology|quotient]] topologies, the [[wedge-sum|wedge sum]] and the [[adjunction-space|adjunction space]] (G1, Chapter 3), and the [[initial-topology|initial]] and [[final-topology|final]] topologies (G1, Chapter 2). From F1 you need [[quotient-set|quotient sets]] and [[least-upper-bound|least upper bounds]] (F1, Chapter 6).
