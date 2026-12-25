---
title: Descent methods
---

N2 introduced [[gradient-descent|gradient descent]], the step $x_{k+1} = x_k - t_k \nabla f(x_k)$ of @eq:ext-descent-step with a step $t_k$ found by halving (@alg:gradient-descent). The rates of this chapter depend on the constant $L$ of an L-smooth function (@def:cvxf-l-smooth) and the modulus $\mu$ of a strongly convex one (@def:cvxf-strongly-convex).

In the whole chapter $f \colon \mathbb{R}^n \to \mathbb{R}$ is differentiable, $f^* = \inf f$, and $x^*$ is a minimizer when one exists. We write $g_k = \nabla f(x_k)$ for the gradient at the iterate $x_k$.

## Descent directions and steps

::: definition def:gdes-descent-direction (Descent direction)
A vector $d \in \mathbb{R}^n$ is a **descent direction** of $f$ at the point $x$ when $\langle \nabla f(x), d \rangle < 0$.
:::

::: lean def:gdes-descent-direction
:::

Along a descent direction $f$ falls for all small steps: $\varphi(t) = f(x + t d)$ has $\varphi'(0) = \langle \nabla f(x), d \rangle < 0$. Among the unit vectors $d$, the Cauchy-Schwarz inequality gives $\langle \nabla f(x), d \rangle \ge - \lVert \nabla f(x) \rVert$, with equality exactly for $d = -\nabla f(x) / \lVert \nabla f(x) \rVert$. So the negative gradient is the direction of steepest descent. For a symmetric positive definite $D$ and $\nabla f(x) \ne 0$, the vector $-D \nabla f(x)$ is also a descent direction; Newton's method in Chapter 8 takes $D$ to be the inverse Hessian.

::: definition def:gdes-step-size (Step size)
Gradient descent from a point $x_0$ is the iteration
$$ x_{k+1} = x_k - t_k \nabla f(x_k) , \qquad k = 0, 1, 2, \dots $$ {#eq:gdes-iteration}
The number $t_k > 0$ is the **step size** of step $k$.
:::

::: lean def:gdes-step-size
:::

In machine learning the step size is called the learning rate. It can be fixed, $t_k = t$; exact, minimizing $t \mapsto f(x_k - t g_k)$ over $t \ge 0$; or found by a line search such as the backtracking of @alg:gradient-descent. @sec:gdes-line-search treats the last two.

A **first-order method** is a method that uses only the values $f(x)$ and the gradients $\nabla f(x)$ at the points it visits. Gradient descent is one. Chapter 7 finds the best rate that such a method can attain.

## One step with a fixed step size

The descent lemma (@thm:cvxf-descent-lemma) at $y = x - t \nabla f(x)$ gives the basic estimate for one step.

::: proposition prop:gdes-one-step (One step with a fixed step size)
Let $f$ be L-smooth, let $x \in \mathbb{R}^n$, and let $g = \nabla f(x)$. Then for each $t > 0$
$$ f(x - t g) \le f(x) - t \Big( 1 - \frac{L t}{2} \Big) \lVert g \rVert^2 . $$ {#eq:gdes-one-step}
In particular $f(x - t g) < f(x)$ when $0 < t < 2/L$ and $g \ne 0$.
:::

::: proof
By @eq:cvxf-descent with $y - x = -t g$,
$$ f(x - t g) \le f(x) + \langle g, -t g \rangle + \frac{L}{2} \lVert t g \rVert^2 = f(x) - t \lVert g \rVert^2 + \frac{L t^2}{2} \lVert g \rVert^2 , $$
which is @eq:gdes-one-step. For $0 < t < 2/L$ the factor $t(1 - Lt/2)$ is positive.
:::

::: lean prop:gdes-one-step
:::

The factor $t(1 - Lt/2)$ is largest at $t = 1/L$, where it equals $1/(2L)$. This is the sufficient decrease @eq:cvxf-sufficient-decrease, $f(x_{k+1}) \le f(x_k) - \frac{1}{2L} \lVert g_k \rVert^2$. In @fig:gdes-descent-lemma the step $1/L$ goes to the lowest point of the parabola @eq:cvxf-descent, which lies above the graph of $f$. @exr:gdes-lean-step checks the algebra in Lean.

::: figure fig:gdes-descent-lemma {fig=c4-gdes-descent-lemma width=0.8}
One step of gradient descent with $t = 1/L$ on $f(x) = \log(1 + e^x) + \frac{1}{10} x^2$, with $L = 0.45$. The parabola $u$ is the upper bound @eq:cvxf-descent at $x_k = 3$. Its minimizer is $x_{k+1} = x_k - f'(x_k)/L \approx -0.450$, where $u$ has the value $f(x_k) - f'(x_k)^2/(2L) \approx 1.270$. The value $f(x_{k+1}) \approx 0.514$ is lower still.
:::

## The algorithm with a fixed step

::: algorithm alg:gdes-fixed (Gradient descent with a fixed step) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, a start $x_0$, a step $t > 0$ and a count of steps $n$.
1. set $x = x_0$ and $g = \nabla f(x)$; record $f(x)$ and $\lVert g \rVert$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $x = x - t g$ and $g = \nabla f(x)$
4. | record $f(x)$ and $\lVert g \rVert$
5. return $x$ and the record
:::

The function `Fixed` in `examples/C4/gradient/` follows the algorithm. Its loop body is

```go file=examples/C4/gradient/gradient.go region=fixed
for i := range x {
    x[i] -= t * g[i] // x_{k+1} = x_k − t ∇f(x_k)
}
g = p.Grad(x)
```

In practice the loop stops when $\lVert g \rVert$ is small (@sec:gdes-practice).

## The method on a valley

The valley @eq:gdes-valley, $f(x, y) = \frac12 (x^2 + \kappa y^2)$ with $\kappa \ge 1$, has $\mu = 1$, $L = \kappa$ and $f^* = 0$ (@prop:cvxf-hessian-bounds). A step of size $t$ maps
$$ (x, y) \mapsto \big( (1 - t) x, \, (1 - \kappa t) y \big) . $$ {#eq:gdes-valley-step}
The steep direction needs $\lvert 1 - \kappa t \rvert \le 1$, that is $t \le 2/L$. Then the flat factor $1 - t$ is at least $1 - 2/\kappa$, close to 1 when $\kappa$ is large.

@fig:gdes-step-sizes shows four fixed steps for $\kappa = 10$ from $(10, 1)$. With $t = 1/L = 0.1$ the first step removes $y$, and then $x_k = 10 \cdot 0.9^k$, so
$$ f(x_k, y_k) = 50 \cdot 0.81^k \qquad (k \ge 1) . $$
This falls below $10^{-3}$ first at $k = 52$. For $\kappa = 100$ from $(1, 1)$ with $t = 1/100$, $f = \frac12 \cdot 0.99^{2k}$ falls below $10^{-6}$ first at $k = 653$. The tests `TestFixedKappa10` and `TestFixedKappa100` check both counts.

::: figure fig:gdes-step-sizes {fig=c4-gdes-step-sizes width=1.0}
Gradient descent on $f(x, y) = \frac12 (x^2 + 10 y^2)$ from $(10, 1)$ with four fixed steps; here $L = 10$. Each panel shows $x_0, \dots, x_{12}$ and the level sets $f = 55$, $20$, $5$ and $1$. (a) $t = 0.5/L$: the factors are $0.95$ and $0.5$. (b) $t = 1/L$: $y$ is gone after one step. (c) $t = 2/L$: $y$ jumps between $1$ and $-1$, and $f(x_k)$ tends to $5$. (d) $t = 2.1/L$: the factor $-1.1$ makes $y$ grow, and the method diverges. After 200 steps $f$ is below $10^{-3}$ in (a), below $10^{-8}$ in (b), equal to $5$ in floating point in (c) and above $10^3$ in (d) (`TestStepSizes`).
:::

The step $2/L$ moves $x$ faster than $1/L$ does, but it never removes $y$. The best fixed step balances the two factors; @sec:gdes-strong finds it, $2/(\mu + L) = 2/11$. With exact steps the path zigzags (@fig:gdes-opening).

## What a rate is

A rate of convergence bounds an error after $k$ steps, as a function of $k$, for a whole class of functions. The errors are the gap $f(x_k) - f^*$, the distance $\lVert x_k - x^* \rVert$ and the norm $\lVert \nabla f(x_k) \rVert$. On the valley with $t = 1/L$, the gap is $f(x_k) - f^* = c q^k$ with $q = (1 - 1/\kappa)^2$, so
$$ \log_{10} \big( f(x_k) - f^* \big) = \log_{10} c + k \log_{10} q . $$
Against $k$ this is a line of slope $\log_{10} q < 0$: each step gains the same count of digits. This is [[order-of-convergence|linear convergence]] in the sense of N1, proved for strongly convex functions in @sec:gdes-strong. For convex functions the gap can fall like $1/k$, a line against $\log k$ (@sec:gdes-convex).

::: check chk:gdes-descent
Let $f(x, y) = x^2 + 2y^2$. Is $d = (1, -1)$ a descent direction at the point $(1, 1)$? What is the constant $L$ of $f$? For which fixed steps $t$ does @prop:gdes-one-step guarantee that $f$ falls at $(1, 1)$, and which $t$ gives the best guarantee?
:::
