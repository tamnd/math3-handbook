---
title: Summary
---

- A point process on a Polish space is a random counting measure (@def:ppp-point-process). The joint laws of its counts, or its Laplace functional, fix its law (@prop:ppp-law).
- Each σ-finite measure $\Lambda$ is the intensity of a Poisson point process with one law (@thm:ppp-existence). Given the number of points in $B$, they are independent with the law $\Lambda(\cdot \cap B)/\Lambda(B)$ (@prop:ppp-conditional).
- Restriction, superposition, mapping, thinning and marking keep the Poisson property and change the intensity (@prop:ppp-restriction, @thm:ppp-mapping, @prop:ppp-thinning, @thm:ppp-marking).
- A sum of $f$ over the points has the mean $\int f \, d\Lambda$ and the variance $\int f^2 \, d\Lambda$ (@thm:ppp-campbell).
- A rate $\lambda(t)$ is a change of time (@prop:ppp-time-change). The likelihood @eq:ppp-likelihood fits it to data.
- Compound Poisson processes are Lévy processes (@prop:ppp-compound, @def:ppp-levy). With exponential claims a martingale gives the ruin probability @eq:ppp-ruin.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N$, $N(A)$ | a point process, and its count in $A$ | @sec:ppp-point-processes |
| $\kappa$, $X_i$ | the number of points, and the points | @sec:ppp-point-processes |
| $\Lambda$ | the intensity measure | @sec:ppp-point-processes |
| $L_N(f)$ | the Laplace functional | @sec:ppp-point-processes |
| $K$, $M$ | the kernel and the space of the marks | @sec:ppp-campbell |
| $\hat N$, $\hat\Lambda$ | the marked process and its intensity | @sec:ppp-campbell |
| $h$, $I(t)$ | the pulse and the current of shot noise | @sec:ppp-campbell |
| $\lambda(t)$, $m(t)$ | a rate function and its integral | @sec:ppp-nonhomogeneous |
| $\rho$, $\nu$ | the jump law, and the Lévy measure | @sec:ppp-levy |
| $\psi(u)$ | the exponent of a Lévy process | @sec:ppp-levy |
| $U_t$, $R$ | the surplus, and the rate of the ruin bound | @sec:ppp-levy |
