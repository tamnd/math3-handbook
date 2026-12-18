---
title: Summary
---

- A covector field assigns a covector $\omega_p \in T_p^*M$ to each point (@def:tlie-covector-field). The differential $df$ is one, and a differential passes the test @eq:tlie-closed. A smooth map pulls covector fields back, and line integrals of covector fields obey the rules of @def:tlie-line-integral. The angle form on $\mathbb{R}^2 \setminus \{0\}$ passes the test and is still not a differential (@prop:tlie-angle-form).
- Covariant $k$-tensors on $T_pM$ form the tensor bundle $T^kT^*M$, with the change of components @eq:tlie-change-of-components. A tensor field is a section of it (@def:tlie-tensor-field), and smooth maps pull tensor fields back.
- A Riemannian metric is a smooth symmetric tensor field of order $2$ that is positive definite at each point (@def:tlie-riemannian-metric). An immersion pulls a metric back to a metric (@prop:tlie-induced-metric). The round metric of $S^2$ is $4(du^2 + dv^2)/(1 + u^2 + v^2)^2$ in the stereographic chart (@prop:tlie-round-metric). The torus carries the flat metric and the metric of the torus of revolution.
- Every manifold has a Riemannian metric, glued from local metrics by a partition of unity (@thm:tlie-metric-exists).
- A metric gives lengths of curves (@def:tlie-length) and the Riemannian distance (@def:tlie-riemannian-distance). The distance is a metric that gives the topology of the manifold (@thm:tlie-distance-metrizes). On the round $S^2$ it is the angle $\arccos(p \cdot q)$.
- An isometry keeps the metric (@def:tlie-isometry). The orthogonal maps are isometries of $S^2$.
- The musical isomorphisms lower and raise with a metric. The gradient $\operatorname{grad} f = (df)^\sharp$ has the components @eq:tlie-gradient-coordinates (@def:tlie-gradient). On a submanifold of $\mathbb{R}^N$ it is the projection of the Euclidean gradient (@prop:tlie-gradient-height). The height of the upright torus has a gradient with four zeros.
- The Lie derivative $\mathcal{L}_X A$ is the derivative at $t = 0$ of the pullback $\theta_t^* A$ by the flow of $X$ (@def:tlie-lie-derivative). On functions it is $Xf$, and on vector fields it is the bracket $[X, Y]$ (@thm:tlie-lie-bracket).
- The product rule and the formula @eq:tlie-lie-formula compute Lie derivatives without the flow (@prop:tlie-product-rule), and $\mathcal{L}_X df = d(Xf)$ (@prop:tlie-lie-d). A tensor field is invariant under a flow exactly when its Lie derivative is $0$ (@thm:tlie-invariance).
- A Killing field is a field with $\mathcal{L}_X g = 0$ (@def:tlie-killing), and the Killing fields form a Lie algebra. On $\mathbb{R}^n$ they are the fields $A\mathbf{x} + \mathbf{b}$ with $A$ antisymmetric (@prop:tlie-killing-plane). On the round $S^2$ they are the rotation fields $V_{\mathbf{a}}$ (@thm:tlie-killing-sphere). The flat torus has two independent Killing fields and the torus of revolution has one (@ex:tlie-killing-tori).
- The first fundamental form of G3 is the induced metric of a surface, and the Theorema Egregium makes the Gauss curvature a function of the metric (@sec:tlie-link-g3).
- By computer, lengths of curves come from Simpson's rule (@alg:tlie-length), and the Lie derivative of a metric from the formula or from the flow (@alg:tlie-lie-derivative).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathfrak{X}^*(M)$ | the vector space of the smooth covector fields on a manifold $M$ | @sec:tlie-covectors |
| $T^k(V^*)$ | the vector space of the covariant $k$-tensors on a vector space $V$ | @sec:tlie-tensor-bundles |
| $T^kT^*M$ | the bundle of the covariant $k$-tensors on the tangent spaces of $M$ | @sec:tlie-tensor-bundles |
| $F^*A$ | the pullback of a covariant tensor field $A$ by a smooth map $F$ | @sec:tlie-tensor-bundles |
| $\langle v, w \rangle_g$ | the inner product of a Riemannian metric $g$ on a tangent space | @sec:tlie-metrics |
| $\lvert v \rvert_g$ | the length of a tangent vector in the metric $g$ | @sec:tlie-metrics |
| $L_g(\gamma)$ | the length of a piecewise smooth curve $\gamma$ in the metric $g$ | @sec:tlie-metrics |
| $d_g(p, q)$ | the Riemannian distance of the metric $g$ | @sec:tlie-metrics |
| $v^\flat$ | the covector $g(v, \cdot)$ obtained by lowering $v$ | @sec:tlie-gradient |
| $\omega^\sharp$ | the tangent vector obtained by raising the covector $\omega$ | @sec:tlie-gradient |
| $\operatorname{grad} f$ | the gradient of $f$ on a Riemannian manifold | @sec:tlie-gradient |
| $\theta_t^*$ | the pullback of tensor fields by the flow of a vector field | @sec:tlie-lie-derivative |
| $\mathcal{L}_X$ | the Lie derivative along the vector field $X$ | @sec:tlie-lie-derivative |
