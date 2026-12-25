---
title: Problems without constraints
---

With $m = p = 0$ the feasible set is all of $\mathbb{R}^n$. N2, Chapter 7 gave the tests for this case. This section restates them as necessary and sufficient conditions, which is the form that the rest of the chapter extends.

## Conditions of the first and second order

Fermat's rule (@thm:fermat-rn) says that at a local minimizer $x^*$ of a differentiable $f$ the gradient is zero. The point is then a [[critical-point|critical point]]. The second derivative gives more.

::: proposition prop:kkt-second-order-unconstrained (Conditions of the second order without constraints) {lean="none: Mathlib has no second order conditions for minimizers of functions of several variables"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$.

1. If $x^*$ is a local minimizer, then $\nabla f(x^*) = 0$ and $\nabla^2 f(x^*)$ is positive semidefinite.
2. If $\nabla f(x^*) = 0$ and $\nabla^2 f(x^*)$ is positive definite, then $x^*$ is a strict local minimizer.
:::

::: proof
1. The gradient is zero by Fermat's rule. Fix $d \in \mathbb{R}^n$ and put $\varphi(t) = f(x^* + t d)$. Then $\varphi$ has a local minimum at $0$, with $\varphi'(0) = \langle \nabla f(x^*), d \rangle = 0$ and $\varphi''(0) = d^{\mathsf T} \nabla^2 f(x^*) d$. By Taylor's formula $\varphi(t) = \varphi(0) + \frac12 \varphi''(0) t^2 + o(t^2)$. If $\varphi''(0) < 0$, then $\varphi(t) < \varphi(0)$ for small $t \ne 0$, which is impossible. So $d^{\mathsf T} \nabla^2 f(x^*) d \ge 0$ for every $d$.
2. This is part 1 of @thm:second-derivative-test-rn.
:::

The Hessian is symmetric, so by the spectral theorem (@thm:spectral-real) it has an orthonormal basis of eigenvectors $q_1, \dots, q_n$ with real eigenvalues $\lambda_1 \le \dots \le \lambda_n$. In this basis $d^{\mathsf T} \nabla^2 f(x^*) d = \sum_k \lambda_k c_k^2$ for $d = \sum_k c_k q_k$. So the Hessian is positive semidefinite exactly when $\lambda_1 \ge 0$, and positive definite exactly when $\lambda_1 > 0$. If $\lambda_1 < 0 < \lambda_n$, then $f$ decreases from $x^*$ along $q_1$ and increases along $q_n$, and $x^*$ is a saddle point.

The two conditions leave a gap: a Hessian that is positive semidefinite but singular. There the test is silent. At $x = 0$ the functions $x^4$, $-x^4$ and $x^3$ all have $f' = 0$ and $f'' = 0$. The first has a strict minimum, the second a strict maximum, and the third neither. Higher derivatives or a direct argument must decide.

::: example ex:kkt-quadratic (A quadratic function)
Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ symmetric. Then $\nabla f(x) = Ax - b$ and $\nabla^2 f = A$. If $A$ is positive definite, the only critical point $x^* = A^{-1} b$ is the global minimizer, since $f$ is strictly convex. If $A$ has a negative eigenvalue $\lambda$ with the eigenvector $q$, then $f(tq) = \frac12 \lambda t^2 - t \, b^{\mathsf T} q \to -\infty$, so $p^* = -\infty$. If $A$ is positive semidefinite and singular, a minimizer exists exactly when $b$ is in the column space of $A$.
:::

## Rosenbrock's function

The function
$$ f(x, y) = (1 - x)^2 + 100 (y - x^2)^2 $$ {#eq:kkt-rosenbrock}
of H. Rosenbrock [@rosenbrock1960] is a standard test for the methods of Chapters 6 to 8. Its gradient is
$$ \nabla f(x, y) = \big( -2(1 - x) - 400 x (y - x^2) , \ 200 (y - x^2) \big) . $$
The second coordinate is zero only on the parabola $y = x^2$, and there the first is $-2(1 - x)$. So $(1, 1)$ is the only critical point. It is the global minimizer, since $f \ge 0 = f(1, 1)$. The Hessian there has the rows $(802, -400)$ and $(-400, 200)$, with the eigenvalues about $1001.6$ and $0.3994$. Both are positive, as part 2 of @prop:kkt-second-order-unconstrained needs, but their ratio is about $2508$.

The ratio of the eigenvalues is the condition number $\kappa$ of Chapter 2. The level curves near $(1, 1)$ are ellipses about $50$ times longer than they are wide, and away from $(1, 1)$ they bend along the parabola, as @fig:kkt-rosenbrock shows. The gradient points across the valley, not along it. So the conditions of this section find the minimizer at once by algebra, but a method that only follows $-\nabla f$ moves slowly along the valley. Chapter 6 measures how slowly.

::: figure fig:kkt-rosenbrock {fig=c4-kkt-rosenbrock width=0.75}
The level curves of Rosenbrock's function @eq:kkt-rosenbrock for the values $0.5$, $2$, $8$, $32$ and $128$, with the parabola $y = x^2$ dashed. The level curves are long and bent around the parabola, and the minimizer $(1, 1)$ lies at the bottom of the curved valley.
:::

::: check chk:kkt-unconstrained
Find the critical points of $f(x, y) = x^3 - 3x + y^2$, and decide the type of each by the eigenvalues of the Hessian. Is the local minimizer global?
:::
