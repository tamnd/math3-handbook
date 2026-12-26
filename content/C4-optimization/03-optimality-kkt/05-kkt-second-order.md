---
title: Conditions of the second order
---

A KKT point need not be a minimizer, in the same way as a critical point need not be one. Without constraints, the Hessian decides. With constraints, two changes are needed. The Hessian of $f$ is replaced by the Hessian of the Lagrange function, which carries the curvature of the constraints. And only the directions where the first order says nothing are tested. In this section $f$, $g_i$ and $h_j$ are of class $C^2$.

## The critical cone

Let $x^*$ be a KKT point with the multipliers $(\lambda^*, \nu^*)$. For $d$ in the linearized cone $\mathcal{F}(x^*)$, the first line of @eq:kkt-conditions gives
$$ \langle \nabla f(x^*), d \rangle = - \sum_{i \in \mathcal{A}(x^*)} \lambda^*_i \langle \nabla g_i(x^*), d \rangle - \sum_j \nu^*_j \langle \nabla h_j(x^*), d \rangle \ge 0 , $$
since each $\lambda^*_i \ge 0$, each $\langle \nabla g_i(x^*), d \rangle \le 0$ and the last sum is zero. If the inequality is strict, $f$ increases to the first order along $d$. The directions with equality are the ones that the second order must decide.

::: definition def:kkt-critical-cone (Critical cone)
The **critical cone** of a KKT point $x^*$ with the multipliers $(\lambda^*, \nu^*)$ is
$$ \mathcal{C}(x^*, \lambda^*) = \{ d \in \mathcal{F}(x^*) : \langle \nabla g_i(x^*), d \rangle = 0 \text{ for all } i \in \mathcal{A}(x^*) \text{ with } \lambda^*_i > 0 \} . $$
:::

::: lean def:kkt-critical-cone
:::

By the computation above, $\mathcal{C}(x^*, \lambda^*)$ is the set of the $d \in \mathcal{F}(x^*)$ with $\langle \nabla f(x^*), d \rangle = 0$. An active constraint with $\lambda^*_i > 0$ must stay active along a critical direction. An active constraint with $\lambda^*_i = 0$ only has to stay satisfied.

::: theorem thm:kkt-second-order (Conditions of the second order) {lean="none: Mathlib has no second order conditions for constrained problems"}
Let $x^*$ be a KKT point with the multipliers $(\lambda^*, \nu^*)$, and let $H = \nabla^2_{xx} \mathcal{L}(x^*, \lambda^*, \nu^*)$ be the Hessian of the Lagrange function in $x$.

1. If $x^*$ is a local minimizer and LICQ holds at $x^*$, then $d^{\mathsf T} H d \ge 0$ for all $d \in \mathcal{C}(x^*, \lambda^*)$.
2. If $d^{\mathsf T} H d > 0$ for all $d \ne 0$ in $\mathcal{C}(x^*, \lambda^*)$, then $x^*$ is a strict local minimizer.
:::

::: proof
Part 1 is @exr:kkt-second-order-proof. For part 2, suppose that $x^*$ is not a strict local minimizer. Then there are $x_k \in S$ with $x_k \ne x^*$, $x_k \to x^*$ and $f(x_k) \le f(x^*)$. Write $x_k = x^* + t_k d_k$ with $t_k = \lVert x_k - x^* \rVert$ and $\lVert d_k \rVert = 1$. Pass to a subsequence with $d_k \to d$, so $\lVert d \rVert = 1$ and $d \in T_S(x^*) \subseteq \mathcal{F}(x^*)$ by @prop:kkt-tangent-linearized.

From $f(x_k) \le f(x^*)$ and Taylor's formula, $\langle \nabla f(x^*), d \rangle \le 0$. The computation before @def:kkt-critical-cone gives the opposite inequality, so $\langle \nabla f(x^*), d \rangle = 0$ and $d \in \mathcal{C}(x^*, \lambda^*)$.

Write $\mathcal{L}(x)$ for $\mathcal{L}(x, \lambda^*, \nu^*)$. For a feasible $x$, $\mathcal{L}(x) \le f(x)$, since $\lambda^*_i g_i(x) \le 0$ and $h_j(x) = 0$. Also $\mathcal{L}(x^*) = f(x^*)$ by complementary slackness, and $\nabla \mathcal{L}(x^*) = 0$. Taylor's formula of the second order gives
$$ \mathcal{L}(x^*) + \tfrac12 t_k^2 \, d_k^{\mathsf T} H d_k + o(t_k^2) = \mathcal{L}(x_k) \le f(x_k) \le f(x^*) = \mathcal{L}(x^*) . $$
Divide by $t_k^2$ and let $k \to \infty$: $d^{\mathsf T} H d \le 0$. This contradicts the hypothesis, since $d \ne 0$ lies in the critical cone.
:::

The Hessian of the Lagrange function is $H = \nabla^2 f(x^*) + \sum_i \lambda^*_i \nabla^2 g_i(x^*) + \sum_j \nu^*_j \nabla^2 h_j(x^*)$. With linear constraints it is the Hessian of $f$. With curved constraints the extra terms matter, and the Hessian of $f$ without them can give the wrong answer.

::: example ex:kkt-saddle-minimizer (A saddle that becomes a minimizer)
Minimize $f(x, y) = y^2 + 2y - x^2$ subject to $h(x, y) = x^2 - y = 0$. The Hessian of $f$ has the eigenvalues $-2$ and $2$, and $f$ has a saddle point at $(0, -1)$. At $(0, 0)$, $\nabla f = (0, 2)$ and $\nabla h = (0, -1)$, so $(0, 0)$ is a KKT point with $\nu^* = 2$. LICQ holds, and $\mathcal{C} = \{ d : d_2 = 0 \}$, the $x$-axis. The Hessian of $f$ gives $d^{\mathsf T} \nabla^2 f \, d = -2 d_1^2 < 0$ there. But
$$ H = \nabla^2 f + 2 \nabla^2 h = \begin{pmatrix} -2 & 0 \\ 0 & 2 \end{pmatrix} + 2 \begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} , $$
which is positive on $\mathcal{C} \setminus \{ 0 \}$. So $(0, 0)$ is a strict local minimizer. Directly: on the parabola $y = x^2$, $f = x^2 + x^4$. @fig:kkt-second-order shows the picture.
:::

::: figure fig:kkt-second-order {fig=c4-kkt-second-order width=0.7}
The level curves of $f(x, y) = y^2 + 2y - x^2$, hyperbolas around the saddle point $(0, -1)$, and the parabola $y = x^2$. The parabola touches the level curve $f = 0$ at the origin and otherwise stays in the region $f > 0$, so the origin is a strict minimizer on the parabola.
:::

## Equality constraints and the reduced Hessian

If all constraints are equations, or if $\lambda^*_i > 0$ for every active $i$, the critical cone is the subspace
$$ \mathcal{C} = \{ d : \langle \nabla g_i(x^*), d \rangle = 0 \text{ for } i \in \mathcal{A}(x^*) , \ \langle \nabla h_j(x^*), d \rangle = 0 \text{ for all } j \} . $$
Let the columns of an $n \times k$ matrix $Z$ be a basis of $\mathcal{C}$. Each $d \in \mathcal{C}$ is $Z u$ for one $u \in \mathbb{R}^k$, and $d^{\mathsf T} H d = u^{\mathsf T} (Z^{\mathsf T} H Z) u$. So the test of @thm:kkt-second-order is a test of the *reduced Hessian* $Z^{\mathsf T} H Z$. Part 2 asks that it be positive definite, and part 1 that it be positive semidefinite. Another basis gives $Z' = Z B$ with an invertible $B$ and the matrix $B^{\mathsf T} (Z^{\mathsf T} H Z) B$. By Sylvester's law of inertia (@thm:form-sylvester) it has the same numbers of positive, negative and zero eigenvalues. So the test does not depend on the basis. Many books test the same thing by the signs of the minors of a bordered Hessian.

If some active $\lambda^*_i$ is zero, the critical cone is a polyhedral cone but not a subspace. Testing a quadratic form on a cone is harder: in general it needs a check of each face, and for large $n$ it is a hard problem.

::: check chk:kkt-second-order
In @ex:kkt-saddle-minimizer, replace the constraint by $x^2 - c y = 0$ with $c > 0$. Find $\nu^*$ and the reduced Hessian at $(0, 0)$. For which $c$ is the origin a strict local minimizer?
:::
