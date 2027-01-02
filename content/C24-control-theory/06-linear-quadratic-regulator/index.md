---
title: "The linear quadratic regulator and the Riccati equation"
---

Chapter 4 placed the roots of a closed loop where we wanted them, but it did not say where we should want them. Fast roots bring the state back quickly and need large forces. This chapter puts a price on both and asks for the law with the least total price. For a linear system and a quadratic price the best law is a linear feedback $u = Kx$, and $K$ comes from a matrix equation of Riccati.

::: figure fig:lqrg-tradeoff {fig=c24-lqrg-tradeoff width=0.95}
The double integrator $x'' = u$ from $x(0) = 1$ at rest, under the optimal law for the price $\int_0^\infty (x^2 + \rho u^2) \, dt$. (a) The place $x(t)$ for $\rho = 100$, $1$ and $0.01$. (b) The force $u(t)$ for the same three prices. A cheaper force brings the mass home sooner and pushes much harder at the start. In (b) the dashed curve for $\rho = 100$ starts at $-0.1$ and lies almost on the axis.
:::

The chapter first solves the problem on a finite interval by completing a square, and shows that the Riccati equation is a linear system in disguise. On an infinite interval it finds the algebraic Riccati equation, its least solution and its stabilizing solution, and the Hamiltonian matrix that gives the second one by linear algebra. Kleinman's method solves the equation with a sequence of Lyapunov equations, and it converges like Newton's method. The optimal law tolerates a large error in the gain. The chapter ends in discrete time, with the Riccati map and with gradient descent on the gain itself, the method that learns a law from data.

## Goals

After this chapter you can:

- solve a linear quadratic problem on a finite interval with the matrix Riccati equation, and prove that the feedback law is the only optimal control;
- find the optimal law on an infinite interval, and decide with stabilizability and detectability whether it stabilizes;
- compute the stabilizing solution of the algebraic Riccati equation from the stable subspace of the Hamiltonian matrix, and by Kleinman's method;
- prove that the optimal law keeps the loop stable when the gain is multiplied by any factor above $\tfrac12$;
- solve the discrete problem with the Riccati map, and explain why gradient descent on the gain converges although the cost is not convex.

## Prerequisites

From Chapter 1 you need control systems, admissible controls and their solutions (@def:fbck-admissible, @def:fbck-solution, @thm:fbck-caratheodory), linear systems with integrable coefficients (@prop:fbck-linear), sampling (@prop:fbck-sampling), Hurwitz matrices (@def:fbck-hurwitz) and the test of Routh and Hurwitz (@thm:fbck-routh). From Chapter 3 you need observability (@def:obsv-observable, @thm:obsv-kalman), the kernels of the observability matrices (@eq:obsv-kernels) and detectability (@def:obsv-detectable, @thm:obsv-detectable). From Chapter 4 you need stabilizability (@def:stbz-stabilizable, @thm:stbz-stabilizable), the double integrator (@ex:stbz-double-integrator), the formula of Ackermann (@thm:stbz-ackermann) and the broom on the cart (@eq:stbz-cart, @ex:stbz-cart-gains). From N4 you need maximal solutions and blow-up (@thm:exu-maximal, @thm:exu-blowup, @prop:exu-c1-lipschitz) and the Lyapunov equation (@thm:lyap-equation). From A2 you need the generalized eigenspaces (@def:jor-generalized-eigenspace, @thm:jor-decomposition), the exponential of a matrix and its limit (@cor:jor-stability), the Sylvester equation (@cor:tp-sylvester) and square roots of positive operators (@thm:spec-square-root). You also need the formula of Gelfand for the spectral radius (@thm:man-gelfand). From C4 you need the inequality of Polyak and Łojasiewicz ([[polyak-lojasiewicz-inequality]]).
