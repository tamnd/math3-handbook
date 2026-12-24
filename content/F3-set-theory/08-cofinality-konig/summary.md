---
title: Summary
---

- A subset of an ordinal $\alpha$ is cofinal when no element of $\alpha$ lies above all of it (@def:cof-cofinal). The cofinality $\operatorname{cf} \alpha$ is the least order type of a cofinal subset (@def:cof-cofinality). It is a cardinal, and $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$ (@prop:cof-cof-cof).
- Below $\varepsilon_0$, the cofinality is $0$, $1$ or $\omega$, and @alg:cof-ordinal computes it with a cofinal sequence from the normal form.
- An infinite cardinal is regular if it is its own cofinality, and singular otherwise (@def:cof-regular, @def:cof-singular). With choice, each successor cardinal is regular (@thm:cof-successor-regular). For a limit $\alpha$, $\operatorname{cf} \aleph_\alpha = \operatorname{cf} \alpha$, so $\aleph_\omega$ is singular (@prop:cof-aleph-omega).
- König's theorem: if $\kappa_i < \lambda_i$ for each $i$, then $\sum_i \kappa_i < \prod_i \lambda_i$ (@thm:cof-konig). The proof is a diagonal argument, and @alg:cof-konig-finite computes the diagonal point for a finite family. Cantor's theorem is a special case (@prop:cof-cantor-special).
- For each infinite $\kappa$, $\kappa < \kappa^{\operatorname{cf} \kappa}$ (@thm:cof-power-cof), and $\operatorname{cf} 2^\kappa > \kappa$ (@cor:cof-cof-power). So $2^{\aleph_0} \ne \aleph_\omega$ (@cor:cof-continuum-not-aleph-omega).
- $\mathsf{CH}$ says $2^{\aleph_0} = \aleph_1$, and $\mathsf{GCH}$ says $2^\kappa = \kappa^+$ for each infinite $\kappa$ (@def:cof-ch, @def:cof-gch). ZFC neither proves nor refutes $\mathsf{CH}$, if ZFC is consistent. By Easton's theorem, for regular $\kappa$, $2^\kappa$ can be any nondecreasing function with $\operatorname{cf} 2^\kappa > \kappa$ (@rem:cof-easton).
- A strong limit cardinal is above $2^\lambda$ for each smaller $\lambda$ (@def:cof-strong-limit). Under $\mathsf{GCH}$, $\kappa^\lambda$ is $\kappa$, $\kappa^+$ or $\lambda^+$, as $\operatorname{cf} \kappa$ decides (@prop:cof-gch-powers). Hausdorff's formula $\aleph_{\alpha + 1}^{\aleph_\beta} = \aleph_{\alpha + 1} \cdot \aleph_\alpha^{\aleph_\beta}$ holds in ZFC (@thm:cof-hausdorff).
- In Mathlib, `Ordinal.cof`, `Cardinal.IsRegular`, `isRegular_succ`, `sum_lt_prod` and `lt_power_cof_ord` state the results of this chapter, and $2^{\aleph_0} \ne \aleph_\omega$ takes five lines.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{cf} \alpha$ | the cofinality of $\alpha$ | @sec:cof-cofinality |
| $\mathsf{CH}$ | the continuum hypothesis | @sec:cof-continuum |
| $\mathsf{GCH}$ | the generalized continuum hypothesis | @sec:cof-continuum |
