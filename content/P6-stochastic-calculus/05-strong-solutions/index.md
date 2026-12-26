---
title: "Strong solutions of stochastic differential equations"
---

An ordinary differential equation $x' = b(x)$ says how a state moves. A stochastic differential equation adds noise whose size may depend on the state: $dX_t = b(X_t) \, dt + \sigma(X_t) \, dB_t$. Chapter 2 gave the integral that makes sense of the second term, and Chapter 3 gave the rules for computing with it. This chapter asks when such an equation has a solution, whether the solution is unique, and what it looks like.

The answer for Lipschitz coefficients is the theorem of Itô (Section 5.3), proved by Picard's iteration as for ordinary equations, with Doob's inequality in place of the supremum norm. The solution depends continuously on the start, and with the inequalities of Chapter 4 even jointly in the start and the time (Section 5.4). It is a Markov process (Section 5.5). Linear equations are solved in closed form (Section 5.6). Sections 5.7 and 5.8 relax the Lipschitz condition in two directions: growth, where a solution may explode, and smoothness, where the theorem of Yamada and Watanabe covers $\sigma(x) = \sqrt x$. Section 5.9 proves that the scheme of Euler and Maruyama converges with the strong order $\frac12$, and Section 5.10 compares this with Euler's method for ordinary equations.

## Goals

After this chapter you can:

- state what a strong solution and pathwise uniqueness are;
- prove existence and uniqueness for Lipschitz coefficients by Picard's iteration and Grönwall's lemma;
- find a version of the solution that is continuous in the start and the time, and prove the Markov property;
- solve linear equations, and compute the laws of geometric Brownian motion, the Ornstein-Uhlenbeck process and the bridge;
- decide whether a solution explodes with a Lyapunov function;
- prove pathwise uniqueness for the equation of Cox, Ingersoll and Ross;
- simulate an equation with the schemes of Euler and Maruyama and of Milstein, and measure their orders.

## Prerequisites

From Chapter 2: the integral against a semimartingale (@def:itoi-semimartingale-integral) under the condition @eq:itoi-local-condition, the Itô isometry (@cor:itoi-isometry), the rules of @prop:itoi-stopping, left sums (@prop:itoi-riemann), and the Wiener integral (@prop:itoi-wiener-gaussian) with @ex:itoi-ou and @ex:itoi-bridge. From Chapter 3: Itô's formula (@thm:itof-ito, @cor:itof-time), the product rule (@thm:itof-product) and the stochastic exponential (@thm:itof-exponential). From Chapter 4: the inequality of Burkholder, Davis and Gundy (@thm:bdg-bdg). From P4: Doob's inequality (@prop:ctm-doob), the theorem of Kolmogorov and Chentsov on the cube (@thm:bmc-chentsov-fields), and the Gaussian processes of @def:gpr-ou and @def:gpr-bridge. From N6: the π-λ theorem (@thm:salg-pi-lambda) and dominated convergence (@thm:mct-dominated).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions (@def:ctm-usual-conditions), and $B = (B^1, \dots, B^m)$ is an $(\mathcal{F}_t)$ Brownian motion in $\mathbb{R}^m$ (@def:bmc-brownian-rd), so that $\langle B^j, B^k \rangle_t = \delta_{jk} t$. For a $d \times m$ matrix $s$, $\lvert s \rvert = (\sum_{i, j} s_{ij}^2)^{1/2}$, and $\lvert x \rvert$ is the Euclidean norm of $x \in \mathbb{R}^d$.
