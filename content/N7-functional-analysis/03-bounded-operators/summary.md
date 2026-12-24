---
title: Summary
---

- The four operators of the book are the Volterra operator $V$, the operator $K$ of the string, the shifts $S$ and $S^*$, and the multiplication operators $M_g$ (@sec:bop-examples). An integral operator $T_k$ integrates against a kernel $k$ (@def:bop-integral-operator). $K f$ solves $-u'' = f$ with $u(0) = u(1) = 0$.
- $B(X, Y)$ is a Banach space exactly when $Y$ is one, if $X$ has a functional that is not $0$ (@thm:bop-complete). $\lVert S \rVert = \lVert S^* \rVert = 1$ and $\lVert M_g \rVert = \lVert g \rVert_\infty$ (@prop:bop-mult-norm). A kernel in $L^2$ bounds the norm by its own norm (@prop:bop-kernel-bound), and the Schur test bounds it by weights (@prop:bop-schur). The test gives $\lVert V \rVert \le 2/\pi$, and $\cos(\pi x/2)$ gives equality (@ex:bop-volterra-norm). The test also gives Hilbert's inequality with the constant $\pi$ (@thm:bop-hilbert-inequality). The power method computes the norm of a matrix (@alg:bop-power).
- An operator close to an invertible operator is invertible. $\lVert V^n \rVert \le 1/n!$ (@prop:bop-volterra-powers), so $I - \lambda V$ is invertible for every $\lambda$, and its inverse is $I$ plus an integral operator with the kernel $\lambda e^{\lambda (x - y)}$ (@thm:bop-volterra-inverse). @alg:bop-neumann sums the Neumann series on a computer.
- The dual $X^*$ is the Banach space of the bounded linear functionals, with the norm of a functional (@def:bop-dual, @prop:bop-dual-complete). $c_0^* \cong \ell^1$, $(\ell^1)^* \cong \ell^\infty$ (@thm:bop-dual-ell1) and $(\ell^p)^* \cong \ell^q$ for $1 < p < \infty$ (@thm:bop-dual-ellp). A functional $\varphi_a$ on $c_0$ attains its norm only when $a$ has finitely many terms that are not $0$ (@exr:bop-dual-c0-attain).
- The dual of $C(K)$ is the space of signed Radon measures with the total variation norm (@sec:bop-measures). On $C[a, b]$ a functional is a Stieltjes integral, and its norm is the variation of the integrator (@ex:bop-variation). The dual of $C[0, 1]$ is not separable.
- The kernel of a bounded operator is closed, and its range need not be. The range of $V$ is dense and not closed (@prop:bop-volterra-range), so $V f = u$ is ill posed. An operator bounded below on a Banach space has a closed range (@thm:bop-closed-range).
- An isometric isomorphism is a linear bijection that keeps norms (@def:bop-isometric-iso), and $\ell^2 \cong L^2[0, 1]$ (@ex:bop-ell2-l2). In finite dimension a linear map that keeps norms is onto, and the right shift shows that this fails in $\ell^2$ (@prop:bop-shift-isometry). A unitary operator on a Hilbert space is an isometric isomorphism onto itself (@ex:bop-unitary).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B(X, Y)$ | the space of the bounded linear maps from $X$ to $Y$, with the operator norm; $B(X) = B(X, X)$ | @sec:bop-examples |
| $T_k$ | the integral operator with the kernel $k$ | @sec:bop-examples |
| $V$ | the Volterra operator, $V f(x)$ is the integral of $f$ from 0 to $x$ | @sec:bop-examples |
| $K$ | the operator of the string on $L^2[0, 1]$, with the kernel $\min(x, y) - xy$ | @sec:bop-examples |
| $S$ | the right shift on a sequence space | @sec:bop-examples |
| $S^*$ | the left shift on a sequence space, the adjoint of the right shift $S$ | @sec:bop-examples |
| $M_g$ | the multiplication operator $f \mapsto gf$ on $L^2[0, 1]$; $M$ is $M_g$ for $g(x) = x$ | @sec:bop-examples |
| $X^*$ | the dual of a normed space $X$, the space of its bounded linear functionals | @sec:bop-dual |
| $\varphi_b$ | the functional $x \mapsto \sum_k b_k x_k$ on a sequence space | @sec:bop-dual |
| $X \cong Y$ | $X$ and $Y$ are isometrically isomorphic | @sec:bop-isometry |
