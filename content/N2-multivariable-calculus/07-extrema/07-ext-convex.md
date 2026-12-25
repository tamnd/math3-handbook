---
title: Convex functions and gradient descent
---

In general a critical point can be a minimum, a maximum or a saddle, and a local minimum need not be global. One class of functions has none of these problems: the convex functions, whose graph lies below each chord, as in N1 (@def:convex-function).

## Convex functions on $\mathbb{R}^n$

Recall from Chapter 2 that a set $C \subseteq \mathbb{R}^n$ is convex when it contains the segment between each two of its points (@sec:top-connected).

::: definition def:convex-function-rn (Convex function on $\mathbb{R}^n$)
Let $C \subseteq \mathbb{R}^n$ be a convex set. A function $f \colon C \to \mathbb{R}$ is **convex** when
$$ f\big((1 - t)\mathbf{x} + t\mathbf{y}\big) \le (1 - t) f(\mathbf{x}) + t f(\mathbf{y}) $$ {#eq:ext-convex}
for all $\mathbf{x}, \mathbf{y} \in C$ and all $t \in [0, 1]$. It is **strictly convex** when the inequality is strict for $\mathbf{x} \ne \mathbf{y}$ and $0 < t < 1$.
:::

::: lean def:convex-function-rn
:::

The point $(1 - t)\mathbf{x} + t\mathbf{y}$ runs along the segment from $\mathbf{x}$ to $\mathbf{y}$, and the right side of @eq:ext-convex runs along the chord of the graph. So $f$ is convex exactly when, on each segment in $C$, the function of one variable $\varphi(t) = f\big(\mathbf{x} + t(\mathbf{y} - \mathbf{x})\big)$ is convex in the sense of N1. @fig:ext-convex-bowl shows a chord and a restriction.

::: figure fig:ext-convex-bowl {fig=n2-convex-bowl width=0.95}
The convex function $f(x, y) = \tfrac12 x^2 + \tfrac14 xy + y^2$. (a) The graph, with the curve over the segment from $P = (-0.9, -0.5)$ to $Q = (0.8, 0.7)$ and the chord between its ends, which lies above the curve. (b) The restriction $\varphi(t) = f\big(P + t(Q - P)\big)$ for $0 \le t \le 1$: a convex parabola below its chord.
:::

Linear functions are convex, with equality in @eq:ext-convex. A norm is convex, since $\lVert (1 - t)\mathbf{x} + t\mathbf{y} \rVert \le (1 - t)\lVert \mathbf{x} \rVert + t \lVert \mathbf{y} \rVert$ by the triangle inequality. For differentiable functions there are two tests, one with the gradient and one with the Hessian matrix.

::: proposition prop:ext-convex-tangent (The tangent plane lies below)
Let $C \subseteq \mathbb{R}^n$ be open and convex, and let $f \colon C \to \mathbb{R}$ be differentiable. Then $f$ is convex if and only if
$$ f(\mathbf{y}) \ge f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x}) \qquad \text{for all } \mathbf{x}, \mathbf{y} \in C . $$ {#eq:ext-tangent-below}
:::

::: proof
Let $f$ be convex, and let $\mathbf{x}, \mathbf{y} \in C$. Since $C$ is open and convex, the set of $t$ with $\mathbf{x} + t(\mathbf{y} - \mathbf{x}) \in C$ is an open interval $I$ that contains $[0, 1]$. On $I$ the function $\varphi(t) = f\big(\mathbf{x} + t(\mathbf{y} - \mathbf{x})\big)$ is convex, and by the chain rule (@eq:chain-along-curve) it is differentiable with $\varphi'(0) = \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x})$. Part 3 of @prop:convex-second-derivative gives $\varphi(1) \ge \varphi(0) + \varphi'(0)$, which is @eq:ext-tangent-below.

Conversely, let @eq:ext-tangent-below hold, and let $\mathbf{z} = (1 - t)\mathbf{x} + t\mathbf{y}$ with $t \in [0, 1]$. Apply @eq:ext-tangent-below at $\mathbf{z}$, once toward $\mathbf{x}$ and once toward $\mathbf{y}$:
$$ f(\mathbf{x}) \ge f(\mathbf{z}) + \nabla f(\mathbf{z}) \cdot (\mathbf{x} - \mathbf{z}), \qquad f(\mathbf{y}) \ge f(\mathbf{z}) + \nabla f(\mathbf{z}) \cdot (\mathbf{y} - \mathbf{z}) . $$
Multiply the first by $1 - t$ and the second by $t$, and add. Since $(1 - t)(\mathbf{x} - \mathbf{z}) + t(\mathbf{y} - \mathbf{z}) = \mathbf{0}$, the result is $(1 - t) f(\mathbf{x}) + t f(\mathbf{y}) \ge f(\mathbf{z})$.
:::

::: lean prop:ext-convex-tangent
:::

::: proposition prop:ext-convex-hessian (Convexity and the Hessian matrix) {lean="none: the proof needs Taylor's formula of order two in R^n, which this library has not stated yet"}
Let $C \subseteq \mathbb{R}^n$ be open and convex, and let $f \colon C \to \mathbb{R}$ be of class $C^2$.

1. The function $f$ is convex if and only if $H_f(\mathbf{x})$ is positive semidefinite for each $\mathbf{x} \in C$.
2. If $H_f(\mathbf{x})$ is positive definite for each $\mathbf{x} \in C$, then $f$ is strictly convex.
:::

::: proof
Let $H_f$ be positive semidefinite on $C$, and let $\mathbf{x}, \mathbf{y} \in C$. The segment $[\mathbf{x}, \mathbf{y}]$ lies in $C$. Taylor's formula with the Lagrange remainder (@eq:hder-taylor-lagrange) gives a point $\mathbf{c}$ on the segment with
$$ f(\mathbf{y}) = f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x}) + \tfrac12 (\mathbf{y} - \mathbf{x})^{\mathsf T} H_f(\mathbf{c}) (\mathbf{y} - \mathbf{x}) . $$
The last term is $\ge 0$, so @eq:ext-tangent-below holds, and $f$ is convex by @prop:ext-convex-tangent.

Conversely, let $f$ be convex, let $\mathbf{x} \in C$ and $\mathbf{h} \in \mathbb{R}^n$. On a small open interval around 0 the function $\varphi(t) = f(\mathbf{x} + t\mathbf{h})$ is convex and twice differentiable. By part 2 of @prop:convex-second-derivative, $\varphi''(0) \ge 0$, and $\varphi''(0) = \mathbf{h}^{\mathsf T} H_f(\mathbf{x}) \mathbf{h}$ by @eq:hder-second-along-segment. This proves part 1.

For part 2, let $\mathbf{x} \ne \mathbf{y}$, let $0 < t < 1$ and $\mathbf{z} = (1 - t)\mathbf{x} + t\mathbf{y}$. Then $\mathbf{x} \ne \mathbf{z}$, and the Taylor formula above, from $\mathbf{z}$ to $\mathbf{x}$, has a positive last term. So $f(\mathbf{x}) > f(\mathbf{z}) + \nabla f(\mathbf{z}) \cdot (\mathbf{x} - \mathbf{z})$, and in the same way for $\mathbf{y}$. The weighted sum of the proof of @prop:ext-convex-tangent now gives $(1 - t) f(\mathbf{x}) + t f(\mathbf{y}) > f(\mathbf{z})$.
:::

The converse of part 2 fails: $x^4 + y^4$ is strictly convex, but its Hessian matrix is zero at the origin.

::: example ex:ext-convex-examples (Some convex functions)
1. A quadratic function $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} - \mathbf{b}^{\mathsf T}\mathbf{x}$ with a symmetric matrix $A$ has $H_f = A$. It is convex when $A$ is positive semidefinite, and strictly convex when $A$ is positive definite. The function of @fig:ext-convex-bowl has $A = \begin{bmatrix} 1 & 1/4 \\ 1/4 & 2 \end{bmatrix}$, with $D = 2 - \tfrac{1}{16} > 0$.
2. The squared error $E(\mathbf{x}) = \lVert A\mathbf{x} - \mathbf{b} \rVert^2$ of @sec:ext-least-squares has $H_E = 2A^{\mathsf T}A$, which is positive semidefinite. So $E$ is convex.
3. The function $e^{x + y}$ has $H = e^{x + y} \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, which is positive semidefinite. So it is convex, but not strictly: it is constant on each line $x + y = s$.
:::

## A critical point of a convex function

For convex functions the local test of Fermat finds the global minimum.

::: theorem thm:convex-critical-global (A critical point of a convex function is a global minimum)
Let $C \subseteq \mathbb{R}^n$ be open and convex, let $f \colon C \to \mathbb{R}$ be convex and differentiable, and let $\mathbf{a} \in C$ be a critical point of $f$. Then $f(\mathbf{a}) \le f(\mathbf{x})$ for all $\mathbf{x} \in C$. If $f$ is strictly convex, then $\mathbf{a}$ is the only point where $f$ takes this value.
:::

::: proof
By @prop:ext-convex-tangent with $\nabla f(\mathbf{a}) = \mathbf{0}$, $f(\mathbf{x}) \ge f(\mathbf{a}) + \mathbf{0} \cdot (\mathbf{x} - \mathbf{a}) = f(\mathbf{a})$ for all $\mathbf{x} \in C$. Let $f$ be strictly convex, and suppose that $f(\mathbf{b}) = f(\mathbf{a})$ with $\mathbf{b} \ne \mathbf{a}$. The midpoint $\mathbf{m} = \tfrac12 (\mathbf{a} + \mathbf{b})$ lies in $C$, and $f(\mathbf{m}) < \tfrac12 f(\mathbf{a}) + \tfrac12 f(\mathbf{b}) = f(\mathbf{a})$. This contradicts the first part.
:::

::: lean thm:convex-critical-global
:::

So for a convex differentiable function each solution of $\nabla f = \mathbf{0}$ is a global minimum point, and no second derivatives are needed. The minimum of @ex:ext-three-variables and the least squares solutions of @prop:least-squares-minimum are examples. For the quadratic function of @ex:ext-convex-examples with $A$ positive definite, $\nabla f(\mathbf{x}) = A\mathbf{x} - \mathbf{b}$, and the only minimum point is $A^{-1}\mathbf{b}$.

## Gradient descent

When the system $\nabla f = \mathbf{0}$ is too hard or too large to solve, we walk downhill. By @thm:gradient-steepest, $-\nabla f(\mathbf{x})$ points in the direction in which $f$ falls fastest. So we take a step of length proportional to $\lVert \nabla f(\mathbf{x}) \rVert$ in this direction, and repeat:
$$ \mathbf{x}_{k+1} = \mathbf{x}_k - t_k \nabla f(\mathbf{x}_k) , \qquad k = 0, 1, 2, \dots $$ {#eq:ext-descent-step}
This is the method of **gradient descent**. The number $t_k > 0$ is the step. If $t_k$ is too small, the walk is slow. If it is too large, the walk can overshoot the valley and climb the far side. A safe rule starts with a trial step $t_0$ and halves it until $f$ falls by a fair amount. This is the backtracking rule of Armijo.

::: algorithm alg:gradient-descent (Gradient descent with backtracking)
1. given $f$, its gradient, a start $\mathbf{x}_0$, a trial step $t_0 > 0$, a constant $c \in (0, 1)$ and a tolerance $\varepsilon > 0$
2. set $\mathbf{x} = \mathbf{x}_0$
3. repeat
4. | set $\mathbf{g} = \nabla f(\mathbf{x})$; if $\lVert \mathbf{g} \rVert \le \varepsilon$, return $\mathbf{x}$
5. | set $t = t_0$
6. | while $f(\mathbf{x} - t\mathbf{g}) > f(\mathbf{x}) - c \, t \lVert \mathbf{g} \rVert^2$, set $t = t/2$
7. | set $\mathbf{x} = \mathbf{x} - t\mathbf{g}$
:::

With a fixed step $t$, leave out steps 5 and 6. The loop in step 6 ends. The function $\psi(t) = f(\mathbf{x} - t\mathbf{g})$ has $\psi'(0) = -\lVert \mathbf{g} \rVert^2$ by the chain rule, so $\psi(t) = f(\mathbf{x}) - t \lVert \mathbf{g} \rVert^2 + o(t)$. Since $c < 1$, this is less than $f(\mathbf{x}) - ct\lVert \mathbf{g} \rVert^2$ for all small $t > 0$. Each step then lowers $f$ by at least $ct\lVert \mathbf{g} \rVert^2$. A small $c$, such as $10^{-4}$, accepts most steps that lower $f$ at all.

The two Go functions follow the algorithm. The function `Fixed` makes $n$ steps with a fixed $t$:

```go file=examples/N2/graddescent/graddescent.go region=fixed
x := append([]float64(nil), x0...)
path := [][]float64{x}
for k := 0; k < n; k++ {
    x = step(x, grad(x), t) // x <- x - t grad f(x)
    path = append(path, x)
}
return path
```

The function `Backtracking` chooses each step by the rule of step 6:

```go file=examples/N2/graddescent/graddescent.go region=backtracking
x := append([]float64(nil), x0...)
path := [][]float64{x}
for k := 0; k < maxIter; k++ {
    g := grad(x)
    gg := dot(g, g)
    if math.Sqrt(gg) <= tol {
        break // the gradient is small: stop
    }
    fx, t := f(x), t0
    y := step(x, g, t)
    for f(y) > fx-c*t*gg {
        t /= 2 // not enough decrease: halve the step
        y = step(x, g, t)
    }
    x = y
    path = append(path, x)
}
return path
```

## Gradient descent on a quadratic

On a quadratic function we can follow each step exactly. Let $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x}$ with $A$ positive definite, with the eigenvalues $0 < \lambda_{\min} \le \dots \le \lambda_{\max}$ and an orthonormal basis of eigenvectors. The minimum point is $\mathbf{0}$. Since $\nabla f(\mathbf{x}) = A\mathbf{x}$, a fixed step $t$ gives
$$ \mathbf{x}_{k+1} = (I - tA)\mathbf{x}_k . $$
In the basis of eigenvectors, the coordinate along an eigenvector with the eigenvalue $\lambda$ is multiplied by $1 - t\lambda$ at each step. So $\mathbf{x}_k \to \mathbf{0}$ from every start exactly when $|1 - t\lambda| < 1$ for each eigenvalue, that is
$$ 0 < t < \frac{2}{\lambda_{\max}} . $$ {#eq:ext-descent-stable}
The slowest coordinate shrinks by the factor $\max\big(|1 - t\lambda_{\min}|, |1 - t\lambda_{\max}|\big)$. This factor is least when $1 - t\lambda_{\min} = t\lambda_{\max} - 1$, that is for $t = 2/(\lambda_{\min} + \lambda_{\max})$, and then it is
$$ \frac{\lambda_{\max} - \lambda_{\min}}{\lambda_{\max} + \lambda_{\min}} = \frac{\kappa - 1}{\kappa + 1}, \qquad \kappa = \frac{\lambda_{\max}}{\lambda_{\min}} . $$ {#eq:ext-descent-rate}
When the ratio $\kappa$ is large, the level sets are long thin ellipses, and the factor is close to 1. Then gradient descent is slow.

::: example ex:ext-descent-valley (A narrow valley)
Let $f(x, y) = \tfrac12 (x^2 + 10y^2)$, so $A = \operatorname{diag}(1, 10)$ and $\kappa = 10$. The best fixed step is $t = 2/11$, and the factor is $9/11$. From $(4, 1)$ the first step gives
$$ \mathbf{x}_1 = \big( (1 - \tfrac{2}{11}) \cdot 4, \ (1 - \tfrac{20}{11}) \cdot 1 \big) = \big( \tfrac{36}{11}, -\tfrac{9}{11} \big) . $$
Both coordinates are multiplied by $\pm \tfrac{9}{11}$ at each step, so $\lVert \mathbf{x}_k \rVert = (9/11)^k \lVert \mathbf{x}_0 \rVert$. The sign of $y$ changes at each step, and the path zigzags across the valley, as in @fig:ext-gradient-descent-path. To reach $\lVert \mathbf{x}_k \rVert \le 10^{-6} \lVert \mathbf{x}_0 \rVert$ it needs $k \ge 6 \ln 10 / \ln(11/9) \approx 68.9$, so 69 steps. The Go test checks this count. With $t = 0.21$, above the bound $2/10$ of @eq:ext-descent-stable, the factor for $y$ is $1 - 2.1 = -1.1$, and $|y_{50}| = 1.1^{50} \approx 117$: the walk diverges.
:::

::: figure fig:ext-gradient-descent-path {fig=n2-gradient-descent-path width=0.95}
Gradient descent in two valleys. (a) The valley $\tfrac12(x^2 + 10y^2)$ with the fixed step $t = 2/11$ from $(4, 1)$: each step crosses the valley, and the distance to the minimum shrinks by the factor $9/11$. (b) Rosenbrock's function $100(y - x^2)^2 + (1 - x)^2$ with backtracking from $(-1.2, 1)$: the path drops into the curved valley along the dashed parabola $y = x^2$ and then creeps along it toward the minimum $(1, 1)$.
:::

::: example ex:ext-rosenbrock (Rosenbrock's function)
Rosenbrock's function $f(x, y) = 100(y - x^2)^2 + (1 - x)^2$ is a standard test. It is at least 0, and it is 0 only at $(1, 1)$, so its minimum is there. The minimum lies at the bottom of a narrow curved valley along the parabola $y = x^2$. The Hessian matrix at $(1, 1)$ is
$$ H = \begin{bmatrix} 802 & -400 \\ -400 & 200 \end{bmatrix}, \qquad \det H = 400, \qquad \operatorname{tr} H = 1002 , $$
with the eigenvalues about $1001.6$ and $0.40$, so $\kappa \approx 2500$. The factor @eq:ext-descent-rate is then about $0.9992$. In the Go test, backtracking with $t_0 = 0.01$ and $c = 10^{-4}$ from $(-1.2, 1)$ needs about 6400 steps to bring $\lVert \nabla f \rVert$ below $10^{-4}$. It ends near $(1, 1)$, and $f$ falls at each step, as in @fig:ext-gradient-descent-path. Chapter 8 meets Newton's method, which uses the Hessian matrix and solves such problems in a few steps.
:::

::: check chk:ext-convex
1. Is $f(x, y) = x^2 + xy + y^2 - 3y$ convex? Use this to say what kind of point its critical point $(-1, 2)$ of @chk:ext-critical is.
2. For $f(x, y) = \tfrac12(x^2 + 4y^2)$, for which fixed steps $t$ does gradient descent converge from every start?
:::
