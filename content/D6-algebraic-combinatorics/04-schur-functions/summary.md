---
title: Summary
---

- The skew Schur function $s_{\lambda/\mu}$ is the sum of $x^T$ over the tableaux of shape $\lambda/\mu$ (@def:schf-schur). It is symmetric (@prop:schf-symmetric), and the $s_\lambda$ with $\lambda \vdash d$ are a $\mathbb{Z}$-basis of $\Lambda^d$ (@prop:schf-basis).
- The skew-symmetric polynomials in $n$ variables are $a_\delta \Lambda_n$ (@prop:schf-alternants), and Pieri's rules hold for alternants (@lem:schf-alternant-pieri).
- For $\ell(\lambda) \le n$, $s_\lambda(x_1, \dots, x_n) = a_{\lambda+\delta}/a_\delta$, and it is $0$ for $\ell(\lambda) > n$ (@thm:schf-bialternant). So $s_\delta = \prod_{i<j} (x_i + x_j)$.
- The Cauchy identity holds (@thm:schf-cauchy), so the $s_\lambda$ with $\lambda \vdash d$ are the orthonormal basis of $\Lambda^d$ (@cor:schf-orthonormal).
- Pieri's rules expand $s_\mu h_k$ and $s_\mu e_k$ over strips (@thm:schf-pieri). Also $\omega(s_\lambda) = s_{\lambda'}$ (@thm:schf-omega) and $s_{\lambda/\mu} = s_\mu^\perp s_\lambda$ (@thm:schf-skew-adjoint).
- The Jacobi-Trudi formulas write $s_{\lambda/\mu}$ as a determinant in the $h_k$ or in the $e_k$ (@thm:schf-jacobi-trudi), and $f^{\lambda/\mu}$ follows (@cor:schf-aitken).
- The hook-content formula gives $s_\lambda(1, q, \dots, q^{n-1})$ (@thm:schf-hook-content, @cor:schf-stable-hook).
- Plane partitions in a box correspond to tableaux of a rectangle, and this gives MacMahon's formulas (@thm:schf-macmahon-box, @cor:schf-macmahon).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s_\lambda$, $s_{\lambda/\mu}$ | the Schur function and the skew Schur function | @sec:schf-tableaux |
| $K_{\lambda/\mu, \alpha}$ | the number of tableaux of shape $\lambda/\mu$ and weight $\alpha$ | @sec:schf-tableaux |
| $\nu^\vee$ | the complement $(N - \nu_m, \dots, N - \nu_1)$ of $\nu$ in the box with $m$ rows of length $N$ | @sec:schf-tableaux |
| $a_\alpha$ | the alternant $\det(x_i^{\alpha_j})$ in $n$ variables | @sec:schf-alternants |
| $\delta$ | the staircase $(n - 1, \dots, 1, 0)$ | @sec:schf-alternants |
| $R_n$ | the ring of formal power series in $x_1, \dots, x_n, y_1, \dots, y_n$ | @sec:schf-bialternant |
| $\tilde{s}_\lambda$ | the quotient $a_{\lambda+\delta}/a_\delta$, before it is known to be $s_\lambda$ | @sec:schf-bialternant |
| $h(c)$ | the hook length of the cell $c$ | @sec:schf-hook-content |
| $\operatorname{ct}(c)$ | the content $j - i$ of the cell $c = (i, j)$ | @sec:schf-hook-content |
| $n(\lambda)$ | the sum $\sum_i (i - 1) \lambda_i$ | @sec:schf-hook-content |
