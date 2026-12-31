---
title: "Stabilization and pole placement"
---

Chapter 2 asked which states a control can reach, and Chapter 3 asked what an output shows of the state. This chapter uses both answers to build feedback laws. A law $u = Kx$ turns $x' = Ax + Bu$ into $x' = (A + BK) x$, and the roots of $\det(sI - A - BK)$ decide whether the closed loop settles. The opening example is a broom on a cart: four gains hold the broom upright and bring the cart home.

::: figure fig:stbz-cart {fig=c24-stbz-cart width=0.6}
The cart at the position $z$ on its rail, with the speed $z'$ and the acceleration $u$. The broom of length $\ell$ turns about an axis on the cart, and $\theta$ is its angle from the vertical, with the rate $\theta'$.
:::

The chapter first places the roots for one input with the formula of Ackermann, and then for several inputs with the lemma of Heymann. Then it shows that a law $u = Kx$ makes the closed loop stable exactly when the part of the system that the control cannot reach is stable by itself. When only an output is measured, an observer builds an estimate of the state, and the closed loop with the estimate has the roots of both parts. A law that uses only the present output can fail. The chapter ends with nonlinear systems, with integral action against a constant disturbance, and with one gain for a family of systems.

## Goals

After this chapter you can:

- compute the gain that gives a single-input pair a chosen characteristic polynomial, by the formula of Ackermann;
- decide whether a pair is stabilizable, by the eigenvalues and the test of Hautus, and compute a stabilizing gain with a Gramian;
- build an observer for a detectable pair, and join it to a state feedback by the separation principle;
- explain why a law that uses only the present output can fail, and what a dynamic law adds;
- stabilize a nonlinear system near an equilibrium by its linear part, and remove a constant disturbance with integral action;
- find one gain for a family of systems by a linear matrix inequality.

## Prerequisites

From Chapter 1 you need admissible controls, linear systems and feedback (@def:fbck-admissible, @prop:fbck-linear, @def:fbck-feedback), Hurwitz polynomials and matrices, and the test of Routh and Hurwitz (@def:fbck-hurwitz, @cor:fbck-hurwitz-minors). From Chapter 2 you need the Gramian (@def:ctrb-gramian, @thm:ctrb-image), the rank condition (@thm:ctrb-kalman), the decomposition and the test of Hautus (@thm:ctrb-decomposition, @thm:ctrb-hautus), and the controller form (@thm:ctrb-companion). From Chapter 3 you need duality and detectability (@thm:obsv-duality, @thm:obsv-detectable). From A2 you need the theorem of Cayley and Hamilton (@thm:minp-cayley-hamilton), the companion matrix (@thm:rcf-cyclic-companion), the Jordan form (@cor:jor-stability) and the Sylvester equation (@cor:tp-sylvester). From N4 you need the Lyapunov equation (@thm:lyap-equation), stability by the linear part (@cor:lyap-linearization) and the theorem of Chetaev (@thm:lyap-chetaev).
