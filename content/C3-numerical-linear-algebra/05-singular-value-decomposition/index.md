---
title: The singular value decomposition
---

@fig:svdc-opening shows the singular values of a blurring matrix of order 64. They fall from 1 to below $10^{-16}$, and the last ones are noise.

::: figure fig:svdc-opening {fig=c3-svdc-opening width=0.9}
The singular values of the Gaussian blurring matrix of order 64 of @sec:svdc-opening, computed in double precision, on a log scale (accent dots). The grey circles are the singular values of the same matrix after each entry was multiplied by $1 + 2^{-53} r$ with $r$ random in $(-1, 1)$. The two sets agree to 1% down to $\sigma_{60}$, and the last three values differ. The dashed line is $64 \varepsilon_{\mathrm{mach}} \sigma_1 \approx 1.4 \cdot 10^{-14}$, with 57 values above it.
:::

A1 proved that every matrix has a singular value decomposition $A = U \Sigma V^{\mathsf T}$ and read off from it the rank, the norms and the best approximations of lower rank. It computed the factors by the one-sided Jacobi method. This chapter computes them the way libraries do, and asks what the computed numbers mean.

The answer starts with perturbation theory: a change $E$ in the matrix moves each singular value by at most $\lVert E \rVert_2$. So singular values are as well conditioned as numbers can be, and the small ones are the ones to watch. The algorithm of Golub, Kahan and Reinsch reduces the matrix to bidiagonal form and then runs a QR iteration that never forms $A^{\mathsf T} A$. The second half of the chapter uses the SVD as a tool. It finds the numerical rank, approximates by low rank, regularizes ill-posed problems and fits data with errors in all variables.

The programs are in `examples/C3/svd/`.

## Goals

After this chapter you can:

- bound the change of the singular values under a perturbation, and say when the singular vectors are sensitive;
- reduce a matrix to bidiagonal form by reflections and count the cost;
- carry out the implicit QR step on a bidiagonal matrix, choose its shift and decide when to deflate;
- define the numerical rank for a tolerance and approximate a matrix by its truncated SVD;
- write the truncated SVD and Tikhonov regularization as filters, test the discrete Picard condition and choose $\lambda$ by the L-curve;
- solve a total least squares problem from the last right singular vector of $[A, b]$.

## Prerequisites

From A1 you need the [[svd|singular value decomposition]] (@thm:svd, @def:svd), [[singular-vectors|singular vectors]] (@def:singular-vectors), the norms from the singular values (@thm:norm-sigma), the [[pseudoinverse|pseudoinverse]] (@thm:pseudoinverse), the theorem of Eckart and Young (@thm:eckart-young) and Weyl's inequality (@lem:weyl-singular). From A2 you need Weyl's theorem for symmetric matrices (@cor:man-weyl) and the randomized range finder (@prop:nla-range-exact). From C1 you need the QR algorithm with the [[wilkinson-shift|Wilkinson shift]] (@def:evc-wilkinson-shift). From this volume you need Householder QR (@alg:qrl-householder-qr), [[givens-rotation|Givens rotations]] (@def:qrl-givens) and the Lanczos recurrence (@prop:arn-lanczos-recurrence).
