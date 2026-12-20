---
title: Summary
---

- An orientation of a manifold is a continuous choice of an orientation of each tangent space (@def:stk-orientation). An oriented atlas has transitions with positive Jacobian determinants (@def:stk-oriented-atlas). The spheres and the tori are orientable, but the open Möbius band is not (@prop:stk-mobius), and $\mathbb{R}P^n$ is orientable exactly when $n$ is odd (@prop:stk-projective).
- A manifold is orientable if and only if it has a volume form, an $n$-form that is never $0$ (@thm:stk-volume-form-orientable). Each manifold has an orientation double cover $\widetilde{M}$, which is orientable (@prop:stk-double-cover). For $\mathbb{R}P^2$ it is $S^2$. The boundary of an oriented manifold gets the orientation with the outward vector first (@def:stk-boundary-orientation).
- A hypersurface with a continuous unit normal is orientable, and so is each regular level set (@prop:stk-level-set-orientable). Each compact hypersurface of $\mathbb{R}^n$ is orientable (@thm:stk-compact-hypersurface), so $\mathbb{R}P^2$ and the Klein bottle are not hypersurfaces of $\mathbb{R}^3$. The count $W(x)$ of @eq:stk-winding proves the Jordan-Brouwer separation theorem (@thm:stk-jordan-brouwer).
- The integral of an $n$-form with compact support over an oriented $n$-manifold is a sum of chart integrals with a partition of unity (@def:stk-integral). It does not depend on the choices, and it changes sign with the orientation (@thm:stk-integral-well-defined). One chart that misses a set of measure zero is enough (@lem:stk-null-sets). The sphere has the area $4\pi$, and the torus $4\pi^2 Rr$.
- Stokes's theorem: $\int_M d\omega = \int_{\partial M} \omega$ for an $(n-1)$-form with compact support on an oriented manifold with boundary (@thm:stk-stokes). An exact form has the integral $0$ over a compact manifold without boundary (@prop:stk-exact-zero), and a compact manifold has no smooth retraction onto its boundary (@prop:stk-no-retraction).
- In $\mathbb{R}^2$ and $\mathbb{R}^3$, Stokes's theorem gives the theorem of Green, the divergence theorem and the classical theorem of Stokes (@prop:stk-green, @prop:stk-gauss, @prop:stk-classical-stokes).
- An oriented Riemannian manifold has the volume form $dV_g$ of @eq:stk-volume-chart. The divergence of a vector field is defined by $\mathcal{L}_X dV_g = (\operatorname{div} X) \, dV_g$ (@def:stk-divergence), and the divergence theorem holds (@thm:stk-divergence), with Green's identities (@prop:stk-green-identities). The group $SO(3)$ has the volume $16\sqrt{2}\pi^2$ for its bi-invariant metric.
- On a surface, the connection form of a frame has $d\theta = -K \, dA$ (@eq:stk-connection-curvature). With Stokes's theorem this gives the local Gauss-Bonnet theorem of G3.
- By computer, integrals of forms are sums of chart integrals with Gauss-Legendre rules (@alg:stk-integrate), and both sides of Stokes's theorem can be compared (@alg:stk-stokes-check).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\widetilde{M}$ | the orientation double cover of a manifold $M$ | @sec:stk-volume-forms |
| $\int_M \omega$ | the integral of an $n$-form with compact support over an oriented $n$-manifold | @sec:stk-integration |
| $dV_g$ | the Riemannian volume form of an oriented Riemannian manifold | @sec:stk-riemannian |
| $\operatorname{div} X$ | the divergence of a vector field on a Riemannian manifold | @sec:stk-riemannian |
