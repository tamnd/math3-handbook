---
title: The dual function
---

The problem of this chapter is @eq:kkt-problem of Chapter 3:
$$ \text{minimize } f(x) \quad \text{subject to} \quad g_i(x) \le 0 \ (i = 1, \dots, m) , \quad h_j(x) = 0 \ (j = 1, \dots, p) . $$
The functions may now take the value $+\infty$, so that a domain can be built into them. Let $D$ be the set of the points where $f$ and all $g_i$ and $h_j$ are finite, and assume that $D$ is not empty. The feasible set is $S = \{ x \in D : g_i(x) \le 0, \ h_j(x) = 0 \}$, and $p^* = \inf_{x \in S} f(x)$, with $p^* = +\infty$ when $S$ is empty. In this chapter the problem is called the **primal problem**. The [[lagrange-function|Lagrange function]] is
$$ \mathcal{L}(x, \lambda, \nu) = f(x) + \sum_{i=1}^m \lambda_i g_i(x) + \sum_{j=1}^p \nu_j h_j(x) , \qquad x \in D , \ \lambda \in \mathbb{R}^m , \ \nu \in \mathbb{R}^p . $$ {#eq:ldual-lagrange}

::: definition def:ldual-dual-function (Dual function)
The **dual function** of the problem is
$$ q(\lambda, \nu) = \inf_{x \in D} \mathcal{L}(x, \lambda, \nu) , \qquad \lambda \in \mathbb{R}^m , \ \nu \in \mathbb{R}^p . $$ {#eq:ldual-dual-function}
It may take the value $-\infty$.
:::

::: lean def:ldual-dual-function
:::

The infimum is over all of $D$, with no constraint. The constraints enter only through their prices $\lambda_i$ and $\nu_j$. The letter $q$ keeps $g$ free for the constraints.

::: proposition prop:ldual-concave (The dual function is concave)
The dual function is concave, whatever the functions $f$, $g_i$ and $h_j$ are.
:::

::: proof
For a fixed $x \in D$, the map $(\lambda, \nu) \mapsto \mathcal{L}(x, \lambda, \nu)$ is affine. So $-q$ is the supremum of the affine functions $-\mathcal{L}(x, \cdot, \cdot)$, and it is convex by @prop:cvxf-supremum.
:::

::: lean prop:ldual-concave
:::

@fig:ldual-dual-function draws this for @eq:ldual-running. Each feasible or infeasible $x$ gives a line $\lambda \mapsto f(x) + \lambda g(x)$, and $q$ is the lower edge of all these lines. A point with $g(x) > 0$ gives a rising line, and a point with $g(x) < 0$ a falling one.

::: figure fig:ldual-dual-function {fig=c4-ldual-dual-function width=0.75}
The lines $\lambda \mapsto x^2 + 1 + \lambda (x - 2)(x - 4)$ for $x = 0, 1, 1.5, 2, 2.5$ and $3$, and their lower envelope $q(\lambda)$ in the accent colour. The line of $x = 2$ is flat at the height $5$, since the constraint is active there. It touches $q$ at its maximum $q(2) = 5$.
:::

## Four examples

The dual function has a closed form for many problems. In each example below, the minimization over $x$ is a minimization without constraints.

::: proposition prop:ldual-lp-dual (The dual of a linear program)
For the linear program "minimize $\langle c, x \rangle$ subject to $Ax = b$ and $x \ge 0$", with an $m \times n$ matrix $A$,
$$ q(\lambda, \nu) = \begin{cases} -\langle b, \nu \rangle & \text{if } c + A^{\mathsf T} \nu - \lambda = 0 , \\ -\infty & \text{otherwise.} \end{cases} $$
:::

::: proof
The constraints are $-x_i \le 0$ with the multipliers $\lambda_i$ and $Ax - b = 0$ with $\nu$. So
$$ \mathcal{L}(x, \lambda, \nu) = \langle c, x \rangle - \langle \lambda, x \rangle + \langle \nu, Ax - b \rangle = -\langle b, \nu \rangle + \langle c + A^{\mathsf T} \nu - \lambda, x \rangle . $$
An affine function of $x$ is bounded below on $\mathbb{R}^n$ only if it is constant.
:::

::: lean prop:ldual-lp-dual
:::

*Least norm.* For "minimize $\lVert x \rVert^2$ subject to $Ax = b$", the Lagrange function $\lVert x \rVert^2 + \langle \nu, Ax - b \rangle$ is a convex quadratic function of $x$. Its gradient $2x + A^{\mathsf T} \nu$ is zero at $x = -\frac12 A^{\mathsf T} \nu$, so
$$ q(\nu) = -\tfrac14 \lVert A^{\mathsf T} \nu \rVert^2 - \langle b, \nu \rangle . $$ {#eq:ldual-least-norm}
This is a concave quadratic function of $\nu$, with no constraints.

*A convex quadratic program.* Let $Q$ be positive definite, and minimize $\frac12 \langle x, Qx \rangle + \langle c, x \rangle$ subject to $Ax \le b$. The gradient of the Lagrange function in $x$ is $Qx + c + A^{\mathsf T} \lambda$, which is zero at $x(\lambda) = -Q^{-1}(c + A^{\mathsf T} \lambda)$. Substitute this to get
$$ q(\lambda) = -\tfrac12 \langle c + A^{\mathsf T} \lambda, Q^{-1} (c + A^{\mathsf T} \lambda) \rangle - \langle b, \lambda \rangle . $$ {#eq:ldual-qp-dual}
The dual is again a quadratic problem, now with the simple constraints $\lambda \ge 0$ in place of $Ax \le b$. A program can evaluate $q$ by solving one linear system.

::: algorithm alg:ldual-dual-value (The dual function by an inner minimization) {lean="none: the routine solves a linear system in floating point, and Mathlib has no specification for its output"}
Input: $Q$ positive definite, $c$, $A$, $b$, and prices $\lambda \ge 0$.
1. solve $Q x = -(c + A^{\mathsf T} \lambda)$
2. $q \leftarrow \frac12 \langle x, Qx \rangle + \langle c, x \rangle + \langle \lambda, Ax - b \rangle$
3. return $q$, and $Ax - b$, the gradient of $q$ at $\lambda$
:::

Step 3 is right because $\nabla_x \mathcal{L} = 0$ at $x(\lambda)$. So the chain rule gives $\nabla q(\lambda) = Ax(\lambda) - b$, the derivative of $\mathcal{L}$ in $\lambda$. With the gradient, the program in `examples/C4/dual/` climbs $q$ by steps $\lambda \leftarrow \max(\lambda + s (Ax - b), 0)$. For the point of the triangle nearest to $(2, 1)$ of @exr:kkt-triangle, written with $Q = I$ and $c = -(2, 1)$, the step $s = \frac13$ gives $q(\lambda)$ within $10^{-8}$ of $f(x^*) = -\frac32$ after $200$ steps. Also $\lambda$ tends to the multipliers $(0, 0, 1)$ of Chapter 3.

```go file=examples/C4/dual/dual.go region=dual-value
r := make([]float64, len(p.C)) // r = −(c + Aᵀλ)
for k := range r {
    r[k] = -p.C[k]
}
for i, a := range p.A {
    addScaled(r, -lam[i], a)
}
x = f.Solve(r) // step 1: Qx = −(c + Aᵀλ)
q = 0.5*dot(x, matVec(p.Q, x)) + dot(p.C, x)
grad = make([]float64, len(p.A))
for i, a := range p.A {
    grad[i] = dot(a, x) - p.B[i] // g_i(x(λ)), the partial derivative of q in λ_i
    q += lam[i] * grad[i]
}
```

*Two-way partitioning.* The fourth problem is not convex. Let $W$ be a symmetric $n \times n$ matrix, and minimize $\langle x, Wx \rangle$ subject to $x_i^2 = 1$ for all $i$. A feasible $x$ has entries $\pm 1$, so it splits $\{ 1, \dots, n \}$ into two parts, and $\langle x, Wx \rangle = \sum_{i, j} W_{ij} x_i x_j$ counts $W_{ij}$ with the sign $+$ inside a part and $-$ across. There are $2^n$ feasible points, and no method is known that finds the best one fast for all $W$. The dual function is easy all the same:
$$ \mathcal{L}(x, \nu) = \langle x, Wx \rangle + \sum_i \nu_i (x_i^2 - 1) = \langle x, (W + \operatorname{diag} \nu) x \rangle - \sum_i \nu_i . $$
A quadratic form is bounded below exactly when its matrix is [[positive-semidefinite|positive semidefinite]], and then its infimum is $0$. So
$$ q(\nu) = \begin{cases} -\sum_i \nu_i & \text{if } W + \operatorname{diag} \nu \text{ is positive semidefinite,} \\ -\infty & \text{otherwise.} \end{cases} $$ {#eq:ldual-partition-dual}

::: proposition prop:ldual-partition-bound (The eigenvalue bound for partitioning) {lean="none: the eigenvalue bound on the quadratic form needs spectral theory of symmetric matrices in a form that is long to use"}
Let $\lambda_{\min}$ be the smallest eigenvalue of $W$. Here $\lambda_{\min}$ and the eigenvalues $\lambda_k$ of $W$ are not multipliers. Then $\langle x, Wx \rangle \ge n \lambda_{\min}$ for all $x \in \{ -1, 1 \}^n$, and $q(\nu) = n \lambda_{\min}$ at $\nu = -\lambda_{\min} (1, \dots, 1)$.
:::

::: proof
For this $\nu$, the matrix $W + \operatorname{diag} \nu = W - \lambda_{\min} I$ has the eigenvalues $\lambda_k - \lambda_{\min} \ge 0$, so $q(\nu) = n \lambda_{\min}$ by @eq:ldual-partition-dual. The inequality is also Rayleigh's theorem: $\langle x, Wx \rangle \ge \lambda_{\min} \lVert x \rVert^2 = n \lambda_{\min}$ by @thm:rayleigh, since $\lVert x \rVert^2 = n$.
:::

## The dual function through conjugates

When the constraints are linear, the dual function is the [[convex-conjugate|conjugate]] of $f$ in disguise. Recall from @def:cvxf-conjugate that $f^*(y) = \sup_x ( \langle y, x \rangle - f(x) )$.

::: proposition prop:ldual-conjugate-form (The dual function through the conjugate)
For "minimize $f(x)$ subject to $Ax \le b$ and $Cx = d$",
$$ q(\lambda, \nu) = -f^*(-A^{\mathsf T} \lambda - C^{\mathsf T} \nu) - \langle b, \lambda \rangle - \langle d, \nu \rangle . $$
:::

::: proof
Collect the terms in $x$:
$$ q(\lambda, \nu) = \inf_x \big( f(x) + \langle A^{\mathsf T} \lambda + C^{\mathsf T} \nu, x \rangle \big) - \langle b, \lambda \rangle - \langle d, \nu \rangle , $$
and $\inf_x ( f(x) - \langle y, x \rangle ) = -f^*(y)$ with $y = -A^{\mathsf T} \lambda - C^{\mathsf T} \nu$.
:::

::: lean prop:ldual-conjugate-form
:::

So a table of conjugates is a table of duals. For "minimize $\lVert x \rVert$ subject to $Ax = b$", with any norm, the conjugate of the norm is the indicator of the unit ball of the dual norm $\lVert \cdot \rVert_*$ of @sec:cvxf-conjugate. The dual function is $q(\nu) = -\langle b, \nu \rangle$ when $\lVert A^{\mathsf T} \nu \rVert_* \le 1$, and $-\infty$ otherwise. Replace $\nu$ by $-\nu$, and the dual problem reads "maximize $\langle b, \nu \rangle$ subject to $\lVert A^{\mathsf T} \nu \rVert_* \le 1$".

::: check chk:ldual-function
Compute the dual function of "minimize $x^2$ subject to $2 - x \le 0$". Where is it largest, and what is the largest value?
:::
