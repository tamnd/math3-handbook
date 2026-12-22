---
title: Summary
---

- A linear system has coefficients $A_{ij}^{\alpha\beta}$, one matrix for each pair of components. It is elliptic in the strong sense if $A\xi : \xi \ge a_0 |\xi|^2$ for all matrices, and in the weak sense if this holds for the matrices $p \otimes q$ (@def:esy-legendre). The form $|\xi|^2 + t \det \xi$ separates the two (@prop:esy-separate).
- With the Legendre-Hadamard condition and continuous coefficients the energy is coercive up to a multiple of $\int |u|^2$ (@thm:esy-garding). For constant coefficients there is no such term.
- The elastic energy sees only the strain $e(u)$. For zero boundary values $\int |\nabla u|^2 \le 2 \int |e(u)|^2$ (@thm:esy-korn), and so a clamped body has exactly one displacement, also if $\lambda$ and $\mu$ jump (@cor:esy-elasticity).
- What rests on the energy and on constant coefficients holds for systems: Caccioppoli's inequality, $H^2$ for Lipschitz coefficients, and $C^{1,\gamma}$ for Hölder continuous coefficients (@thm:esy-linear).
- What rests on the maximum principle or on level sets fails. For $n = N \ge 3$ a linear system with bounded coefficients has the solution $x \, |x|^{-\gamma}$ with $\gamma > 1$, and this is not bounded (@thm:esy-de-giorgi).
- Smooth coefficients do not help if they depend on $u$. The field $\frac{x}{|x|}$ solves a system with smooth coefficients $A(u)$ (@prop:esy-giusti-miranda).
- If the scaled energy $E(x, r)$ is small for one small radius, then it goes to $0$ like a power of $r$ (@lem:esy-small-energy). So a solution of $\operatorname{div}(A(x, u) \nabla u) = 0$ is Hölder continuous outside of a closed set $S$ with $\mathcal{H}^{n-2}(S) = 0$ (@thm:esy-partial).
- In the plane $S$ is empty (@cor:esy-plane). For maps into a sphere that minimize the energy the set $S$ has a dimension of at most $n - 3$, and $\frac{x}{|x|}$ on the ball of $\mathbb{R}^3$ shows that this is the best bound (@rem:esy-schoen-uhlenbeck).
- A program can check an exponent by differences (@alg:esy-residual) and compute the displacement of a plate with linear elements (@alg:esy-elastic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e(u)$ | the strain, the symmetric part of the gradient of a displacement u, as e(u) | @eq:esy-strain |
| $\sigma(u)$ | the stress of an elastic body with the displacement u, as \sigma(u) | @eq:esy-stress |
| $\lambda$ | the first constant of Lamé, the factor of the divergence in the stress | @eq:esy-stress |
| $\mu$ | the second constant of Lamé, half the factor of the strain in the stress | @eq:esy-stress |
| $A_{ij}^{\alpha\beta}$ | the coefficients of an elliptic system | @eq:esy-coefficients |
| $\xi : \eta$ | the sum of the products of the entries of two matrices of the same size | @sec:esy-opening |
| $\operatorname{sym} \xi$ | the symmetric part of a square matrix | @sec:esy-opening |
| $p \otimes q$ | the matrix with the entries p^\alpha q_i, for a vector p of R^N and a vector q of R^n, as p \otimes q | @sec:esy-ellipticity |
| $\omega$ | the direction x/\|x\| of a point x | @sec:esy-counterexample |
| $E(x, r)$ | the scaled energy r^(2-n) times the integral of \|grad u\|^2 over the ball B_r(x), as E(x, r) | @eq:esy-scaled-energy |
| $\chi$ | the modulus of continuity of the coefficients, a concave function of the square of the distance | @eq:esy-modulus |
| $S$ | the singular set of a weak solution, the points where the scaled energy does not go to 0 | @eq:esy-singular-set |
