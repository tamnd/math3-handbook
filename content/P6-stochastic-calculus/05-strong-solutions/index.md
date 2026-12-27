---
title: "Strong solutions of stochastic differential equations"
---

An ordinary differential equation $x' = b(x)$ says how a state moves. A stochastic differential equation adds noise whose size may depend on the state: $dX_t = b(X_t) \, dt + \sigma(X_t) \, dB_t$. This chapter asks when such an equation has a unique solution. @fig:ssde-gbm shows twenty solutions of the equation of a stock price from @ex:ssde-stock.

::: figure fig:ssde-gbm {fig=p6-ssde-gbm width=0.95}
Twenty paths of geometric Brownian motion with $\mu = 0.05$, $\sigma = 0.2$ and $S_0 = 100$ on $[0, 10]$ (thin), the mean $100 e^{0.05 t}$ (solid) and the median $100 e^{0.03 t}$ (dashed). At $t = 10$ the mean is $164.87$ and the median $134.99$.
:::

For Lipschitz coefficients the answer is the theorem of Itô (Section 5.3). The solution is continuous in the start and the time (Section 5.4) and Markov (Section 5.5). Linear equations are solved in closed form (Section 5.6). Sections 5.7 and 5.8 relax the growth and the smoothness of the coefficients. Section 5.9 proves that the scheme of Euler and Maruyama has the strong order $\frac12$.

## Goals

After this chapter you can:

- state what a strong solution and pathwise uniqueness are;
- prove existence and uniqueness for Lipschitz coefficients by Picard's iteration and Grönwall's lemma;
- build a flow of solutions and prove the Markov property;
- solve linear equations;
- rule out explosion with a Lyapunov function;
- prove pathwise uniqueness for the equation of Cox, Ingersoll and Ross;
- simulate an equation and measure the order of the scheme.

## Prerequisites

From Chapter 2: the integral against a semimartingale (@def:itoi-semimartingale-integral) under the condition @eq:itoi-local-condition, the Itô isometry (@cor:itoi-isometry), the rules of @prop:itoi-stopping, left sums (@prop:itoi-riemann), and the Wiener integral (@prop:itoi-wiener-gaussian) with @ex:itoi-ou and @ex:itoi-bridge. From Chapter 3: Itô's formula (@thm:itof-ito, @cor:itof-time), the product rule (@thm:itof-product) and the stochastic exponential (@thm:itof-exponential). From Chapter 4: the inequality of Burkholder, Davis and Gundy (@thm:bdg-bdg). From P3: the law of large numbers (@prop:brown-lln). From P4: hitting times (@prop:ctm-hitting-times), Doob's inequality (@prop:ctm-doob), the theorem of Kolmogorov and Chentsov on the cube (@thm:bmc-chentsov-fields), and the Gaussian processes of @def:gpr-ou and @def:gpr-bridge. From N6: the π-λ theorem (@thm:salg-pi-lambda) and dominated convergence (@thm:mct-dominated).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions (@def:ctm-usual-conditions), and $B = (B^1, \dots, B^m)$ is an $(\mathcal{F}_t)$ Brownian motion in $\mathbb{R}^m$ (@def:bmc-brownian-rd), so that $\langle B^j, B^k \rangle_t = \delta_{jk} t$. For a $d \times m$ matrix $s$, $\lvert s \rvert = (\sum_{i, j} s_{ij}^2)^{1/2}$, and $\lvert x \rvert$ is the Euclidean norm of $x \in \mathbb{R}^d$.
