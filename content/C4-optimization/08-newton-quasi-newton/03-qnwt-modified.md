---
title: Modified Newton and trust regions
---

Far from a minimizer of a nonconvex $f$, the Hessian can have negative eigenvalues, and the Newton system @eq:qnwt-newton-system can point toward a saddle point or a maximum. One repair changes the matrix. The other limits the length of the step.

## An indefinite Hessian

Let $f(x, y) = \frac14 x^4 - \frac12 x^2 + \frac12 y^2$. Then $\nabla f = (x^3 - x, y)$ and $\nabla^2 f = \operatorname{diag}(3x^2 - 1, 1)$. The minimizers are $(\pm 1, 0)$ with $f = -\frac14$, and $(0, 0)$ is a [[saddle-point|saddle point]] with the Hessian $\operatorname{diag}(-1, 1)$.

At $(0.3, 1)$ the gradient is $(-0.273, 1)$ and the Hessian is $\operatorname{diag}(-0.73, 1)$, which is indefinite. The Newton step $p = (-0.3740, -1)$ lands at $(-0.0740, 0)$, next to the saddle point: in $x$ the model has negative curvature, and the step goes to its maximum. With $0.73$ in place of $-0.73$ the step is $(0.3740, -1)$, toward the minimizer $(1, 0)$ (@fig:qnwt-indefinite).

::: figure fig:qnwt-indefinite {fig=c4-qnwt-indefinite width=0.8}
Level curves of $f$ for $f = -0.2$, $-0.1$, $0$, $0.2$ and $0.6$; the curve $f = 0$ is a figure eight through the saddle point (hollow). From $(0.3, 1)$ the Newton step goes to $(-0.074, 0)$, and the modified step to $(0.674, 0)$.
:::

Here $p$ is still a [[descent-direction|descent direction]]. At $(0.3, 0.1)$ it is not: there $p = (-0.3740, -0.1)$ and $\nabla f^{\mathsf T} p = 0.102 - 0.01 > 0$, so no line search can help.

## Three modifications

Write $H = \nabla^2 f(x_k)$ and $g = \nabla f(x_k)$. Each modification replaces $H$ by a [[positive-definite|positive definite]] $\tilde H$ and takes $p = -\tilde H^{-1} g$, a descent direction by @prop:qnwt-descent. The line search of @alg:qnwt-damped-newton applies unchanged.

1. Shift. Use $\tilde H = H + \tau I$ with $\tau > -\lambda_{\min}(H)$. The function `Direction` tries $\tau = 0$, $10^{-3}$, $10^{-2}, \dots$ until the Cholesky factorization succeeds:

```go file=examples/C4/newton/newton.go region=direction
L, ok := Cholesky(H)
for t := 1e-3; !ok; t *= 10 { // H is not positive definite: shift it
    tau = t
    L, ok = Cholesky(shift(H, tau))
}
```

On the example $\tau = 1$ is the first success (`TestIndefinite`), with $\tilde H = \operatorname{diag}(0.27, 2)$ and $p = (1.011, -0.5)$. Each trial costs a [[cholesky-factorization|Cholesky factorization]], about $n^3/3$ operations. A large $\tau$ gives nearly the short gradient step $-g/\tau$.

2. Modified Cholesky. The method of Gill and Murray runs @alg:cholesky once and increases each pivot that is too small. It gives $L L^{\mathsf T} = H + E$ with a diagonal $E \succeq 0$, and $E = 0$ when $H$ is safely positive definite [@nocedal2006, Section 3.4].

3. Eigenvalues. By @thm:spectral-real, $H = Q \operatorname{diag}(\lambda_i) Q^{\mathsf T}$ with $Q$ orthogonal. Put $\tilde H = Q \operatorname{diag}(\max(\lvert \lambda_i \rvert, \delta)) Q^{\mathsf T}$ with a small $\delta > 0$. Along an eigenvector of a negative eigenvalue the step now goes downhill. On the example every $\delta \le 0.73$ gives $\operatorname{diag}(0.73, 1)$.

Near a minimizer with a positive definite Hessian the three modifications leave $H$ unchanged, so @thm:qnwt-local-quadratic still applies.

## Trust regions

A line search chooses a direction and then a length. A trust region method bounds the length first, and then minimizes the model inside the bound.

::: definition def:qnwt-trust-region (Trust region method)
Let $f$ be twice continuously differentiable, let $B_k$ be symmetric, for example $\nabla^2 f(x_k)$, and let $m_k(p) = f(x_k) + \nabla f(x_k)^{\mathsf T} p + \frac12 p^{\mathsf T} B_k p$. Fix $\eta \in [0, \frac14)$ and $\Delta_{\max} > 0$. Given $\Delta_k \in (0, \Delta_{\max}]$, the **trust region method** takes an approximate solution $p_k$ of
$$ \min_p \; m_k(p) \quad \text{subject to} \quad \lVert p \rVert \le \Delta_k , $$ {#eq:qnwt-tr-sub}
with $m_k(p_k) < m_k(0)$, and the ratio of the actual to the predicted decrease
$$ \rho_k = \frac{f(x_k) - f(x_k + p_k)}{m_k(0) - m_k(p_k)} . $$ {#eq:qnwt-ratio}
It sets $x_{k+1} = x_k + p_k$ if $\rho_k > \eta$, and $x_{k+1} = x_k$ otherwise. It sets $\Delta_{k+1} = \Delta_k / 4$ if $\rho_k < \frac14$, $\Delta_{k+1} = \min(2 \Delta_k, \Delta_{\max})$ if $\rho_k > \frac34$ and $\lVert p_k \rVert = \Delta_k$, and $\Delta_{k+1} = \Delta_k$ otherwise.
:::

::: lean def:qnwt-trust-region
:::

The ball $\lVert p \rVert \le \Delta_k$ is the trust region. It is compact, so @eq:qnwt-tr-sub has a minimizer even when $B_k$ is indefinite. A ratio near $1$ says that the model is good on the ball, and a small ratio says that it is poor.

## The Cauchy point

The cheapest useful step minimizes the model along $-g$ in the ball. From now on $g = \nabla f(x_k) \ne 0$, $B = B_k$, $\Delta = \Delta_k$ and $m(p) = g^{\mathsf T} p + \frac12 p^{\mathsf T} B p$, without the constant $f(x_k)$.

::: proposition prop:qnwt-cauchy-point (The Cauchy point) {lean="none: Mathlib has no trust region results, and the case analysis of the one dimensional model is long"}
Let $B$ be symmetric, $g \ne 0$ and $\Delta > 0$. Put $\tau = 1$ if $g^{\mathsf T} B g \le 0$, and $\tau = \min \big( \lVert g \rVert^3 / (\Delta \, g^{\mathsf T} B g), 1 \big)$ otherwise. Then the Cauchy point $p^C = -\tau (\Delta / \lVert g \rVert) \, g$ minimizes $m$ over the segment $\{ -s g / \lVert g \rVert : 0 \le s \le \Delta \}$, and
$$ m(0) - m(p^C) \ge \frac12 \lVert g \rVert \min \Big( \Delta, \frac{\lVert g \rVert}{\lVert B \rVert} \Big) , $$ {#eq:qnwt-cauchy-decrease}
where the minimum is $\Delta$ if $B = 0$.
:::

::: proof
Let $u = g / \lVert g \rVert$ and $c = u^{\mathsf T} B u$, so $\lvert c \rvert \le \lVert B \rVert$ and $\varphi(s) = m(-s u) = -s \lVert g \rVert + \frac12 c s^2$.

Case 1: $c \le 0$. Then $\varphi$ decreases on $[0, \Delta]$, its minimizer there is $s = \Delta$ ($\tau = 1$), and the decrease is $\Delta \lVert g \rVert - \frac12 c \Delta^2 \ge \Delta \lVert g \rVert$.

Case 2: $c > 0$. The parabola $\varphi$ has its minimizer at $s^* = \lVert g \rVert / c = \lVert g \rVert^3 / g^{\mathsf T} B g$. If $s^* \le \Delta$, then $s^* = \tau \Delta$, and the decrease is $\lVert g \rVert^2 / (2c) \ge \lVert g \rVert^2 / (2 \lVert B \rVert)$. If $s^* > \Delta$, then $\tau = 1$, $\varphi$ decreases on $[0, \Delta]$, and $c \Delta < \lVert g \rVert$, so the decrease is $\Delta \lVert g \rVert - \frac12 c \Delta^2 > \frac12 \Delta \lVert g \rVert$.

Each case gives @eq:qnwt-cauchy-decrease.
:::

## The dogleg

Let $B$ be positive definite. The model has its minimizer at the Newton point $p^B = -B^{-1} g$, and along $-g$ at $p^U = -(g^{\mathsf T} g / g^{\mathsf T} B g) \, g$. The dogleg path goes from $0$ to $p^U$ and then straight to $p^B$. The dogleg step is $p^B$ if $\lVert p^B \rVert \le \Delta$, the Cauchy point $-\Delta g / \lVert g \rVert$ if $\lVert p^U \rVert \ge \Delta$, and otherwise the point $p^U + s (p^B - p^U)$, $0 < s < 1$, where the path leaves the ball (@fig:qnwt-trust-region).

On the second leg $m$ is a convex quadratic in $s$ with the derivative $\nabla m(p^B)^{\mathsf T} (p^B - p^U) = 0$ at $s = 1$. So $m$ decreases along the path, and the dogleg step decreases the model at least as much as the Cauchy point. The norm grows along the path [@nocedal2006, Lemma 4.2], so the path leaves the ball once. The function `Dogleg` is

```go file=examples/C4/newton/newton.go region=dogleg
cauchy := func() []float64 { // the minimizer of the model along −g in the ball
    tau := 1.0
    if gBg > 0 {
        tau = math.Min(gn*gn*gn/(delta*gBg), 1)
    }
    return axpy(make([]float64, len(g)), -tau*delta/gn, g)
}
L, ok := Cholesky(B)
if !ok {
    return cauchy()
}
minus := axpy(make([]float64, len(g)), -1, g)
pB := CholSolve(L, minus) // the Newton step
if convex.Norm2(pB) <= delta {
    return pB
}
pU := axpy(make([]float64, len(g)), -gn*gn/gBg, g) // the minimizer along −g
if convex.Norm2(pU) >= delta {
    return cauchy()
}
// the point where the segment from pU to pB leaves the ball: |pU + s (pB − pU)| = delta
dd := axpy(pB, -1, pU)
a, b, c := convex.Dot(dd, dd), 2*convex.Dot(pU, dd), convex.Dot(pU, pU)-delta*delta
s := (-b + math.Sqrt(b*b-4*a*c)) / (2 * a)
return axpy(pU, s, dd)
```

::: figure fig:qnwt-trust-region {fig=c4-qnwt-trust-region width=0.8}
The dogleg for $g = (-1.5, -2)$, $B = \operatorname{diag}(1, 4)$ and $\Delta = 1.1$, with level curves of the model around $p^B = (1.5, 0.5)$. The point $p^U = (0.514, 0.685)$ is inside the ball, so it is the Cauchy point. At the dogleg point $(0.916, 0.610)$ the model is $-1.430$, against $-1.070$ at $p^U$.
:::

## The algorithm

::: algorithm alg:qnwt-trust-region (Dogleg trust region method) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ with its gradient and Hessian, a start $x_0$, radii $0 < \Delta_0 \le \Delta_{\max}$, $\eta \in [0, \frac14)$ and a tolerance $\varepsilon$.
1. set $x = x_0$ and $\Delta = \Delta_0$
2. while $\lVert \nabla f(x) \rVert \ge \varepsilon$:
3. | set $g = \nabla f(x)$, $B = \nabla^2 f(x)$, and $p$ the dogleg step (the Cauchy point if $B$ is not positive definite)
4. | set $\rho = (f(x) - f(x + p)) / (m(0) - m(p))$
5. | if $\rho < \frac14$, set $\Delta = \Delta / 4$; if $\rho > \frac34$ and $\lVert p \rVert = \Delta$, set $\Delta = \min(2 \Delta, \Delta_{\max})$
6. | if $\rho > \eta$, set $x = x + p$
7. return $x$
:::

The function `TrustRegion` in `examples/C4/newton/` follows the algorithm line by line.

On Rosenbrock's function @eq:kkt-rosenbrock from $(-1.2, 1)$, with $\Delta_0 = 1$, $\Delta_{\max} = 10$ and $\eta = 0.1$, it brings $\lVert \nabla f \rVert$ below $10^{-8}$ in $24$ iterations, rejected ones included, against $21$ for damped Newton (`TestRosenbrock`).

The theory needs only the Cauchy decrease. Let $f$ be bounded below with a Lipschitz gradient near the level set of $x_0$, and let $\lVert B_k \rVert$ be bounded. Let each step decrease the model by a fixed fraction of @eq:qnwt-cauchy-decrease, as the dogleg does. Then $\liminf_k \lVert \nabla f(x_k) \rVert = 0$ for $\eta = 0$, and $\lim_k \lVert \nabla f(x_k) \rVert = 0$ for $\eta > 0$ [@nocedal2006, Theorems 4.5 and 4.6]. Near a minimizer with a positive definite Hessian the method takes full Newton steps and converges quadratically [@nocedal2006, Section 4.4].

::: check chk:qnwt-modified
For the model of @fig:qnwt-trust-region with $\Delta = 0.5$, which step does the dogleg take? Compare its model value with the bound @eq:qnwt-cauchy-decrease.
:::
