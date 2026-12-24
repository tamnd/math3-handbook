---
title: Summary
---

- Each $f \in L^1$ is $g + \sum_k b_k$ at the height $\alpha$: $|g| \le 2^n \alpha$, and each $b_k$ has integral $0$ and lives on a dyadic cube $Q_k$. The cubes are disjoint, and their total measure is at most $\frac1\alpha \lVert f \rVert_1$ (@thm:hcz-decomposition).
- An operator with a bound on $L^2$ and a kernel with Hörmander's condition has the weak bound on $L^1$ and bounds on $L^p$ for $1 < p \le 2$. If the transposed kernel satisfies the condition too, the bounds hold for $1 < p < \infty$ (@thm:hcz-weak).
- For a convolution three conditions on $K$ are enough: size, smoothness, and bounded integrals over shells. The truncations have uniform bounds, and they converge if the integrals over shells do (@thm:hcz-main).
- A kernel $\Omega(x / |x|) |x|^{-n}$ needs $\int \Omega \, d\sigma = 0$. Its symbol has a formula (@prop:hcz-symbol). For odd $\Omega \in L^1$ the bound follows from the line (@thm:hcz-rotations).
- The Riesz transforms have the symbols $-i \xi_j / |\xi|$. So $\lVert \partial_i \partial_j u \rVert_p \le \lVert H \rVert_p^2 \lVert \Delta u \rVert_p$ (@cor:hcz-riesz-norm). Up to a constant factor they are the only bounded operators on $L^2(\mathbb{R}^n)$ that commute with translations and dilations and turn with the coordinates under all orthogonal maps (@prop:hcz-riesz-rotation).
- The largest truncation is bounded at a point by maximal functions of $Tf$ and $f$ (@thm:hcz-cotlar). This gives convergence almost everywhere (@cor:hcz-pointwise).
- The weak bound and the bounds on $L^p$ hold for values in Hilbert spaces of finite dimension, with constants that do not depend on the dimensions (@thm:hcz-vector).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $b_k$, $Q_k$ | the bad parts and the stopping cubes | @sec:hcz-decomposition |
| $K(x, y)$ | the kernel of a singular integral | @sec:hcz-weak |
| $T_\varepsilon$, $T_{\varepsilon,R}$ | the truncated integrals | @sec:hcz-main |
| $S^{n-1}$ | the unit sphere | @sec:hcz-homogeneous |
| $R_j$ | the Riesz transforms | @sec:hcz-riesz |
| $T^* f$ | the maximal truncation of $T$ | @sec:hcz-truncations |
