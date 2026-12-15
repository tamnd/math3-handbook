---
title: Complex inner product spaces
---

A sound card records a signal as a list of numbers, say eight samples $x_0, \dots, x_7$. To find the frequencies in the signal, write $x$ in the basis of pure waves of @fig:cip-opening. The entries of these vectors are complex numbers on a circle. The eight vectors are orthonormal, so each coefficient is an inner product, as in A1. But the inner product must be a new one. The dot product $\sum_j z_jw_j$ of A1 gives $(1, i) \cdot (1, i) = 1 + i^2 = 0$, and a nonzero vector with length 0 breaks every theorem about lengths.

::: figure fig:cip-opening {fig=a2-cip-opening width=0.95}
The Fourier basis of $\mathbb{C}^8$. Row $k$ shows the vector $f_k$: entry $j$ is the complex number $e^{2\pi i jk/8}/\sqrt8$, drawn as an arrow in its own small complex plane. Row 0 stands still, row 1 (coloured) turns one eighth of a turn to the left at each step, row 4 flips, and row 7 (coloured) turns one eighth to the right. The eight rows are orthonormal for the inner product of this chapter.
:::

The repair is to conjugate one of the two entries: $\langle z, w \rangle = \overline{z_1}w_1 + \dots + \overline{z_n}w_n$. Then $\langle z, z \rangle = |z_1|^2 + \dots + |z_n|^2$ is positive for $z \neq 0$. With this one change, the geometry of A1 carries over to complex spaces. The chapter then studies the adjoint $T^*$ of an operator, the unitary operators, which keep lengths, and the self-adjoint operators $T = T^*$, which have real eigenvalues. Quantum mechanics is written in this language. The last section returns to the signal: its coordinates in the Fourier basis are the discrete Fourier transform.

## Goals

After this chapter you can:

- compute with the inner product of $\mathbb{C}^n$ and of complex functions;
- prove the Cauchy-Schwarz inequality and run the Gram-Schmidt process over $\mathbb{C}$;
- write a linear functional as an inner product with a fixed vector;
- find the adjoint of a map as the conjugate transpose of its matrix;
- test an operator for being unitary;
- prove that a self-adjoint operator has real eigenvalues, and split any operator as $A + iB$;
- compute Fourier coefficients and the discrete Fourier transform.

## Prerequisites

From A1 you need [[inner-product|inner products]], [[orthonormal-basis|orthonormal bases]], the [[gram-schmidt|Gram-Schmidt process]], [[orthogonal-projection|orthogonal projections]], [[orthogonal-matrix|orthogonal matrices]] and [[symmetric-matrix|symmetric matrices]]. From school algebra you need complex numbers, the conjugate $\bar z$, the modulus $|z|$ and the form $e^{i\theta}$. From this book you need the dual space of Chapter 3 (@def:dual-space) and the dual map $T'$ (@def:dual-map). @sec:cip-fourier uses integrals of continuous functions from N1.
