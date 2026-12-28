---
title: Summary
---

- The space $A^2(\Omega)$ of square integrable holomorphic functions is a closed subspace of $L^2(\Omega)$, and convergence in it is locally uniform (@prop:berg-space).
- The Bergman kernel reproduces: $f(z) = \int_\Omega K_\Omega(z, w) \, f(w) \, d\lambda(w)$. It is $\sum_j e_j(z) \overline{e_j(w)}$ for each complete orthonormal system, and $K_\Omega(z, z)$ is the largest value of $\lvert f(z) \rvert^2$ for $\lVert f \rVert \le 1$ (@thm:berg-kernel).
- For a biholomorphic map $F$ we have $K_\Omega(z, w) = \det F'(z) \, K_{\Omega'}(F(z), F(w)) \, \overline{\det F'(w)}$ (@thm:berg-transform).
- With a weight $e^{-\varphi}$ the same theory holds, and $\log K_\varphi(z, z)$ is plurisubharmonic (@prop:berg-weight).
- On a Reinhardt domain the monomials are a complete orthogonal system (@prop:berg-reinhardt). This gives the kernels of the ball and the polydisc (@prop:berg-ball), of an ellipsoid and of the Hartogs triangle.
- The Bergman metric has the matrix $\partial_j \bar\partial_k \log K_\Omega(z, z)$. On a bounded open set it is positive, and biholomorphic maps keep it (@thm:berg-metric). It is complete if $\lvert f \rvert^2 / K_\Omega(z, z) \to 0$ at the boundary for all $f \in A^2(\Omega)$ (@prop:berg-complete).
- At a strongly pseudoconvex boundary point of a bounded pseudoconvex set, $d^{\, n+1} K_\Omega \to \frac{n!}{4 \pi^n} \prod_j \lambda_j$ along the normal, with the eigenvalues of the Levi form (@thm:berg-boundary). Only the part of the set near the point matters (@lem:berg-local).
- A CR function satisfies the tangential Cauchy-Riemann equations (@def:berg-cr). A smooth function is a CR function if and only if it has a smooth extension with $\bar\partial f_1 = 0$ on the hypersurface (@prop:berg-cr).
- The Levi form is the part of $[L, \bar L]$ outside the complex tangent space (@prop:berg-commutator).
- Let $n \ge 2$, and let the complement of $\overline\Omega$ be connected. Each smooth CR function on $\partial\Omega$ is the boundary value of a holomorphic function (@thm:berg-bochner).
- Near a point of $\mathbb{C}^2$ with a positive Levi form a CR function extends to the side $\rho < 0$ (@thm:berg-lewy-extension).
- If Lewy's equation with the right side $\psi'(t)$ has a $C^1$ solution near $0$, then $\psi$ is real analytic near $0$ (@thm:berg-lewy). So for some smooth right sides there is no solution.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A^2(\Omega)$ | the Bergman space, with the inner product $(g, f) = \int \bar g f$ | @sec:berg-kernel |
| $K_\Omega(z, w)$, $K_w$ | the Bergman kernel, and the function $K_\Omega(\cdot, w)$ | @sec:berg-kernel |
| $P_\Omega$ | the Bergman projection | @sec:berg-kernel |
| $A^2(\Omega, \varphi)$, $K_\varphi$ | the space and the kernel for the weight $e^{-\varphi}$ | @sec:berg-kernel |
| $k_\Omega$ | the kernel on the diagonal, $k_\Omega(z) = K_\Omega(z, z)$ | @sec:berg-metric |
| $g_{j\bar k}$, $\lvert v \rvert_z$ | the Bergman metric, and the length of $v$ at $z$ | @sec:berg-metric |
| $d_\Omega(z, w)$ | the Bergman distance | @sec:berg-metric |
| $G_\Omega$ | the determinant of $(g_{j\bar k})$ divided by $k_\Omega$, an invariant of biholomorphic maps | @sec:berg-metric |
| $H_p$ | the complex tangent space of a hypersurface at $p$ | @sec:berg-hypersurface |
| $L$ | a tangential Cauchy-Riemann field | @sec:berg-hypersurface |
| $\bar\partial_b$ | the operator that $\bar\partial$ gives on a hypersurface | @sec:berg-lewy |
