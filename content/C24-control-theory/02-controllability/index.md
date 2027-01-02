---
title: "Controllability and the Kalman rank condition"
---

Chapter 1 asked which states a control can reach. For the linear system $x' = Ax + Bu$ with $n$ states and $m$ inputs this chapter gives the full answer. Without a bound on the control, the answer does not depend on the time that we allow. It depends only on the rank of one matrix of size $n \times nm$, which we can compute by hand or with exact arithmetic. The opening example is a cart that carries two pendulums, and the rank test tells when one push can balance both.

::: figure fig:ctrb-two-pendulums {fig=c24-ctrb-two-pendulums width=0.6}
A cart with two inverted pendulums of the lengths $\ell_1$ and $\ell_2$. The control $u$ is the acceleration of the cart, and $\theta_1$ and $\theta_2$ are the angles of the rods from the vertical.
:::

The chapter first finds the reachable set with a Gramian, an integral of matrices, and the control of least energy. Then it proves the rank condition of Kalman and the eigenvector test of Hautus. It splits each system into a part that we can steer and a part that we cannot, and it puts a system with one input into a normal form. After that it treats coefficients that change with time, nonlinear systems near a solution, controls with a bound, and the cost of a short time.

## Goals

After this chapter you can:

- compute the reachable set of a linear system and the control of least energy that steers one state to another;
- decide controllability by the rank of $[B, AB, \dots, A^{n-1} B]$ and by the rank of $[\lambda I - A, B]$ at the eigenvalues;
- split a pair $(A, B)$ into a controllable part and a part that no control reaches, and put a controllable pair with one input into its controller form;
- prove controllability on an interval for coefficients that change with time, and local controllability of a nonlinear system near a solution;
- decide when controls with $|u_i| \le 1$ bring each state to rest, and estimate the energy that a short time costs.

## Prerequisites

From Chapter 1 you need control systems and admissible controls (@def:fbck-control-system, @def:fbck-admissible), linear equations with integrable data and the principal matrix (@prop:fbck-linear), and, for @sec:ctrb-time-varying, the endpoint map (@thm:fbck-variational). From A1 and A2 you need the rank, the Cayley-Hamilton theorem (@thm:minp-cayley-hamilton), cyclic subspaces and companion matrices (@thm:rcf-cyclic-companion, @cor:rcf-cyclic-test), and the Jordan form (@thm:jor-existence). From N4 you need the matrix exponential (@prop:lsys-exp-derivative) and the power series solutions of linear equations (@thm:frob-analytic). From N2 and N6 you need the inverse function theorem (@thm:inverse-function) and the space $L^2$ (@thm:lsp-projection). @sec:ctrb-bounded separates convex sets as in C4 (@prop:cvxs-disjoint-separation, @thm:cvxs-separation). @sec:ctrb-cost uses the equation of Sylvester from A2 (@cor:tp-sylvester), and one exercise uses the theorem of Weierstrass from N1 (@thm:weierstrass-approximation).
