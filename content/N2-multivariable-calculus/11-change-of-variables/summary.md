---
title: Summary
---

- A map of class $C^1$ sends sets of content zero in a compact set to sets of content zero (@lem:cov-lipschitz-content-zero). A matrix $A$ multiplies volumes by $|\det A|$, and $\int_{A(D)} f = |\det A| \int_D f \circ A$ (@thm:linear-change-volume). A shear keeps area, and a rotation keeps integrals over discs.
- A diffeomorphism is a bijection of class $C^1$ between open sets with an inverse of class $C^1$ (@def:diffeomorphism). Its Jacobian determinant $\det J_{\boldsymbol{\Phi}}$ is not 0 at any point (@def:jacobian-determinant).
- The change of variables theorem: $\int_{\boldsymbol{\Phi}(D)} f = \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}|$ for a diffeomorphism, a compact Jordan measurable $D$ and a continuous $f$ (@thm:change-of-variables). The proof rests on the fact that small cubes go to near parallelograms (@lem:cov-near-parallelogram). The map may fail to be one to one, or its determinant may be 0, on the boundary of $D$ (@cor:cov-boundary), but not inside (@pit:cov-covering-twice).
- In polar coordinates $dA = r \, dr \, d\theta$ (@thm:polar-integral). Do not forget the factor $r$ (@pit:cov-forgot-r). The integral of $e^{-x^2 - y^2}$ over the plane is $\pi$, so $\int e^{-x^2} \, dx = \sqrt\pi$ (@prop:gaussian-integral-polar).
- In cylindrical coordinates $dV = r \, dr \, d\theta \, dz$, and in spherical coordinates $dV = \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta$ (@thm:spherical-integral). The function $r^{-p}$ is integrable near the origin of the plane exactly when $p < 2$, and $\rho^{-p}$ near the origin of space exactly when $p < 3$.
- The volume of the unit ball satisfies $\omega_n = \frac{2\pi}{n} \omega_{n-2}$, so $\omega_n = \pi^{n/2} / \Gamma(\frac{n}{2} + 1)$ (@thm:volume-ball). It is largest at $n = 5$ and tends to 0. In high dimension almost all of the volume of a cube lies in its corners, and almost all of the volume of a ball lies near its surface.
- For a symmetric positive definite matrix $A$, $\int_{\mathbb{R}^n} e^{-\mathbf{x} \cdot A\mathbf{x}} \, d\mathbf{x} = \pi^{n/2} / \sqrt{\det A}$ (@prop:gaussian-integral-rn). This gives the constant of the normal density in $n$ dimensions. If $A$ is not positive definite, the integral is infinite (@pit:cov-gauss-positive).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\frac{\partial(x, y)}{\partial(u, v)}$ | the Jacobian determinant of the map $(u, v) \mapsto (x, y)$, the determinant of its Jacobian matrix | @sec:cov-theorem |
| $\omega_n$ | the volume of the unit ball in $\mathbb{R}^n$ | @sec:cov-ball |
