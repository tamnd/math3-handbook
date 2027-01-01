---
title: Summary
---

- For the double integrator with the price $\int (x_1^2 + \rho u^2) \, dt$, the best control is a linear feedback, and a law $u = Kx$ with $A + BK$ Hurwitz has the price $(x^0)^{\mathsf T} X x^0$ from a Lyapunov equation (@lem:lqrg-lyapunov).
- On a finite horizon, the matrix Riccati equation @eq:lqrg-riccati has a solution $P(t) \succeq 0$ on the whole interval. The least price is $(x^0)^{\mathsf T} P(0) x^0$, and the only optimal control is $u = -R^{-1} B^{\mathsf T} P x$ (@thm:lqrg-finite). Without $Q \succeq 0$ the solution can blow up.
- The Riccati equation is a linear system in disguise: $P = Y X^{-1}$ (@prop:lqrg-linear). For constant data the Hamiltonian matrix @eq:lqrg-hamiltonian has its eigenvalues in pairs $\lambda$, $-\lambda$ (@prop:lqrg-pairs).
- On an infinite horizon with $(A, B)$ stabilizable, the finite solutions increase to the least solution $P \succeq 0$ of the algebraic Riccati equation, and $u = -R^{-1} B^{\mathsf T} P x$ is the only optimal control (@thm:lqrg-infinite). With $(Q, A)$ detectable the loop is Hurwitz and $P$ is the only solution $P \succeq 0$ (@thm:lqrg-detectable).
- The stable subspace of the Hamiltonian matrix is the graph of the stabilizing solution (@lem:lqrg-stable-subspace). For $Q = C^{\mathsf T} C$ this solution exists exactly under stabilizability and the rank condition @eq:lqrg-axis-rank on the imaginary axis (@thm:lqrg-hamiltonian).
- Kleinman's method solves one Lyapunov equation a step. From a stabilizing gain, all gains stabilize, the prices decrease, and the convergence is quadratic (@thm:lqrg-kleinman).
- The optimal law keeps the loop Hurwitz for each gain factor $\mu > \frac12$, and $\frac12$ is sharp (@thm:lqrg-margin).
- In discrete time the Riccati map @eq:lqrg-riccati-map gives the finite horizon (@prop:lqrg-discrete-finite). Under conditions (a) and (b) it has exactly one fixed point $P \succeq 0$, its iterates converge to $P$ from each start, and the gain of $P$ stabilizes (@thm:lqrg-discrete).
- The expected price $C(K)$ of a gain is not convex, but $\nabla C = 2 E_K \Sigma_K$ and $C$ satisfies the inequality of Polyak and Łojasiewicz (@thm:lqrg-gradient). So the gradient flow and gradient descent with a small step converge to the optimal gain at a linear rate (@thm:lqrg-policy).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\rho$ | the weight of the force in the price of the opening | @sec:lqrg-opening |
| $Q$, $R$, $S$ | the weights of the state, of the control and of the end state | @sec:lqrg-finite |
| $x^0$ | the start of a motion in continuous time | @sec:lqrg-opening |
| $P(t)$ | the solution of the matrix Riccati equation | @sec:lqrg-finite |
| $G$ | the matrix $B R^{-1} B^{\mathsf T}$ | @sec:lqrg-infinite |
| $H$ | the Hamiltonian matrix of the problem | @sec:lqrg-hamiltonian |
| $J$ | the price of a control, with the index $T$ or $N$ on a finite horizon; in the sections on the Hamiltonian matrix, the matrix with the blocks $0$, $I$, $-I$, $0$ | @sec:lqrg-opening, @sec:lqrg-hamiltonian |
| $N$ | the symmetric matrix of the lemma on the stable subspace, the number of steps of a finite horizon in discrete time, and the weight of the cross term of an exercise | @sec:lqrg-subspace, @sec:lqrg-discrete, @exr:lqrg-cross-term |
| $\operatorname{Ric}$ | the map $X \mapsto A^{\mathsf T} X + X A - X G X + Q$, the left side of the algebraic Riccati equation | @sec:lqrg-infinite |
| $\Pi(T)$ | the solution on $[0, T]$ with $S = 0$, taken at $t = 0$ | @sec:lqrg-infinite |
| $P_i$, $K_i$ | the price matrix and the gain of step $i$ of Kleinman's method | @sec:lqrg-kleinman |
| $x_0$ | the start in discrete time | @sec:lqrg-discrete |
| $\Pi_k$ | the iterate $\mathcal{F}^k(0)$, the price matrix of $k$ steps with $S = 0$ | @sec:lqrg-discrete |
| $\mathcal{F}$ | the Riccati map of discrete time | @sec:lqrg-discrete |
| $M_X$, $K_X$ | the matrix $R + B^{\mathsf T} X B$ and the gain $-M_X^{-1} B^{\mathsf T} X A$ | @sec:lqrg-discrete |
| $A_K$ | the matrix $A + BK$ of the closed loop in discrete time | @sec:lqrg-discrete |
| $W$ | the covariance of the noise in the dual problem of the filter | @sec:lqrg-discrete |
| $\Sigma_0$ | the matrix $\mathbb{E}[x_0 x_0^{\mathsf T}]$ of the random start | @sec:lqrg-policy |
| $C(K)$ | the expected price of the gain $K$ | @sec:lqrg-policy |
| $K^*$ | the gain with the least expected price $C^*$ | @sec:lqrg-policy |
| $\mathcal{S}$ | the set of the gains with all eigenvalues of $A + BK$ in the open unit disc | @sec:lqrg-policy |
| $P_K$, $\Sigma_K$ | the price matrix and the sum of the state covariances of the gain $K$ | @sec:lqrg-policy |
| $M_K$ | the matrix $R + B^{\mathsf T} P_K B$ | @sec:lqrg-policy |
| $E_K$ | the matrix $(R + B^{\mathsf T} P_K B) K + B^{\mathsf T} P_K A$ in the gradient | @sec:lqrg-policy |
| $\mathcal{L}_c$ | the sublevel set $\{ K \in \mathcal{S} : C(K) \le c \}$ | @sec:lqrg-policy |
