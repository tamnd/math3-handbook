---
title: Monoidal categories from vector spaces, sets and functors
---

A product of three factors needs brackets, and the two ways to set them give two different sets (@fig:mnct-brackets). We move the brackets with a bijection and then forget about it. When is it safe to forget?

::: figure fig:mnct-brackets {fig=f14-mnct-brackets width=0.9}
The two ways to bracket a product of three sets, as trees, and what they do to an element. On the left $x$ and $y$ are joined first, and on the right $y$ and $z$. The associator $\alpha$ sends $((x, y), z)$ to $(x, (y, z))$.
:::

This volume studies categories in which objects can be multiplied: sets, vector spaces, representations of a group, functors. The product is associative only up to isomorphisms, and these are part of the data. The definition in F6 asks them for two equations, the pentagon and the triangle.

Are two equations enough? @sec:mnct-unit proves from them that $\lambda_I = \rho_I$, and @sec:mnct-scalars deduces that the endomorphisms of $I$ commute. This explains at once why linear maps $K \to K$ commute and why the natural endomorphisms of the identity functor commute.

@sec:mnct-functors and @sec:mnct-equivalence compare monoidal categories by functors, adjoint pairs and equivalences. @sec:mnct-cocycle takes vector spaces graded by a group and multiplies the associator by scalars. Already for the group with two elements a sign appears that no change of the product removes. A Go program `cocycle` checks the pentagon for such scalars.

## Goals

After this chapter you can:

- write down the associator and the unit maps in eleven examples;
- prove equations about the unit object from the pentagon and the triangle;
- prove that the scalars of a monoidal category commute;
- check that a functor is lax, oplax or strong monoidal, and compose such functors;
- move a monoidal structure along an adjunction and along an equivalence;
- build a monoidal category from a 3-cocycle, and prove that a sign in its associator cannot be removed.

## Prerequisites

You need from F6 the definitions of a [[monoidal-category|monoidal category]] (@def:mcc-monoidal) and of a [[monoidal-functor|monoidal functor]] (@def:mcc-monoidal-functor), [[natural-transformation|natural transformations]] (@def:fnt-natural), [[adjunction|adjunctions]] with their unit and counit (@thm:adj-unit-counit) and [[equivalence-of-categories|equivalences]] (@thm:eqv-criterion). The examples use the [[tensor-product|tensor product]] of vector spaces (@thm:tp-universal), the [[tensor-product-modules|tensor product of modules]] (@thm:tnsm-universal), [[bimodule|bimodules]] (@def:lmod-bimodule) and [[group-representation|representations]] (@def:rgal-representation).
