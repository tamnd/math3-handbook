---
title: Toeplitz operators and Szegő's limit theorem
---

Take a matrix of size $n$ whose entries depend only on the difference of row and column. How does its determinant grow with $n$? Such matrices appear when we predict a random signal from its past, when we solve a difference equation, and when we ask how two distant spins of a magnet depend on each other. The matrix is large, but it contains only one sequence of numbers.

::: figure fig:tplz-matrix {fig=n24-tplz-matrix width=0.85}
Left: a Toeplitz matrix with the entries $a_{j-k}$. Equal colors are equal numbers, and they lie on parallels to the diagonal. The coefficients with a positive index are below the diagonal. Right: a Hankel matrix with the entries $a_{j+k+1}$. Its equal numbers lie on the lines $j + k = \text{constant}$.
:::

The sequence consists of the Fourier coefficients of a function $a$ on the unit circle, the symbol. In 1915 Gábor Szegő showed that the geometric mean of $a$ gives the exponential growth of the determinants. In 1952 he found the constant factor in front, after a question from physics. The answer uses the Fourier coefficients of $\log a$.

This chapter proves both theorems. The matrices are corners of an infinite matrix, and this is the matrix of an operator on a space of holomorphic functions, the Hardy space. So integral equations, determinants of operators and complex functions meet here. The first theorem is a problem of least squares with polynomials. The second one is a determinant of an operator in the sense of Chapter 2. Between them we study the operators themselves: their norm, their products, their spectrum and the eigenvalues of their corners. The last section shows what happens for symbols with zeros and jumps.

## Goals

After this chapter you can:

- find the symbol of a Toeplitz matrix, and compute its determinants by a program;
- decide if a function is in the Hardy space, and use the fact that the logarithm of its modulus is integrable;
- compute the norm of a Toeplitz operator, and give bounds for its spectrum;
- write the error of $T(ab) = T(a) T(b)$ with two Hankel operators, and decide if it is compact;
- find the exponential growth of the determinants from the geometric mean of the symbol;
- say how the eigenvalues of a large self-adjoint Toeplitz matrix are distributed;
- compute the determinant of $e^{-X} e^Y e^X e^{-Y}$ from a trace;
- find the limit of $D_n / G^n$ from the Fourier coefficients of $\log a$;
- recognize a symbol with a zero or a jump, and say which power of $n$ to expect.

## Prerequisites

From Chapter 2 you need the determinant of the identity plus a product of two Hilbert-Schmidt operators, with its trace (@sec:fdet-trace-class, @prop:fdet-trace, @thm:fdet-trace-class-determinant). Chapters 3 to 9 are not needed.

From N8 you need Fourier coefficients with Parseval's identity (@thm:ltwo-riesz-fischer, @thm:ltwo-parseval-fejer), the theorem of Fejér and good kernels (@prop:fejr-fejer-formula, @thm:fejr-fejer, @prop:fejr-poisson-good, @thm:fejr-good-kernel), and absolutely convergent Fourier series (@thm:fser-absolute-convergence). From N5 you need power series and Jensen's formula for the zeros of a holomorphic function (@thm:ent-jensen).

From N7 you need the shift (@def:bop-shift, @prop:bop-shift-isometry), the spectrum (@def:sptr-spectrum), compact operators (@prop:fred-ideal, @prop:fred-weak-to-norm), Hilbert's inequality (@thm:bop-hilbert-inequality) and Hilbert-Schmidt operators (@def:cst-hilbert-schmidt). From N6 you need the limit theorems for integrals (@thm:mct-monotone, @thm:mct-fatou, @thm:mct-dominated), Jensen's inequality (@prop:lsp-jensen) and subsequences that converge almost everywhere (@prop:lsp-riesz-subsequence). From N3 you need the Neumann series (@prop:cmap-neumann) and the theorem of Weierstrass (@thm:sw-weierstrass). From A1 you need the trace as the sum of the eigenvalues (@thm:trace-det-eigenvalues).

The solutions of two exercises use three more theorems: the theorem of Arzelà and Ascoli from N3 (@thm:asc-arzela-ascoli), the product for the sine from N5 (@thm:ent-sine-product), and the theorem of Plancherel from N8 (@thm:plch-plancherel).

The circle has the measure 1 in this chapter, so an integral over the circle is a mean. Inner products are linear in the second place. Rows and columns of matrices start with the number 0. Two functions in $L^1$ are equal if they are equal almost everywhere.
