---
title: Summary
---

- The Legendre map sends a velocity $v$ to the covector $p = \partial L/\partial v$ (@def:hmec-legendre-map). It is a local diffeomorphism when $L$ is regular, and a diffeomorphism $TQ \to T^*Q$ when $L$ is hyperregular (@def:hmec-hyperregular). A natural system has $p = Wv$ and is hyperregular (@prop:hmec-natural-legendre).
- The Legendre transform of a strictly convex function that grows faster than linear functions has the inverse gradient, and its transform is the first function (@prop:hmec-legendre-involution). Newton's method needs an interval around the solution to be safe (@alg:hmec-legendre).
- With $H = p \cdot v - L$, Lagrange's equations become $q' = \partial H/\partial p$ and $p' = -\partial H/\partial q$ (@thm:hmec-hamilton-equations). For a natural system $H = T + U$. The function $H$ is constant if it does not contain $t$.
- The equations say $i_{X_H}\omega = dH$ with $\omega = -d\lambda$, so they have one form in all natural charts (@prop:hmec-coordinates). The sphere with its area form is also a phase space (@prop:hmec-sphere).
- The motions keep $\omega$ and the volume of phase space, also when $H$ depends on $t$ (@thm:hmec-liouville). Friction $-cp$ shrinks the volume by the factor $e^{-nct}$ (@prop:hmec-damped).
- A bounded region that a map keeps, with a map that keeps the volume, has states that come back infinitely often in each open set (@thm:hmec-poincare-recurrence). The theorem gives no useful time.
- The canonical momentum of a charge is $m\mathbf{v} + e\mathbf{A}$. A change of $\mathbf{A}$ by a gradient changes $p$ and no motion (@prop:hmec-magnetic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{F}L$ | the Legendre map $TQ \to T^*Q$ | @sec:hmec-opening |
| $p = (p_i)$ | the conjugate momentum, a covector | @sec:hmec-opening |
| $W$ | the matrix of the second derivatives of $L$ in $v$ | @sec:hmec-opening |
| $f$, $g$ | a convex function and its Legendre transform | @sec:hmec-legendre |
| $H$ | the Hamiltonian function | @sec:hmec-equations |
| $J$ | the matrix with $\mathbf{x}' = J\nabla H$ | @sec:hmec-equations |
| $\nu$, $\ell$ | the angular frequency of small swings, and the length of a pendulum | @sec:hmec-equations |
| $\lambda$, $\omega$ | the tautological one-form, and $\omega = -d\lambda$ | @sec:hmec-symplectic |
| $X_H$ | the Hamiltonian vector field | @sec:hmec-symplectic |
| $\Phi_{t,s}$, $P_{t,s}$ | the map of the states from the time $s$ to the time $t$, and the open set of the states where it is defined | @sec:hmec-liouville |
| $\Phi_t$ | the flow, when $H$ does not depend on $t$ | @sec:hmec-liouville |
| $\operatorname{vol}$ | the Liouville volume | @sec:hmec-liouville |
| $c$ | the damping constant | @sec:hmec-liouville |
| $\Phi$, $V$, $K$ | a map that keeps volume, the volume of a box, a cube or a ball | @sec:hmec-recurrence |
| $U_M$ | the effective potential energy for the angular momentum $M$ | @sec:hmec-examples |
| $\mathbf{A}$, $\phi$, $e$, $\chi$ | the potentials, the charge, and the function that changes them | @sec:hmec-examples |
