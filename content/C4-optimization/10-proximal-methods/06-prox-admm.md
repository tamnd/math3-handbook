---
title: ADMM
---

The proximal gradient method needs one smooth part and one part with an easy proximal operator. Many problems have two nonsmooth parts, or a part that is easy only in other variables. Let
$$ \text{minimize} \quad f(x) + g(z) \quad \text{subject to} \quad Ax + Bz = c , $$ {#eq:prox-admm-problem}
with $x \in \mathbb{R}^n$, $z \in \mathbb{R}^m$, matrices $A$ and $B$ with $p$ rows, $c \in \mathbb{R}^p$, and $f$ and $g$ proper, convex and closed. The lasso is a case: $f(x) = \frac12 \lVert Dx - b \rVert^2$ with the data matrix now called $D$, $g(z) = \lambda \lVert z \rVert_1$, and the constraint $x - z = 0$.

## The method

Chapter 9 adds a penalty to the Lagrange function of @eq:prox-admm-problem and gets the augmented Lagrangian, for $\rho > 0$,
$$ \mathcal{L}_\rho(x, z, y) = f(x) + g(z) + \langle y, Ax + Bz - c \rangle + \frac{\rho}{2} \lVert Ax + Bz - c \rVert^2 . $$ {#eq:prox-augmented}
The method of multipliers of Chapter 9 minimizes $\mathcal{L}_\rho$ over $x$ and $z$ together and then moves the multiplier $y$ by $\rho$ times the residual. The joint minimization is as hard as the problem. ADMM does one sweep over the two blocks in its place.

::: definition def:prox-admm (ADMM)
The **alternating direction method of multipliers** starts from $z_0$ and $y_0$, and for $k = 0, 1, 2, \dots$ sets
$$ \begin{aligned} x_{k+1} &= \operatorname*{argmin}_x \mathcal{L}_\rho(x, z_k, y_k) , \\ z_{k+1} &= \operatorname*{argmin}_z \mathcal{L}_\rho(x_{k+1}, z, y_k) , \\ y_{k+1} &= y_k + \rho (A x_{k+1} + B z_{k+1} - c) . \end{aligned} $$ {#eq:prox-admm}
:::

::: lean def:prox-admm
:::

ADMM dates from the middle of the 1970s [@glowinski1975; @gabay1976]. The update of $y$ is the update of the method of multipliers. The linear and the quadratic term of @eq:prox-augmented combine into one square.

::: proposition prop:prox-scaled-admm (Scaled form)
Put $u_k = y_k / \rho$. Then @eq:prox-admm is
$$ \begin{aligned} x_{k+1} &= \operatorname*{argmin}_x \Big( f(x) + \frac{\rho}{2} \lVert Ax + Bz_k - c + u_k \rVert^2 \Big) , \\ z_{k+1} &= \operatorname*{argmin}_z \Big( g(z) + \frac{\rho}{2} \lVert Ax_{k+1} + Bz - c + u_k \rVert^2 \Big) , \\ u_{k+1} &= u_k + A x_{k+1} + B z_{k+1} - c . \end{aligned} $$ {#eq:prox-admm-scaled}
:::

::: proof
For any vector $r$, $\langle y, r \rangle + \frac{\rho}{2} \lVert r \rVert^2 = \frac{\rho}{2} \lVert r + u \rVert^2 - \frac{\rho}{2} \lVert u \rVert^2$ with $u = y/\rho$. Take $r = Ax + Bz - c$. The last term does not depend on $x$ or $z$, so the two minimizations do not change. Divide the update of $y$ by $\rho$.
:::

::: lean prop:prox-scaled-admm
:::

The vector $u_k$ is the running sum of the residuals: $u_k = u_0 + \sum_{j=1}^k r_j$ with $r_j = Ax_j + Bz_j - c$. When $A = I$, $B = -I$ and $c = 0$, the two minimizations are proximal steps: $x_{k+1} = \operatorname{prox}_{f/\rho}(z_k - u_k)$ and $z_{k+1} = \operatorname{prox}_{g/\rho}(x_{k+1} + u_k)$. So ADMM needs the proximal operators of $f$ and $g$, and no gradient.

## Convergence

The method needs two numbers to stop. The primal residual $r_k = Ax_k + Bz_k - c$ measures the constraint. The dual residual $s_k = \rho A^{\mathsf T} B (z_k - z_{k-1})$ measures the condition of optimality for $x$: by the minimality of $x_{k+1}$, the vector $-A^{\mathsf T} y_{k+1} + s_{k+1}$ is a subgradient of $f$ at $x_{k+1}$, and it would be $-A^{\mathsf T} y_{k+1}$ at a solution. The condition for $z$ holds after each step: $-B^{\mathsf T} y_{k+1} \in \partial g(z_{k+1})$.

::: theorem thm:prox-admm-convergence (Convergence of ADMM) {lean="none: Mathlib has no convergence results for the ADMM method"}
Let $f$ and $g$ be proper, convex and closed, let the minimizations in @eq:prox-admm have solutions, and let the Lagrange function $\mathcal{L}_0$ of @eq:prox-admm-problem have a saddle point $(x^*, z^*, y^*)$. Then for every $\rho > 0$, as $k \to \infty$:

1. the residuals tend to $0$: $r_k \to 0$ and $s_k \to 0$;
2. the values tend to the optimal value: $f(x_k) + g(z_k) \to p^* = f(x^*) + g(z^*)$;
3. the multipliers $y_k$ tend to a solution of the dual problem.
:::

The plan of the proof has two steps, and we take the details from S. Boyd and his coauthors [@boyd2011, Appendix A].

1. Write the conditions of optimality of the two minimizations at step $k$ and the saddle point conditions, and combine them by the monotonicity of the subdifferentials (@sec:prox-moreau). This gives that the energy $V_k = \frac{1}{\rho} \lVert y_k - y^* \rVert^2 + \rho \lVert B(z_k - z^*) \rVert^2$ satisfies $V_{k+1} \le V_k - \rho \lVert r_{k+1} \rVert^2 - \rho \lVert B(z_{k+1} - z_k) \rVert^2$.
2. Sum over $k$. The sums of $\lVert r_k \rVert^2$ and $\lVert B(z_{k+1} - z_k) \rVert^2$ are finite, so these terms tend to $0$, and so do $s_k$. Two bounds on $f(x_k) + g(z_k) - p^*$ in terms of $r_k$, $s_k$ and $y_k$ give the values. The sequence $y_k$ is bounded since $V_k$ is, and each limit point of it is dual optimal. A further argument with the same energy shows that the whole sequence converges.

The energy $V_k$ plays the part of $E_k$ in @prop:nest-lyapunov. The theorem holds for every $\rho$, but $\rho$ changes the speed. In practice ADMM reaches a modest accuracy in a few tens of steps and then slows down.

::: algorithm alg:prox-admm (ADMM in scaled form) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: the problem @eq:prox-admm-problem with solvers for the two minimizations of @eq:prox-admm-scaled, a parameter $\rho > 0$, a tolerance $\varepsilon$, and a count of steps $n$.
1. set $z = z_0$ and $u = 0$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $x = \operatorname{argmin}_x \big( f(x) + \frac{\rho}{2} \lVert Ax + Bz - c + u \rVert^2 \big)$
4. | set $z^- = z$ and $z = \operatorname{argmin}_z \big( g(z) + \frac{\rho}{2} \lVert Ax + Bz - c + u \rVert^2 \big)$
5. | set $r = Ax + Bz - c$, $s = \rho A^{\mathsf T} B (z - z^-)$ and $u = u + r$
6. | if $\lVert r \rVert \le \varepsilon$ and $\lVert s \rVert \le \varepsilon$: return $x$, $z$ and $y = \rho u$
7. return $x$, $z$ and $y = \rho u$
:::

## The lasso and consensus

*The lasso.* With $f(x) = \frac12 \lVert Dx - b \rVert^2$, $g(z) = \lambda \lVert z \rVert_1$ and the constraint $x - z = 0$, the steps of @eq:prox-admm-scaled are
$$ x_{k+1} = (D^{\mathsf T} D + \rho I)^{-1} \big( D^{\mathsf T} b + \rho (z_k - u_k) \big) , \qquad z_{k+1} = S_{\lambda/\rho}(x_{k+1} + u_k) , \qquad u_{k+1} = u_k + x_{k+1} - z_{k+1} . $$
The first is @eq:prox-quadratic. The matrix $D^{\mathsf T} D + \rho I$ is positive definite, and one Cholesky factorization serves all steps. The function `ADMMLasso` has the loop body

```go file=examples/C4/proximal/proximal.go region=admm
r := make([]float64, nv)
for i := range r {
    r[i] = atb[i] + rho*(z[i]-u[i])
}
x = cholSolve(C, r) // minimize f(x) + (ρ/2)‖x − z + u‖²
zold := z
v := make([]float64, nv)
for i := range v {
    v[i] = x[i] + u[i]
}
z = SoftVec(v, p.Lam/rho) // minimize g(z) + (ρ/2)‖x − z + u‖²
for i := range u {
    u[i] += x[i] - z[i] // the scaled multiplier collects the residual
}
```

On the lasso of @sec:prox-fista with $\rho = 1$, both residuals fall below $10^{-6}$ after $403$ steps, at the solution that FISTA finds (`TestLassoCounts`). Each step solves with a $200 \times 200$ Cholesky factor, about $2 \cdot 200^2$ operations, against $4 \cdot 50 \cdot 200$ for a step of FISTA. Here FISTA is the better choice.

*Consensus.* Let $N$ agents each hold a part $f_i(x) = \frac12 \lVert A_i x - b_i \rVert^2$ of the data, and minimize $\sum_i f_i(x)$ without moving the data. Give each agent its own copy $x_i$ and add the constraints $x_i = z$. In the scaled form, each agent minimizes $f_i(x_i) + \frac{\rho}{2} \lVert x_i - z_k + u_{i,k} \rVert^2$ on its own data, the center sets $z_{k+1}$ to the mean of the $x_{i,k+1} + u_{i,k}$, and each agent adds $x_{i,k+1} - z_{k+1}$ to $u_{i,k}$. The agents exchange only vectors of length $n$. The primal residual collects all $x_i - z$, and the dual residual is $\rho \sqrt{N} \lVert z_{k+1} - z_k \rVert$.

@fig:prox-admm shows how much $\rho$ matters. The limit $z$ solves the stacked least squares problem with all $50$ rows, to the accuracy of the test (`TestConsensus`). Rules that raise $\rho$ when $r_k$ is much larger than $s_k$ and lower it in the opposite case keep the two residuals in balance [@boyd2011, Section 3.4].

::: figure fig:prox-admm {fig=c4-prox-admm width=1}
ADMM on a consensus least squares problem with $N = 10$ blocks, each a $5 \times 3$ matrix $A_i$ and a vector $b_i$, from $z = u_i = 0$. (a) The primal residual $r_k$ and the dual residual $s_k$ for $\rho = 1$, on a logarithmic scale. Both fall below $10^{-6}$ at $k = 46$. (b) The larger of the two residuals for $\rho = 0.1$, $1$ and $10$. They fall below $10^{-6}$ at $k = 413$, $46$ and $109$. A small $\rho$ lets the copies disagree for long, and a large $\rho$ forces them together before they fit the data.
:::

*Other names.* ADMM is the Douglas-Rachford splitting of P.-L. Lions and B. Mercier [@lions1979] applied to the dual problem, as Gabay showed some years later. With $\rho = 0$ in the two minimizations and a separate step in the update of $y$, the updates of @eq:prox-admm are dual ascent, a gradient method on the dual function of Chapter 4. Dual ascent needs minimizations with unique solutions, and the augmented term removes this condition.

::: check chk:prox-admm
Run three steps of @eq:prox-admm-scaled on "minimize $\frac12 (x - 3)^2 + \lvert z \rvert$ subject to $x - z = 0$" with $\rho = 1$, from $z_0 = u_0 = 0$. What are the limits of $x_k$, $z_k$ and $y_k = \rho u_k$? Check that the limit of $y_k$ is a subgradient of $\lvert z \rvert$ at the limit of $z_k$.
:::
