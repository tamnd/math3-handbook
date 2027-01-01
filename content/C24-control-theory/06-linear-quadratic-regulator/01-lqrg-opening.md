---
title: How hard should the hand push?
---

A mass on a rail obeys $x'' = u$, where $u$ is the force of a hand. It starts at rest at the distance $1$ from its home $x = 0$. With $x_1 = x$ and $x_2 = x'$ this is the double integrator
$$ x' = Ax + Bu , \qquad A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix} , \qquad x(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$ {#eq:lqrg-double}
By @ex:stbz-double-integrator the closed loop of a law $u = k_1 x_1 + k_2 x_2$ has the polynomial $s^2 - k_2 s - k_1$, so each law with $k_1 < 0$ and $k_2 < 0$ brings the mass home. Large gains bring it home fast, but they need a large force. We put a price on both: the distance costs $x_1^2$ per unit of time, the force costs $\rho u^2$, and the total price is
$$ J = \int_0^\infty \bigl( x_1(t)^2 + \rho \, u(t)^2 \bigr) \, dt , $$ {#eq:lqrg-price}
with a fixed number $\rho > 0$. Which control gives the least price?

## The price of a linear law

For a law $u = Kx$ the price is a quadratic form in the start, and a Lyapunov equation gives it. Chapter 10 of N4 solves this equation for a positive definite right side (@thm:lyap-equation). Here the right side is often only semidefinite, so we prove the form that we need. Throughout, $M \succeq 0$ means that the symmetric matrix $M$ is [[positive-semidefinite]], and $M \succ 0$ that it is [[positive-definite]]. We write $M \preceq N$ for $N - M \succeq 0$.

::: lemma lem:lqrg-lyapunov (Lyapunov equation with a semidefinite right side) {lean="none: Mathlib has no integral formula for the Lyapunov equation"}
Let $F \in \mathbb{R}^{n \times n}$ be a Hurwitz matrix and let $M \in \mathbb{R}^{n \times n}$ be symmetric.

1. The equation $F^{\mathsf T} X + X F = -M$ has exactly one solution $X \in \mathbb{R}^{n \times n}$, namely $X = \int_0^\infty e^{F^{\mathsf T} t} M e^{Ft} \, dt$, and $X$ is symmetric.
2. If $M \succeq 0$, then $X \succeq 0$. If $M \succ 0$, then $X \succ 0$.
3. Each solution of $x' = Fx$ satisfies $\int_0^\infty x(t)^{\mathsf T} M x(t) \, dt = x(0)^{\mathsf T} X x(0)$.
:::

::: proof
By @cor:jor-stability, $e^{Ft} \to 0$ as $t \to \infty$. So there is $t_0 > 0$ with $\|e^{F t_0}\| \le \tfrac12$, in the spectral norm. Let $c = \max_{0 \le s \le t_0} \|e^{Fs}\|$. For $t = k t_0 + s$ with $k \in \mathbb{N}$ and $0 \le s < t_0$ we get $\|e^{Ft}\| \le \|e^{Fs}\| \, \|e^{F t_0}\|^k \le c \, 2^{-k} \le 2c \, e^{-\alpha t}$ with $\alpha = (\ln 2) / t_0$. So the integral converges absolutely, and $X$ is symmetric because $M$ is.

The derivative of $e^{F^{\mathsf T} t} M e^{Ft}$ is $F^{\mathsf T} e^{F^{\mathsf T} t} M e^{Ft} + e^{F^{\mathsf T} t} M e^{Ft} F$. We integrate it from $0$ to $T$ and let $T \to \infty$: the left side tends to $0 - M$, and the right side to $F^{\mathsf T} X + XF$. So $X$ is a solution. The eigenvalues $\lambda$ of $F^{\mathsf T}$ and $\mu$ of $F$ satisfy $\operatorname{Re} (\lambda + \mu) < 0$, so $\lambda + \mu \ne 0$. By @cor:tp-sylvester the equation has no other solution.

For part 3, $x(t) = e^{Ft} x(0)$, and $x(0)^{\mathsf T} X x(0) = \int_0^\infty x(t)^{\mathsf T} M x(t) \, dt$ by the formula for $X$. If $M \succeq 0$, the integrand is at least $0$, so $X \succeq 0$. If $M \succ 0$ and $x(0) \ne 0$, then $x(t) \ne 0$ because $e^{Ft}$ is invertible, the integrand is positive, and $X \succ 0$.
:::

For the law $u = Kx$ the closed loop is $x' = (A + BK) x$, and the integrand of @eq:lqrg-price is $x^{\mathsf T} (Q + K^{\mathsf T} \rho K) x$ with $Q = \operatorname{diag}(1, 0)$. So if $A + BK$ is Hurwitz, the price from the start $x^0$ is $(x^0)^{\mathsf T} X x^0$, where
$$ (A + BK)^{\mathsf T} X + X (A + BK) = -(Q + \rho K^{\mathsf T} K) . $$ {#eq:lqrg-price-lyapunov}

::: example ex:lqrg-two-laws (Two laws for the price with $\rho = 1$)
Take $\rho = 1$ and $K = (-1, -1)$. Then $F = A + BK$ has the rows $(0, 1)$ and $(-1, -1)$, and $Q + K^{\mathsf T} K$ has the rows $(2, 1)$ and $(1, 1)$. For $X$ with the rows $(a, b)$ and $(b, c)$,
$$ F^{\mathsf T} X + XF = \begin{bmatrix} -2b & a - b - c \\ a - b - c & 2b - 2c \end{bmatrix} . $$
@eq:lqrg-price-lyapunov gives $b = 1$, $c = \tfrac32$ and $a = \tfrac32$. The price from $x(0) = (1, 0)$ is $a = 1.5$.

Now take $K = (-1, -\sqrt2)$. The same steps give $b = 1$, $2 - 2\sqrt2 \, c = -2$ and $a - \sqrt2 \, b - c = -\sqrt2$, so $c = \sqrt2$, $a = \sqrt2$, and the price is $\sqrt2 = 1.41421$. This law is cheaper.
:::

@sec:lqrg-infinite proves that $u = -x_1 - \sqrt2 \, x_2$ is the best control of all for $\rho = 1$, and gives the best control for each $\rho$: it is $u = -\rho^{-1/2} x_1 - \sqrt2 \, \rho^{-1/4} x_2$. The program of this chapter computes its parts of the price.

| $\rho$ | $k_1$ | $k_2$ | $\int x_1^2$ | $\rho \int u^2$ | $J$ |
| --- | --- | --- | --- | --- | --- |
| $100$ | $-0.1$ | $-0.44721$ | $3.35410$ | $1.11803$ | $4.47214$ |
| $1$ | $-1$ | $-1.41421$ | $1.06066$ | $0.35355$ | $1.41421$ |
| $0.01$ | $-10$ | $-4.47214$ | $0.33541$ | $0.11180$ | $0.44721$ |

@fig:lqrg-tradeoff shows the three motions. Two things are strange. First, we asked for the best control among all functions of time, and the answer is a feedback law. Second, the law is linear in the state. Nobody asked for either property. The rest of the chapter explains both.

## When the loop is not stable

@lem:lqrg-lyapunov needs a Hurwitz matrix. Without it the equation can have a solution that is not the price. Take $n = 1$, $F = 1$ and $M = 1$. The equation $2X = -1$ has the solution $X = -\tfrac12$, but $x(t) = e^t x^0$ and $\int_0^\infty x(t)^2 \, dt = \infty$ for $x^0 \ne 0$. For the double integrator with $u = 0$ the equation $A^{\mathsf T} X + XA = -Q$ has no solution at all, since its entry $(1, 1)$ reads $0 = -1$, and the price is infinite because $x_1(t) = 1$ for all $t$.

::: check chk:lqrg-opening
1. Find the price of the law $u = -2 x_1 - 2 x_2$ for $\rho = 1$ from $x(0) = (1, 0)$.
2. For $n = 1$, $F = -3$ and $M = 6$, solve $F X + X F = -M$ and check the formula for $X$ as an integral.
3. Why does the price of a law $u = Kx$ depend on the start only through a quadratic form?
:::
