---
title: "Applications: covariance estimation and sparse recovery"
---

A sample of $N$ points in $\mathbb{R}^n$ shows the shape of a law only in part. @fig:aps-opening has three samples of a Gaussian vector in the plane. How large must $N$ be, if $n$ is large and the shape must be right in every direction?

::: figure fig:aps-opening {fig=p8-aps-opening width=0.9 panels=3}
The ellipse $\langle x, \Sigma^{-1} x \rangle = 4$ of a Gaussian vector in the plane, dashed, and the same ellipse for the matrix $\Sigma_N$ of a sample, solid. The dots are the sample. (a) $N = 5$. (b) $N = 20$. (c) $N = 200$. Dots outside the frame are left out.
:::

The second question of the chapter has fewer data than unknowns. We know $m$ linear measurements of a vector in $\mathbb{R}^n$, and $m$ is much smaller than $n$. If the vector has few nonzero coordinates, then a convex program finds it from the measurements.

Both answers use a matrix with independent random rows that almost keeps the lengths of the vectors of a set. For the first question the set is the whole sphere. For the second one it is a small part of the sphere, and Gordon's theorem turns the width of this part into the number of measurements that is enough.

## Goals

After this chapter you can:

- say how many samples are enough to find a covariance matrix, for sub-Gaussian and for bounded vectors;
- bound the error of the first principal component by the gap of the eigenvalues;
- describe exact recovery of a vector by a convex cone and the kernel of a matrix;
- count the Gaussian measurements that are enough for sparse vectors and for matrices of low rank;
- prove the restricted isometry of a random matrix and use it for all sparse vectors at once;
- bound the size of a random section of a bounded set, and the error of a recovery with noise;
- compute the solution of the least $\ell^1$ norm.

## Prerequisites

Chapter 1: @prop:sgv-norm, @sec:sgv-psi1, @lem:sgv-product, @eq:sgv-bernstein-weights. Chapter 2: @sec:rvd-isotropic, @def:rvd-sub-gaussian, @prop:rvd-product, @ex:rvd-basis. Chapter 5: @thm:lsi-herbst, @thm:lsi-poincare. Chapter 6: @prop:rmn-volume, @eq:rmn-net-symmetric, @ex:rmn-coupon, @cor:rmn-isometry, @thm:rmn-davis-kahan. Chapter 7: @cor:mci-expectation, @eq:mci-effective-rank. Chapter 8: @thm:gcp-sudakov-fernique, @thm:gcp-gaussian-matrix, @prop:gcp-width, @prop:gcp-width-table, @thm:gcp-escape, @exr:gcp-sparse. A1: @thm:spectral-real, @thm:norm-sigma. A2: @cor:man-weyl. P1: @thm:union-bound.

Vectors are columns, $\lvert x \rvert$ is the Euclidean length, and $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$. The norm of a matrix is its largest singular value. The support of $x$ is $\{ i : x_i \ne 0 \}$, and $x$ is $s$-sparse if the support has at most $s$ elements. As in Chapter 8, $a_k$ is the mean length of a standard Gaussian vector in $\mathbb{R}^k$, so $\sqrt{k - 1} \le a_k \le \sqrt k$. The programs are in `examples/P8/recovery/`.
