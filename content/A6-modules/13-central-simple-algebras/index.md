---
title: Central simple algebras and the Brauer group
---

Over $\mathbb{R}$ there are many central simple algebras: $M_n(\mathbb{R})$ and $M_n(\mathbb{H})$ for each $n$. Up to the size of the matrices there are two of them, $\mathbb{R}$ and $\mathbb{H}$, and the tensor product multiplies them like the group $\mathbb{Z}/2$, with $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{H} \cong M_4(\mathbb{R})$ (@fig:csa-opening). This chapter builds this group, the Brauer group, for each field, with the Skolem-Noether and double centralizer theorems as tools. It starts with the quaternion algebras $(a, b)_k$.

::: figure fig:csa-opening {fig=a6-csa-opening width=0.8}
The Brauer group of $\mathbb{R}$. Each point is a class of central simple algebras: $[\mathbb{R}]$ holds the rings $M_n(\mathbb{R})$, and $[\mathbb{H}]$ holds the rings $M_n(\mathbb{H})$. The table gives the product $[A][B] = [A \otimes_{\mathbb{R}} B]$.
:::

## Goals

After this chapter you can:

- compute products, norms and inverses in a quaternion algebra, and decide whether it is a division ring or $M_2(k)$;
- show that each automorphism of a central simple algebra is inner, and write the automorphisms of $\mathbb{H}$ as rotations;
- find centralizers of subalgebras and maximal subfields, with the double centralizer theorem;
- compute in the Brauer group, and find $\operatorname{Br}(\mathbb{R})$, $\operatorname{Br}(\mathbb{C})$ and $\operatorname{Br}(\mathbb{F}_q)$;
- prove that a finite division ring is a field, and split a quaternion algebra over $\mathbb{F}_p$ by an algorithm.

## Prerequisites

You need [[simple-ring|simple rings]] and Wedderburn's theorem from Chapter 11 (@def:artw-simple-ring, @thm:artw-matrix-simple, @thm:artw-wedderburn, @cor:artw-closed), the [[tensor-product-algebras|tensor product of algebras]] from Chapter 5 (@thm:tnsm-algebra, @thm:tnsm-free) and [[clifford-algebra|Clifford algebras]] from Chapter 8 (@def:talg-clifford-algebra). From A4 you need the quaternions (@sec:rng-examples), and from A3 the [[class-equation|class equation]] (@thm:act-class-equation). Section 13.2 uses an [[algebraic-closure|algebraic closure]] (@thm:aclo-existence).
