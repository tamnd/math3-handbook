---
title: Summary
---

- The rank of a smooth map $F$ at $p$ is the rank of $dF_p$ (@def:sie-rank). An immersion has an injective differential at each point, and a submersion a surjective one (@def:sie-immersion, @def:sie-submersion). The rank can only go up near a point (@prop:sie-rank-semicontinuous). The height on the upright torus drops rank at four points, and the figure eight $(\sin 2t, \sin t)$ is an injective immersion.
- The rank theorem: a map of constant rank $r$ is $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^r, 0, \dots, 0)$ in suitable charts (@thm:sie-rank-theorem). The proof uses the inverse function theorem twice. Immersions are locally inclusions and submersions are locally projections (@cor:sie-local-forms).
- A smooth embedding is an immersion that is a homeomorphism onto its image (@def:sie-smooth-embedding). The figure eight on an open interval and the dense line of irrational slope on the torus are injective immersions that are not embeddings (@prop:sie-figure-eight, @prop:sie-dense-line). A proper injective immersion, for example one of a compact manifold, is an embedding (@thm:sie-proper-embedding).
- An embedded submanifold is a subset with the subspace topology and a smooth structure that makes the inclusion an embedding (@def:sie-embedded-submanifold). A subset is an embedded submanifold exactly when it has slice charts, and then its structure is unique (@thm:sie-slice-chart). Graphs of smooth maps and images of embeddings are examples (@prop:sie-graph). The tangent space $T_pS$ is a subspace of $T_pM$, the velocities of curves in $S$ (@prop:sie-tangent-subspace).
- A critical point of $F$ is a point where $dF_p$ is not onto, and a regular value is a value whose level set has no critical point (@def:sie-critical-point, @def:sie-regular-value). A regular level set $F^{-1}(c)$ is a closed embedded submanifold of dimension $m - n$, with $T_pS = \ker dF_p$ (@thm:sie-regular-level-set). The cone $x^2 + y^2 = z^2$ at the critical value $0$ is not a submanifold.
- The spheres, $O(n)$ of dimension $n(n-1)/2$ with $T_I O(n)$ the skew matrices, $SO(n)$, $SL(n, \mathbb{R})$ of dimension $n^2 - 1$ and $O(2, 1)$ of dimension $3$ are regular level sets (@prop:sie-orthogonal-group, @prop:sie-lorentz). The Cayley charts of $SO(3)$ give the same structure (@prop:sie-so3).
- A smooth map is a submersion exactly when it has local sections through each point (@thm:sie-submersion-sections). Submersions are open maps (@prop:sie-open-map), and a map out of the target of a surjective submersion is smooth when its composite with the submersion is (@cor:sie-characteristic).
- The Hopf map $H(z_1, z_2) = (2 z_1 \bar{z}_2, |z_1|^2 - |z_2|^2)$ is a submersion of $S^3$ onto $S^2$ whose fibres are the circles $\lambda z$ (@prop:sie-hopf-map). In the stereographic picture any two fibres are linked circles.
- An immersed submanifold has a topology and a smooth structure that make the inclusion an immersion (@def:sie-immersed-submanifold). The figure eight has two such structures. A smooth map into $M$ with values in $S$ is smooth into $S$ when it is continuous into $S$, and always when $S$ is embedded (@thm:sie-immersed-smooth).
- The regular surfaces of G3 are the embedded submanifolds of dimension $2$ of $\mathbb{R}^3$, and the graph and level set theorems of G3 are cases of this chapter (@sec:sie-link-g3).
- By computer, the rank of a Jacobian matrix is the number of its singular values above a tolerance (@alg:sie-rank). The differential of the Hopf map has the singular values $2$, $2$ and $0$ at each point (@alg:sie-hopf).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{rank}_{p} F$ | the rank of a smooth map $F$ at a point $p$, the rank of its differential $dF_p$ | @sec:sie-rank |
