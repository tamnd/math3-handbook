---
title: Summary
---

- For distinct nodes there is exactly one interpolant in $\mathcal{P}_n$; the Vandermonde determinant is $\prod_{i < j} (x_j - x_i)$ (@def:itp-vandermonde, @prop:itp-vandermonde-det), but the monomial basis is badly conditioned (@fig:itp-vandermonde).
- The barycentric formula evaluates the interpolant in $O(n)$ operations from the weights $w_j = 1/\ell'(x_j)$ (@def:itp-node-polynomial, @prop:itp-barycentric). Equispaced weights are $(-1)^{j} \binom{n}{j}$, Chebyshev weights $(-1)^{j} \delta_j$ (@prop:itp-weights-equispaced, @prop:itp-weights-chebyshev).
- Divided differences are symmetric and satisfy a recurrence (@prop:itp-divided-symmetric); they give Newton's form (@prop:itp-newton), and $f[x_0, \dots, x_n] = f^{(n)}(\xi)/n!$ (@thm:itp-divided-mean).
- The error is $f^{(n + 1)}(\xi) \ell(x)/(n + 1)!$ (@thm:itp-error). For equispaced nodes $\lvert \ell \rvert$ is about $2^{n}$ times larger near the ends than in the middle.
- Interpolation is within a factor $1 + \Lambda_n$ of the best approximation (@thm:itp-lebesgue). $\Lambda_n$ grows like $2^{n}$ for equispaced points, which explains the Runge phenomenon, and like $\log n$ for Chebyshev points (@prop:itp-chebyshev-log).
- Hermite interpolation of values and slopes has one solution in $\mathcal{P}_{2n + 1}$ and the error $f^{(2n + 2)}(\xi) \ell(x)^2/(2n + 2)!$ (@thm:itp-hermite).
- A natural cubic spline comes from a diagonally dominant tridiagonal system (@prop:itp-spline-system) and has the least $\int s''^2$ among interpolating functions (@thm:itp-holladay); the clamped spline has error $\frac{5}{384} h^4 \lVert f^{(4)} \rVert_\infty$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\ell(x)$ | the node polynomial $(x - x_0)(x - x_1) \cdots (x - x_n)$ of the interpolation points | @sec:itp-barycentric |
| $f[x_0, \dots, x_k]$ | the divided difference of $f$ at the nodes $x_0, \dots, x_k$ | @sec:itp-newton |
| $\Lambda_n$ | the Lebesgue constant of $n + 1$ interpolation points | @sec:itp-runge |
