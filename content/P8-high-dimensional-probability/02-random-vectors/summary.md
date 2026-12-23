---
title: Summary
---

- The length of a standard Gaussian vector in $\mathbb{R}^n$ has a mean near $\sqrt n$ and a variance below $1$, which tends to $\frac12$ (@ex:rvd-gaussian-length).
- For independent coordinates with $\mathbb{E}[X_i^2] = 1$ and norms of at most $K$, $\big\lVert \lvert X \rvert - \sqrt n \big\rVert_{\psi_2} \le C K^2$ (@thm:rvd-norm).
- $X$ is isotropic if $\mathbb{E}[X X^{\mathsf T}] = I_n$ (@def:rvd-isotropic). Then $\mathbb{E} \langle X, x \rangle^2 = \lvert x \rvert^2$, $\mathbb{E} \lvert X \rvert^2 = n$, and $\mathbb{E} \langle X, Y \rangle^2 = n$ for an independent isotropic $Y$ (@prop:rvd-isotropic).
- The direction of $g$ is uniform on the sphere and independent of the length (@lem:rvd-direction). The sphere, the cube, the Gaussian law, a scaled basis and families with $\sum u_i u_i^{\mathsf T} = A I_n$ give isotropic laws (@prop:rvd-gallery).
- The norm $\lVert X \rVert_{\psi_2}$ is the supremum over the projections (@def:rvd-sub-gaussian). It is bounded without $n$ for independent coordinates (@prop:rvd-product) and for the sphere (@thm:rvd-sphere). For a random vector of the basis it is $\sqrt{n/\log(n+1)}$.
- A fixed number of coordinates of $\sqrt n \, \theta$ converges to a standard Gaussian vector (@thm:rvd-maxwell), and the error for $k$ coordinates is of the order $k/n$ (@rem:rvd-diaconis-freedman).
- There are $e^{n \varepsilon^2/4}$ unit vectors in $\mathbb{R}^n$ with all products below $\varepsilon$ in absolute value (@prop:rvd-almost-orthogonal).
- The signs of $\langle g, u \rangle$ and $\langle g, v \rangle$ have the mean product $\frac2\pi \arcsin \langle u, v \rangle$ (@lem:rvd-sign-identity). This gives Grothendieck's inequality with Krivine's constant (@thm:rvd-grothendieck) and the factor $0.8785$ for the largest cut (@prop:rvd-rounding).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $g$ | a standard Gaussian vector in $\mathbb{R}^n$ | @sec:rvd-opening |
| $\Sigma$ | the matrix $\mathbb{E}[X X^{\mathsf T}]$ of the second moments | @sec:rvd-isotropic |
| $\sigma_{n-1}$ | the uniform probability measure on $S^{n-1}$ | @sec:rvd-gallery |
| $\theta$ | a random point with the law $\sigma_{n-1}$ | @sec:rvd-gallery |
| $\lVert X \rVert_{\psi_2}$ | the sub-Gaussian norm of a random vector | @sec:rvd-sub-gaussian |
| $c_n$ | the largest value of the density of $\sqrt n \, \theta_1$ for $n \ge 3$ | @sec:rvd-maxwell |
| $\varphi_k$ | the density of a standard Gaussian vector in $\mathbb{R}^k$ | @sec:rvd-maxwell |
| $x^{\otimes q}$ | the vector of all products of $q$ coordinates of $x$ | @sec:rvd-grothendieck |
