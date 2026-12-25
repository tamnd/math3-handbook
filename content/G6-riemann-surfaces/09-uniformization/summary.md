---
title: Summary
---

- The models $\mathbb{P}^1$, $\mathbb{C}$ and $\mathbb{D}$ are simply connected and not biholomorphic to each other. Every automorphism of $\mathbb{P}^1$ has a fixed point, and the automorphisms of $\mathbb{C}$ without one are translations (@prop:unfm-models).
- A subharmonic function lies below the harmonic function with the same values on the boundary of a disc. It is enough to test the mean value inequality on small circles. Subharmonic functions satisfy a maximum principle, and maxima and Poisson modifications of them are subharmonic (@def:unfm-subharmonic, @prop:unfm-maximum, @prop:unfm-max-subharmonic, @prop:unfm-poisson-modification).
- The envelope of a Perron family is harmonic or $\infty$ everywhere (@def:unfm-perron-family, @thm:unfm-perron). This gives the potential of a disc in a domain with a good boundary (@lem:unfm-domains, @lem:unfm-potential). On a grid the method is a convergent iteration (@alg:unfm-discrete-perron).
- $X$ has a Green's function if and only if it does not have small cutoffs. On a surface with small cutoffs bounded holomorphic functions are constant. Compact surfaces, also without finitely many points, have small cutoffs (@def:unfm-green, @prop:unfm-green-disc, @prop:unfm-compact-no-green, @lem:unfm-liouville, @thm:unfm-green).
- Each simply connected Riemann surface is biholomorphic to exactly one of $\mathbb{P}^1$, $\mathbb{C}$ and $\mathbb{D}$. The map comes from Green's functions if they exist, and from dipole functions otherwise (@thm:unfm-uniformization, @prop:unfm-dipole).
- Each Riemann surface is $M/\Gamma$ with a model $M$ and $\Gamma \cong \pi_1(X)$. The model is $\mathbb{D}$, except for $\mathbb{P}^1$, $\mathbb{C}$, $\mathbb{C} \setminus \{ 0 \}$ and the tori (@lem:unfm-cover, @thm:unfm-quotients, @def:unfm-hyperbolic-surface, @prop:unfm-list).
- The curvature of $\lambda \, |dz|$ is $- \Delta \log \lambda / \lambda^2$. The disc and the half-plane have a metric with $K = -1$ that all automorphisms keep and no holomorphic map $\mathbb{D} \to \mathbb{D}$ increases (@def:unfm-conformal-metric, @def:unfm-curvature, @prop:unfm-hyperbolic-metric, @prop:unfm-area, @alg:unfm-hyperbolic-distance). Each Riemann surface has a conformal metric with constant curvature $1$, $0$ or $-1$ (@thm:unfm-curvature-metric).
- An entire function that omits two values is constant (@thm:unfm-picard).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H$ | the upper half-plane | @sec:unfm-models |
| $u_B$ | the Poisson modification of $u$ in the closed coordinate disc $B$ | @sec:unfm-subharmonic |
| $\omega_\Omega$ | the potential of a disc $D$ in $\Omega$, with the value $1$ on $\partial D$ and $0$ on $\partial \Omega$ | @sec:unfm-perron |
| $G_p$ | Green's function with the pole $p$ | @sec:unfm-green |
| $\mathcal{F}_p$ | the Perron family whose envelope is $G_p$ | @sec:unfm-green |
| $f_p$ | the map of a simply connected surface with $f_p(p) = 0$ or a simple pole at $p$ | @sec:unfm-theorem |
| $m_{\mathbb{D}}$ | the hyperbolic metric of the disc | @sec:unfm-metrics |
