---
title: Lower-order effects and stopping
---

The rates of @sec:gdes-convex and @sec:gdes-strong count steps in exact arithmetic. A program must also decide when to stop, it can change the variables to make $\kappa$ smaller, and it computes in floating point. This section treats these points and then a variant that changes one coordinate at a time.

## Stopping rules

The error $f(x_k) - f^*$ is not known during a run, but the gradient is, and it is zero exactly at the minimizers of a convex $f$. So the usual test stops at the first $k$ with
$$ \lVert \nabla f(x_k) \rVert \le \varepsilon . $$ {#eq:gdes-stop}
For a $\mu$-strongly convex $f$ the gradient bounds both errors:
$$ f(x) - f^* \le \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2 , \qquad \lVert x - x^* \rVert \le \frac{1}{\mu} \lVert \nabla f(x) \rVert . $$ {#eq:gdes-stop-bounds}
The first is @eq:cvxf-pl. For the second, write @eq:cvxf-strong-lower twice, once from $x$ to $x^*$ and once from $x^*$ to $x$, with $\nabla f(x^*) = 0$:
$$ f^* \ge f(x) + \langle \nabla f(x), x^* - x \rangle + \frac{\mu}{2} \lVert x - x^* \rVert^2 , \qquad f(x) \ge f^* + \frac{\mu}{2} \lVert x - x^* \rVert^2 . $$
Add the two inequalities. This gives $\mu \lVert x - x^* \rVert^2 \le \langle \nabla f(x), x - x^* \rangle \le \lVert \nabla f(x) \rVert \, \lVert x - x^* \rVert$ by the Cauchy-Schwarz inequality. Divide by $\lVert x - x^* \rVert$.

So the test @eq:gdes-stop puts the value within $\varepsilon^2 / (2\mu)$ of $f^*$ and the point within $\varepsilon / \mu$ of $x^*$. Both bounds can be sharp. On @eq:gdes-valley with the step $1/L$ from $(10, 1)$, the iterates after the first step are $(10 \cdot 0.9^k, 0)$, and with $\mu = 1$ both bounds hold with equality.

Without strong convexity a small gradient says less. The iterates stay in the ball of radius $R = \lVert x_0 - x^* \rVert$ about $x^*$ by @prop:gdes-monotone-distance, and convexity gives $f(x) - f^* \le \langle \nabla f(x), x - x^* \rangle \le R \, \lVert \nabla f(x) \rVert$. This bound contains the unknown $R$.

- The relative test $\lVert \nabla f(x_k) \rVert \le \varepsilon \lVert \nabla f(x_0) \rVert$ does not change when $f$ is multiplied by a constant. Codes often use both tests and a limit on the number of steps.
- For the projected gradient method the test uses the gradient mapping $G_t(x_k)$ of @def:gdes-gradient-mapping. The Frank-Wolfe gap @eq:gdes-fw-gap is a free upper bound on $f(x_k) - f^*$.

## Scaling

The constant $\kappa$ depends on the variables. Put $x = Dz$ with an invertible matrix $D$, and $h(z) = f(Dz)$. Then $\nabla h(z) = D^{\mathsf T} \nabla f(Dz)$ and $\nabla^2 h(z) = D^{\mathsf T} \nabla^2 f(Dz) D$. A step of gradient descent on $h$, written in the variable $x = Dz$, is
$$ x_{k+1} = x_k - t \, D D^{\mathsf T} \nabla f(x_k) . $$ {#eq:gdes-scaled}
When $\nabla f(x_k) \ne 0$ this is a descent direction in the sense of @def:gdes-descent-direction, and the step $t$ must use the constants of $h$. On @eq:gdes-valley, $D = \mathrm{diag}(1, \kappa^{-1/2})$ gives $h(z) = \frac12 (z_1^2 + z_2^2)$, and one step with $t = 1$ reaches the minimum. With $DD^{\mathsf T} = A^{-1}$ for a quadratic, @eq:gdes-scaled is Newton's method of Chapter 8, which needs a solve with $A$.

A diagonal $D$ costs nothing to apply. The usual choice $D = \mathrm{diag}(A)^{-1/2}$ makes the diagonal of $DAD$ equal to $1$. We call it [Jacobi scaling]{.idx}. It corrects a bad choice of units, but it does not remove the coupling between the variables. For $A = \mathrm{diag}(1, \kappa)$ it gives the [[condition-number|condition number]] $1$. For the matrix $A$ of @fig:gdes-coordinate below, with the eigenvalues $1$ and $10$ and the axes turned by $30$ degrees, it lowers $\kappa$ only from $10$ to $7.95$. For least squares, the Jacobi scaling of $A^{\mathsf T} A$ divides each column of $A$ by its norm.

## Rounding errors

In floating point a step computes $T(x) = x - t \nabla f(x)$ with an error: $\hat x_{k+1} = T(\hat x_k) + e_k$ with $\lVert e_k \rVert \le \delta$. Let $T$ be a contraction with the factor $q < 1$ and the fixed point $x^*$, as in @prop:gdes-contraction. Then $\lVert \hat x_{k+1} - x^* \rVert \le q \lVert \hat x_k - x^* \rVert + \delta$, and by induction
$$ \lVert \hat x_k - x^* \rVert \le q^k \lVert x_0 - x^* \rVert + \delta (1 + q + \dots + q^{k-1}) \le q^k \lVert x_0 - x^* \rVert + \frac{\delta}{1 - q} . $$ {#eq:gdes-rounding}
The errors do not accumulate: each old error is multiplied by $q$ at every later step. If $T$ is only nonexpansive about $x^*$, as for a convex $f$ by @prop:gdes-monotone-distance, the same argument gives $\lVert x_0 - x^* \rVert + k\delta$, which grows with $k$.

How large is $\delta$? Let $u = \varepsilon_{\mathrm{mach}} / 2$ be the unit roundoff, half the [[machine-epsilon|machine epsilon]]. For a quadratic with the step $t = 1 / \lVert A \rVert_2$, the computed gradient near $x^*$ has an error of order $u \lVert A \rVert_2 \lVert x^* \rVert$, so $\delta$ is of order $u \lVert x^* \rVert$. With $q = 1 - 1/\kappa$, @eq:gdes-rounding gives
$$ \frac{\lVert \hat x_k - x^* \rVert}{\lVert x^* \rVert} \lesssim q^k \frac{\lVert x_0 - x^* \rVert}{\lVert x^* \rVert} + c \, \kappa u , $$
with a modest constant $c$. A backward stable solver of $Ax = b$ gives the same relative error $\kappa u$, so the iteration loses nothing beyond what the problem loses.

## Coordinate descent

**Coordinate descent** changes one coordinate at each step: it chooses an index $i$ and moves $x$ along $e_i$ [@wright2015]. For a quadratic $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ symmetric positive definite, the minimum along $e_i$ is explicit. Put $g_i = \partial f / \partial x_i = (Ax - b)_i$. Then $f(x - s e_i) = f(x) - s g_i + \frac12 s^2 A_{ii}$, which is least for $s = g_i / A_{ii}$, and
$$ f\Bigl( x - \frac{g_i}{A_{ii}} e_i \Bigr) = f(x) - \frac{g_i^2}{2 A_{ii}} . $$ {#eq:gdes-coordinate-decrease}
The step needs one row of $A$, so $n$ coordinate steps, a sweep, cost about as much as one gradient step.

::: algorithm alg:gdes-coordinate (Coordinate descent on a quadratic) {lean="none: the routine may draw random coordinates and works with floating point numbers, so its output has no exact value to prove"}
Input: a symmetric positive definite $n \times n$ matrix $A$, a vector $b$, a start $x_0$, the count $N$ of steps, and an order (cyclic or random).
1. set $x \leftarrow x_0$ and $k \leftarrow 0$
2. if $k = N$: stop
3. cyclic order: $i \leftarrow (k \bmod n) + 1$; random order: draw $i$ uniformly and independently from $\{1, \dots, n\}$
4. $g_i \leftarrow (Ax)_i - b_i$
5. $x_i \leftarrow x_i - g_i / A_{ii}$, set $k \leftarrow k + 1$, and go to step 2
:::

Steps 4 and 5 of the function `Coordinate`:

```go file=examples/C4/gradient/gradient.go region=coordinate
gi := convex.Dot(q.A[i], x) - q.B[i] // the partial derivative of f in x_i
x[i] -= gi / q.A[i][i]               // the minimum of f along the coordinate i
```

Nesterov proved rates of this kind for the random order [@nesterov2012].

::: proposition prop:gdes-coordinate (Rate of random coordinate descent) {lean="none: the claim is about expected values for random coordinates, which needs probability that Mathlib does not link to this method"}
Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ symmetric positive definite, $\mu = \lambda_{\min}(A)$ and $L_{\max} = \max_i A_{ii}$. Coordinate descent in the random order satisfies
$$ \mathbb{E} \bigl[ f(x_{k+1}) - f^* \bigm| x_k \bigr] \le \Bigl( 1 - \frac{\mu}{n L_{\max}} \Bigr) \bigl( f(x_k) - f^* \bigr) , $$ {#eq:gdes-coordinate-rate}
and so $\mathbb{E} \bigl[ f(x_k) - f^* \bigr] \le \bigl( 1 - \mu / (n L_{\max}) \bigr)^k \bigl( f(x_0) - f^* \bigr)$.
:::

::: proof
Fix $x_k = x$ and $g = \nabla f(x)$. Each index has the probability $1/n$, so by @eq:gdes-coordinate-decrease
$$ \mathbb{E} \bigl[ f(x_{k+1}) \bigm| x_k = x \bigr] = f(x) - \frac1n \sum_{i=1}^n \frac{g_i^2}{2 A_{ii}} \le f(x) - \frac{1}{2 n L_{\max}} \lVert g \rVert^2 . $$
The Hessian of $f$ is $A \succeq \mu I$, so $f$ is $\mu$-strongly convex by @prop:cvxf-hessian-bounds, and @eq:cvxf-pl gives $\lVert g \rVert^2 \ge 2\mu \bigl( f(x) - f^* \bigr)$. Insert this and subtract $f^*$. This is @eq:gdes-coordinate-rate. Take the expectation of both sides, which removes the condition, and use induction on $k$.
:::

Since $A_{ii} \le \lambda_{\max} = L \le \operatorname{tr} A \le n L_{\max}$, we have $L_{\max} \le L \le n L_{\max}$. A sweep of $n$ random steps multiplies the expected gap by at most $e^{-\mu / L_{\max}} \le e^{-\mu / L}$, and one gradient step of about the same cost by $1 - \mu / L$ (@thm:gdes-strong-rate). For large $\kappa$ the two bounds are close when $L_{\max} = L$, and the sweep gains a factor of order $n$ when $L$ is close to $n L_{\max}$, as for $A = I + \mathbf{1} \mathbf{1}^{\mathsf T}$.

In the cyclic order a sweep is one step of the Gauss-Seidel iteration, as @sec:gdes-link-c1 explains; it converges for every symmetric positive definite $A$ (@prop:itm-gauss-seidel-spd). The known bounds for the cyclic order are weaker, although it is often faster in practice [@wright2015].

On @eq:gdes-valley coordinate descent ends after one sweep for every $\kappa$, because the minimum in $x$ does not depend on $y$. Coordinate descent sees the condition number only through the coupling of the variables. So @fig:gdes-coordinate turns the valley with $\kappa = 10$ by $30$ degrees, with $b = 0$. The cyclic order makes a staircase toward $x^* = 0$, and each step after the first multiplies $f$ by $A_{12}^2 / (A_{11} A_{22}) \approx 0.603$. The mean of the random order falls by $0.801$ for each step. Gradient descent with the step $1/L$ falls by $0.81$ for each step, and a step costs two coordinate steps.

::: figure fig:gdes-coordinate {fig=c4-gdes-coordinate width=0.95}
Coordinate descent on $f(x) = \frac12 x^{\mathsf T} A x$, where $A$ has the eigenvalues $1$ and $10$ and axes turned by $30$ degrees. (a) The first $10$ cyclic steps from $x_0 = (-2.5, -1)$, on the level sets through $x_0$ and $x_2$. (b) $f(x_k)$ for the cyclic order, the mean of the random order, and the bound of @prop:gdes-coordinate.
:::

::: check chk:gdes-practice
A run of gradient descent on $f(x, y) = \frac12 (x^2 + 100 y^2)$ stops when $\lVert \nabla f(x_k) \rVert \le 10^{-3}$. What does @eq:gdes-stop-bounds guarantee for $f(x_k) - f^*$ and for $\lVert x_k - x^* \rVert$? Find the Jacobi scaling of the Hessian, and say what gradient descent with $t = 1$ does on the scaled function.
:::
