---
title: Summary
---

- Separation of variables finds the solutions that are products and then adds them (@def:psv-separation). For a rod the sum is a solution for all continuous data that vanish at the ends (@thm:psv-rod). For a string it is of class $C^2$ if the data are smooth and meet the corner conditions (@prop:psv-string).
- On a box the products of sines and cosines are complete (@prop:psv-rectangle). On a disc the products of $J_m(j_{m,k} r)$ with $\cos m\theta$ and $\sin m\theta$ are complete, with the eigenvalues $j_{m,k}^2$ (@thm:psv-disc).
- The harmonic polynomials of degree $l$ on the sphere have the dimension $2l + 1$ and the eigenvalue $l(l+1)$ (@prop:psv-dimension), and they are complete (@thm:psv-spherical-harmonics). The Poisson integral on the ball is $\sum r^l Y_l$ (@prop:psv-laplace-series).
- On every bounded open set there is a complete orthonormal system of eigenfunctions in the energy space. They are smooth inside, and $\lambda_k \to \infty$ (@thm:psv-eigenfunctions). On a connected set $\lambda_1$ is simple and $\varphi_1$ has no zero (@prop:psv-first).
- The series $\sum c_k e^{-\lambda_k t} \varphi_k$ solves the heat equation for all data in $L^2(U)$, is smooth for $t > 0$, and decays like $e^{-\lambda_1 t}$ (@prop:psv-heat-general).
- The number $\lambda_k$ is a min-max of the Rayleigh quotient (@thm:psv-minmax). So larger sets have smaller eigenvalues (@cor:psv-monotone), and each trial function bounds $\lambda_1$ from above.
- If the boundary is a null set, then $N(\lambda) \lambda^{-n/2} \to \frac{\omega_n |U|}{(2\pi)^n}$ (@thm:psv-weyl).
- The five-point matrix with inverse iteration computes $\lambda_1$ (@alg:psv-inverse-iteration). A corner that points inward or a curved boundary makes the error larger.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $J_m$ | the Bessel function of the integer order $m$ | @sec:psv-disc |
| $j_{m,k}$ | the positive zero number $k$ of the Bessel function $J_m$ | @sec:psv-disc |
| $\mathcal{H}_l$ | the harmonic homogeneous polynomials of degree $l$ on $\mathbb{R}^3$ | @sec:psv-sphere |
| $P_l$ | the Legendre polynomial of degree $l$ | @sec:psv-sphere |
| $Y_l$ | the part of degree $l$ of a function on the sphere | @sec:psv-sphere |
| $V(U)$ | the energy space of the open set $U$ | @sec:psv-general |
| $D(u, v)$ | the integral of the product of the gradients of $u$ and $v$ | @sec:psv-general |
| $\lambda_k$ | the Dirichlet eigenvalue number $k$, in increasing order with repetition | @sec:psv-general |
| $\varphi_k$ | the eigenfunction for the Dirichlet eigenvalue number $k$, with norm 1 | @sec:psv-general |
| $e^{t\Delta}$ | the map from the start to the solution of the heat equation at the time $t$ | @sec:psv-evolution |
| $N(\lambda)$ | the number of the Dirichlet eigenvalues that are at most $\lambda$ | @sec:psv-minmax |
| $\lambda_1^h$ | the smallest eigenvalue of the five-point matrix with the step $h$ | @sec:psv-computing |
