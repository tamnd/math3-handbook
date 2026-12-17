---
title: Summary
---

- A map $F \colon M \to N$ between smooth manifolds is smooth when its local representatives $\psi \circ F \circ \varphi^{-1}$ are smooth (@def:tgt-smooth-map). Composites of smooth maps are smooth (@prop:tgt-composition). The height function of $S^2$, the quotient map $S^2 \to \mathbb{R}P^2$ and the map $A \mapsto A\mathbf{e}_3$ of $SO(3)$ are smooth.
- A diffeomorphism of manifolds is a smooth bijection with a smooth inverse (@def:tgt-diffeomorphism). The line with the chart $t \mapsto t^3$ is diffeomorphic to $\mathbb{R}$, by the map $t \mapsto t^3$ and not by the identity (@prop:tgt-cube-root).
- For a surface in $\mathbb{R}^3$, a tangent vector acts on functions as a directional derivative, which obeys the product rule. A derivation at $p$ is a linear map $C^\infty(M) \to \mathbb{R}$ with this Leibniz rule, and the tangent space $T_pM$ is the space of the derivations at $p$ (@def:tgt-tangent-space).
- Derivations are local, by bump functions (@prop:tgt-local). Hadamard's lemma writes $f(\mathbf{x}) = f(\mathbf{a}) + \sum_i (x^i - a^i) g_i(\mathbf{x})$ (@prop:tgt-hadamard), and it shows that the partial derivatives at $\mathbf{a}$ are a basis of $T_{\mathbf{a}}\mathbb{R}^n$ (@thm:tgt-basis). So $\dim T_pM = \dim M$.
- The differential $dF_p(v)(f) = v(f \circ F)$ is a linear map $T_pM \to T_{F(p)}N$ (@def:tgt-differential). It obeys the chain rule (@thm:tgt-chain-rule), and its matrix in the coordinate tangent vectors is the Jacobian matrix of the local representative (@prop:tgt-jacobian).
- Under a change of charts, the coordinate tangent vectors and the components of a vector both change through the Jacobian matrix of the transition map (@prop:tgt-change-of-coordinates). The velocity of a curve is the differential of the curve applied to $d/dt$ (@def:tgt-velocity), and each tangent vector is a velocity. For a manifold in $\mathbb{R}^N$, $T_pM$ is the tangent space of N2 (@prop:tgt-level-set).
- The tangent bundle $TM$ is the union of the tangent spaces. Its natural charts make it a smooth manifold of dimension $2n$, with the transition maps $(\mathbf{x}, \mathbf{v}) \mapsto (\tau(\mathbf{x}), D\tau(\mathbf{x})\mathbf{v})$ (@thm:tgt-tangent-bundle). $TS^1$ is the cylinder $S^1 \times \mathbb{R}$.
- A smooth map with an invertible differential at $p$ is a local diffeomorphism near $p$ (@thm:tgt-inverse-function). The quotient map $S^2 \to \mathbb{R}P^2$ is a local diffeomorphism, two to one (@prop:tgt-double-cover). Dimension and boundary points are invariant under diffeomorphisms (@thm:tgt-invariance).
- The cotangent space $T^*_pM$ is the dual of $T_pM$. The differential $df_p$ of a function is a covector, and the $dx^i|_p$ are the dual basis of the $\partial/\partial x^i|_p$ (@prop:tgt-dual-basis). Covector components change by the transpose of the Jacobian matrix. The cotangent bundle $T^*M$ is a manifold of dimension $2n$ (@def:tgt-cotangent-bundle).
- The tangent plane and the differential of G3 are the tangent space and the differential of a regular surface as a $2$-manifold (@sec:tgt-link-g3).
- By computer, a derivation can be estimated by central differences, with an error of order $h^2$, and the differential of a map in charts by its Jacobian matrix (@alg:tgt-derivation, @alg:tgt-pushforward).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C^\infty(M)$ | the algebra of the smooth functions on a manifold $M$ | @sec:tgt-smooth-maps |
| $T_pM$ | the tangent space of a manifold $M$ at a point $p$, the derivations at $p$ | @sec:tgt-derivations |
| $\frac{\partial}{\partial x^i}\Big\vert_p$ | the coordinate tangent vector of a chart $(x^i)$ at $p$ | @sec:tgt-differential |
| $dF_p$ | the differential of a smooth map $F$ at a point $p$, a linear map of tangent spaces | @sec:tgt-differential |
| $TM$ | the tangent bundle of a manifold $M$, the union of its tangent spaces | @sec:tgt-tangent-bundle |
| $T_p^*M$ | the cotangent space of $M$ at $p$, the dual of the tangent space | @sec:tgt-cotangent |
| $df_p$ | the differential of a smooth function $f$ at $p$, a covector | @sec:tgt-cotangent |
| $T^*M$ | the cotangent bundle of a manifold $M$, the union of its cotangent spaces | @sec:tgt-cotangent |
