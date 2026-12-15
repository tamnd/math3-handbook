---
title: Summary
---

- A generalized eigenvector for $\lambda$ is killed by a power of $T - \lambda$. The kernels of $(T - \lambda)^k$ grow with $k$ and stop at $k = n$ or before, so the generalized eigenspace is $G_\lambda = \ker (T - \lambda)^n$ (@lem:jor-kernel-chain). It is invariant under $T$, and $T$ has only the eigenvalue $\lambda$ on it (@prop:jor-generalized-invariant).
- If $\chi_T$ splits, then $V$ is the direct sum of the generalized eigenspaces, and $\dim G_\lambda$ is the algebraic multiplicity of $\lambda$ (@thm:jor-decomposition). This is the primary decomposition of Chapter 5 with linear factors.
- A nilpotent operator has a basis of chains $N^{k-1} v, \dots, Nv, v$ (@thm:jor-nilpotent-structure). In the dot diagram, row $k$ has $r_{k-1} - r_k$ dots, with $r_k = \operatorname{rank} N^k$ (@prop:jor-dot-rows). So the ranks of the powers decide the lengths of the chains.
- Each operator whose characteristic polynomial splits has a Jordan basis, in which its matrix is a sum of Jordan blocks $J_k(\lambda) = \lambda I + N_k$ (@thm:jor-existence). The number of blocks for $\lambda$ is its geometric multiplicity, and the largest block is the exponent of $x - \lambda$ in $m_T$.
- The Jordan form is unique up to the order of the blocks: the number of blocks $J_k(\lambda)$ is $r_{k-1} - 2r_k + r_{k+1}$, with $r_k = \operatorname{rank}(T - \lambda)^k$ (@thm:jor-uniqueness). Two matrices with split characteristic polynomials are similar exactly when these ranks agree (@thm:jor-similarity).
- The Jordan form is not continuous: $N_n + \varepsilon E$ has $n$ distinct eigenvalues of size $|\varepsilon|^{1/n}$ (@prop:jor-perturbation). So programs compute it in exact arithmetic, and numerical work uses the Schur form.
- Powers and exponentials of a block have closed forms: the entries of $J_k(\lambda)^m$ are $\binom{m}{j} \lambda^{m-j}$, and those of $e^{t J_k(\lambda)}$ are $t^j e^{\lambda t}/j!$ (@prop:jor-power, @thm:jor-exp-block). The system $\mathbf{x}' = A\mathbf{x}$ is stable exactly when each eigenvalue has a negative real part, for each $A$ (@cor:jor-stability).
- A real matrix has a real Jordan form, with blocks $J_k(\lambda)$ for its real eigenvalues and blocks $C_k(a, b)$ for each pair $a \pm bi$ (@thm:jor-real).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G_\lambda(T)$ | the generalized eigenspace of $T$ for the eigenvalue $\lambda$ | @sec:jor-generalized |
| $J_k(\lambda)$ | the Jordan block of size $k$ with eigenvalue $\lambda$ | @sec:jor-existence |
| $C_k(a, b)$ | the real Jordan block with $k$ diagonal blocks for the pair $a \pm bi$ | @sec:jor-functions |
