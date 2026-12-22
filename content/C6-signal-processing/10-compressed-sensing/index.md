---
title: "Compressed sensing"
---

In a magnetic resonance scanner the machine does not photograph the body. It measures numbers from the Fourier transform of the picture, one line through the plane of frequencies after another. Each line takes time, and the patient must not move. So we would like to measure fewer lines.

@fig:cpsr-scan shows what can happen. The picture is the phantom of @sec:imgp-radon with $128 \times 128$ values. We keep its discrete Fourier transform on $16$ lines through the origin, which is one eighth of the coefficients. If we put $0$ for the missing coefficients and transform back, the relative error is $38$ percent, and the picture is full of streaks. The last picture uses the same data. Among all pictures with these data it has the smallest total variation, and its relative error is $1.8$ percent. With $17$ lines the same method returns the phantom up to rounding errors.

::: figure fig:cpsr-scan {fig=c6-cpsr-scan width=1}
From left to right: the phantom, the $16$ lines of measured frequencies with the origin in the middle, and two pictures from these data. The first has $0$ for the missing coefficients, and the second has the smallest total variation.
:::

A camera records millions of numbers and then throws most of them away, because the picture is sparse in a good basis. Chapter 9 explained why so few coefficients are enough. This chapter asks if we can measure only a few numbers in the first place.

The difficulty is that we do not know which coefficients will be the large ones. A linear measurement of $m$ numbers from a vector of length $N > m$ loses information, and infinitely many vectors have the same data. But most of them are not sparse. We shall see that a random matrix with about $k \log \frac Nk$ rows keeps all $k$-sparse vectors apart, and that a linear program finds the right one.

The milestone of the volume is @thm:cpsr-exact-recovery. It says that basis pursuit recovers every $k$-sparse vector if the matrix nearly keeps the lengths of all $2k$-sparse vectors.

## Goals

After this chapter you can:

- decide from the null space of a matrix whether basis pursuit recovers all $k$-sparse vectors;
- compute isometry constants of small matrices, and bound them by the coherence;
- prove that a small isometry constant gives exact recovery, and stable recovery from noisy data;
- prove that a random matrix has a small isometry constant when it has enough rows;
- say how many measurements basis pursuit needs at least;
- run Prony's method, and explain why it fails when the data have errors;
- program basis pursuit by splitting and iterative hard thresholding.

## Prerequisites

You need Chapter 9: sparse vectors (@def:sprs-sparse), the coherence (@def:sprs-coherence), basis pursuit (@def:sprs-basis-pursuit) and the proof of @thm:sprs-basis-pursuit. From P1 you need Chernoff's bound (@thm:chernoff-bound), the union bound (@thm:union-bound) and moment generating functions (@def:mgf). From N3 you need nets (@def:cpt-epsilon-net), and from A1 the spectral theorem (@thm:spectral-real). @sec:cpsr-lower uses the difference equations of @sec:ztrf-difference, and the Vandermonde matrix (@def:itp-vandermonde). @sec:cpsr-stable names the lasso (@def:prox-lasso). @sec:cpsr-algorithms uses ADMM (@def:prox-admm), and total variation (@def:imgp-total-variation). One exercise uses Hoeffding's inequality (@thm:hoeffding).

The notation is that of Chapter 9. $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$, the product $\langle u, v \rangle = \sum_i \overline{u_i} v_i$ is conjugate linear in $u$, and $\lVert x \rVert$ is the Euclidean norm. $A$ is an $m \times N$ matrix. For a set $S$ of indices, $h_S$ is here the vector of length $N$ that agrees with $h$ on $S$ and is $0$ elsewhere, and $S^c$ is the set of the other indices.
