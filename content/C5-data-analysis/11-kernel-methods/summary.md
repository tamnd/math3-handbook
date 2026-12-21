---
title: Summary
---

- A method that uses the data only through inner products runs in a feature space with the kernel $k(x, y) = \langle \varphi(x), \varphi(y) \rangle$ (@sec:krn-opening).
- A positive definite kernel is a symmetric function whose Gram matrices are positive semidefinite (@def:krn-kernel). Sums, products and limits of kernels are kernels (@thm:krn-schur, @prop:krn-closure), and so is the Gaussian kernel (@prop:krn-gaussian).
- Each positive definite kernel has exactly one RKHS, in which $f(x) = \langle f, k(\cdot, x) \rangle$ (@def:krn-rkhs, @thm:krn-moore-aronszajn). Evaluation is bounded by the norm (@prop:krn-evaluation).
- A penalized fit in an RKHS has its minimizers among the sums $\sum_i \alpha_i k(\cdot, x_i)$ (@thm:krn-representer). Kernel ridge regression has $\alpha = (K + \lambda I)^{-1} y$ (@prop:krn-ridge, @alg:krn-ridge).
- The soft-margin support vector machine minimizes the hinge loss plus $\frac12 \lVert f \rVert^2$. Its dual is the dual of C4 with the Gram matrix in place of inner products (@thm:krn-svm-dual), and SMO solves it (@alg:krn-svm-smo).
- Kernel principal components are the eigenvectors of the centred Gram matrix $J K J$ (@def:krn-kpca, @prop:krn-centring).
- Random Fourier features give $\mathbb{E} \langle z(x), z(y) \rangle = k(x, y)$ for the Gaussian kernel, with the error bound $2 \exp(-D \varepsilon^2 / 8)$ for a pair (@thm:krn-random-features).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi$ | a feature map into an inner product space | @sec:krn-opening |
| $k(x, y)$ | a positive definite kernel | @sec:krn-kernels |
| $K$ | the Gram matrix $(k(x_i, x_j))$ of the data | @sec:krn-kernels |
| $\sigma$ | the width of the Gaussian kernel | @sec:krn-kernels |
| $\mathcal{H}_k$ | the RKHS of the kernel $k$ | @sec:krn-rkhs |
| $\lambda$ | the penalty of kernel ridge regression | @sec:krn-representer |
| $C$ | the bound on the multipliers of the support vector machine | @sec:krn-svm |
| $K_c$ | the centred Gram matrix $J K J$ | @sec:krn-kpca |
| $z(x)$ | the random Fourier features of $x$ | @sec:krn-random-features |
