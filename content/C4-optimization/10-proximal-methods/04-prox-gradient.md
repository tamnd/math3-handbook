---
title: The proximal gradient method
---

Many problems are a sum of a smooth function and a function with corners whose proximal operator is easy. Let
$$ F(x) = f(x) + g(x) , $$ {#eq:prox-composite}
where $f \colon \mathbb{R}^n \to \mathbb{R}$ is convex and L-smooth (@def:cvxf-l-smooth), and $g$ is proper, convex and closed. We assume that $F$ has a minimizer $x^*$, and we write $F^* = F(x^*)$.

## The method

At a point $y$, replace $f$ by its model of @thm:cvxf-descent-lemma and keep $g$ as it is:
$$ f(y) + \langle \nabla f(y), x - y \rangle + \frac{L}{2} \lVert x - y \rVert^2 + g(x) . $$
This function lies above $F$, and it is equal to $F$ at $x = y$. Completing the square shows that its minimizer is $\operatorname{prox}_{g/L} \big( y - \nabla f(y)/L \big)$.

::: definition def:prox-gradient-method (Proximal gradient method)
The **proximal gradient method** for @eq:prox-composite starts at $x_0$ and sets
$$ x_{k+1} = \operatorname{prox}_{g/L} \Big( x_k - \frac{1}{L} \nabla f(x_k) \Big) , \qquad k = 0, 1, 2, \dots $$ {#eq:prox-gradient}
:::

::: lean def:prox-gradient-method
:::

Each step is a gradient step on $f$, the forward step, and then a proximal step on $g$, the backward step. The method is also called forward-backward splitting [@lions1979]. Three cases are familiar. If $g = 0$, it is gradient descent with the step $1/L$. If $g = \iota_C$, @prop:prox-indicator-projection makes it the projected gradient method of Chapter 6 (@def:gdes-projected-gradient). If $f = 0$, it is the proximal point method.

The vector $G_{1/L}(x) = L \big( x - \operatorname{prox}_{g/L}(x - \nabla f(x)/L) \big)$ is the gradient mapping of @def:gdes-gradient-mapping with $g$ in place of $\iota_C$. It vanishes exactly at the minimizers of $F$, as we show below, and $\lVert G_{1/L}(x) \rVert$ is a natural test to stop.

## The rate

The analysis rests on one inequality, the analogue of @eq:nest-basic for a proximal step.

Let $y \in \mathbb{R}^n$, $y^+ = \operatorname{prox}_{g/L}(y - \nabla f(y)/L)$ and $d = y^+ - y$. The descent lemma @eq:cvxf-descent and the convexity of $f$ at $y$ (@eq:cvxf-first-order) give $f(y^+) \le f(x) + \langle \nabla f(y), y^+ - x \rangle + \frac{L}{2} \lVert d \rVert^2$ for each $x$. By @prop:prox-characterization, $-\nabla f(y) - L d \in \partial g(y^+)$, so $g(y^+) \le g(x) + \langle \nabla f(y) + L d, x - y^+ \rangle$. Add the two bounds. The terms with $\nabla f(y)$ cancel, and $\langle d, x - y^+ \rangle = \langle d, x - y \rangle - \lVert d \rVert^2$. So for all $x$
$$ F(x) - F(y^+) \ge \frac{L}{2} \lVert y^+ - y \rVert^2 + L \langle y^+ - y, y - x \rangle . $$ {#eq:prox-basic}
The fixed points of @eq:prox-gradient are the minimizers of $F$. If $y^+ = y$, then @eq:prox-basic says $F(x) \ge F(y)$ for all $x$. If $y$ minimizes $F$, then @eq:prox-basic with $x = y$ gives $0 \ge F(y) - F(y^+) \ge \frac{L}{2} \lVert y^+ - y \rVert^2$, so $y^+ = y$.

If $f$ is also $\mu$-strongly convex (@def:cvxf-strongly-convex), the convexity bound gains the term $\frac{\mu}{2} \lVert x - y \rVert^2$, and so does the right side of @eq:prox-basic.

::: theorem thm:prox-gradient-rate (Rate of the proximal gradient method) {lean="none: Mathlib has no convergence rates for the proximal gradient method"}
Let $f$ be convex and L-smooth, let $g$ be proper, convex and closed, and let $x^*$ minimize $F = f + g$. Run @eq:prox-gradient from $x_0 \in \operatorname{dom} g$.

1. The values $F(x_k)$ do not increase, and for $k \ge 1$
$$ F(x_k) - F^* \le \frac{L \lVert x_0 - x^* \rVert^2}{2k} . $$ {#eq:prox-gradient-rate}
2. If $f$ is also $\mu$-strongly convex, then $\lVert x_k - x^* \rVert^2 \le (1 - \mu/L)^k \lVert x_0 - x^* \rVert^2$.
:::

The plan of the proof follows @thm:gdes-projected-rate with the proximal operator in place of the projection, and @exr:prox-gradient-rate-proof asks for the details.

1. Apply @eq:prox-basic with $y = x_j$, so that $y^+ = x_{j+1}$. With $x = x_j$ it gives $F(x_j) - F(x_{j+1}) \ge \frac{L}{2} \lVert x_{j+1} - x_j \rVert^2$, so the values do not increase.
2. With $x = x^*$, complete the square: $\frac{L}{2} \lVert d \rVert^2 + L \langle d, x_j - x^* \rangle = \frac{L}{2} \big( \lVert x_{j+1} - x^* \rVert^2 - \lVert x_j - x^* \rVert^2 \big)$. Sum over $j < k$. The distances telescope, and the monotone values give $k (F(x_k) - F^*) \le \sum_{j=1}^k (F(x_j) - F^*)$.
3. Under strong convexity, the same step with the extra term $\frac{\mu}{2} \lVert x_j - x^* \rVert^2$ and $F^* \le F(x_{j+1})$ gives $\lVert x_{j+1} - x^* \rVert^2 \le (1 - \mu/L) \lVert x_j - x^* \rVert^2$.

The rates are those of gradient descent on a smooth function (@thm:gdes-convex-rate, @thm:gdes-strong-rate). The corners of $g$ cost nothing, since the method never takes a gradient of $g$.

## The lasso

The opening example in penalty form is the problem that made proximal methods popular.

::: definition def:prox-lasso (Lasso)
Let $A$ be an $m \times n$ matrix, $b \in \mathbb{R}^m$ and $\lambda > 0$. The **lasso** is the problem
$$ \text{minimize} \quad F(x) = \frac12 \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert_1 . $$ {#eq:prox-lasso}
:::

::: lean def:prox-lasso
:::

R. Tibshirani proposed it in 1996 [@tibshirani1996]. Chapter 4 writes its weight as $\tau$ and derives its dual @eq:ldual-lasso-dual. Here $f(x) = \frac12 \lVert Ax - b \rVert^2$ has the gradient $A^{\mathsf T}(Ax - b)$ and the constant $L = \lVert A \rVert^2$, the largest eigenvalue of $A^{\mathsf T} A$. By @prop:prox-soft-thresholding, the step @eq:prox-gradient is
$$ x_{k+1} = S_{\lambda/L} \Big( x_k - \frac{1}{L} A^{\mathsf T} (A x_k - b) \Big) . $$ {#eq:prox-ista}
This is ISTA, the iterative shrinkage-thresholding algorithm. I. Daubechies and her coauthors proved its convergence in 2004 [@daubechies2004]. A step costs a product with $A$ and one with $A^{\mathsf T}$, about $4mn$ operations.

For $A = I$ we have $L = 1$, and one step from any $x_0$ gives $x_1 = S_\lambda(x_0 - (x_0 - b)) = S_\lambda(b)$, the exact solution. For example, $\frac12 (x - 3)^2 + \lvert x \rvert$ has the minimizer $S_1(3) = 2$.

::: proposition prop:prox-lasso-zero (When the lasso returns zero)
The point $x = 0$ solves @eq:prox-lasso if and only if $\lambda \ge \lambda_{\max} = \lVert A^{\mathsf T} b \rVert_\infty$.
:::

::: proof
The minimizers of $F$ are the fixed points of @eq:prox-gradient, as we showed after @eq:prox-basic. So $0$ is a solution exactly when the step @eq:prox-ista sends $0$ to $0$, that is, $S_{\lambda/L}(A^{\mathsf T} b / L) = 0$. By @eq:prox-soft this says $\lvert (A^{\mathsf T} b)_i \rvert / L \le \lambda / L$ for each $i$.
:::

::: lean prop:prox-lasso-zero
:::

Chapter 4 found the same number from the dual. A search for $\lambda$ starts there.

## Backtracking

The constant $L$ may be unknown, or larger than the curvature near the solution. Backtracking finds a step that works, by the test of @alg:gdes-backtracking applied to the model.

::: algorithm alg:prox-ista (Proximal gradient method with backtracking) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, the operator $\operatorname{prox}_{\lambda g}$, a start $x_0$, a first guess $L_0 > 0$, a factor $\eta > 1$ and a count of steps $n$.
1. set $x = x_0$ and $L = L_0$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $z = \operatorname{prox}_{g/L}(x - \nabla f(x)/L)$
4. | while $f(z) > f(x) + \langle \nabla f(x), z - x \rangle + \frac{L}{2} \lVert z - x \rVert^2$:
5. | | set $L = \eta L$ and $z = \operatorname{prox}_{g/L}(x - \nabla f(x)/L)$
6. | set $x = z$
7. return $x$
:::

The test of line 4 is the descent lemma at the new point, the one fact about $L$ that the proof of @eq:prox-basic uses. So @thm:prox-gradient-rate holds with $\max(L_0, \eta L)$ in place of $L$. The test passes once $L$ reaches the true constant, so $L$ grows at most $\lceil \log_\eta (L / L_0) \rceil$ times. For the lasso the test is $\lVert A d \rVert^2 \le L \lVert d \rVert^2$ with $d = z - x$, which the function `ISTABacktrack` computes without the cancellation of two close values of $f$:

```go file=examples/C4/proximal/proximal.go region=backtrack
z := p.proxStep(x, L)
d := make([]float64, len(x))
for i := range d {
    d[i] = z[i] - x[i]
}
tr.Evals++
// f(z) ≤ f(x) + ⟨∇f(x), d⟩ + (L/2)‖d‖² is ‖Ad‖² ≤ L‖d‖² for f = ½‖Ax − b‖², with no cancellation
if Ad := MulVec(p.A, d); Dot(Ad, Ad) <= L*Dot(d, d) {
    x = z
    break
}
L *= eta
```

On the lasso of @sec:prox-fista, with $L = \lVert A \rVert^2 = 2.84047$, ISTA with the fixed step $1/L$ needs $602$ steps to bring $F(x_k) - F^*$ below $10^{-6}$. Backtracking from $L_0 = 1$ with $\eta = 2$ stops at $L = 2$ and needs $423$ steps (`TestLassoCounts`). The longer step $1/2$ passes because the curvature of $f$ along the steps $d$ is smaller than $\lVert A \rVert^2$.

## The lasso path

In practice we solve the lasso for many values of $\lambda$ and choose one by its fit to new data (@sec:prox-link-p2). Each solve starts from the last solution, a warm start.

::: algorithm alg:prox-lasso-path (Lasso path) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: $A$, $b$, a count of weights $N$, a ratio $\theta \in (0, 1)$, a tolerance $\varepsilon$.
1. set $\lambda_{\max} = \lVert A^{\mathsf T} b \rVert_\infty$, $L = \lVert A \rVert^2$ and $x = 0$
2. for $j = 0, 1, \dots, N$:
3. | set $\lambda = \lambda_{\max} \theta^j$
4. | from $x$, run FISTA with restart (@alg:prox-fista) on @eq:prox-lasso with this $\lambda$ until $x$ changes by less than $\varepsilon$
5. | record $x_j = x$
6. return $x_0, x_1, \dots, x_N$
:::

The function `LassoPath` runs the solver in blocks of $50$ steps:

```go file=examples/C4/proximal/proximal.go region=path
tr := FISTA(p, x, L, 50, true) // 50 steps from the warm start
done := Dist(tr.X, x) <= tol
x = tr.X
```

@fig:prox-lasso-path follows the path of a problem with $30$ equations and $8$ variables, $b = A x^\circ + 0.01 e$, where $x^\circ = (1, 0, -1, 0, 1, 0, -1, 0)$. Here $\lambda_{\max} = 0.3463747$, attained at the entry $6$ of $A^{\mathsf T} b$ (we count from $0$). So $x_6$ is the first entry to leave $0$, as @prop:prox-lasso-zero predicts.

::: figure fig:prox-lasso-path {fig=c4-prox-lasso-path width=0.8}
The lasso path of a problem with $30$ equations and $8$ variables: the entries of the solution against $\lambda$ from $\lambda_{\max}$ down to $\lambda_{\max}/100$, on a logarithmic scale. With $\lambda = \lambda_{\max} 10^{-j/40}$, the entry $x_6$ leaves $0$ at $j = 1$, then $x_0$ and $x_2$ at $j = 2$ and $x_4$ at $j = 9$. The two entries $x_1$ and $x_5$ of $x^\circ$ that are $0$ enter only at $j = 58$ and $j = 65$ (muted). The entries $x_3$ and $x_7$ stay $0$. At $\lambda_{\max}/100$ the solution is at the distance $0.0533$ from $x^\circ$.
:::

The four entries that are nonzero in $x^\circ$ enter first, well before the others. The lasso has found the support of $x^\circ$ from $30$ noisy equations.

The dual of Chapter 4 gives a test to stop. For any $x$, the point $y = r \min(1, \lambda / \lVert A^{\mathsf T} r \rVert_\infty)$ with $r = b - Ax$ is feasible for @eq:ldual-lasso-dual with $\tau = \lambda$. By @thm:ldual-fenchel the gap $F(x) - \langle b, y \rangle + \frac12 \lVert y \rVert^2$ bounds $F(x) - F^*$ and tends to $0$.

::: check chk:prox-gradient
Let $A$ be the $2 \times 2$ diagonal matrix with the entries $1$ and $2$, $b = (3, 2)$ and $\lambda = 1$. Find $L$ and $\lambda_{\max}$. Run two steps of @eq:prox-ista from $x_0 = 0$. Show that the second entry is exact after one step, and that the error of the first entry falls by the factor $\frac34$ at each step.
:::
