---
title: Summary
---

- The ordered, the alternating and the full Čech complex have the same cohomology (@prop:cech-alternating), and a finer cover gives a map that does not depend on choices (@prop:cech-refinement).
- The comparison map $\kappa^i$ goes from $\check{H}^i(\mathfrak{U}, \mathcal{F})$ to $H^i(X, \mathcal{F})$. If the lower cohomology of all intersections is $0$, its image is the set of classes that vanish on the pieces (@lem:cech-low).
- A quasi-coherent sheaf on an affine scheme has no higher cohomology, over every ring (@thm:cech-affine). So a cover with affine intersections computes $H^i(X, \mathcal{F})$ (@thm:cech-compare), and $r$ such pieces give $H^i = 0$ for $i \geq r$ (@cor:cech-bound).
- On a quasi-compact and quasi-separated scheme cohomology commutes with localization and filtered colimits (@prop:cech-localize).
- A quasi-compact scheme is affine exactly when $H^1(X, \mathcal{I}) = 0$ for all quasi-coherent sheaves of ideals (@thm:cech-serre-criterion).
- The sheaves $R^if_\ast\mathcal{F}$ are quasi-coherent (@thm:cech-direct-image), and an affine morphism keeps cohomology (@cor:cech-affine-morphism).
- Cohomology commutes with flat base change (@thm:cech-flat-base-change). A base change to a fibre can produce new sections (@ex:cech-not-flat).
- The cup product is $c_{i_0 \dots i_p} \otimes c'_{i_p \dots i_{p+q}}$ on cochains (@prop:cech-cup). Over a field it gives the cohomology of a product (@thm:cech-kunneth).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\check{C}^p(\mathfrak{U}, \mathcal{G})$, $\check{H}^p(\mathfrak{U}, \mathcal{G})$ | ordered Čech cochains and Čech cohomology of the cover $\mathfrak{U}$ | @sec:cech-complex |
| $\check{C}_{\mathrm{full}}^p(\mathfrak{U}, \mathcal{G})$ | cochains on all sequences of indices | @sec:cech-complex |
| $\check{C}_{\mathrm{alt}}^p(\mathfrak{U}, \mathcal{G})$ | alternating cochains | @sec:cech-complex |
| $\check{\mathcal{C}}^p(\mathfrak{U}, \mathcal{F})$ | the terms of the Čech resolution | @sec:cech-complex |
| $\kappa^i$ | the comparison map $\check{H}^i(\mathfrak{U}, \mathcal{F}) \to H^i(X, \mathcal{F})$ | @sec:cech-complex |
| $\alpha \cup \beta$ | the cup product of classes of sheaf cohomology | @sec:cech-products |
| $\mathcal{F} \boxtimes \mathcal{G}$ | $\mathrm{pr}_1^\ast\mathcal{F} \otimes \mathrm{pr}_2^\ast\mathcal{G}$ on $X \times_k Y$ | @sec:cech-products |
