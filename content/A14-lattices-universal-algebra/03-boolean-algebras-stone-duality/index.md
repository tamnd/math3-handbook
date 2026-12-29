---
title: "Boolean algebras and Stone duality"
---

A finite Boolean algebra is the power set of its atoms. An infinite one need not be a power set, and the finite and cofinite subsets of $\mathbb{N}$ show this. These sets are, however, the clopen sets of a compact space, and @fig:stn-opening shows the space. This chapter proves that each Boolean algebra is the algebra of the clopen sets of a compact, Hausdorff and zero-dimensional space. Up to homeomorphism, there is exactly one such space. Homomorphisms become continuous maps in the opposite direction. The chapter then uses the duality to describe free Boolean algebras and to find the spaces of the complete Boolean algebras. It also proves that any two countable atomless Boolean algebras with $0 \ne 1$ are isomorphic.

::: figure fig:stn-opening {fig=a14-stn-opening width=0.85}
Left: some elements of the algebra of the finite and cofinite subsets of $\mathbb{N}$. The sets $\{0\}$, $\{1\}$, $\{2\}$ are atoms, and the set of the even numbers is not an element. Right: the space $\mathbb{N} \cup \{\infty\}$, in which the open neighbourhoods of $\infty$ are the sets that contain $\infty$ and miss finitely many numbers.
:::

## Goals

After this chapter you can:

- prove that a compact Hausdorff space has a basis of clopen sets exactly when it is totally disconnected;
- build the Stone space of a Boolean algebra from its ultrafilters, and prove that its clopen sets give the algebra back;
- recover a compact, Hausdorff and zero-dimensional space from its clopen sets;
- translate homomorphisms, filters, ideals and finite products of Boolean algebras into maps, closed sets, open sets and disjoint unions of spaces;
- describe the free Boolean algebra on a set by a Cantor cube;
- prove by a back-and-forth argument that each countable atomless Boolean algebra with $0 \ne 1$ is isomorphic to the clopen algebra of the Cantor set;
- recognize the complete Boolean algebras from the topology of their Stone spaces.

## Prerequisites

You need [[boolean-algebra|Boolean algebras]] (@def:bool-algebra), their [[boolean-atom|atoms]] (@def:bool-atom), [[boolean-homomorphism|homomorphisms]] (@def:bool-homomorphism), [[boolean-filter|filters]] and [[ultrafilter|ultrafilters]] (@def:bool-filter, @def:bool-ultrafilter), and the ultrafilter lemma (@thm:bool-ultrafilter-lemma) from F2. From Chapter 2 you need prime filters (@def:mdi-prime) and @exr:mdi-boolean. From G1 you need [[hausdorff-space|Hausdorff spaces]] and compactness (@thm:tcpt-fip, @thm:tcpt-homeomorphism), [[quasi-component|quasi-components]] (@def:tcon-quasi-component), the [[product-topology|product topology]] (@def:spq-product) and [[cantor-cube|Cantor cubes]] (@def:tych-cantor-cube). The [[cantor-set|Cantor set]] is that of N3 (@def:cpt-cantor-set).
