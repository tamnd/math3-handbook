---
title: Cofinality, regular cardinals and König's theorem
---

Some infinite cardinals have a short path to them from below, and others do not. The cardinal $\aleph_\omega$ is the limit of $\aleph_0, \aleph_1, \aleph_2, \dots$, so a sequence of length $\omega$ reaches it. No sequence of length $\omega$ reaches $\aleph_1$ or $\aleph_{\omega_1}$. The least length of such a path is the cofinality. It splits the infinite cardinals into the regular ones, which no shorter path reaches, and the singular ones. @fig:cof-opening shows two paths.

::: figure fig:cof-opening {fig=f3-cof-opening width=0.8}
Two paths up the alephs. On the top row, $\omega$ steps $\aleph_0, \aleph_1, \aleph_2, \dots$ reach $\aleph_\omega$, so $\operatorname{cf} \aleph_\omega = \omega$. On the bottom row, the steps pass $\aleph_\omega$ and $\aleph_{\omega+1}$, and $\omega_1$ steps are necessary to reach $\aleph_{\omega_1}$.
:::

Cofinality controls the powers of cardinals. König's theorem says that a sum of cardinals is smaller than a product of larger cardinals. It gives $\kappa < \kappa^{\operatorname{cf} \kappa}$, and so $2^{\aleph_0} \ne \aleph_\omega$. This is almost all that ZFC proves about the size of the continuum: Gödel, Cohen and Easton showed that the other values are consistent. The chapter ends with the powers $\kappa^\lambda$ under the generalized continuum hypothesis, Hausdorff's formula, and the Mathlib statements.

## Goals

After this chapter you can:

- compute the cofinality of an ordinal, and of each ordinal below $\varepsilon_0$ with @alg:cof-ordinal;
- prove that $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$, that each successor cardinal is regular, and that $\operatorname{cf} \aleph_\alpha = \operatorname{cf} \alpha$ for a limit $\alpha$;
- prove König's theorem by a diagonal argument, and compute the diagonal point for a finite family with @alg:cof-konig-finite;
- prove $\kappa < \kappa^{\operatorname{cf} \kappa}$ and $\operatorname{cf} 2^\kappa > \kappa$, and deduce $2^{\aleph_0} \ne \aleph_\omega$;
- state $\mathsf{CH}$, $\mathsf{GCH}$ and Easton's theorem, and say what ZFC proves about $2^\kappa$;
- compute $\kappa^\lambda$ under $\mathsf{GCH}$, and use Hausdorff's formula;
- read the Mathlib statements `Ordinal.cof`, `Cardinal.IsRegular`, `Cardinal.sum_lt_prod` and `Cardinal.lt_power_cof_ord`.

## Prerequisites

You need ordinals, successors and limits from Chapter 3 (@def:wo-ordinal, @def:wo-successor, @def:wo-limit), and the normal form of Chapter 5 (@thm:oar-cantor-normal-form). You need the alephs, the sums, products and powers of cardinals, and the union bound from Chapter 6 (@def:crd-aleph, @def:crd-family-sum, @def:crd-power, @thm:crd-union-bound, @thm:crd-hessenberg). From Section 8.2 on we use the axiom of choice, as in Chapter 7 (@cor:cho-cardinal).
