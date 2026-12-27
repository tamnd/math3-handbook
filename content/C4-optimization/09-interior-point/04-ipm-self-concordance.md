---
title: Self-concordance
---

Each centering of the barrier method is a run of damped Newton. The bound of @thm:qnwt-damped on its steps contains the constants $\mu$, $M$ and $L$ of the Hessian, which depend on the coordinates. A barrier has no such constants: its Hessian blows up at the boundary. Y. Nesterov and A. Nemirovski found the right class of functions [@nesterov1994]. Its condition ties the third derivative to the second, and both sides change in the same way under a change of coordinates.

::: definition def:ipm-self-concordant (Self-concordant function)
Let $f$ be convex and of class $C^3$ on an open convex set $D \subseteq \mathbb{R}^n$. Then $f$ is **self-concordant** if for every $x \in D$ and $v \in \mathbb{R}^n$ the function $\phi(s) = f(x + sv)$ satisfies
$$ \lvert \phi'''(s) \rvert \le 2 \, \phi''(s)^{3/2} $$ {#eq:ipm-self-concordant}
for all $s$ with $x + sv \in D$.
:::

::: lean def:ipm-self-concordant
:::

Linear and convex quadratic functions are self-concordant, since $\phi''' = 0$. For $\phi(s) = -\log s$ we get $\phi'' = 1/s^2$ and $\phi''' = -2/s^3$, so @eq:ipm-self-concordant holds with equality. The constant $2$ is a choice of scale, made so that $-\log$ satisfies it exactly. The function $e^s$ is not self-concordant, since $\phi'''/\phi''^{3/2} = e^{-s/2}$ is not bounded (@exr:ipm-log-self-concordant).

::: proposition prop:ipm-self-concordant-calculus (Rules for self-concordance) {lean="none: the three rules need third derivatives of sums and compositions, which are long to handle in Lean"}
1. If $f$ is self-concordant and $a \ge 1$, then $a f$ is self-concordant.
2. If $f_1$ and $f_2$ are self-concordant, then $f_1 + f_2$ is self-concordant on the intersection of their domains.
3. If $f$ is self-concordant, then $x \mapsto f(Bx + d)$ is self-concordant, for every matrix $B$ and vector $d$.
:::

::: proof
1. $\lvert a \phi''' \rvert \le 2 a \phi''^{3/2} \le 2 (a \phi'')^{3/2}$, since $a \le a^{3/2}$. 2. With $u_k = \phi_k'' \ge 0$, we have $\lvert \phi_1''' + \phi_2''' \rvert \le 2 (u_1^{3/2} + u_2^{3/2}) \le 2 (u_1 + u_2)^{3/2}$, since $u \mapsto u^{3/2}$ is convex and zero at $0$, hence superadditive. 3. The restriction of $x \mapsto f(Bx + d)$ to a line is the restriction of $f$ to a line.
:::

So $t \langle c, x \rangle - \sum_i \log (b_i - a_i^{\mathsf T} x)$ is self-concordant for every $t \ge 0$: each term is $-\log$ after an affine substitution, and the linear term adds nothing to $\phi''$ or $\phi'''$. This covers every centering problem of a linear program.

## Newton's method on a self-concordant function

::: theorem thm:ipm-self-concordant-newton (Damped Newton on a self-concordant function) {lean="none: Mathlib has no convergence results for the Newton method on self concordant functions"}
Let $f$ be strictly convex and self-concordant, with closed sublevel sets and the least value $p^*$. Run @alg:qnwt-damped-newton with $\alpha \in (0, \frac12)$ and $\beta \in (0, 1)$, and put
$$ \eta = \frac{1 - 2\alpha}{4} , \qquad \gamma = \frac{\alpha \beta \eta^2}{1 + \eta} . $$

1. If $\lambda(x_k) > \eta$, then $f(x_{k+1}) \le f(x_k) - \gamma$.
2. If $\lambda(x_k) \le \eta$, then the line search takes $t = 1$, and $2 \lambda(x_{k+1}) \le \big( 2 \lambda(x_k) \big)^2$.

So $f(x_k) - p^* \le \varepsilon$ for every $k$ at least $(f(x_0) - p^*)/\gamma + \log_2 \log_2 (1/\varepsilon)$, for $\varepsilon \in (0, \frac12)$.
:::

The plan of the proof has three steps [@boyd2004, Section 9.6]. Let $p$ be the Newton step at $x$ and $\lambda = \lambda(x)$.

1. Integrating @eq:ipm-self-concordant twice along the ray gives $f(x + sp) \le f(x) - s \lambda^2 - s \lambda - \log(1 - s\lambda)$ for $0 \le s < 1/\lambda$. The step $s = 1/(1 + \lambda)$ passes the Armijo test, so backtracking stops at $s \ge \beta / (1 + \lambda)$. The decrease is then at least $\alpha \beta \lambda^2 / (1 + \lambda) \ge \gamma$ when $\lambda > \eta$.
2. For $\lambda \le \eta$ the bound of step 1 at $s = 1$ passes the test. The same integration for the gradient gives $\lambda(x + p) \le \lambda^2 / (1 - \lambda)^2 \le 2 \lambda^2$, since $\lambda \le \frac14$.
3. Part 1 can hold for at most $(f(x_0) - p^*)/\gamma$ steps. In part 2 the number $2\lambda$ is squared at each step, starting below $\frac12$, and $f(x) - p^* \le \lambda(x)^2$ when $\lambda(x) \le 0.68$.

The bound contains neither the dimension nor any constant of $f$. It depends only on $\alpha$, $\beta$ and the initial gap. For $\alpha = 0.1$ and $\beta = 0.8$ the factor $1/\gamma = (20 - 8\alpha)/\big(\alpha \beta (1 - 2\alpha)^2\big)$ is $375$, far above the counts of practice. In the runs of @exr:ipm-barrier-counts-compute on a linear program with $100$ constraints, each centering takes between $1$ and $12$ Newton steps.

The theorem applies to each centering of a linear program. At the old center $x^*(t)$, the new function $\kappa t f + \varphi$ exceeds its least value by at most $m(\kappa - 1 - \log \kappa)$. For $\kappa = 1 + 1/\sqrt m$ this is less than $\frac12$, so each centering takes a bounded number of Newton steps. About $\sqrt m \log (m/(t_0 \varepsilon))$ centerings suffice, and the total count of Newton steps is $O(\sqrt m \log (m/(t_0 \varepsilon)))$ [@boyd2004, Section 11.5]. @sec:ipm-path-following proves a bound of this form directly for linear programs.

## The Dikin ellipsoid

The Hessian of a self-concordant function also tells how far a step may go. The ellipsoid $\{ y : (y - x)^{\mathsf T} \nabla^2 f(x) (y - x) < 1 \}$ around $x$ lies inside the domain of $f$ [@nesterov2018, Section 5.1]. I. Dikin used these ellipsoids for linear programs in 1967 [@dikin1967]. For the barrier of a polyhedron the proof is short. With $s_i = b_i - a_i^{\mathsf T} x$, @prop:ipm-barrier-convex gives
$$ (y - x)^{\mathsf T} \nabla^2 \varphi(x) (y - x) = \sum_i \Big( \frac{a_i^{\mathsf T} (y - x)}{s_i} \Big)^2 . $$
If this is less than $1$, then each term is less than $1$, and $b_i - a_i^{\mathsf T} y = s_i - a_i^{\mathsf T}(y - x) > 0$. So $y$ is strictly feasible. @fig:ipm-self-concordance shows such ellipsoids.

::: figure fig:ipm-self-concordance {fig=c4-ipm-self-concordance width=0.75}
The ellipses $(y - x)^{\mathsf T} \nabla^2 \varphi(x) (y - x) < 1$ of the barrier of the quadrilateral of @fig:ipm-central-path, at the analytic centre, at the point $(1.5, 0.9)$ near the side $3x + y = 6$, and at $(0.25, 1.75)$ near the corner $(0, 2)$. Each ellipse lies inside the quadrilateral and is thin in the directions of the nearby sides.
:::

The Newton step has the length $\lambda(x)$ in the norm of the Hessian. So for $\lambda(x) < 1$ the full Newton step stays in the domain, which is one reason why the pure phase of the theorem works.

::: check chk:ipm-self-concordance
Let $f(x) = -\log x - \log(1 - x)$ on $(0, 1)$. Compute $f''$ and $f'''$, and check @eq:ipm-self-concordant at $x = \frac14$ directly. At $x = \frac14$, find the interval $\{ y : f''(x) (y - x)^2 < 1 \}$, and check that it lies in $(0, 1)$.
:::
