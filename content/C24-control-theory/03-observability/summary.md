---
title: Summary
---

- A station that measures the angle of a satellite sees the whole state, and a station that measures the distance misses the angle (@sec:obsv-opening).
- Two starts give the same output if and only if their difference lies in $N(C, A) = \ker \mathcal{O}(C, A) = \ker M_T$. This subspace is the largest invariant subspace of $A$ in $\ker C$, and the pair is observable if and only if $\operatorname{rank} \mathcal{O}(C, A) = n$ (@thm:obsv-kalman). The Gramian $M_T$ recovers the start from the output (@prop:obsv-reconstruction).
- $(C, A)$ is observable if and only if $(A^{\mathsf T}, C^{\mathsf T})$ is controllable. The map $F$ is onto exactly when the observability inequality holds for the dual pair (@eq:obsv-inequality, @thm:obsv-duality).
- The pair is observable if and only if no eigenvector of $A$ lies in $\ker C$ (@prop:obsv-hautus). It is detectable if and only if each eigenvalue of $A_N$ has a negative real part (@thm:obsv-detectable).
- Each system splits into four parts, and only the part that is reached and seen enters $G(s) = C(sI - A)^{-1} B + D$ and the Markov parameters $h_k$ (@thm:obsv-four-parts, @prop:obsv-external).
- Each proper rational matrix has a realization (@prop:obsv-realization). A realization is minimal if and only if it is controllable and observable, and two minimal realizations differ by exactly one change of coordinates (@thm:obsv-minimal).
- A sequence $h_k$ has a realization if and only if the ranks of the block Hankel matrices $H_{r,s}$ have a common bound. Then a factorization of $H_{K,K}$ and the shifted matrix $H^\sigma_{K,K}$ give a minimal realization (@thm:obsv-ho-kalman).
- Samples with the step $h$ keep observability when no two different eigenvalues of $A$ give the same $e^{\lambda h}$ (@prop:obsv-sampling). For a nonlinear system, $n$ independent derivatives $D(L_f^k g_j)(x^0)$ separate the starts near $x^0$ (@thm:obsv-nonlinear).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{O}(C, A)$ | the observability matrix with the blocks $C, CA, \dots, CA^{n-1}$ | @sec:obsv-observability |
| $N(C, A)$ | the unobservable subspace, the kernel of $\mathcal{O}(C, A)$ | @sec:obsv-observability |
| $M_T$ | the observability Gramian on $[0, T]$ | @sec:obsv-observability |
| $F$ | the map from a control $u \in L^2(0, T; \mathbb{R}^m)$ to $\int_0^T e^{A(T - t)} B u(t) \, dt$ | @sec:obsv-duality |
| $A_N$ | the matrix of $A$ on $N$ in a basis $V$ of $N$, with $AV = V A_N$ | @sec:obsv-detectability |
| $\Psi(t)$ | the impulse response $C e^{At} B$ | @sec:obsv-external |
| $G(s)$ | the rational matrix $C(sI - A)^{-1} B + D$ | @sec:obsv-external |
| $h_k$ | the Markov parameter $C A^{k-1} B$ | @sec:obsv-external |
| $\mathcal{O}_K$, $\mathcal{C}_K$ | the matrices with the blocks $C, \dots, CA^{K-1}$ and $B, \dots, A^{K-1} B$ | @sec:obsv-minimal |
| $H_{r,s}$ | the block Hankel matrix with the block $h_{i+j-1}$ at the place $(i, j)$ | @sec:obsv-hankel |
| $H^\sigma_{r,s}$ | the shifted block Hankel matrix with the block $h_{i+j}$ at the place $(i, j)$ | @sec:obsv-hankel |
| $L_f \varphi$ | the derivative $D\varphi \cdot f$ of $\varphi$ along $f$ | @sec:obsv-sampling |
