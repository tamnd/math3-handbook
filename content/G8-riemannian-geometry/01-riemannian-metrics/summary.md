---
title: Summary
---

- A Riemannian metric is an extra structure on a manifold. A torus has a flat metric, and no compact surface in $\mathbb{R}^3$ is flat (@sec:rmet-opening).
- Each point has a neighbourhood with an orthonormal frame field, made from any frame by the process of Gram and Schmidt (@prop:rmet-frames).
- A metric $dr^2 + f(r)^2 ds^2$ on a punctured ball extends smoothly to the centre exactly if $f$ extends to a smooth odd function with $f'(0) = 1$ (@prop:rmet-rotational). For $\mathbb{R}^n$, $S^n$ and $\mathbb{H}^n$ the function $f$ is $r$, $\sin r$ and $\sinh r$.
- Let $\pi \colon M \to N$ be a surjective submersion, and let a group of isometries of $M$ act transitively on each fibre. Then $N$ has exactly one metric that makes $\pi$ a Riemannian submersion (@thm:rmet-quotient-metric). The Fubini-Study metric on $\mathbb{C}P^n$ comes from $S^{2n+1}$ in this way (@def:rmet-fubini-study).
- Metrics go up along coverings, and down along covering space actions by isometries (@prop:rmet-covering-metric). This gives metrics on $\mathbb{R}P^n$, on lens spaces and on flat tori.
- Two flat tori are isometric exactly if an orthogonal map takes one lattice to the other (@prop:rmet-flat-tori). In dimension $2$ a reduced basis decides this (@alg:rmet-lattice).
- The hyperboloid, the ball and the half-space are isometric models of hyperbolic space (@prop:rmet-hyperbolic-models).
- $\mathbb{R}^n$, $S^n$ and $\mathbb{H}^n$ are homogeneous and isotropic, and their isometries reach each orthonormal basis of each tangent space (@prop:rmet-models-symmetric).
- Each compact Lie group has a bi-invariant metric, found as a mean over the group (@prop:rmet-biinvariant).
- The Riemannian density integrates functions with compact support, with no orientation (@prop:rmet-density). If all fibres of a Riemannian submersion of compact manifolds have the volume $v$, then $\mathrm{vol}(M) = v \, \mathrm{vol}(N)$ (@prop:rmet-submersion-volume). So $\mathrm{vol}(\mathbb{C}P^n) = \frac{\pi^n}{n!}$ (@ex:rmet-cpn-volume).
- Shortest paths in a grid graph give an upper bound for a distance, up to the error of the midpoint rule. The number of directions decides the excess, not the mesh width (@alg:rmet-length-grid).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B \times_f F$ | the warped product with the metric $g_B + f^2 g_F$ | @sec:rmet-warped |
| $\mathrm{sn}_k$ | the solution of $f'' + kf = 0$ with $f(0) = 0$ and $f'(0) = 1$ | @sec:rmet-warped |
| $\Lambda$ | a lattice in $\mathbb{R}^n$ | @sec:rmet-quotients |
| $\mathbb{H}^n$ | hyperbolic space of dimension $n$ | @sec:rmet-hyperbolic |
| $\langle x, y \rangle_{\mathrm{L}}$ | the Lorentz form of $\mathbb{R}^{n+1}$ | @sec:rmet-hyperbolic |
| $\operatorname{Ad}(h)$ | the derivative at $e$ of $x \mapsto hxh^{-1}$ | @sec:rmet-symmetry |
| $dV_g$ | the Riemannian density, or the volume form if $M$ is oriented | @sec:rmet-volume |
| $\mathrm{vol}(M)$ | the volume of $M$ | @sec:rmet-volume |
