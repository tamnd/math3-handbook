---
title: Summary
---

- A complex has $d^2 = 0$, and its differential raises the degree. A chain complex is read by $C^i = C_{-i}$. The cohomology is $H^i = Z^i/B^i$ (@def:chcx-cohomology), and kernels and exactness of complexes are taken in each degree (@prop:chcx-abelian).
- In any abelian category a morphism is epi exactly when every morphism to its target lifts after a cover (@prop:chcx-covers). With this rule a chase with elements proves the five lemma, the snake lemma and the three by three lemma (@thm:chcx-five, @thm:chcx-snake, @lem:chcx-three-by-three).
- A homotopy is a family $s$ with $f - g = ds + sd$ (@def:chcx-homotopy). Homotopic morphisms agree on cohomology, and every additive functor keeps homotopies (@prop:chcx-additive-homotopy).
- A quasi-isomorphism is an isomorphism on cohomology. Exact functors keep it. The complex $\mathbb{Z}/4$ with all maps $2$ is acyclic and not contractible (@prop:chcx-not-contractible).
- The shift has $C[1]^i = C^{i+1}$ and $d_{C[1]} = -d_C$. The truncations $\tau^{\le n}$ and $\tau^{\ge n}$ keep the cohomology on one side of $n$ (@prop:chcx-truncation).
- The cohomology of the Hom complex is the group of homotopy classes $A \to B[n]$ (@thm:chcx-hom-cohomology). The tensor product and the Hom complex are adjoint, and the form of A6 has a sign (@thm:chcx-adjunction).
- A double complex that is $0$ to the left of one column and below one row, with exact rows, has an acyclic total complex (@thm:chcx-acyclic-rows). So a morphism that is a quasi-isomorphism on rows is one on total complexes (@cor:chcx-rows-qis).
- The table in @sec:chcx-signs has the signs of the book.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{Ch}(\mathcal{A})$ | the category of the complexes in an abelian category | @sec:chcx-complexes |
| $\mathsf{K}(\mathcal{A})$ | the homotopy category of the complexes in an abelian category | @sec:chcx-homotopy |
| $Z^i(C)$, $B^i(C)$, $H^i(C)$ | cocycles, coboundaries, cohomology | @sec:chcx-complexes |
| $C[n]$ | the shift by $n$ | @sec:chcx-shift |
| $\tau^{\le n}C$, $\tau^{\ge n}C$ | the truncations at $n$ | @sec:chcx-shift |
| $\sigma^{\le n}C$, $\sigma^{\ge n}C$ | the brutal truncations | @sec:chcx-shift |
| $\operatorname{Hom}^\bullet(A, B)$ | the Hom complex | @sec:chcx-hom-tensor |
| $\operatorname{Tot}(C)$, $\operatorname{Tot}^{\oplus}(C)$, $\operatorname{Tot}^{\Pi}(C)$ | the total complex, with sums and with products | @sec:chcx-double |
