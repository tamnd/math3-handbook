---
title: Damped Newton and the Newton decrement
---

Pure Newton on Rosenbrock's function raised $f$ from $4.73$ to $1411.8$ in one step. The cure is the line search of Chapter 6: keep the direction of the Newton step, and shorten the step until $f$ falls enough.

::: proposition prop:qnwt-descent (The Newton step is a descent direction)
If $\nabla^2 f(x)$ is positive definite and $\nabla f(x) \ne 0$, then the Newton step $p = -\nabla^2 f(x)^{-1} \nabla f(x)$ is a descent direction of $f$ at $x$ (@def:gdes-descent-direction).
:::

::: proof
The inverse of a positive definite matrix is positive definite. So $\nabla f(x)^{\mathsf T} p = - \nabla f(x)^{\mathsf T} \nabla^2 f(x)^{-1} \nabla f(x) < 0$.
:::

::: lean prop:qnwt-descent
:::

This is the case $D = \nabla^2 f(x)^{-1}$ of the remark after @def:gdes-descent-direction.

## The Newton decrement

The number $-\nabla f(x)^{\mathsf T} p$ in the proof measures how far $x$ is from the minimizer, in a way that does not depend on the coordinates.

::: definition def:qnwt-decrement (Newton decrement)
Let $\nabla^2 f(x)$ be positive definite. The **Newton decrement** of $f$ at $x$ is
$$ \lambda(x) = \big( \nabla f(x)^{\mathsf T} \nabla^2 f(x)^{-1} \nabla f(x) \big)^{1/2} . $$ {#eq:qnwt-decrement}
:::

::: lean def:qnwt-decrement
:::

With the Newton step $p$, we have $\lambda(x)^2 = -\nabla f(x)^{\mathsf T} p = p^{\mathsf T} \nabla^2 f(x) p$. So $\lambda(x)$ is the length of the Newton step in the norm $(v^{\mathsf T} \nabla^2 f(x) v)^{1/2}$ given by the Hessian. It is affine invariant: with $g(y) = f(Ay + b)$, the formulas in the proof of @prop:qnwt-affine-invariance give $\lambda_g(y) = \lambda_f(Ay + b)$ (@exr:qnwt-affine-decrement).

::: proposition prop:qnwt-decrement-bound (The decrement measures the gap) {lean="none: the second part needs Hessian bounds for functions of several variables, which Mathlib does not have"}
Let $\nabla^2 f(x)$ be positive definite.

1. The model @eq:qnwt-model at $x$ has the least value $f(x) - \frac12 \lambda(x)^2$.
2. If $\mu I \preceq \nabla^2 f(y) \preceq M I$ for all $y \in \mathbb{R}^n$, with $0 < \mu \le M$, and $f^* = \min f$, then
$$ \frac{\mu}{2M} \lambda(x)^2 \le f(x) - f^* \le \frac{M}{2\mu} \lambda(x)^2 . $$
:::

::: proof
1. The minimizer of the model is the Newton step $p$. With $\nabla f(x)^{\mathsf T} p = -\lambda^2$ and $p^{\mathsf T} \nabla^2 f(x) p = \lambda^2$, the model has the value $f(x) - \lambda^2 + \frac12 \lambda^2$ there.
2. Write $g = \nabla f(x)$ and $H = \nabla^2 f(x)$. The eigenvalues of $H^{-1}$ lie in $[1/M, 1/\mu]$, so $\lVert g \rVert^2 / M \le \lambda^2 \le \lVert g \rVert^2 / \mu$. By @prop:cvxf-hessian-bounds, $f$ is strongly convex with the modulus $\mu$ and L-smooth with the constant $M$. The inequality @eq:cvxf-pl gives $f(x) - f^* \le \lVert g \rVert^2 / (2\mu) \le M \lambda^2 / (2\mu)$. The descent lemma (@thm:cvxf-descent-lemma) at the point $x - g/M$ gives $f^* \le f(x) - \lVert g \rVert^2 / (2M)$, so $f(x) - f^* \ge \lVert g \rVert^2 / (2M) \ge \mu \lambda^2 / (2M)$.
:::

Part 1 says that $\frac12 \lambda(x)^2$ is the decrease that the model predicts. For a quadratic $f$ it is the exact gap $f(x) - f^*$. So methods stop when $\frac12 \lambda(x)^2 \le \varepsilon$. Part 2 justifies the test up to the factor $M/\mu$, and the theory of self-concordant functions removes this factor (see below).

## The damped Newton method

The Armijo condition @eq:gdes-armijo along the Newton step reads $f(x + tp) \le f(x) - \alpha t \lambda(x)^2$, since $\nabla f(x)^{\mathsf T} p = -\lambda(x)^2$. Backtracking tries $t = 1$ first, so the method takes the full Newton step whenever that step lowers $f$ enough.

::: algorithm alg:qnwt-damped-newton (Damped Newton method) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$, its gradient and its Hessian, a start $x_0$, constants $\alpha \in (0, \frac12)$ and $\beta \in (0, 1)$, a tolerance $\varepsilon > 0$ and a count of steps $n$.
1. set $x = x_0$
2. for $k = 0, 1, \dots, n - 1$:
3. | solve $\nabla^2 f(x) \, p = -\nabla f(x)$ by Cholesky, and set $\lambda^2 = -\nabla f(x)^{\mathsf T} p$
4. | if $\lambda^2 / 2 \le \varepsilon$: return $x$
5. | set $t = 1$
6. | while $f(x + t p) > f(x) - \alpha t \lambda^2$:
7. | | set $t = \beta t$
8. | set $x = x + t p$
9. return $x$
:::

The function `Damped` in `examples/C4/newton/` has the loop body

```go file=examples/C4/newton/newton.go region=damped-newton
d, lam2, _ := Direction(p.Hess(x), g) // solve the Newton system by Cholesky
tr.Dec = append(tr.Dec, math.Sqrt(lam2))
if lam2/2 <= eps { // the decrement bounds f(x) − f*: stop
    break
}
t := 1.0
for p.F(axpy(x, t, d)) > fx-alpha*t*lam2 { // backtracking on the Newton step
    t *= beta
    tr.Evals++
}
x = axpy(x, t, d)
```

On Rosenbrock's function from $(-1.2, 1)$ with $\alpha = 10^{-4}$ and $\beta = \frac12$, the first step is full, and $f$ falls from $24.2$ to $4.732$. The second step is cut to $t = \frac18$. In all, the method takes $21$ steps and $50$ values of $f$ to bring the gradient below $10^{-8}$ (`TestRosenbrock`). Here and below, a count of values includes every call of $f$ in the code, also repeated calls at the same point. The function `Direction` also shifts a Hessian that is not positive definite, as @sec:qnwt-modified explains.

## Two phases

The convergence theory of Boyd and Vandenberghe [@boyd2004, Section 9.5.3] splits the run into two phases. While the gradient is large, each step lowers $f$ by at least a fixed amount. Once the gradient is small, the full step is accepted and the convergence is quadratic.

::: theorem thm:qnwt-damped (The two phases of damped Newton) {lean="none: Mathlib has no convergence results for the damped Newton method"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$, and let $0 < \mu \le M$ and $L > 0$ be constants such that, for all $x, y \in \mathbb{R}^n$,
$$ \mu I \preceq \nabla^2 f(x) \preceq M I , \qquad \lVert \nabla^2 f(x) - \nabla^2 f(y) \rVert \le L \lVert x - y \rVert . $$
Run the steps of @alg:qnwt-damped-newton, without the stopping test, with $\alpha \in (0, \frac12)$ and $\beta \in (0, 1)$, and put
$$ \eta = \min \big( 1, 3 (1 - 2\alpha) \big) \frac{\mu^2}{L} , \qquad \gamma = \alpha \beta \eta^2 \frac{\mu}{M^2} . $$

1. If $\lVert \nabla f(x_k) \rVert \ge \eta$, then $f(x_{k+1}) \le f(x_k) - \gamma$.
2. If $\lVert \nabla f(x_k) \rVert < \eta$, then the line search takes $t = 1$, $\lVert \nabla f(x_{k+1}) \rVert < \eta$, and
$$ \frac{L}{2\mu^2} \lVert \nabla f(x_{k+1}) \rVert \le \Big( \frac{L}{2\mu^2} \lVert \nabla f(x_k) \rVert \Big)^2 . $$
Let $f^* = \min f$, $\varepsilon_0 = 2\mu^3 / L^2$ and $0 < \varepsilon \le \varepsilon_0 / 2$. Then $f(x_k) - f^* \le \varepsilon$ for every $k$ at least
$$ \frac{f(x_0) - f^*}{\gamma} + \log_2 \log_2 \frac{\varepsilon_0}{\varepsilon} . $$ {#eq:qnwt-count}
:::

The plan of the proof follows, and @exr:qnwt-damped-proof asks for the details. Write $g = \nabla f(x_k)$, $p$ for the Newton step and $\lambda = \lambda(x_k)$.

1. By the bound $\nabla^2 f \preceq M I$ and $\lVert p \rVert^2 \le \lambda^2 / \mu$, we get $f(x_k + tp) \le f(x_k) - t \lambda^2 + \frac{M}{2\mu} t^2 \lambda^2$. So every $t \le \mu / M$ passes the Armijo test, and backtracking stops with $t \ge \beta \mu / M$. The decrease is at least $\alpha \beta (\mu / M) \lambda^2 \ge \alpha \beta \mu \lVert g \rVert^2 / M^2 \ge \gamma$.
2. The Lipschitz bound on the Hessian along the ray gives $f(x_k + p) \le f(x_k) - \lambda^2 \big( \frac12 - \frac{L \lambda}{6 \mu^{3/2}} \big)$. For $\lVert g \rVert < \eta$ the bracket is at least $\alpha$, so $t = 1$ passes. Then $\nabla f(x_k + p) = \int_0^1 \big( \nabla^2 f(x_k + sp) - \nabla^2 f(x_k) \big) p \, ds$, whose norm is at most $\frac{L}{2} \lVert p \rVert^2 \le \frac{L}{2\mu^2} \lVert g \rVert^2$.
3. Since $f$ decreases, part 1 holds for at most $(f(x_0) - f^*)/\gamma$ steps. Part 2 then holds forever, the number $\frac{L}{2\mu^2} \lVert g \rVert$ is squared at each step from at most $\frac12$, and @eq:cvxf-pl turns this into a bound for $f(x_k) - f^*$.

The second term of @eq:qnwt-count is small: for $\varepsilon = 10^{-20} \varepsilon_0$ it is about $6.1$. The first term is a poor guide. The constants $\mu$, $M$ and $L$ depend on the coordinates, while the method does not (@prop:qnwt-affine-invariance), and $\gamma$ is often tiny. For self-concordant functions, whose restriction $\varphi$ to each line satisfies $\lvert \varphi''' \rvert \le 2 (\varphi'')^{3/2}$, the same two phases hold with a $\gamma$ that depends only on $\alpha$ and $\beta$ [@boyd2004, Section 9.6], [@nesterov2018]. Chapter 9 uses this theory.

## The two phases in a run

Let $f(x, y) = \log (e^{x + y} + e^{-x} + e^{-y})$, strictly convex with the minimizer $(0, 0)$ and $f^* = \log 3$. Far from the origin one exponential dominates, and the Hessian is almost $0$. At $(10, 2)$ the Newton step has the length $8.9 \cdot 10^8$. With $\alpha = \frac14$ and $\beta = \frac12$, backtracking cuts it to $t = 2^{-26}$, and the next point is $(-1.87, 7.93)$. The steps are
$$ 2^{-26}, \; 2^{-15}, \; \tfrac18, \; 1, \; 1, \; 1, \; 1 , $$
and the decrements $\lambda(x_k)$ are $1.996 \cdot 10^4$, $367.2$, $2.952$, $0.6347$, $0.1782$, $0.008457$, $2.56 \cdot 10^{-5}$ and $2.32 \cdot 10^{-10}$ (`TestDampedPhases`). From $k = 3$ on, $\lambda(x_{k+1}) \le \lambda(x_k)^2$. The function is not strongly convex on all of $\mathbb{R}^2$, so the theorem does not apply as stated, but @fig:qnwt-damped shows the two phases. Pure Newton from $(6, 6)$ jumps to about $(-7.3 \cdot 10^6, -7.3 \cdot 10^6)$.

::: figure fig:qnwt-damped {fig=c4-qnwt-damped width=0.8}
The Newton decrement $\lambda(x_k)$ on a logarithmic scale for damped Newton on $\log (e^{x + y} + e^{-x} + e^{-y})$ with $\alpha = \frac14$ and $\beta = \frac12$, from three starting points. Hollow points mark a cut step ($t < 1$) from $x_k$. The dotted line marks the start of the pure phase of the run from $(10, 2)$. From $(6, 6)$ the steps are $2^{-20}$, $\frac14$, $1$, $1$, and from $(-8, 4)$ they are $2^{-12}$, $\frac12$, $1$, $1$, $1$.
:::

::: check chk:qnwt-damped
Let $f(x) = x - \log x$, with $f(x) = +\infty$ for $x \le 0$. At $x_0 = 3$, compute the Newton step and $\lambda(x_0)$. Find the step $t$ that backtracking with $\alpha = \frac14$ and $\beta = \frac12$ accepts. At the new point $x_1$, compare $\frac12 \lambda(x_1)^2$ with $f(x_1) - f^*$.
:::
