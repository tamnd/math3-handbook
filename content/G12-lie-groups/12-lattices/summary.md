---
title: Summary
---

- A lattice in $G$ is a discrete subgroup $\Gamma$ for which $G/\Gamma$ has a finite invariant measure $\ne 0$ (@def:mahl-lattice). A group with a lattice is unimodular (@prop:mahl-unimodular).
- A Borel set that meets each coset has at least the volume $\operatorname{covol}(\Gamma)$ (@lem:mahl-count).
- $SL(2, \mathbb{Z})$ is a lattice in $SL(2, \mathbb{R})$ with the domain $\mathcal{F}$ of area $\frac\pi3$, and it is not cocompact (@thm:mahl-modular).
- Each lattice in $\mathbb{R}^n$ has a basis in the Siegel set (@thm:mahl-siegel). The Siegel set has finite volume, so $SL(n, \mathbb{Z})$ is a lattice in $SL(n, \mathbb{R})$ (@thm:mahl-finite-volume).
- A set of unimodular lattices has a compact closure exactly if their nonzero vectors have a common positive lower bound for the length (@thm:mahl-mahler).
- The mean of $\sum_{v \ne 0} f(v)$ over all unimodular lattices is $\int f$, and for primitive vectors it is $\int f/\zeta(n)$ (@thm:mahl-siegel-formula). For $n = 2$ and $r \le 1$ a vector shorter than $r$ occurs with the probability $3r^2/\pi$ (@eq:mahl-short).
- If an integral quadratic form has no zero in $\mathbb{Z}^n$ except $0$, then the integer points of its group are a cocompact lattice in the group (@thm:mahl-anisotropic).
- $\alpha$ is badly approximable exactly if the orbit $g_t\Lambda_\alpha$, $t \ge 0$, is bounded in $X_2$ (@thm:mahl-dani).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{covol}(\Gamma)$ | the covolume of a discrete subgroup | @sec:mahl-lattices |
| $K$ | the group $SO(n)$ | @sec:mahl-modular |
| $A$ | the positive diagonal matrices of determinant $1$ | @sec:mahl-modular |
| $N$ | the upper triangular matrices with $1$ on the diagonal | @sec:mahl-modular |
| $a_i$ | the diagonal entries of $a$ in $g = kan$ | @sec:mahl-modular |
| $t_i$ | the quotients $a_i/a_{i + 1}$ | @sec:mahl-modular |
| $\rho(a)$ | the density $\prod_{i < j} a_i/a_j$ | @sec:mahl-modular |
| $\tau(g)$ | the shape $v_2/v_1 = x + iy$ of a basis of the plane | @sec:mahl-modular |
| $\mathcal{F}$ | the modular domain | @sec:mahl-modular |
| $\mathfrak{S}$ | the Siegel set | @sec:mahl-siegel |
| $X_n$ | the space $SL(n, \mathbb{R})/SL(n, \mathbb{Z})$ of lattices | @sec:mahl-criterion |
| $\ell(\Lambda)$ | the length of a shortest nonzero vector | @sec:mahl-criterion |
| $\lambda_1$ | the invariant probability measure on $X_n$ | @sec:mahl-criterion |
| $\zeta(n)$ | $\sum_{m \ge 1} m^{-n}$ | @sec:mahl-mean-value |
| $H$ | the group of a quadratic form $Q$ | @sec:mahl-cocompact |
| $H_{\mathbb{Z}}$ | the integer points of $H$ | @sec:mahl-cocompact |
| $\lVert x \rVert$, $c(\alpha)$ | the distance to the nearest integer, and $\inf_q q\,\lVert q\alpha \rVert$ | @sec:mahl-dani |
| $\Lambda_\alpha$ | the lattice of the vectors $(q\alpha - p, q)$ | @sec:mahl-dani |
| $g_t$ | the matrix $\operatorname{diag}(e^t, e^{-t})$ | @sec:mahl-dani |
