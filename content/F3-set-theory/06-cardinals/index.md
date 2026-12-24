---
title: Cardinals and the cardinality of products and unions
---

List the pairs of natural numbers square by square: first $(0, 0)$, then the three pairs with largest entry $1$, then the five pairs with largest entry $2$, and so on. Each pair gets a place, and each place gets a pair. So there are as many pairs of natural numbers as natural numbers. @fig:crd-opening shows the listing on the square $5 \times 5$. The same order, on the pairs of any infinite initial ordinal, proves that $\kappa \cdot \kappa = \kappa$ for each infinite cardinal $\kappa$.

::: figure fig:crd-opening {fig=f3-crd-opening width=0.55}
The canonical order on $5 \times 5$. The path joins the pairs in order, and each pair carries its place. The path fills the square $1 \times 1$, then $2 \times 2$, then $3 \times 3$, and so on, before it leaves each square. So the square $n \times n$ holds the places $0$ to $n^2 - 1$.
:::

F1 compared the sizes of sets, but it did not say what a size is. This chapter makes sizes into sets. The cardinal of a set is the least ordinal of its size, and the cardinals are the initial ordinals. Hartogs' theorem gives, for each set, an ordinal too large to inject into it, with no use of choice. With it, the infinite cardinals form one increasing list, the alephs $\aleph_0 < \aleph_1 < \aleph_2 < \dots$. Then the chapter defines the sum, product and power of cardinals, proves that sums and products of infinite cardinals are maxima, and computes the sizes of the sets of analysis. The last section states the same facts in Lean.

## Goals

After this chapter you can:

- tell which ordinals are cardinals, and find the cardinal of a well-ordered set;
- prove Hartogs' theorem, and define the alephs $\aleph_\alpha$ and the initial ordinals $\omega_\alpha$;
- add, multiply and raise cardinals to powers, and use the laws of these operations;
- prove that $\kappa \cdot \kappa = \kappa$ for each infinite cardinal, and that $\kappa + \lambda = \kappa \cdot \lambda = \max(\kappa, \lambda)$ when one of them is infinite and both are nonzero;
- compute Cantor's pairing function and the canonical order of $\omega \times \omega$, with @alg:crd-cantor-pairing and @alg:crd-canonical-order;
- bound the size of a union of sets, and say where the axiom of choice enters;
- find the sizes of $\mathbb{R}$, $\mathbb{R}^n$, $C(\mathbb{R})$ and $\mathbb{R}^{\mathbb{R}}$ as beth numbers;
- read the Mathlib statements `Cardinal.mul_eq_self`, `Cardinal.power_def` and `Cardinal.mk_real`.

## Prerequisites

You need equinumerous sets, the Schröder-Bernstein theorem and Cantor's theorem from F1, Chapter 10 (@def:equinumerous, @thm:schroeder-bernstein, @thm:cantor-power-set). You need ordinals and order types from Chapter 3 (@def:wo-ordinal, @thm:wo-ordinal-type), and transfinite induction and recursion from Chapter 4 (@thm:tfr-induction, @thm:tfr-recursion). Chapter 5 gives the ordinal operations that this chapter contrasts with the cardinal ones. Section 6.8 uses the Lean of the earlier chapters.
