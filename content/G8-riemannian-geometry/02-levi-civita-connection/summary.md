---
title: Summary
---

- A connection takes $X$ and a section $s$ to $\nabla_X s$. It is linear over functions in $X$, and it satisfies the product rule in $s$ (@def:lcc-connection). The difference of two connections is a tensor, and each bundle has a connection (@prop:lcc-affine).
- In a frame $\nabla_X s_j = \omega^i_j(X) s_i$ and $\nabla s = dy + \omega y$. Under a change of frame $\omega' = a^{-1} da + a^{-1} \omega a$ (@prop:lcc-connection-matrix).
- Along a curve there is one derivative $D_t$ (@thm:lcc-along-curve). The equation $D_t s = 0$ gives linear isomorphisms $P_c$ between the fibres (@thm:lcc-parallel-transport), and they determine $\nabla$ (@prop:lcc-from-transport).
- Around the circle at the angle $\varphi$ from the pole of the unit sphere a vector turns by $2\pi(1 - \cos\varphi)$ (@ex:lcc-latitude).
- Connections pass to sums, duals, tensor products, homomorphisms and pullbacks (@prop:lcc-induced). A connection is metric exactly if transport keeps inner products (@prop:lcc-metric).
- The curvature is a $2$-form with values in $\operatorname{End} E$, and $\Omega = d\omega + \omega \wedge \omega$ (@thm:lcc-structure). It vanishes exactly if there are parallel frames near each point (@thm:lcc-flat).
- The curvature is the vertical part of brackets of horizontal lifts, up to the sign (@prop:lcc-horizontal). Flat bundles correspond to homomorphisms $\pi_1(M, p) \to \mathrm{GL}(r)$ up to conjugation (@thm:lcc-flat-bundles). The form $\operatorname{tr} \Omega$ is closed, and its class depends only on the bundle (@prop:lcc-bianchi).
- A Riemannian manifold has exactly one metric connection with no torsion (@thm:lcc-levi-civita). The formulas @eq:lcc-koszul and @eq:lcc-christoffel compute it. On a submanifold it is the tangential part (@prop:lcc-submanifold).
- In an orthonormal frame $d\theta^i = -\omega^i_j \wedge \theta^j$ with skew $\omega$ determines it (@thm:lcc-cartan-first). For a bi-invariant metric $\nabla_X Y = \frac{1}{2} [X, Y]$ (@prop:lcc-biinvariant).
- $\operatorname{Hess} f$ is the derivative of the gradient (@def:lcc-hessian). The divergence is the trace of $\nabla X$, and its integral over a compact manifold is $0$ (@prop:lcc-divergence). $X$ is a Killing field exactly if $\nabla X$ is skew (@prop:lcc-killing).
- A program finds the symbols with dual numbers (@alg:lcc-christoffel) and carries vectors with an error of the order $h^4$ (@alg:lcc-transport).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\nabla_X s$ | the covariant derivative of the section $s$ along $X$ | @sec:lcc-connections |
| $\omega^i_j$ | the connection forms in a frame, with $\nabla_X s_j = \omega^i_j(X) s_i$ | @sec:lcc-connections |
| $\Gamma^k_{ij}$ | the Christoffel symbols, with $\nabla_{\partial_i} \partial_j = \Gamma^k_{ij} \partial_k$ | @sec:lcc-connections |
| $D_t$ | the covariant derivative along a curve | @sec:lcc-curves |
| $P_c$ | the parallel transport along the curve $c$ | @sec:lcc-curves |
| $R(X, Y)$ | the curvature $\nabla_X \nabla_Y - \nabla_Y \nabla_X - \nabla_{[X, Y]}$ | @sec:lcc-curvature |
| $\Omega^i_j$ | the curvature forms in a frame | @sec:lcc-curvature |
| $\operatorname{Hol}_p(\nabla)$ | the holonomy group at $p$ | @sec:lcc-holonomy |
| $T(X, Y)$ | the torsion $\nabla_X Y - \nabla_Y X - [X, Y]$ | @sec:lcc-levi-civita |
| $\operatorname{Hess} f$ | the Hessian of $f$ | @sec:lcc-frames |
