---
title: Monoids, modules and Hopf algebras in a monoidal category
---

There are two groups with four elements, $\mathbb{Z}/4$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$. Their group algebras over $\mathbb{C}$ are the same algebra: both are $\mathbb{C}^4$ with the product in each coordinate. So the algebra has lost the group. What must we add to get the group back?

::: figure fig:hpfm-two-groups {fig=f14-hpfm-two-groups width=0.95}
The two groups inside the one algebra $\mathbb{C}^4$. Each group element is a vector of four numbers, and the product is taken in each coordinate. Left: the powers of $g = (1, i, -1, -i)$. Right: the products of $a = (1, -1, 1, -1)$ and $b = (1, 1, -1, -1)$. Each table gives the product of two elements.
:::

The answer is a map in the other direction. A product takes two elements to one. A *coproduct* takes one element to a sum of pairs, and for a group algebra it is $g \mapsto g \otimes g$. @fig:hpfm-two-groups shows one algebra, but the two coproducts on it are different, and each of them remembers its group.

An algebra with such a map that fits its product is a bialgebra. If it also has a map that replaces the inverse, then it is a Hopf algebra. All the axioms are equations between string diagrams. So the definitions make sense in each symmetric monoidal category, and in the category of sets they give the groups again. The chapter ends with an algebra of dimension 4 that is a Hopf algebra and comes from no group.

## Goals

After this chapter you can:

- turn a definition with elements into string diagrams, for monoids, modules, comonoids and Hopf algebras;
- write each order-preserving map as a tensor product of iterated products, and explain why this makes one monoid the universal one;
- compute with Sweedler's notation and with convolution;
- prove that the antipode is unique and reverses products, and decide if a bialgebra has one;
- build Taft's algebras and compute with Sweedler's algebra of dimension 4;
- find the dual of a finite-dimensional Hopf algebra, and prove that an algebra is a Frobenius algebra.

## Prerequisites

You need [[monoidal-category|monoidal categories]] (@def:mcc-monoidal), lax and strong [[monoidal-functor|monoidal functors]] (@def:mcc-monoidal-functor), the symmetry (@def:mcc-braided) and [[monoid-object|monoid objects]] (@def:mcc-monoid-object) from F6. From this volume you need the examples of Chapter 1, the rule that leaves out $\alpha$, $\lambda$ and $\rho$ (@cor:mlch-diagrams), and the pictures of @sec:strd-value. From A2 and A6 we use the [[tensor-product|tensor product]] of vector spaces with its basis (@thm:tp-basis, and @prop:mcc-free-strong for infinite bases), the [[dual-space|dual space]] (@thm:dual-basis), the [[group-algebra|group algebra]] (@def:lmod-group-algebra) and the product on $A \otimes B$ (@thm:tnsm-algebra).
