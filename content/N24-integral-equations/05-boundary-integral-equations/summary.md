---
title: Summary
---

In all statements $\Gamma$ is a closed curve of class $C^2$ in the plane, $n$ is its normal that points out of the inside $\Omega$, and $\Omega'$ is the outside.

- A harmonic function in $\Omega$ with a normal derivative from inside is $u = S_0(\partial_n u) - D(u|_\Gamma)$ in $\Omega$, and the right side is 0 in $\Omega'$ (@thm:layr-representation).
- The integral of $\frac{\partial \Phi(x - y)}{\partial n(y)}$ over $y \in \Gamma$ is $-1$ inside, $-\frac12$ on $\Gamma$ and 0 outside (@lem:layr-gauss). So $K1 = -\frac12$.
- The kernel $k(x, y)$ of $K$ is continuous on $\Gamma \times \Gamma$ and has the value $-\frac{\kappa(x)}{4\pi}$ on the diagonal (@lem:layr-kernel). So $K$ is compact.
- For $\varphi, \psi \in C(\Gamma)$ the limits at $\Gamma$ are $K\varphi - \frac12\varphi$ from inside and $K\varphi + \frac12\varphi$ from outside for $D\varphi$ (@thm:layr-double-jump). They are $K'\psi + \frac12\psi$ and $K'\psi - \frac12\psi$ for the normal derivative of $S_0\psi$, and $S_0\psi$ itself is continuous (@thm:layr-single-jump).
- The equation $(K - \frac12)\varphi = f$ has exactly one solution for each $f \in C(\Gamma)$, and $D\varphi$ solves the Dirichlet problem in $\Omega$ (@thm:layr-dirichlet). With $N$ nodes it becomes a linear system (@alg:layr-dirichlet).
- The equation $(K' + \frac12)\psi = g$ has a solution if and only if $\int_\Gamma g \, ds = 0$, and $S_0\psi$ solves the Neumann problem (@thm:layr-neumann).
- The bounded solution of the Dirichlet problem outside is $D\varphi + \int_\Gamma \varphi \, ds$, where $(K + \frac12)\varphi + \int_\Gamma \varphi \, ds = f$ (@thm:layr-exterior). The Neumann problem outside has a bounded solution if and only if $\int_\Gamma g \, ds = 0$ (@prop:layr-outer-neumann).
- There is one density $\psi_0$ with the total charge 1 and a constant potential $V = \frac{1}{2\pi} \log \frac{1}{c(\Gamma)}$ on $\Gamma$, and it is positive. The equation $S_0\psi = 0$ on $\Gamma$ has only the solution 0 if and only if $c(\Gamma) \ne 1$ (@thm:layr-equilibrium). A circle has $c(\Gamma) = r$, and an ellipse $c(\Gamma) = \frac{a + b}{2}$ (@ex:layr-capacity-ellipse).
- $S_0K' = KS_0$, and $K'$ is symmetric for the scalar product $\int_\Gamma \varphi \, \overline{S_0\psi} \, ds$ on the densities with the integral 0 (@thm:layr-symmetrization).
- The eigenvalues of $K$ are real and are in $[-\frac12, \frac12)$, and $-\frac12$ is simple (@thm:layr-spectrum). For an ellipse they are $-\frac12$ and $\pm\frac12 \big( \frac{a - b}{a + b} \big)^n$, $n \ge 1$, and 0 for $a = b$ (@prop:layr-ellipse).
- With $m(f) = \int_\Gamma f\psi_0 \, ds$ the solution is $\varphi = -m(f) - 2\sum_{j \ge 0} (2K)^j (f - m(f))$, and the series converges like a geometric series (@thm:layr-neumann-series).
- On a closed surface of class $C^2$ in $\mathbb{R}^3$ the same equations hold with $\frac{1}{4\pi|x|}$, and there is no exception for the capacity (@thm:layr-surface). At a corner of a curve $K$ is not compact, but for a square $\frac12 - \widetilde K$ is still a Fredholm operator and invertible (@prop:layr-square).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma$, $\Omega$, $\Omega'$ | the curve $\gamma$, its inside and its outside | @sec:layr-green |
| $n$, $T$, $\kappa$ | the outer unit normal, the unit tangent vector and the curvature of $\Gamma$ | @sec:layr-green |
| $\Gamma_s$, $\Omega_s$ | the parallel curve at the distance $\lvert s \rvert$ and its inside | @sec:layr-green |
| $\Phi$ | the fundamental solution, $\frac{1}{2\pi} \log \frac{1}{\lvert x \rvert}$ in the plane and $\frac{1}{4\pi \lvert x \rvert}$ in space | @sec:layr-green |
| $\partial_n^{\mathrm{in}} v$, $\partial_n^{\mathrm{ex}} v$ | the normal derivative of $v$ on $\Gamma$ from inside and from outside | @sec:layr-green |
| $D\varphi$ | the double layer potential with the density $\varphi$ | @sec:layr-double |
| $k$, $K$ | the kernel $\frac{(x - y) \cdot n(y)}{2\pi \lvert x - y \rvert^2}$ on $\Gamma$ and its operator | @sec:layr-double |
| $S_0\psi$ | the single layer potential with the density $\psi$, in the plane and on $\Gamma$ | @sec:layr-single |
| $K'$ | the operator with the kernel $k(y, x)$ | @sec:layr-single |
| $\psi_0$, $V$ | the equilibrium density and its potential on $\Gamma$ | @sec:layr-capacity |
| $c(\Gamma)$ | the logarithmic capacity $e^{-2\pi V}$ | @sec:layr-capacity |
| $\langle \varphi, \psi \rangle$ | the scalar product $\int_\Gamma \varphi \, \overline{S_0\psi} \, ds$ of densities with the integral 0 | @sec:layr-neumann-poincare |
| $m(f)$ | the mean $\int_\Gamma f \psi_0 \, ds$, the value at infinity of the bounded solution outside | @sec:layr-neumann-poincare |
| $q_\Gamma$ | the largest value of $2 \lvert \lambda \rvert$ over the eigenvalues $\lambda \ne -\frac12$ of $K$ | @sec:layr-neumann-poincare |
| $\widetilde K$ | the operator $K$ with its value changed at the corners | @sec:layr-surfaces |
