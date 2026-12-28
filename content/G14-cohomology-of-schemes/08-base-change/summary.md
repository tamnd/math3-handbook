---
title: Summary
---

- For a flat family over an affine Noetherian base there is one finite complex $K^\bullet$ of projective modules that computes the cohomology of all fibres and after all base changes (@thm:cohb-complex).
- The numbers $h^i(y)$ can only jump up at special points, and $\chi(y)$ is locally constant (@thm:cohb-semicontinuity).
- If $h^i$ is constant and the base is reduced, then $R^if_\ast\mathcal{F}$ is a vector bundle whose fibres are the groups $H^i$ of the fibres (@thm:cohb-grauert). Over any base, surjectivity of $\varphi^i(y)$ at one point is enough for base change near it (@thm:cohb-base-change).
- A line bundle on $X \times T$ that is trivial on all fibres over $T$ comes from $T$, if $T$ is reduced (@thm:cohb-seesaw). So $\operatorname{Pic}\mathbb{P}(\mathcal{E}) = \mathbb{Z} \times \operatorname{Pic} Y$ (@cor:cohb-projective-bundle-picard).
- First-order deformations are counted by $H^1(\mathcal{O}_X)$ for line bundles (@thm:cohb-deformations), by $H^1(\mathcal{T}_X)$ for smooth schemes (@thm:cohb-kodaira-spencer) and by $H^0(\mathcal{N}_{Z/X})$ for closed subschemes (@prop:cohb-hilbert-tangent). Obstructions of smooth schemes lie in $H^2(\mathcal{T}_X)$.
- The completion of $R^if_\ast\mathcal{F}$ at $y$ is the limit of the cohomology of the thickenings of the fibre, without flatness (@thm:cohb-formal-functions).
- If $f_\ast\mathcal{O}_X = \mathcal{O}_Y$, then all fibres are geometrically connected (@thm:cohb-connected). Each proper morphism is such a morphism followed by a finite one (@thm:cohb-stein).
- A proper morphism with finite fibres is finite (@cor:cohb-finite). A quasi-projective morphism with finite fibres is an open immersion followed by a finite morphism (@thm:cohb-zariski).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h^i(y)$, $h^i(y, \mathcal{F})$ | the dimension of $H^i(X_y, \mathcal{F}_y)$ over $\kappa(y)$ | @sec:cohb-complex |
| $K^\bullet$ | a finite complex that computes the cohomology of all fibres | @sec:cohb-complex |
| $\varphi^i(y)$ | the base change map $R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y)$ | @sec:cohb-base-change |
| $X[\varepsilon]$ | the scheme $X \times_k \operatorname{Spec} k[\varepsilon]$ with $\varepsilon^2 = 0$ | @sec:cohb-deformations |
| $\mathcal{T}_X$ | the tangent sheaf $\mathcal{H}om(\Omega_{X/k}, \mathcal{O}_X)$ | @sec:cohb-deformations |
| $\mathcal{N}_{Z/X}$ | the normal sheaf of $Z$ in $X$ | @sec:cohb-deformations |
| $X_m$, $\mathcal{F}_m$ | the thickening of a fibre given by $I^m$, and the restriction of $\mathcal{F}$ | @sec:cohb-formal-functions |
