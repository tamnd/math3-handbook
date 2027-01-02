---
title: Exercises
---

::: exercise exr:ctrb-four-ranks {level=1}
Compute the rank of $\mathcal{C}(A, b)$ for these four pairs, and say which are controllable.

1. $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $b = e_1$.
2. $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $b = e_2$.
3. $A = \operatorname{diag}(1, 2)$, $b = (1, 1)^{\mathsf T}$.
4. $A = I_2$, $b = (1, 1)^{\mathsf T}$.
:::

::: exercise exr:ctrb-reachable-space {level=1}
Let $A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ and $b = (1, 0, 1)^{\mathsf T}$. Find the space $R_T(0)$ and an equation for it.
:::

::: exercise exr:ctrb-scalar-gramian {level=1}
For $x' = -x + u$, compute $W_T$ and its limit $W_\infty$, and check @eq:ctrb-lyapunov. What is the least energy from $0$ to $1$, and from $1$ to $0$, in the time $T$? What happens as $T \to \infty$?
:::

::: exercise exr:ctrb-diagonal {level=1}
Let $A = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ be real and $b \in \mathbb{R}^n$. Show that $(A, b)$ is controllable if and only if the $\lambda_i$ are distinct and each $b_i \ne 0$.
:::

::: exercise exr:ctrb-two-inputs {level=2}
Let $\lambda$ be an eigenvalue of $A$ with two linearly independent eigenvectors. Show that $(A, B)$ controllable implies $\operatorname{rank} B \ge 2$.
:::

::: exercise exr:ctrb-double-integrator-cost {level=2}
For the double integrator, find the least energy that steers $(a, b)$ to $0$ in the time $T$. Check it against @ex:ctrb-double-integrator for $(a, b) = (1, 0)$.
:::

::: exercise exr:ctrb-gramian-grows {level=2}
1. Show that $W_T \le W_{T'}$ in the order of quadratic forms for $0 < T \le T'$.
2. Let $P$ be positive definite. Show that $x^{\mathsf T} P^{-1} x = \max_y \big( 2 x^{\mathsf T} y - y^{\mathsf T} P y \big)$.
3. Conclude that $W_{T'}^{-1} \le W_T^{-1}$ when $(A, B)$ is controllable, and compare with the argument by controls in @sec:ctrb-cost.
:::

::: exercise exr:ctrb-bbt {level=2}
Show that $(A, B)$ is controllable if and only if $(A, B B^{\mathsf T})$ is controllable.
:::

::: exercise exr:ctrb-broom-form {level=2}
The broom on a cart has the state $(z, z', \theta, \theta')$ with $z'' = u$ and $\theta'' = (g/\ell) \theta - u/\ell$. Find $\chi_A$, the vectors $v_1, \dots, v_4$ of the proof of @thm:ctrb-companion, and the equation @eq:ctrb-order-n.
:::

::: exercise exr:ctrb-triple-integrator {level=2 compute=true}
Take three integrators in a row: $x_1' = x_2$, $x_2' = x_3$, $x_3' = u$.

1. Compute $W_T$ and $\det W_T$, and the diagonal entries of $W_T^{-1}$.
2. Show that $T^5 / (720 + 192 T^2 + 9 T^4) \le \lambda_{\min}(W_T) \le T^5 / 720$.
3. Compute $\lambda_{\min}(W_T) / T^5$ for $T = 1, 0.1, 0.01$ with a program, and compare with @prop:ctrb-short-time.
:::

::: exercise exr:ctrb-discrete-steps {level=2}
Let $x_{k+1} = A x_k + b u_k$ with $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $b = e_2$. Steer $x_0 = (1, 0)$ to $0$ in two steps. Why is one step not enough?
:::

::: exercise exr:ctrb-two-systems {level=3}
Two systems $y' = A_1 y + b_1 u$ in $\mathbb{R}^{n_1}$ and $z' = A_2 z + b_2 u$ in $\mathbb{R}^{n_2}$ share one control $u$. Show that the joint system for $x = (y, z)$ is controllable if and only if both pairs $(A_i, b_i)$ are controllable and $A_1$ and $A_2$ have no common complex eigenvalue. What does this say about the two pendulums of @sec:ctrb-opening?
:::

::: exercise exr:ctrb-energy-ball {level=3}
Let $(A, B)$ be controllable and $T > 0$. Show that the states reached from $0$ at the time $T$ by controls with $\int_0^T |u|^2 \le 1$ form the ellipsoid $x^{\mathsf T} W_T^{-1} x \le 1$. Conclude that these controls do not reach all of $\mathbb{R}^n$.
:::

::: exercise exr:ctrb-flat {level=3}
Let $b(t) = e^{-1/t}$ for $t > 0$ and $b(t) = 0$ for $t \le 0$. This $b$ is in $C^\infty$, and all its derivatives vanish at $0$. Take $x' = b(t) u$ with $n = m = 1$.

1. Show that $B_i(0) = 0$ for all $i$ in @thm:ctrb-silverman.
2. Show that the system is controllable on $[-1, 1]$ but not on $[-1, 0]$.
3. Why does this not contradict the converse for analytic data?
:::

::: exercise exr:ctrb-positive-control {level=3}
For the double integrator with $0 \le u \le 1$, show that the states that can be steered to $0$ are $0$ and the states with $x_2 < 0$ and $x_1 \ge x_2^2 / 2$. Why does @thm:ctrb-bounded not apply?
:::

::: exercise exr:ctrb-polynomial-control {level=3}
Let $(A, B)$ be controllable and $T > 0$.

1. Show that there is an $N$ such that for all $x^0, x^1$ a control whose entries are polynomials of degree at most $N$ in $t$ steers $x^0$ to $x^1$ in the time $T$. Use @thm:weierstrass-approximation.
2. For $x_1' = x_2$, $x_2' = -x_1 + u$ and $T = 2\pi$, show that degree $1$ is not enough and degree $2$ is enough.
:::

::: exercise exr:ctrb-lean-rank {level=2 lean=true}
In Lean with Mathlib, prove that the change of coordinates $x = Sz$ with an invertible $S$ does not change the rank of $[B, AB]$: the new pair $(S^{-1} A S, S^{-1} B)$ gives a matrix of the same rank. Use `Matrix.fromCols`, `Matrix.mul_fromCols` and `Matrix.rank_mul_eq_right_of_isUnit_det`.
:::

## Talk about it

- Two pendulums of nearly equal length can be balanced in theory. What do @eq:ctrb-pendulum-det and @prop:ctrb-short-time suggest about the force in practice?
- The controllable pairs are open and dense (@prop:ctrb-generic), yet the tanks with the inflow in the middle are not controllable. Which features of real designs put a pair in the thin set?
- The satellite moves along its orbit cheaply if it may wait. Find another system where waiting makes a move cheap, and one where waiting does not help.
