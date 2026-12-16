---
title: Minimization and steepest descent
---

A ball on a curved surface rolls downhill and comes to rest at the lowest point. For a symmetric positive definite matrix there is a surface whose lowest point is the solution of $Ax = b$. We can solve the system by walking downhill, with only products with $A$. This view leads to conjugate gradients; its simplest form is steepest descent.

## The quadratic

Let $A$ be symmetric positive definite, $x^{*} = A^{-1} b$, and
$$ f(x) = \frac{1}{2} x^{\mathsf T} A x - b^{\mathsf T} x . $$ {#eq:itm-quadratic}
The [A-norm]{.idx}, or energy norm, is $\lVert v \rVert_A = (v^{\mathsf T} A v)^{1/2}$. It is a norm because $A$ is positive definite.

::: proposition prop:itm-quadratic (The quadratic of a positive definite system)
For every $y$,
$$ f(y) - f(x^{*}) = \frac{1}{2} \lVert y - x^{*} \rVert_A^{2} , \qquad \nabla f(y) = A y - b = -r(y) , $$
where $r(y) = b - Ay$ is the residual. So $x^{*}$ is the unique minimum of $f$, and to make $f$ smaller is to make the A-norm of the error smaller.
:::

::: proof
Put $y = x^{*} + e$ and use $A x^{*} = b$ and $A^{\mathsf T} = A$:
$$ f(x^{*} + e) = \tfrac{1}{2} x^{*\mathsf T} A x^{*} + e^{\mathsf T} A x^{*} + \tfrac{1}{2} e^{\mathsf T} A e - b^{\mathsf T} x^{*} - b^{\mathsf T} e = f(x^{*}) + \tfrac{1}{2} e^{\mathsf T} A e . $$
The gradient of $\frac{1}{2} x^{\mathsf T} A x$ is $Ax$ for symmetric $A$, and the gradient of $b^{\mathsf T} x$ is $b$.
:::

The level sets of $f$ are ellipsoids around $x^{*}$, with axes along the eigenvectors of $A$. The axis for the eigenvalue $\lambda$ has a length proportional to $\lambda^{-1/2}$. So the ratio of the longest axis to the shortest is $\sqrt{\kappa}$, where $\kappa = \lambda_n/\lambda_1$ is the condition number.

Suppose we are at $x$ with the residual $r$ and walk along a direction $p$. The function $\alpha \mapsto f(x + \alpha p)$ is a parabola, $f(x) - \alpha p^{\mathsf T} r + \frac{1}{2} \alpha^{2} p^{\mathsf T} A p$. Its minimum, the [exact line search]{.idx}, is at
$$ \alpha = \frac{p^{\mathsf T} r}{p^{\mathsf T} A p} , $$ {#eq:itm-line-search}
and the new residual $r - \alpha A p$ is orthogonal to $p$. The direction lowers $f$ exactly when $p^{\mathsf T} r \ne 0$.

## Steepest descent

The function falls fastest along the negative gradient, which is the residual. This is the [[gradient-descent|method of steepest descent]] of multivariable calculus, with a step that we can compute exactly.

::: definition def:itm-steepest-descent (Steepest descent for a linear system)
Let $A$ be symmetric positive definite. The [steepest descent]{.idx} method for $Ax = b$ starts from $x_0$ and computes, for $k = 0, 1, 2, \dots$,
$$ r_k = b - A x_k , \qquad \alpha_k = \frac{r_k^{\mathsf T} r_k}{r_k^{\mathsf T} A r_k} , \qquad x_{k + 1} = x_k + \alpha_k r_k . $$ {#eq:itm-steepest}
:::

One product with $A$ per step is enough, since $r_{k + 1} = r_k - \alpha_k A r_k$ reuses the product:

```go file=examples/C1/iterative/iterative.go region=steepest
for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
    A(r, ar)
    alpha := dot(r, r) / dot(r, ar) // the minimum of the quadratic along r
    for i := range x {
        x[i] += alpha * r[i]
        r[i] -= alpha * ar[i] // the new residual b - Ax
    }
    res = append(res, norm(r)/nb)
}
```

Example: for $A = \operatorname{diag}(1, 2)$, $b = (1, 2)$ and $x_0 = 0$, the residual is $r_0 = (1, 2)$, so $r_0^{\mathsf T} r_0 = 5$, $r_0^{\mathsf T} A r_0 = 9$, and $x_1 = \frac{5}{9}(1, 2)$. The answer is $(1, 1)$, so the error has fallen from $(1, 1)$ to $(\frac{4}{9}, -\frac{1}{9})$.

Non-example: the iteration $x_{k + 1} = x_k + \tau r_k$ with a fixed $\tau$ also walks along the residual, but it is not steepest descent. It is Richardson iteration, and it diverges when $\tau > 2/\lambda_n$, while steepest descent never makes $f$ larger.

## The rate

::: theorem thm:itm-descent-rate (Rate of steepest descent)
Let $A$ be symmetric positive definite with the condition number $\kappa$, and $e_k = x^{*} - x_k$. Steepest descent satisfies
$$ \lVert e_{k + 1} \rVert_A \le \frac{\kappa - 1}{\kappa + 1} \lVert e_k \rVert_A . $$
:::

::: proof
We have $r_k = A e_k$ and $e_{k + 1} = e_k - \alpha_k r_k$. Expand, with $r = r_k$:
$$ \lVert e_{k + 1} \rVert_A^{2} = e_k^{\mathsf T} A e_k - 2\alpha_k r^{\mathsf T} A e_k + \alpha_k^{2} r^{\mathsf T} A r = \lVert e_k \rVert_A^{2} - \frac{(r^{\mathsf T} r)^{2}}{r^{\mathsf T} A r} . $$
Since $\lVert e_k \rVert_A^{2} = e_k^{\mathsf T} A e_k = r^{\mathsf T} A^{-1} r$, this is
$$ \lVert e_{k + 1} \rVert_A^{2} = \lVert e_k \rVert_A^{2} \left( 1 - \frac{(r^{\mathsf T} r)^{2}}{(r^{\mathsf T} A r)(r^{\mathsf T} A^{-1} r)} \right) . $$
The fraction does not change when $r$ is scaled, so let $\lVert r \rVert_2 = 1$. We need the [Kantorovich inequality]{.idx} [@kantorovich1948]
$$ (r^{\mathsf T} A r)(r^{\mathsf T} A^{-1} r) \le \frac{(\lambda_1 + \lambda_n)^{2}}{4 \lambda_1 \lambda_n} \qquad \text{for } \lVert r \rVert_2 = 1 . $$
For every eigenvalue $\lambda$ of $A$, $(\lambda - \lambda_1)(\lambda - \lambda_n) \le 0$, and division by $\lambda$ gives $\lambda + \lambda_1 \lambda_n / \lambda \le \lambda_1 + \lambda_n$. Write $r = \sum_i c_i q_i$ in orthonormal eigenvectors, with $\sum_i c_i^{2} = 1$. Then
$$ r^{\mathsf T} A r + \lambda_1 \lambda_n \, r^{\mathsf T} A^{-1} r = \sum_i c_i^{2} \Bigl( \lambda_i + \frac{\lambda_1 \lambda_n}{\lambda_i} \Bigr) \le \lambda_1 + \lambda_n . $$
By the inequality of the arithmetic and geometric means, the left side is at least $2 \bigl( \lambda_1 \lambda_n (r^{\mathsf T} A r)(r^{\mathsf T} A^{-1} r) \bigr)^{1/2}$. Square and divide to get the Kantorovich inequality. Then
$$ 1 - \frac{4 \lambda_1 \lambda_n}{(\lambda_1 + \lambda_n)^{2}} = \frac{(\lambda_n - \lambda_1)^{2}}{(\lambda_n + \lambda_1)^{2}} = \Bigl( \frac{\kappa - 1}{\kappa + 1} \Bigr)^{2} . $$
:::

The rate is the same as that of Richardson iteration with the best fixed step (@ex:itm-richardson). Steepest descent needs no $\lambda_1$ and $\lambda_n$, but it is no faster: the gap $1 - \rho$ is still about $2/\kappa$. On the model problem with $m = 16$ the Go code needs 1,044 steepest descent steps, about as many as Jacobi.

Why so slow? The exact line search makes the new residual orthogonal to the old one, so the walk turns by a right angle at every step. In a long narrow valley it crosses the valley again and again and makes little progress along it. @fig:itm-zigzag shows this for $\kappa = 8$, from a start where the bound of @thm:itm-descent-rate holds with equality at every step.

::: figure fig:itm-zigzag {fig=c1-itm-zigzag width=0.8}
Level sets of $f$ for a $2 \times 2$ matrix with the eigenvalues 1 and 8, rotated by $30^\circ$. Steepest descent (black) starts at the lower left and turns by a right angle at each step; the A-norm of the error falls by exactly $7/9$ per step. Conjugate gradients (accent) start at the same point and reach the centre $x^{*}$ in two steps.
:::

::: pitfall pit:itm-descent-residual
Steepest descent makes $f$, and so the A-norm of the error, smaller at every step. It need not make the residual smaller. For $A = \operatorname{diag}(1, 100)$ and $e_0 = (1, 0.001)$, the first step multiplies $\lVert e \rVert_A$ by 0.70 but $\lVert r \rVert_2$ by about 4.9 (@exr:itm-cg-monotone).
:::

The fix for the zigzag is not to choose a better step length but a better direction. After the first step, the next direction should not undo the progress made along the earlier ones. This is the idea of conjugate directions.

::: check chk:itm-descent
1. Find $f$, $x^{*}$ and $f(x^{*})$ for $A = \operatorname{diag}(2, 4)$ and $b = (2, 4)$.
2. Show that $r_{k + 1}^{\mathsf T} r_k = 0$ in steepest descent.
3. A matrix has $\kappa = 10^{4}$. About how many steepest descent steps reduce the A-norm error by $10^{6}$?
:::
