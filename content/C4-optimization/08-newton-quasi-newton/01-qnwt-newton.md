---
title: Newton's method for minimization
---

Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be twice continuously differentiable. Gradient descent replaces $f$ near $x_k$ by its tangent plane plus a fixed bowl $\frac{1}{2t} \lVert p \rVert^2$. Newton's method uses the bowl that $f$ itself has at $x_k$, given by the [[hessian-matrix|Hessian]].

## The Newton step

By Taylor's formula of the second order, near $x_k$ the function $f(x_k + p)$ is close to the quadratic model
$$ m_k(p) = f(x_k) + \nabla f(x_k)^{\mathsf T} p + \frac12 p^{\mathsf T} \nabla^2 f(x_k) p . $$ {#eq:qnwt-model}
The error is $o(\lVert p \rVert^2)$. If $\nabla^2 f(x_k)$ is positive definite, the model is strictly convex, and its minimizer is the point where $\nabla f(x_k) + \nabla^2 f(x_k) p = 0$.

::: definition def:qnwt-newton-step (Newton step)
Let $\nabla^2 f(x_k)$ be positive definite. The **Newton step** at $x_k$ is the solution $p_k$ of the linear system
$$ \nabla^2 f(x_k) \, p = - \nabla f(x_k) , $$ {#eq:qnwt-newton-system}
that is, the minimizer of the model @eq:qnwt-model. **Newton's method for minimization** starts at $x_0$ and sets $x_{k+1} = x_k + p_k$ for $k = 0, 1, 2, \dots$
:::

::: lean def:qnwt-newton-step
:::

So this is [[newton-method|Newton's method]] of N1 (@alg:newton) and N2 (@alg:newton-rn) applied to $\nabla f = 0$, whose Jacobian matrix is the Hessian. In one variable the step is $x_{k+1} = x_k - f'(x_k) / f''(x_k)$. The minimization adds three things: the Hessian is symmetric, it is positive definite near a strict minimizer (@prop:kkt-second-order-unconstrained), and the values of $f$ can judge a step.

For example, let $f(x) = x - \log x$ on $x > 0$. Then $f'(x) = 1 - 1/x$ and $f''(x) = 1/x^2$, so $f$ is strictly convex with the minimizer $x^* = 1$. At $x_0 = 0.5$ we have $f'(0.5) = -1$ and $f''(0.5) = 4$, so the model is $f(0.5) - (x - 0.5) + 2 (x - 0.5)^2$. Its minimizer is $x_1 = 0.5 + \frac14 = 0.75$. @fig:qnwt-model shows the model and the function.

::: figure fig:qnwt-model {fig=c4-qnwt-model width=0.8}
The function $f(x) = x - \log x$ (solid) and its quadratic model $m_0$ at $x_0 = 0.5$ (dashed). The two curves touch to the second order at $x_0$. The model bends up faster, so its minimizer $x_1 = 0.75$ lies between $x_0$ and the minimizer $x^* = 1$ of $f$. The value $f(x_1) \approx 1.038$ is below $f(x_0) \approx 1.193$.
:::

If $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ positive definite, the model is exact, and one Newton step from any point lands on $x^* = A^{-1} b$. On the valley @eq:gdes-valley this one step replaces about $\kappa$ gradient steps per digit.

## Affine invariance

Gradient descent depends on the coordinates: with $z = \sqrt{\kappa} \, y$ the valley becomes the round bowl $\frac12 (x^2 + z^2)$, which gradient descent solves in one step. Newton's method does not see such a change.

::: proposition prop:qnwt-affine-invariance (Affine invariance) {lean="none: the proof needs the chain rule for the Hessian, which Mathlib does not give in matrix form"}
Let $A$ be an invertible $n \times n$ matrix, $b \in \mathbb{R}^n$ and $g(y) = f(Ay + b)$. Let $y_0 \in \mathbb{R}^n$ and $x_0 = A y_0 + b$. If the Newton iterates $x_k$ of $f$ from $x_0$ are defined, then so are the Newton iterates $y_k$ of $g$ from $y_0$, and $x_k = A y_k + b$ for all $k$.
:::

::: proof
By the chain rule, $\nabla g(y) = A^{\mathsf T} \nabla f(Ay + b)$ and $\nabla^2 g(y) = A^{\mathsf T} \nabla^2 f(Ay + b) A$. Let $x_k = A y_k + b$, and write $H = \nabla^2 f(x_k)$ and $p_k = -H^{-1} \nabla f(x_k)$. Then $A^{\mathsf T} H A$ is positive definite, as $(Az)^{\mathsf T} H (Az) > 0$ for $z \ne 0$. The Newton step of $g$ at $y_k$ is
$$ q_k = - (A^{\mathsf T} H A)^{-1} A^{\mathsf T} \nabla f(x_k) = - A^{-1} H^{-1} \nabla f(x_k) = A^{-1} p_k . $$
So $A y_{k+1} + b = A y_k + b + A q_k = x_k + p_k = x_{k+1}$. The claim follows by induction on $k$.
:::

The gradient step of $g$ becomes $-t A A^{\mathsf T} \nabla f(x_k)$ in the coordinates of $f$, a different step unless $A$ is orthogonal. So the condition number $\kappa$ of Chapter 6 plays no role for Newton's method. The theorem below still uses norms, which depend on the coordinates; @sec:qnwt-damped returns to this point.

## Quadratic convergence

The norm of a matrix below is the operator norm $\lVert H \rVert = \max_{\lVert v \rVert = 1} \lVert H v \rVert$. For a symmetric $H$ it is the largest $\lvert \lambda \rvert$ over the eigenvalues $\lambda$ of $H$.

::: theorem thm:qnwt-local-quadratic (Local quadratic convergence) {lean="none: Mathlib has no convergence results for the Newton method in several variables"}
Let $\mu > 0$ and $L > 0$, let $x^* \in \mathbb{R}^n$, and let $f$ be of class $C^2$ on an open set that contains the closed ball $\bar B = \{ x : \lVert x - x^* \rVert \le \mu / (2L) \}$. Assume that $\nabla f(x^*) = 0$, that $\nabla^2 f(x^*) \succeq \mu I$, and that
$$ \lVert \nabla^2 f(x) - \nabla^2 f(y) \rVert \le L \lVert x - y \rVert \qquad \text{for all } x, y \in \bar B . $$
If $x_k \in \bar B$, then $\nabla^2 f(x_k) \succeq \frac{\mu}{2} I$, the Newton step at $x_k$ is defined, and
$$ \lVert x_{k+1} - x^* \rVert \le \frac{L}{\mu} \lVert x_k - x^* \rVert^2 . $$ {#eq:qnwt-quadratic}
So if $x_0 \in \bar B$, then every $x_k$ lies in $\bar B$, and $\frac{L}{\mu} \lVert x_k - x^* \rVert \le \big( \frac{L}{\mu} \lVert x_0 - x^* \rVert \big)^{2^k} \le 2^{-2^k}$.
:::

The plan of the proof has two steps, and @exr:qnwt-local-quadratic-proof asks for the details. Write $e = x_k - x^*$ and $A_k = \nabla^2 f(x_k)$.

1. For a unit vector $v$, the Lipschitz bound gives $v^{\mathsf T} A_k v \ge v^{\mathsf T} \nabla^2 f(x^*) v - L \lVert e \rVert \ge \mu - \frac{\mu}{2}$. So $A_k \succeq \frac{\mu}{2} I$, and $\lVert A_k^{-1} \rVert \le 2/\mu$.
2. Since $\nabla f(x^*) = 0$, the fundamental theorem of calculus along the segment from $x^*$ to $x_k$ gives
$$ x_{k+1} - x^* = e - A_k^{-1} \nabla f(x_k) = A_k^{-1} \int_0^1 \big( A_k - \nabla^2 f(x^* + s e) \big) e \, ds . $$
The norm of the integrand is at most $L (1 - s) \lVert e \rVert^2$, and its integral is $\frac{L}{2} \lVert e \rVert^2$. With step 1 this gives @eq:qnwt-quadratic. The rest follows by induction, since $\frac{L}{\mu} \lVert e \rVert \le \frac12$ in $\bar B$.

For $n = 1$ this is @thm:newton-quadratic of N1 for the equation $f' = 0$, with $m = \mu/2$ and $M_2 = L$; @thm:bder-newton of N3 is the version in Banach spaces. The method has the [[order-of-convergence|order of convergence]] $2$: near $x^*$ the number of correct digits about doubles at each step.

For $f(x) = x - \log x$ the step is $x_{k+1} = x_k - (1 - 1/x_k) x_k^2 = 2 x_k - x_k^2$. So
$$ 1 - x_{k+1} = (1 - x_k)^2 $$
exactly. From $x_0 = 0.5$ the iterates are $0.75$, $0.9375$, $0.99609375$, $0.9999847412109375$, and the error $1 - x_k$ is $0.5^{2^k}$ (`TestXMinusLog`). @fig:qnwt-quadratic plots it.

::: figure fig:qnwt-quadratic {fig=c4-qnwt-quadratic width=0.8}
The error $1 - x_k$ on a logarithmic scale for $f(x) = x - \log x$ from $x_0 = 0.5$. For Newton's method $\log_{10} (1 - x_k)$ is $-0.6$, $-1.2$, $-2.4$, $-4.8$, $-9.6$ at $k = 1, \dots, 5$. Gradient descent with the step $\frac14 = 1/L$, where $L = 4$ bounds $f''$ on $[0.5, \infty)$, gains a factor near $\frac34$ per step and is still at $0.0076$ at $k = 12$.
:::

The theorem is cautious. Here $\mu = f''(1) = 1$ and $L = \max \lvert f''' \rvert = 2/(1 - r)^3$ on $[1 - r, 1 + r]$, so $r = \mu/(2L)$ gives $r \approx 0.152$. But the exact formula shows convergence from every $x_0 \in (0, 2)$.

## Failures far from the minimizer

Far from $x^*$ the model can be a poor guide, in three ways. First, if the Hessian is not positive definite, the solution of @eq:qnwt-newton-system can be a maximum or a [[saddle-point|saddle point]] of the model. @sec:qnwt-modified gives an example and repairs the Hessian.

Second, the method can diverge even when $f$ is strictly convex. For $f(x) = \sqrt{1 + x^2}$ the Newton map is $x \mapsto -x^3$, so from $\lvert x_0 \rvert > 1$ the iterates grow without bound (@exr:qnwt-sqrt-diverge). Far from $0$ the model is a flat bowl with its bottom far away.

Third, a step can raise $f$ even when every Hessian on the way is positive definite. Pure Newton on Rosenbrock's function from $(-1.2, 1)$ gives the values
$$ 24.2, \; 4.73, \; 1411.8, \; 0.056, \; 0.313, \; 1.85 \cdot 10^{-11}, \; 3.4 \cdot 10^{-20} . $$
The second step jumps from $x_1 = (-1.175, 1.381)$ out of the valley to $x_2 = (0.763, -3.175)$. The method then recovers by luck, and $x_6$ lies within $10^{-8}$ of $(1, 1)$ (`TestPureRosenbrock`). A line search on the values of $f$ forbids the jump, and @sec:qnwt-damped adds one.

## The cost of a step

A Newton step needs the gradient, the $n(n + 1)/2$ different entries of the Hessian, and the solution of @eq:qnwt-newton-system. The [[cholesky-factorization|Cholesky factorization]] $\nabla^2 f(x_k) = L_k L_k^{\mathsf T}$ (@def:cholesky-factorization) solves the system with about $n^3/3$ operations and two triangular solves. The factorization also tests the hypothesis: it breaks down exactly when the matrix is not positive definite. The function `Pure` in `examples/C4/newton/` uses it. For large $n$ this cost is too high, and the quasi-Newton methods of @sec:qnwt-bfgs reduce it to order $n^2$ per step.

::: check chk:qnwt-newton
Let $f(x, y) = x^4 + y^2$. Compute the Newton step from $(1, 1)$ and the iterates $x_k$. Show that they converge to the minimizer $0$ only linearly, and name the hypothesis of @thm:qnwt-local-quadratic that fails.
:::
