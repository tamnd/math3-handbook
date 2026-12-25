---
title: The strongly convex case
---

For a $\mu$-strongly convex $f$, gradient descent has the factor $1 - 1/\kappa$ (@thm:gdes-strong-rate), but the method with $t_k$ has only the bound $1/k^2$. A constant momentum, chosen from $\kappa$, gives the factor $1 - 1/\sqrt{\kappa}$. In this section $f$ is $\mu$-strongly convex and L-smooth, $\kappa = L/\mu$, and $x^*$ is the minimizer.

## Constant momentum

::: algorithm alg:nest-agd-strong (Nesterov's method with constant momentum) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, the constants $L$ and $\mu$, a start $x_0$ and a count of steps $n$.
1. set $\beta = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ with $\kappa = L/\mu$, and $x = y = x_0$; record $f(x)$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $x^+ = y - \nabla f(y)/L$
4. | set $y = x^+ + \beta (x^+ - x)$ and $x = x^+$; record $f(x)$
5. return $x$ and the record
:::

In formulas, from $x_{-1} = x_0$,
$$ x_{k+1} = y_k - \frac1L \nabla f(y_k) , \qquad y_{k+1} = x_{k+1} + \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \big( x_{k+1} - x_k \big) . $$ {#eq:nest-agd-strong}
For $\kappa = 100$ the momentum is $\beta = 9/11 \approx 0.818$; the heavy ball of @thm:nest-heavy-ball-quadratic uses its square. The function `AGDStrong` in `examples/C4/accel/` follows the algorithm. Its loop body is

```go file=examples/C4/accel/accel.go region=agd-strong
for i := range x {
    next := y[i] - g[i]/L
    y[i] = next + beta*(next-x[i]) // constant momentum
    x[i] = next
}
```

## The linear rate

::: theorem thm:nest-strong-rate (Rate of Nesterov's method for strongly convex functions) {lean="none: Mathlib has no convergence rates for accelerated methods"}
Let $f$ be $\mu$-strongly convex and L-smooth with the minimizer $x^*$, and run @eq:nest-agd-strong from $x_{-1} = x_0$. Then for each $k \ge 0$
$$ f(x_k) - f^* \le \Big( 1 - \frac{1}{\sqrt{\kappa}} \Big)^k \Big( f(x_0) - f^* + \frac{\mu}{2} \lVert x_0 - x^* \rVert^2 \Big) . $$ {#eq:nest-strong-rate}
:::

Nesterov proves this rate with estimate sequences [@nesterov2018, Theorem 2.2.3]. We give a proof with a [[lyapunov-function-algorithm|Lyapunov function of the method]], as in @sec:nest-method. Write $q = 1/\sqrt{\kappa} = \sqrt{\mu/L}$, so that $\beta = (1 - q)/(1 + q)$ and $q^2 = \mu/L$. Put
$$ z_k = x_k + (\sqrt{\kappa} - 1)(x_k - x_{k-1}) , \qquad \Phi_k = f(x_k) - f^* + \frac{\mu}{2} \lVert z_k - x^* \rVert^2 . $$ {#eq:nest-strong-energy}
Then $z_0 = x_0$, and $\Phi_0$ is the number in the large brackets of @eq:nest-strong-rate. Two identities follow from @eq:nest-agd-strong by substitution:
$$ (1 + q) y_k = x_k + q z_k , \qquad z_{k+1} = (1 - q) z_k + q y_k - \frac{q}{\mu} \nabla f(y_k) . $$ {#eq:nest-strong-identities}
The first gives $x_k - y_k = q (y_k - z_k)$. @exr:nest-strong-rate-proof writes out the algebra of the proof.

::: proof
Fix $k$, and write $y = y_k$, $z = z_k$ and $g = \nabla f(y)$.

Step 1. The sufficient decrease @eq:cvxf-sufficient-decrease gives $f(x_{k+1}) \le f(y) - \frac{1}{2L} \lVert g \rVert^2$.

Step 2. Expand $\frac{\mu}{2} \lVert z_{k+1} - x^* \rVert^2$ by the second identity and $\lVert (1 - q) a + q b \rVert^2 = (1 - q) \lVert a \rVert^2 + q \lVert b \rVert^2 - q (1 - q) \lVert a - b \rVert^2$, with $a = z - x^*$ and $b = y - x^*$. The term $\frac{q^2}{2\mu} \lVert g \rVert^2 = \frac{1}{2L} \lVert g \rVert^2$ cancels step 1, and the cross term is $-q \langle g, (y - x^*) + (1 - q)(z - y) \rangle$.

Step 3. Strong convexity @eq:cvxf-strong-lower at $y$ toward $x^*$ bounds $-q \langle g, y - x^* \rangle$ by $q (f^* - f(y)) - \frac{q\mu}{2} \lVert y - x^* \rVert^2$. By the first identity and convexity toward $x_k$, $-q(1 - q) \langle g, z - y \rangle = (1 - q) \langle g, x_k - y \rangle \le (1 - q)(f(x_k) - f(y))$.

Add the three steps. The values $f(y)$ and the terms in $\lVert y - x^* \rVert^2$ cancel, and
$$ \Phi_{k+1} \le (1 - q) \Phi_k - \frac{\mu}{2} q (1 - q) \lVert z - y \rVert^2 \le (1 - q) \Phi_k . $$
So $f(x_k) - f^* \le \Phi_k \le (1 - q)^k \Phi_0$.
:::

## Counting steps

Since $1 - q \le e^{-q}$, the bound @eq:nest-strong-rate is below $\varepsilon$ once $k \ge \sqrt{\kappa} \log(\Phi_0/\varepsilon)$. Gradient descent needs about $\kappa \log(1/\varepsilon)$ steps (@cor:gdes-iteration-count). By @thm:nest-lower-strong no first-order method needs fewer than a constant times $\sqrt{\kappa} \log(1/\varepsilon)$, so @alg:nest-agd-strong is optimal up to a constant factor.

On the valley $\frac12 (x^2 + 100 y^2)$ from $(1, 1)$ the method reaches $f < 10^{-6}$ in $84$ steps, where the bound with $\Phi_0 = 51.5$ is below $10^{-6}$ from $k = 169$. Gradient descent with the step $1/L$ needs $653$ steps (`TestCounts`).

For $\kappa = 10$, $100$, $1000$ and $10^4$ gradient descent needs $63$, $653$, $6558$ and $65609$ steps, and Nesterov's method $23$, $84$, $275$ and $880$ (`TestCountsKappa`, @fig:nest-counts). A hundred times the condition number costs about a hundred times the steps of gradient descent, and about ten times the steps of Nesterov's method.

::: figure fig:nest-counts {fig=c4-nest-counts width=0.85}
The number of steps to reach $f(x_k) < 10^{-6}$ on $\frac12 (x^2 + \kappa y^2)$ from $(1, 1)$, against $\kappa$, on logarithmic axes. Gradient descent with the step $1/L$ lies on a line of slope $1$, and Nesterov's method with constant momentum @alg:nest-agd-strong near a line of slope $\frac12$.
:::

## Estimate sequences

Nesterov found the method by another route [@nesterov2018, Section 2.2]. An **estimate sequence** of $f$ is a sequence of functions $\phi_k$ with numbers $\lambda_k \to 0$ such that
$$ \phi_k(x) \le (1 - \lambda_k) f(x) + \lambda_k \phi_0(x) \qquad \text{for all } x \text{ and } k . $$ {#eq:nest-estimate}
If a method keeps $f(x_k) \le \min \phi_k$, then
$$ f(x_k) \le \phi_k(x^*) \le (1 - \lambda_k) f^* + \lambda_k \phi_0(x^*) , $$
so $f(x_k) - f^* \le \lambda_k \big( \phi_0(x^*) - f^* \big)$. Nesterov builds the $\phi_k$ as quadratics, each a mix of $\phi_{k-1}$ and the lower bound @eq:cvxf-strong-lower at a new point, and he chooses the points so that $f(x_k) \le \min \phi_k$ stays true. With $\phi_0(x) = f(x_0) + \frac{\mu}{2} \lVert x - x_0 \rVert^2$ and $\lambda_k = (1 - 1/\sqrt{\kappa})^k$ this gives @eq:nest-strong-rate.

::: check chk:nest-strong
Let $\kappa = 400$. Give the momentum $\beta$ of @alg:nest-agd-strong and the factor $1 - 1/\sqrt{\kappa}$ of @thm:nest-strong-rate. How many steps does the bound need to reduce $\Phi_0$ by the factor $10^{-6}$? Compare with the factor $1 - 1/\kappa$ of gradient descent.
:::
