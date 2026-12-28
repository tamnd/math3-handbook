---
title: Notes
---

## History

The Picard number $\rho$ is the rank of the group of all curves on a surface modulo algebraic equivalence. In Kleiman's account Picard found the number $\rho$ in 1901 from his integrals. In 1905 Severi proved, in effect, that it is the rank of this group. Néron proved the result in every characteristic in 1952 [@kleiman2005]. The papers are [@severi1906] and [@neron1952].

Hodge proved the index theorem in 1937 by analytic methods [@hodge1937]. Weil's proof of the Riemann hypothesis for curves used correspondences and appeared in full in 1948 [@weil1948b]. Milne tells the later story [@milne2015, Section 1]. In 1958 Mattuck and Tate found a short proof of the inequality of Castelnuovo and Severi with the theorem of Riemann and Roch on the product of two curves [@mattucktate1958]. Grothendieck wanted to see how far their method goes. He found that it gives the index theorem on every surface [@grothendieck1958a]. The proofs in @sec:rrsf-index and @sec:rrsf-weil follow this order of ideas.

Nakai published his criterion for ample sheaves in 1963 [@nakai1963].

## Where it goes

Chapter 13 obtains @thm:rrsf-noether from the theorem of Hirzebruch, Riemann and Roch, which holds in every dimension. For curves of genus $1$ the Weil bound is Hasse's theorem, which belongs to T4. G22 classifies the compact complex surfaces, and exceptional curves and ruled surfaces are the start of that work.

Two questions about surfaces lead to recent work. For a smooth complex projective surface and an ample $L$, when is $K + mL$ globally generated? It is so for all $m \geq 3$, by a theorem of Reider [@openai2026fujita, Section 1]. Fujita's conjecture says that $m \geq n + 1$ is enough in dimension $n$ over the complex numbers. A preprint of September 23, 2026 claims a proof in every dimension, and it is not refereed [@openai2026fujita]. How large can the sum of the multiplicities of a complex plane curve of degree $d$ in $r \geq 10$ points be? For special points it can be large. Nagata's conjecture over the complex numbers says that it is less than $d\sqrt{r}$ if the points avoid a countable union of proper closed sets. A second preprint of the same day claims a proof, and it is not refereed [@openai2026nagata].

Mathlib [@mathlib2026] has quadratic forms and their signature. In the version of November 2026 we did not find intersection numbers on a surface, blow-ups of schemes, the canonical sheaf of a scheme or the Weil bound there.

## Other books

Hartshorne [@hartshorne1977] treats surfaces in his fifth chapter. Beauville [@beauville1996] treats complex surfaces and their classification. The Stacks project [@stacksproject2026] proves the contraction of exceptional curves in its chapter on the resolution of surfaces, in a form for regular schemes of dimension $2$.
