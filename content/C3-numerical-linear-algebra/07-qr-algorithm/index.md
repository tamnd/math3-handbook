---
title: The QR algorithm
---

@fig:qra-opening runs the QR algorithm on the discrete Laplacian of order 6 and watches its last subdiagonal entry. Without a shift it falls by a fixed factor per step. With the Wilkinson shift it reaches $10^{-17}$ in four steps.

::: figure fig:qra-opening {fig=c3-qra-opening width=0.9}
The size of $a_{65}$ in the QR iteration on the discrete Laplacian of order 6. Grey: no shift, a factor 0.263 per step. Dashed: the Rayleigh shift, which stalls at 0.45. Accent: the Wilkinson shift, with $3.7 \cdot 10^{-6}$ after three steps and $4.6 \cdot 10^{-17}$ after four.
:::

The QR algorithm finds all eigenvalues of a dense matrix in about $10 n^{3}$ flops. It is simultaneous iteration in disguise. Three ideas make it fast: the Hessenberg form makes each step cost $O(n^{2})$, shifts make it converge quadratically or better, and the Francis double shift keeps real matrices real. For symmetric matrices, divide and conquer is a second method.

The programs are in `examples/C3/hqr/`.

## Goals

After this chapter you can:

- explain the QR algorithm as simultaneous and inverse iteration;
- reduce a matrix to Hessenberg form and count the cost;
- do a QR step by rotations, and use the implicit Q theorem to do it implicitly;
- prove quadratic convergence of the Rayleigh shift and choose the Wilkinson shift;
- run the Francis double shift step with deflation and exceptional shifts;
- read eigenvalues and eigenvectors off a real Schur form, and find polynomial roots;
- solve a symmetric tridiagonal problem by QR, bisection or divide and conquer.

## Prerequisites

From A2, Chapter 14, you need [[hessenberg-matrix|Hessenberg matrices]] (@def:nla-hessenberg, @thm:nla-hessenberg) and the QR step (@thm:nla-qr-step). From C1, Chapter 9, you need [[simultaneous-iteration|simultaneous iteration]] (@thm:evc-qr-simultaneous), the [[wilkinson-shift|Wilkinson shift]] (@def:evc-wilkinson-shift) and [[sturm-sequence|Sturm sequences]] (@thm:evc-sturm-count). From Chapter 4 you need [[householder-reflection|reflections]], [[givens-rotation|rotations]] and their backward stability (@thm:qrl-householder-stable).
