---
title: Summary
---

- The QR algorithm $A_{k - 1} - s_k I = Q_k R_k$, $A_k = R_k Q_k + s_k I$ is simultaneous iteration on $I$; its last row runs inverse iteration with the shift $s_k$ (@sec:qra-subspace).
- Reflections reduce $A$ to Hessenberg form in $10 n^{3} / 3$ flops, and a symmetric matrix to tridiagonal form in $4 n^{3} / 3$, with a small backward error (@thm:qra-hessenberg-reduction).
- A QR step on a Hessenberg matrix costs $6 n^{2}$ flops (@prop:qra-step-cost). By the implicit Q theorem the first column of $Q$ fixes the step for an unreduced matrix (@thm:qra-implicit-q).
- The Rayleigh shift converges locally quadratically, and cubically for symmetric matrices (@thm:qra-rayleigh-quadratic), but it can stall (@prop:qra-rayleigh-fails). The Wilkinson shift converges for every symmetric tridiagonal matrix (@thm:qra-wilkinson-global).
- The Francis step takes two conjugate shifts in real arithmetic by chasing a bulge (@def:qra-francis-step, @prop:qra-double-shift-real). Deflation costs one rounding (@prop:qra-deflation), and exceptional shifts break cycles.
- Every real matrix has a real Schur form (@thm:qra-real-schur). Eigenvectors follow by back substitution (@alg:qra-schur-vectors), and polynomial roots as eigenvalues of the companion matrix.
- Divide and conquer splits a tridiagonal matrix into halves and a rank-one change, whose eigenvalues are the roots of the secular equation (@thm:qra-secular). It costs about $4 n^{3} / 3$ flops (@prop:qra-cuppen-cost).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\bar Q_k$ | the product $Q_1 \cdots Q_k$ of the orthogonal factors of $k$ QR steps | @sec:qra-subspace |
