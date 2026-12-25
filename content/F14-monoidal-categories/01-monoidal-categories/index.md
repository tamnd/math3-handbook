---
title: Monoidal categories from vector spaces, sets and functors
---

A product of three factors needs brackets, and the two ways to set them give two different sets (@fig:mnct-brackets). We move the brackets with a bijection and then forget about it. When is it safe to forget?

::: figure fig:mnct-brackets {fig=f14-mnct-brackets width=0.9}
The two ways to bracket a product of three sets, as trees, and what they do to an element. On the left $x$ and $y$ are joined first, and on the right $y$ and $z$. The elements $((x, y), z)$ and $(x, (y, z))$ are different pairs. The associator $\alpha$ sends the first one to the second one.
:::

This volume studies categories in which objects can be multiplied: sets, vector spaces, representations of a group, functors. The product is associative only up to isomorphism, and these isomorphisms are part of the data. The chapter starts from three products that you know and asks what they have in common. The answer is the definition of a monoidal category in F6, with two equations, the pentagon and the triangle.

Two equations look like a small number. Do they imply that $\lambda_I = \rho_I$, that is, that the two ways to remove the second unit from $I \otimes I$ agree? @sec:mnct-unit proves this, and @sec:mnct-scalars deduces that the endomorphisms of $I$ commute. This explains at once why linear maps $K \to K$ commute and why a natural endomorphism of the identity functor commutes with each other one.

@sec:mnct-functors and @sec:mnct-equivalence compare monoidal categories by functors, and show what an equivalence and an adjoint pair do to the product. In @sec:mnct-cocycle the brackets have an effect that you can compute. On vector spaces graded by a group we change the associator by scalars. The pentagon becomes an equation in the group cohomology of degree $3$, and already for the group with two elements a sign appears that no change of the product removes.

A Go program `cocycle` checks the pentagon for a finite group and a table of scalars.

## Goals

After this chapter you can:

- write down the associator and the unit maps for sets, vector spaces, bimodules, representations, graded spaces, relations and functors;
- prove equations about the unit object from the pentagon and the triangle;
- prove that the scalars of a monoidal category commute, and give an example where they act differently from the left and from the right;
- check that a functor is lax, oplax or strong monoidal, and compose such functors;
- move a monoidal structure along an adjunction and along an equivalence;
- decide whether a function of three group elements is a normalized 3-cocycle, and use it to build a monoidal category;
- prove that a sign in an associator cannot be removed.

## Prerequisites

You need from F6 the definitions of a [[monoidal-category|monoidal category]] (@def:mcc-monoidal) and of a [[monoidal-functor|monoidal functor]] (@def:mcc-monoidal-functor), [[natural-transformation|natural transformations]] (@def:fnt-natural), [[adjunction|adjunctions]] with their unit and counit (@thm:adj-unit-counit) and [[equivalence-of-categories|equivalences]] (@thm:eqv-criterion). The examples use the [[tensor-product|tensor product]] of vector spaces (@thm:tp-universal), the [[tensor-product-modules|tensor product of modules]] (@thm:tnsm-universal), [[bimodule|bimodules]] (@def:lmod-bimodule) and [[group-representation|representations]] (@def:rgal-representation).
