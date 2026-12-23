---
title: Summary
---

- $SU(2)$ has one irreducible representation $V_m$ in each dimension $m + 1$, on the polynomials of degree $m$ in two variables. $V_m$ is a representation of $SO(3)$ exactly for even $m$ (@thm:sutw-irreducible).
- The character of $V_m$ at $d(t)$ is $\sin((m+1)t)/\sin t$, and $d(t)$ is the turn by $2t$. A class function has the mean $\frac2\pi\int_0^\pi f(t)\sin^2 t \, dt$ (@thm:sutw-integration).
- The $\chi_m$ are orthonormal and complete (@thm:sutw-complete). The character determines the representation (@cor:sutw-multiplicity).
- $V_m \otimes V_n = V_{m+n} \oplus V_{m+n-2} \oplus \dots \oplus V_{|m-n|}$, with the explicit maps $T_r$ (@thm:sutw-clebsch-gordan).
- $\mathcal{P}_l = \mathcal{H}_l \oplus |v|^2\mathcal{H}_{l-2} \oplus \cdots$ and $\mathcal{H}_l \cong V_{2l}$. On the sphere the $\mathcal{H}_l$ are orthogonal, and their sum is dense in $L^2$ (@thm:sutw-harmonics).
- The Casimir element is $-\frac14m(m+2)$ on $V_m$. On functions on the sphere it is the Laplace-Beltrami operator, with the value $-l(l+1)$ on $\mathcal{H}_l$ (@prop:sutw-casimir).
- The Wigner matrices have an explicit formula (@thm:sutw-wigner-formula), and their middle entries are Legendre polynomials (@prop:sutw-middle). The recursion keeps the digits (@alg:sutw-wigner-d).
- $V_m$ has the real type for even $m$ and the quaternionic type for odd $m$. The integral of $\chi(g^2)$ is $1$, $0$ or $-1$ and tells the type (@thm:sutw-indicator).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\chi_V$, $\chi_m$ | the characters of $V$ and of $V_m$ | @sec:sutw-representations |
| $V_m$, $p_j$ | the polynomials of degree $m$ in $z_1, z_2$, and their basis | @sec:sutw-irreducible |
| $d(t)$, $r(\beta)$ | the elements over the turns by $2t$ about the $z$-axis and by $\beta$ about the $y$-axis | @sec:sutw-irreducible |
| $\Omega$, $T_r$ | the operator on polynomials in $z, w$, and the maps $V_m \otimes V_n \to V_{m+n-2r}$ | @sec:sutw-clebsch-gordan |
| $L$, $L_S$ | the Laplacian of $\mathbb{R}^3$ and the Laplace-Beltrami operator of $S^2$ | @sec:sutw-harmonics |
| $\mathcal{P}_l$, $\mathcal{H}_l$ | the homogeneous and the harmonic polynomials of degree $l$ | @sec:sutw-harmonics |
| $C$ | the Casimir element $X_1^2 + X_2^2 + X_3^2$ | @sec:sutw-harmonics |
| $D^m(g)$ | the Wigner matrix of $g$ on $V_m$ | @sec:sutw-wigner |
| $P_l$ | the Legendre polynomial of degree $l$ | @sec:sutw-wigner |
