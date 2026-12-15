---
title: Numerical linear algebra and the road ahead
---

No program finds the eigenvalues of a $1000 \times 1000$ matrix from its characteristic polynomial. The roots of a polynomial of high degree move far when its coefficients change in the last digit, and by Abel's theorem no formula gives them in a finite number of steps. The methods that run on computers are iterations that use only products, rotations and reflections, and they work in floating point. @fig:nla-opening shows the most used of them, the QR algorithm, at work.

::: figure fig:nla-opening {fig=a2-nla-opening width=0.95}
The entries of a $6 \times 6$ upper Hessenberg matrix $H_k$ after $k$ QR steps, with the eigenvalues $32, 16, 8, 4, 2, 1$. A darker square is a larger entry, and the outlined squares are the subdiagonal. Each step divides the subdiagonal entry $(i + 1, i)$ by about $\lambda_i / \lambda_{i + 1} = 2$, so $H_k$ tends to a triangular matrix with the eigenvalues on its diagonal.
:::

This chapter is a short tour of the field, and it ends the book. We first fix a model of floating point arithmetic and ask what a good algorithm can promise: a computed answer that is the exact answer for slightly changed data. Then we study three families of methods. The QR algorithm finds all the eigenvalues of a dense matrix. Krylov methods use only products $Av$, so they work for the large sparse matrices of science and engineering. Randomized methods find the main part of a large matrix from a few random samples. The last section shows the volumes that continue A2.

## Goals

After this chapter you can:

- state the model of floating point arithmetic, and bound the rounding error of an inner product;
- tell the forward error from the backward error, and judge an algorithm by its backward error and the condition number;
- reduce a matrix to Hessenberg form and run the shifted QR algorithm;
- build a Krylov subspace by the Arnoldi and Lanczos methods, and solve a positive definite system by conjugate gradients with a bound on the error;
- find an approximate SVD of a large matrix by random sampling;
- choose the next volume to read after A2.

## Prerequisites

From N1 you need floating point numbers and the rounding bound $\operatorname{fl}(x) = x(1 + \delta)$, $\lvert \delta \rvert \le u$ (@def:num-float, @prop:num-rounding, @rem:num-ieee). From A1 you need [[round-off-error|round-off error]] and [[partial-pivoting|partial pivoting]], the LU and QR factorizations (@alg:lu, @thm:qr), Householder reflections (@def:householder-reflection, @alg:householder-qr), and the power method (@alg:power-method, @prop:power-method). You also need [[positive-definite|positive definite]] matrices (@def:positive-definite) and the SVD with the theorem of Eckart and Young (@thm:svd, @thm:eckart-young).

From Chapter 13 you need the operator norms, the condition number of a linear system and the backward error of a solution (@thm:man-perturbation, @prop:man-backward-error), and the interlacing of eigenvalues (@cor:man-interlacing).
