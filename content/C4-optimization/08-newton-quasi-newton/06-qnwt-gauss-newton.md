---
title: Nonlinear least squares
---

A model with parameters $x \in \mathbb{R}^n$ predicts $N \ge n$ measurements. The misfits form the residual map $r : \mathbb{R}^n \to \mathbb{R}^N$, and we minimize $f(x) = \frac12 \lVert r(x) \rVert^2$. Let $J(x)$ be the $N \times n$ [[jacobian-matrix|Jacobian matrix]] of $r$, with the rows $\nabla r_i(x)^{\mathsf T}$. The chain rule gives
$$ \nabla f(x) = J(x)^{\mathsf T} r(x) , \qquad \nabla^2 f(x) = J(x)^{\mathsf T} J(x) + \sum_{i=1}^N r_i(x) \, \nabla^2 r_i(x) . $$ {#eq:qnwt-ls-hessian}
The first term needs only first derivatives. The second term is small when the residuals are small or when $r$ is close to affine.

## The Gauss-Newton method

::: definition def:qnwt-gauss-newton (Gauss-Newton method)
Write $r_k = r(x_k)$ and $J_k = J(x_k)$, and let $J_k$ have full column rank. The **Gauss-Newton method** sets $x_{k+1} = x_k + d_k$, where
$$ J_k^{\mathsf T} J_k \, d_k = -J_k^{\mathsf T} r_k . $$ {#eq:qnwt-gn}
:::

::: lean def:qnwt-gauss-newton
:::

This is the Newton system @eq:qnwt-newton-system without the second term of @eq:qnwt-ls-hessian. By @thm:normal-equations, @eq:qnwt-gn are the normal equations of the linear least squares problem $\min_d \lVert J_k d + r_k \rVert^2$. So $d_k$ minimizes the linearization $r_k + J_k d$ of $r(x_k + d)$; in practice QR solves this problem (@thm:least-squares-qr).

The matrix $J_k^{\mathsf T} J_k$ is positive definite (@thm:ata-invertible) even where $\nabla^2 f$ is not. If $\nabla f(x_k) \ne 0$, then $\nabla f(x_k)^{\mathsf T} d_k = -d_k^{\mathsf T} J_k^{\mathsf T} J_k d_k < 0$, and $d_k$ is a descent direction (@def:gdes-descent-direction).

## Local convergence

::: theorem thm:qnwt-gauss-newton (Local convergence of Gauss-Newton) {lean="none: Mathlib has no convergence results for the Gauss Newton method"}
Let $r$ be continuously differentiable on an open set that contains a closed ball $B$ about $x^*$, and let $J(x^*)^{\mathsf T} r(x^*) = 0$. Suppose that for all $x, y \in B$
$$ J(x)^{\mathsf T} J(x) \succeq s^2 I , \quad \lVert J(x) - J(y) \rVert \le L \lVert x - y \rVert , \quad \lVert J(x) \rVert \le \beta , \quad \lVert (J(x) - J(x^*))^{\mathsf T} r(x^*) \rVert \le \nu \lVert x - x^* \rVert , $$
with $s > 0$ and $\nu < s^2$. Then for $x \in B$ the Gauss-Newton point $x_+ = x + d$ satisfies
$$ \lVert x_+ - x^* \rVert \le \frac{\nu}{s^2} \lVert x - x^* \rVert + \frac{\beta L}{2 s^2} \lVert x - x^* \rVert^2 . $$ {#eq:qnwt-gn-rate}
:::

::: proof
Write $J = J(x)$, $r = r(x)$ and $e = x - x^*$. By @eq:qnwt-gn, $x_+ - x^* = (J^{\mathsf T} J)^{-1} J^{\mathsf T} (J e - r)$. Since $J(x^*)^{\mathsf T} r(x^*) = 0$, we have $J^{\mathsf T} r(x^*) = (J - J(x^*))^{\mathsf T} r(x^*)$, so
$$ J^{\mathsf T} (J e - r) = J^{\mathsf T} \bigl( r(x^*) - r(x) + J e \bigr) - (J - J(x^*))^{\mathsf T} r(x^*) . $$
The segment from $x$ to $x^*$ lies in $B$, and $r(x^*) - r(x) + J e = \int_0^1 \bigl( J(x - te) - J \bigr) (-e) \, dt$. By the Lipschitz bound its norm is at most $\int_0^1 L t \lVert e \rVert^2 \, dt = \frac{L}{2} \lVert e \rVert^2$. The last term has norm at most $\nu \lVert e \rVert$, and $\lVert (J^{\mathsf T} J)^{-1} \rVert \le 1/s^2$. With $\lVert J^{\mathsf T} \rVert \le \beta$ this gives @eq:qnwt-gn-rate.
:::

If $r$ is twice differentiable, the best $\nu$ near $x^*$ is about the norm of the dropped term $S = \sum_i r_i(x^*) \nabla^2 r_i(x^*)$. Close to $x^*$ the right side of @eq:qnwt-gn-rate is below $q \lVert x - x^* \rVert$ with $q < 1$, and the iterates converge. There are three cases [@nocedal2006, Section 10.3].

- Zero residual, $r(x^*) = 0$: then $\nu = 0$, and the convergence is quadratic.
- Small residual, $\nu \ll s^2$: fast linear convergence with a factor of about $\nu/s^2$.
- Large residual, $\nu \ge s^2$: the method can fail to converge even near $x^*$, and Newton or quasi-Newton methods are better.

### Fitting a circle

We fit a circle with the center $c$ and the radius $R$ to points $p_1, \dots, p_N$ in the plane. The unknowns are $x = (c_1, c_2, R)$, and $r_i(x) = \lVert p_i - c \rVert - R$ is the signed distance from $p_i$ to the circle. The fit of @ex:lsq-circle in A1 measures a different error, which is linear in other unknowns.

The points $(4, 2)$, $(1, 5)$, $(-2, 2)$ and $(1 + 3\cos 1, 2 + 3\sin 1)$ lie on the circle with the center $(1, 2)$ and the radius $3$, so the residual at the solution is zero. From $(0, 0, 1)$ the values of $f$ are $25.04$, $2.854$, $0.04366$, $7.86 \cdot 10^{-6}$, $5.6 \cdot 10^{-13}$, $6 \cdot 10^{-27}$ and $0$. The exponent about doubles at each step, and the method recovers $(1, 2, 3)$ to $10^{-10}$ (`TestCircle`).

@fig:qnwt-circle-fit has 14 points with noise, and at the fit the largest $\lvert r_i \rvert$ is $0.226$. The errors $\lVert x_k - x^* \rVert$ fall from $3.0$ to $2.7 \cdot 10^{-12}$ in six steps. From $k = 3$ on, each is about $0.003$ times the one before: linear but fast convergence. At $x^*$ we have $s^2 = 1.604$ and $\lVert S \rVert / s^2 = 0.012$, so @eq:qnwt-gn-rate allows the factor $0.012$.

::: figure fig:qnwt-circle-fit {fig=c4-qnwt-circle-fit width=0.8}
Gauss-Newton fits a circle to 14 points with noise. The dashed circle is the start $x_0 = (0, 0, 1)$, the dotted circle is $x_1$, and the solid circle is the fit $x^*$, with the center $c = (1.034, 1.987)$ and the radius $3.004$.
:::

## The Levenberg-Marquardt method

Far from $x^*$, or when $J_k$ is close to rank deficient, the Gauss-Newton step can be far too long. Levenberg [@levenberg1944] and Marquardt [@marquardt1963] added a multiple of the identity to $J_k^{\mathsf T} J_k$.

::: proposition prop:qnwt-levenberg-marquardt (The Levenberg-Marquardt step) {lean="none: the properties of the damped step need long matrix algebra that Mathlib does not have"}
Let $J \in \mathbb{R}^{N \times n}$ and $r \in \mathbb{R}^N$ with $J^{\mathsf T} r \ne 0$. For $\lambda > 0$ put
$$ d(\lambda) = -(J^{\mathsf T} J + \lambda I)^{-1} J^{\mathsf T} r . $$ {#eq:qnwt-lm}

1. $d(\lambda)$ is the unique minimizer of $\lVert J d + r \rVert^2 + \lambda \lVert d \rVert^2$.
2. $d(\lambda)$ minimizes $\lVert J d + r \rVert^2$ over the ball $\lVert d \rVert \le \lVert d(\lambda) \rVert$.
3. $\lVert d(\lambda) \rVert$ decreases strictly in $\lambda$, and $\lambda d(\lambda) \to -J^{\mathsf T} r$ as $\lambda \to \infty$. If $J$ has full column rank, $d(\lambda)$ tends to the Gauss-Newton step as $\lambda \to 0$.
:::

::: proof
(1) The function $\lVert J d + r \rVert^2 + \lambda \lVert d \rVert^2$ is a quadratic with the matrix $J^{\mathsf T} J + \lambda I$, whose eigenvalues are at least $\lambda > 0$. So it is strictly convex, and its gradient $2 (J^{\mathsf T} J + \lambda I) d + 2 J^{\mathsf T} r$ is zero only at $d(\lambda)$.

(2) Let $\lVert d \rVert \le \lVert d(\lambda) \rVert$. By (1),
$$ \lVert J d + r \rVert^2 \ge \lVert J d(\lambda) + r \rVert^2 + \lambda \bigl( \lVert d(\lambda) \rVert^2 - \lVert d \rVert^2 \bigr) \ge \lVert J d(\lambda) + r \rVert^2 . $$

(3) By @thm:spectral-real, $J^{\mathsf T} J = Q \operatorname{diag}(\theta_1, \dots, \theta_n) Q^{\mathsf T}$ with $Q$ orthogonal and all $\theta_i \ge 0$. Put $c = Q^{\mathsf T} J^{\mathsf T} r \ne 0$. Then
$$ \lVert d(\lambda) \rVert^2 = \sum_{i=1}^n \frac{c_i^2}{(\theta_i + \lambda)^2} , \qquad \lambda d(\lambda) = -Q \operatorname{diag}\Bigl( \frac{\lambda}{\theta_i + \lambda} \Bigr) c . $$
Each term of the sum decreases in $\lambda$, strictly when $c_i \ne 0$. As $\lambda \to \infty$, $\lambda d(\lambda) \to -Q c = -J^{\mathsf T} r$. With full column rank all $\theta_i > 0$, and $d(\lambda) \to -Q \operatorname{diag}(1/\theta_i) c = -(J^{\mathsf T} J)^{-1} J^{\mathsf T} r$.
:::

By (2), $d(\lambda)$ is the trust region step of @sec:qnwt-modified for the model $\frac12 \lVert J d + r \rVert^2$ with the radius $\lVert d(\lambda) \rVert$. The method controls $\lambda$ in place of the radius. By (3), a large $\lambda$ gives a short step close to the gradient step $-\nabla f / \lambda$, and a small $\lambda$ gives the Gauss-Newton step. The **Levenberg-Marquardt method** takes the steps @eq:qnwt-lm. It decreases $\lambda_k$ after a step that lowers $f$, and it increases $\lambda_k$ and tries again after a step that does not.

::: algorithm alg:qnwt-gauss-newton (Levenberg-Marquardt, with Gauss-Newton for $\lambda_0 = 0$) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $r$ and $J$, a start $x_0$, the parameter $\lambda_0 \ge 0$ and a count of steps $n$.
1. set $x = x_0$ and $\lambda = \lambda_0$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $g = J(x)^{\mathsf T} r(x)$ and $A = J(x)^{\mathsf T} J(x) + \lambda I$
4. | solve $A d = -g$ by Cholesky; stop if $A$ is not positive definite
5. | if $\lambda_0 = 0$ or $f(x + d) < f(x)$: set $x = x + d$ and $\lambda = \lambda/10$
6. | else: set $\lambda = 10 \lambda$
7. return $x$
:::

The function `LevenbergMarquardt` in `examples/C4/newton/` follows the algorithm. Its loop body is

```go file=examples/C4/newton/newton.go region=gauss-newton
for i := range A { // A = J^T J + λ I
    for j := range A {
        for l := range J {
            A[i][j] += J[l][i] * J[l][j]
        }
    }
    A[i][i] += lambda
}
L, ok := Cholesky(A)
if !ok {
    break // J has dependent columns and λ = 0
}
d := CholSolve(L, axpy(make([]float64, len(g)), -1, g))
y := axpy(x, 1, d)
ry := p.R(y)
if lambda0 == 0 || half(ry) < half(r) {
    x, r = y, ry // take the step
    lambda /= 10
} else {
    lambda *= 10 // reject it and move toward a short gradient step
}
```

### An exponential decay

Let $t_i = i$ for $i = 0, \dots, 9$ and $y_i = 2 e^{-t_i/2} + \epsilon_i$, with the noise $\epsilon = (0.03, -0.02, 0.04, -0.01, 0.02, -0.03, 0.01, 0, -0.02, 0.01)$. We fit $x_1 e^{x_2 t}$, so $r_i(x) = x_1 e^{x_2 t_i} - y_i$.

- From $(1, 0)$, Gauss-Newton and Levenberg-Marquardt with $\lambda_0 = 10^{-3}$ both reach $x^* = (2.02261179, -0.50265704)$ with $f(x^*) = 0.00212862354$ (`TestExpFit`).
- From $(1, -1)$, Gauss-Newton breaks down. Its first step goes to about $(2.00, 0.599)$, a growing exponential with $f \approx 1.4 \cdot 10^5$. At step six $f$ jumps to about $10^{29}$, and later steps overflow.
- From $(1, -1)$, Levenberg-Marquardt rejects three trial steps and raises $\lambda$ to $1$. Then each step is accepted until $f$ stops changing. The value $f$ falls from $1.204$ to $0.220$, $0.0203$, $0.00228$ and $0.0021286$, and the method reaches the same $x^*$ (`TestExpFit`).

::: check chk:qnwt-gauss-newton
Let $r(x) = (x^2 - 4, \, x - 2)$ for $x \in \mathbb{R}$. From $x_0 = 1$, compute the Gauss-Newton step and the Levenberg-Marquardt step with $\lambda = 5$, and compare $f$ at the two new points. Which rate does @thm:qnwt-gauss-newton give near $x^* = 2$, and why?
:::
