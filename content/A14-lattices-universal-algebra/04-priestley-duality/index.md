---
title: "Distributive lattices and Priestley duality"
---

The chain $0 < a < 1$ and the square $\mathbf{2} \times \mathbf{2}$ each have two prime filters. A topology on these two points cannot tell the lattices apart, but the inclusion of the filters can, and @fig:prd-opening shows this. This chapter proves that each bounded distributive lattice is the lattice of the clopen up-sets of a compact ordered space, a Priestley space. This space is unique up to a homeomorphism that is also an order isomorphism. Homomorphisms become continuous maps that keep the order, in the opposite direction. The chapter then uses the duality for finite lattices, Boolean algebras, free lattices and filters. It ends with the dualities of Esakia and of Stone for Heyting algebras and spectral spaces, with some parts only stated.

::: figure fig:prd-opening {fig=a14-prd-opening width=0.85}
Left: the chain $\mathbf{3}$ and its two prime filters, which are comparable, with the up-set $\{y\}$ that stands for $a$. Right: the lattice $\mathbf{2} \times \mathbf{2}$ and its two prime filters, which are not comparable.
:::

## Goals

After this chapter you can:

- recognize Priestley spaces, and prove that each one is a Boolean space;
- build the dual space of a bounded distributive lattice from its prime filters, and prove that it is a Priestley space;
- recover a lattice from its dual space and a Priestley space from its clopen up-sets, with two uses of compactness;
- translate bounded homomorphisms into continuous maps that keep the order, and injective and surjective homomorphisms into surjections and order embeddings;
- find the dual spaces of finite lattices, Boolean algebras and free bounded distributive lattices, and match filters with closed up-sets;
- find the dual spaces of Heyting algebras, and pass between Priestley spaces and spectral spaces.

## Prerequisites

From Chapter 2 you need [[lattice-filter|filters]], [[lattice-ideal|ideals]] and [[prime-filter|prime filters]] (@def:mdi-prime), and the prime ideal theorem (@thm:mdi-prime-ideal). You also need the representation by sets (@thm:mdi-representation) and Birkhoff's theorem for finite lattices (@prop:mdi-finite-birkhoff). From Chapter 3 you need [[stone-space|Stone spaces]] and [[stone-duality|Stone duality]] (@thm:stn-stone-space, @thm:stn-maps) for [[boolean-algebra|Boolean algebras]]. From G1 you need [[hausdorff-space|Hausdorff spaces]], compactness (@thm:tcpt-fip, @thm:tcpt-homeomorphism), the [[product-topology|product topology]] (@def:spq-product) and [[cantor-cube|Cantor cubes]] (@def:tych-cantor-cube). Section 8 uses the [[prime-ideal|prime ideals]] of A4 (@def:rquo-prime-ideal).
