---
title: The quadratic penalty method
---

Take the problem @eq:kkt-problem with equality constraints only: minimize $f(x)$ subject to $h(x) = 0$, where $h = (h_1, \dots, h_p)$ maps $\mathbb{R}^n$ to $\mathbb{R}^p$. A penalty method drops the constraint and charges a price for its violation instead.

::: definition def:ipm-quadratic-penalty (Quadratic penalty function)
For $\rho > 0$ the quadratic penalty function of the problem is
$$ P_\rho(x) = f(x) + \frac{\rho}{2} \lVert h(x) \rVert^2 . $$ {#eq:ipm-penalty}
The **quadratic penalty method** minimizes $P_\rho$ for an increasing sequence of values of $\rho$, each time from the last minimizer. An inequality $g_i(x) \le 0$ adds the term $\frac{\rho}{2} \max(0, g_i(x))^2$.
:::

::: lean def:ipm-quadratic-penalty
:::

::: algorithm alg:ipm-penalty (Quadratic penalty method) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and $h$ with their derivatives, a start $x_0$, a first penalty $\rho_0 > 0$, a factor $\kappa > 1$ and a count $N$ of rounds.
1. set $x = x_0$ and $\rho = \rho_0$
2. for $k = 0, 1, \dots, N - 1$:
3. | minimize $P_\rho$ by damped Newton (@alg:qnwt-damped-newton) from $x$, and set $x$ to the minimizer
4. | set $\nu = \rho \, h(x)$, the estimate of the multipliers
5. | set $\rho = \kappa \rho$
6. return $x$ and $\nu$
:::

Take $f(x, y) = x^2 + y^2$ and $h(x, y) = x + y - 1$. The solution is $(\frac12, \frac12)$, and the Lagrange condition $2x + \nu = 0$ there gives the multiplier $\nu^* = -1$. By symmetry the minimizer of $P_\rho$ has $x = y$, and $2x + \rho (2x - 1) = 0$ gives $x_\rho = y_\rho = \rho / (2 + 2\rho)$. This is $0.25$, $0.4545$, $0.4950$ and $0.4995$ for $\rho = 1$, $10$, $100$ and $1000$, and each minimization takes one Newton step, since $P_\rho$ is quadratic (`TestPenaltyExample`). The estimate $\rho \, h(x_\rho) = -\rho / (1 + \rho)$ tends to $\nu^* = -1$. @fig:ipm-penalty shows the level curves.

::: figure fig:ipm-penalty {fig=c4-ipm-penalty width=1}
The level curves $P_\rho = \min P_\rho + d$ for $d = 0.02$, $0.08$ and $0.2$ of the penalty function of $x^2 + y^2$ with the constraint $x + y = 1$, for $\rho = 1$, $10$ and $100$. The black point is the minimizer $x_\rho = y_\rho = \rho/(2 + 2\rho)$, and the hollow point is the solution $(\frac12, \frac12)$ on the grey line. The Hessian has the eigenvalues $2 + 2\rho$ across the line and $2$ along it, so the ellipses get thinner as $\rho$ grows.
:::

## Convergence

::: theorem thm:ipm-penalty-convergence (Convergence of the penalty method) {lean="none: Mathlib has no convergence results for penalty methods, and the proof of all three parts is long"}
Let $f$ and $h$ be continuous, and let $x^*$ be a global minimizer of $f$ on the set $\{ h = 0 \}$. Let $0 < \rho_0 < \rho_1 < \dots$ with $\rho_k \to \infty$, and let $x_k$ be a global minimizer of $P_{\rho_k}$.

1. The values $P_{\rho_k}(x_k)$ and $f(x_k)$ increase with $k$, they are at most $f(x^*)$, and $\lVert h(x_k) \rVert$ decreases.
2. Every limit point of $(x_k)$ is a global minimizer of $f$ on $\{ h = 0 \}$.
:::

The plan of the proof has three steps, and @exr:ipm-penalty-convergence-proof asks for the details.

1. Compare $x_k$ and $x_{k+1}$ in $P_{\rho_k}$ and in $P_{\rho_{k+1}}$, and add the two inequalities. This gives part 1 apart from the bound.
2. Since $h(x^*) = 0$, we have $f(x_k) + \frac{\rho_k}{2} \lVert h(x_k) \rVert^2 \le P_{\rho_k}(x^*) = f(x^*)$.
3. Along a subsequence $x_k \to \bar x$, step 2 gives $\lVert h(x_k) \rVert^2 \le 2 (f(x^*) - f(x_k)) / \rho_k \to 0$, so $h(\bar x) = 0$, and $f(\bar x) \le f(x^*)$.

In practice $x_k$ is a stationary point, not a global minimizer. The estimate of step 4 of @alg:ipm-penalty then gives the multipliers.

::: proposition prop:ipm-penalty-multiplier (The penalty estimates the multipliers) {lean="none: the limit of the multipliers needs a long argument with the rank of the Jacobian matrix"}
Let $f$ and $h$ be of class $C^1$, with the Jacobian matrix $J(x)$ of $h$. Let $\rho_k \to \infty$, $\nabla P_{\rho_k}(x_k) = 0$ and $x_k \to \bar x$, where $J(\bar x)$ has rank $p$. Then $\nu_k = \rho_k h(x_k)$ converges to a vector $\nu^*$, and
$$ h(\bar x) = 0 , \qquad \nabla f(\bar x) + J(\bar x)^{\mathsf T} \nu^* = 0 . $$
:::

::: proof
The gradient of @eq:ipm-penalty gives $\nabla f(x_k) + J(x_k)^{\mathsf T} \nu_k = 0$. The matrix $J(\bar x) J(\bar x)^{\mathsf T}$ is invertible, so $J(x_k) J(x_k)^{\mathsf T}$ is invertible for large $k$, by continuity. Multiply by $J(x_k)$ and solve:
$$ \nu_k = - \big( J(x_k) J(x_k)^{\mathsf T} \big)^{-1} J(x_k) \nabla f(x_k) \to - \big( J(\bar x) J(\bar x)^{\mathsf T} \big)^{-1} J(\bar x) \nabla f(\bar x) = \nu^* . $$
The limit of the gradient equation is $\nabla f(\bar x) + J(\bar x)^{\mathsf T} \nu^* = 0$. Since $(\nu_k)$ is bounded, $h(x_k) = \nu_k / \rho_k \to 0$.
:::

So $\bar x$ satisfies the conditions @eq:kkt-conditions with the multiplier $\nu^*$, and $h(x_k)$ is about $\nu^* / \rho_k$. To meet the constraint to the tolerance $\varepsilon$, the method needs $\rho$ of the order $\lVert \nu^* \rVert / \varepsilon$. A large $\rho$ has a cost.

::: proposition prop:ipm-penalty-conditioning (Large penalties give bad conditioning) {lean="none: the eigenvalue bounds need spectral theory of symmetric matrices in a form that is long to use"}
Let $H$ be a symmetric $n \times n$ matrix, let $J$ be a $p \times n$ matrix of rank $p < n$ with the smallest singular value $s_p > 0$, and let $\rho > 0$. Let $\lambda_1 \ge \dots \ge \lambda_n$ be the eigenvalues of $H + \rho J^{\mathsf T} J$. Then $\lambda_p \ge \rho s_p^2 - \lVert H \rVert$, and $\lambda_{p+1}, \dots, \lambda_n$ lie in $[-\lVert H \rVert, \lVert H \rVert]$.
:::

::: proof
Let $R(v)$ be the Rayleigh quotient of $H + \rho J^{\mathsf T} J$. On the row space of $J$, which has the dimension $p$, we have $\lVert Jv \rVert \ge s_p \lVert v \rVert$, so $R(v) \ge -\lVert H \rVert + \rho s_p^2$. On the null space of $J$, of dimension $n - p$, we have $R(v) = v^{\mathsf T} H v / \lVert v \rVert^2 \le \lVert H \rVert$. The theorem of Courant and Fischer (@thm:man-courant-fischer) turns these two bounds into $\lambda_p \ge \rho s_p^2 - \lVert H \rVert$ and $\lambda_{p+1} \le \lVert H \rVert$. Finally $\lambda_n \ge -\lVert H \rVert$, since $\rho J^{\mathsf T} J$ is positive semidefinite.
:::

The Hessian of $P_\rho$ is $\nabla^2 f + \sum_j \rho h_j \nabla^2 h_j + \rho J^{\mathsf T} J$. Its first two terms form the Hessian of the Lagrange function at $\nu = \rho h$, which stays bounded by @prop:ipm-penalty-multiplier. So $p$ eigenvalues grow like $\rho$ and the others stay bounded, and the condition number grows at least like $\rho$. In the example the eigenvalues are $2 + 2\rho$ and $2$. Newton's method is affine invariant (@prop:qnwt-affine-invariance), so it is not slowed down, but each Newton system loses about $\log_{10} \rho$ digits. Gradient descent slows down by the factor $\rho$.

## Exact penalties

A nonsmooth penalty avoids the large $\rho$.

::: definition def:ipm-exact-penalty (The $\ell_1$ penalty function)
The $\ell_1$ penalty function of @eq:kkt-problem is
$$ f(x) + \rho \Big( \sum_{j=1}^p \lvert h_j(x) \rvert + \sum_{i=1}^m \max(0, g_i(x)) \Big) . $$
It is an **exact penalty function**: by @prop:ipm-exact-penalty, a finite $\rho$ makes a solution of the problem a minimizer of it.
:::

::: lean def:ipm-exact-penalty
:::

::: proposition prop:ipm-exact-penalty (A finite penalty is exact)
Let $f$ be convex, let $h(x) = Ax - b$, and let $x^*$ minimize the Lagrange function $f + \langle \nu^*, h \rangle$ with $h(x^*) = 0$. If $\rho \ge \lVert \nu^* \rVert_\infty$, then $x^*$ minimizes $f + \rho \lVert h \rVert_1$. If $\rho > \lVert \nu^* \rVert_\infty$, then every minimizer of $f + \rho \lVert h \rVert_1$ is feasible, and so it solves the problem.
:::

::: proof
For every $x$, $f(x) + \langle \nu^*, h(x) \rangle \ge f(x^*)$, and $\lvert \langle \nu^*, h(x) \rangle \rvert \le \lVert \nu^* \rVert_\infty \lVert h(x) \rVert_1$. So
$$ f(x) + \rho \lVert h(x) \rVert_1 \ge f(x^*) + (\rho - \lVert \nu^* \rVert_\infty) \lVert h(x) \rVert_1 \ge f(x^*) . $$
If $\rho > \lVert \nu^* \rVert_\infty$ and $h(x) \ne 0$, the middle term is larger than $f(x^*)$, so $x$ is not a minimizer.
:::

::: lean prop:ipm-exact-penalty
:::

In the example $\nu^* = -1$. For $\rho < 1$ the minimizer of $x^2 + y^2 + \rho \lvert x + y - 1 \rvert$ is $(\frac\rho2, \frac\rho2)$, and for $\rho \ge 1$ it is the solution $(\frac12, \frac12)$. The price is a kink at the solution, where Newton's method does not apply. The next section keeps the smooth penalty and adds the multiplier term of the proof.

::: check chk:ipm-penalty
Minimize $x^2$ subject to $x = 1$. Find $\nu^*$. Find the minimizer of $x^2 + \rho \lvert x - 1 \rvert$ for $\rho = 1$ and for $\rho = 3$, and compare with @prop:ipm-exact-penalty.
:::
