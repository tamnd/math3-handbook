---
title: Summary
---

- A canonical map keeps the symplectic form (@def:cano-canonical-transformation). Equivalently, it carries $X_{H \circ \Phi}$ to $X_H$ for every $H$ (@prop:cano-fields). One $H$ is not enough.
- Four tests agree: $\Phi^*\bar\omega = \omega$, all brackets are kept, $D^{\mathsf T}JD = J$, and $DJD^{\mathsf T} = J$ (@thm:cano-characterization, @prop:cano-linear).
- The bracket is $\{f, g\} = \omega(X_f, X_g) = X_gf$ (@def:cano-poisson-bracket). It satisfies Jacobi's identity (@thm:cano-jacobi-identity), and $[X_f, X_g] = -X_{\{f, g\}}$ (@prop:cano-bracket-fields).
- Along the motion $f' = \partial f/\partial t + \{f, H\}$ (@prop:cano-first-integral). The bracket of two integrals is an integral, but it can be a known one (@thm:cano-poisson-theorem).
- $\{M_1, M_2\} = M_3$ and its cyclic forms hold (@prop:cano-angular-brackets). For $H < 0$ the Kepler integrals $\mathbf{M}$ and $\mathbf{D}$ span a copy of $\mathfrak{so}(4)$ (@prop:cano-kepler-algebra).
- Hamiltonian flows and cotangent lifts are canonical (@prop:cano-cotangent-lift). A lifted symmetry has the function $\langle p, \xi_Q \rangle$ (@prop:cano-momentum-map).
- Near each point every symplectic form is $\sum dq^i \wedge dp_i$ in some chart (@thm:cano-darboux). In the plane an integral gives the chart (@prop:cano-darboux-planar).
- Symplectic Euler and Störmer-Verlet have canonical steps (@prop:cano-euler-canonical, @prop:cano-verlet-canonical). Their energy error stays level over long times in our runs, but the error of the position grows.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi$, $\Phi^*\bar\omega$ | a canonical map, and the pullback of a form | @sec:cano-opening |
| $J$, $P$ | the matrix of the form, and a linear canonical map | @sec:cano-opening |
| $K_a$, $L_a$ | a kick and a drift | @sec:cano-opening |
| $\{f, g\}$ | the Poisson bracket | @sec:cano-poisson |
| $\mathbf{M}$, $\mathbf{A}$, $\mathbf{D}$ | the angular momentum, the Runge-Lenz vector and its scaled form | @sec:cano-integrals |
| $D$ | the matrix of partial derivatives of a map | @sec:cano-tests |
| $\hat{h}$, $M_\xi$ | the cotangent lift, and a component of the momentum map | @sec:cano-tests |
| $S_h$ | one step of Störmer-Verlet | @sec:cano-integrators |
| $\tilde{H}$, $\tilde{H}_h$ | the modified Hamiltonian, and its first part | @sec:cano-link-c1 |
