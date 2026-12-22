---
title: Summary
---

- A symmetric operator $-\operatorname{div}(A \nabla u) + cu = \lambda \rho u$ with bounded measurable coefficients has a complete system of eigenfunctions, and $\lambda_k \to \infty$ (@thm:eei-spectrum). The min-max formula compares two problems: more stiffness or a smaller domain gives higher tones, more mass gives lower ones (@cor:eei-monotone).
- With smooth data and a smooth boundary the eigenfunctions are smooth on $\bar U$ (@prop:eei-regularity).
- The Neumann eigenvalues start with $\mu_1 = 0$, and $\mu_2^{-1/2}$ is the best constant in the Poincaré-Wirtinger inequality (@prop:eei-neumann). They are not monotone in the domain (@ex:eei-rectangles).
- An operator with a drift has a real eigenvalue $\lambda_1$ with a positive eigenfunction. It is simple, and all other eigenvalues have a larger real part (@thm:eei-principal). The maximum principle holds if and only if $\lambda_1 > 0$ (@thm:eei-maximum). Each positive function $w$ gives the lower bound $\inf \frac{Lw}{w} \le \lambda_1$ (@cor:eei-min-max).
- An eigenfunction of $-\Delta$ for $\lambda_k$ has at most $k$ nodal domains (@thm:eei-courant).
- When the boundary moves with the speed $V$, a simple eigenvalue changes at the rate $-\int_{\partial U} (\partial_\nu \varphi)^2 \, V \cdot \nu \, dS$ (@prop:eei-hadamard). Among the domains of a fixed area the disc has the smallest $\lambda_1$ (stated in @eq:eei-faber-krahn).
- For $2 < p < 2^*$ the equation $-\Delta u = |u|^{p-2} u$ has a positive solution of least energy (@thm:eei-ground-state). For $p \ge 2^*$ a star-shaped domain has no positive solution (@thm:eei-pohozaev).
- A solution of $-\Delta u = f(u)$ is stable if the energy has a second derivative $\ge 0$ in every direction (@def:eei-stable). A positive solution $v$ of $-\Delta v \ge f'(u) v$ proves it (@prop:eei-positive-stable).
- In the plane each bounded solution of $-\Delta u = u - u^3$ with $\partial_y u > 0$ is the profile $\tanh \frac{s}{\sqrt2}$ in one direction (@thm:eei-de-giorgi-plane).
- Inverse iteration gives upper and lower bounds for $\lambda_1$ of a matrix in each step, without symmetry (@alg:eei-principal). A search through a grid counts nodal domains (@alg:eei-nodal).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\rho$ | the density of a membrane, a function between two positive bounds | @sec:eei-opening |
| $a(u, v)$ | the bilinear form of an elliptic operator, as a(u, v) | @sec:eei-symmetric |
| $\langle u, v \rangle_\rho$ | the integral of the product of two functions with the density rho | @sec:eei-symmetric |
| $\lambda_k$ | the eigenvalue number k of a symmetric elliptic operator, in increasing order with repetition, as \lambda_k | @sec:eei-symmetric |
| $\varphi_k$ | an eigenfunction for the eigenvalue number k, as \varphi_k | @sec:eei-symmetric |
| $\mu_k$ | the Neumann eigenvalue number k, in increasing order with repetition, as \mu_k | @sec:eei-neumann |
| $\psi_k$ | an eigenfunction for the Neumann eigenvalue number k, as \psi_k | @sec:eei-neumann |
| $\lambda_1(L)$ | the principal eigenvalue of an elliptic operator L, as \lambda_1(L) | @sec:eei-principal |
| $\Phi_t$ | the map that moves each point x to x + tV(x) | @sec:eei-shape |
| $U_t$ | the image of the domain U under the map that moves each point x to x + tV(x) | @sec:eei-shape |
| $2^*$ | the Sobolev exponent 2n/(n - 2) of the exponent 2, infinite for n at most 2 | @sec:eei-ground-state |
| $J(w)$ | the energy whose critical points are the solutions of the equation with the power p - 1, as J(w) | @sec:eei-ground-state |
| $E(u)$ | the energy of the Allen-Cahn equation, as E(u) | @sec:eei-stable |
