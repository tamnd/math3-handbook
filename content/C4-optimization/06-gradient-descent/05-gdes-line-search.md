---
title: Line search
---

The step $1/L$ of @sec:gdes-convex needs the constant $L$, which is seldom known, and which describes the worst place. A [[line-search|line search]] chooses the step $t_k$ from the values of $f$ along the ray $x_k - t \nabla f(x_k)$. This section treats exact line search on a quadratic and backtracking with the Armijo condition, as in @alg:gradient-descent of N2.

## Exact line search

Let $A$ be symmetric positive definite and $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$. At a point $x$ with the gradient $g = Ax - b \ne 0$, the function along the ray is a parabola in $t$:
$$ f(x - t g) = f(x) - t \, g^{\mathsf T} g + \frac{t^2}{2} \, g^{\mathsf T} A g . $$
Its minimum is at
$$ t = \frac{g^{\mathsf T} g}{g^{\mathsf T} A g} . $$ {#eq:gdes-exact-step}
This is gradient descent with exact line search. The function `Exact` of the package computes the step:

```go file=examples/C4/gradient/gradient.go region=exact
t := gg / convex.Dot(g, mulVec(q.A, g)) // the minimum of the parabola t ↦ f(x − t g)
```

::: proposition prop:gdes-exact-line-search (Rate of exact line search) {lean="none: the proof needs the Kantorovich inequality, which Mathlib does not have"}
Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ symmetric positive definite, $\mu$ and $L$ the least and the largest eigenvalue of $A$, and $\kappa = L/\mu$. Gradient descent with the steps @eq:gdes-exact-step satisfies
$$ f(x_{k+1}) - f^* \le \Big( \frac{\kappa - 1}{\kappa + 1} \Big)^2 \big( f(x_k) - f^* \big) . $$
:::

::: proof
The minimizer is $x^* = A^{-1} b$. By @prop:itm-quadratic, $f(x) - f^* = \frac12 \lVert x - x^* \rVert_A^2$ and $\nabla f(x) = -r(x)$, with the residual $r(x) = b - Ax$. So the step $x_{k+1} = x_k + t_k r_k$ with $t_k = r_k^{\mathsf T} r_k / r_k^{\mathsf T} A r_k$ is the step of steepest descent in C1 (@def:itm-steepest-descent). By @thm:itm-descent-rate, the errors $e_k = x^* - x_k$ satisfy $\lVert e_{k+1} \rVert_A \le \frac{\kappa - 1}{\kappa + 1} \lVert e_k \rVert_A$. Square this and multiply by $\frac12$.
:::

The bound cannot be improved: on the valley @eq:gdes-valley from $(\kappa, 1)$, every step multiplies $f$ by the factor of the proposition (@exr:gdes-exact-worst). For $\kappa = 10$ the steps are all $2/11$, $f$ falls by $\frac{81}{121}$ in each step, and $28$ steps bring it below $10^{-3}$ (`TestExactZigzag`). This is the zigzag of @fig:gdes-opening.

The factor is that of the best fixed step $2/(\mu + L)$ of @prop:gdes-optimal-step, and from $(10, 1)$ the two give the same iterates. Exact line search needs neither $\mu$ nor $L$, but for a function that is not quadratic the minimum along the ray has no formula, and a careful search for it costs many values of $f$. Practical methods accept any step that lowers $f$ enough.

## The Armijo condition

::: definition def:gdes-armijo (Armijo condition)
Let $d$ be a descent direction of $f$ at $x$ (@def:gdes-descent-direction), and $c \in (0, 1)$. A step $t > 0$ satisfies the **Armijo condition** when
$$ f(x + t d) \le f(x) + c \, t \, \langle \nabla f(x), d \rangle . $$ {#eq:gdes-armijo}
For the direction $d = -g$ with $g = \nabla f(x)$, the condition is $f(x - t g) \le f(x) - c \, t \lVert g \rVert^2$.
:::

::: lean def:gdes-armijo
:::

The condition is also called the sufficient decrease condition. With $\varphi(t) = f(x + t d)$, it asks that the graph of $\varphi$ lies below the line through $(0, \varphi(0))$ with the slope $c \varphi'(0)$, less steep than the tangent. Since $\varphi(t) = \varphi(0) + t \varphi'(0) + o(t)$ and $\varphi'(0) < c \varphi'(0)$, this holds for all small $t > 0$. @fig:gdes-armijo shows the picture.

A **line search** is a rule that chooses the step $t_k$ from values of $f$, and sometimes of $\nabla f$, along the ray. The simplest rule tries a step and makes it shorter until the Armijo condition holds.

::: algorithm alg:gdes-backtracking (Backtracking line search) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, a point $x$ with $g = \nabla f(x) \ne 0$, a trial step $t_0 > 0$, a factor $\beta \in (0, 1)$ and a constant $c \in (0, 1)$.
1. set $t = t_0$
2. while $f(x - t g) > f(x) - c \, t \lVert g \rVert^2$:
3. | set $t = \beta t$
4. return $t$ and the new point $x - t g$
:::

Gradient descent with backtracking runs the algorithm at each iterate, from the same $t_0$. With $\beta = \frac12$ this is @alg:gradient-descent of N2, which suggests $c = 10^{-4}$. The function `Backtracking` of the package follows the algorithm:

```go file=examples/C4/gradient/gradient.go region=backtracking
t := t0
for {
    for i := range x {
        y[i] = x[i] - t*g[i]
    }
    if p.F(y) <= fx-c*t*gg { // the Armijo condition
        break
    }
    t *= beta // the step was too long: shrink it
}
```

::: figure fig:gdes-armijo {fig=c4-gdes-armijo width=0.8}
The Armijo condition on the valley $\frac12 (x^2 + 10 y^2)$ at $(10, 1)$, where $g = (10, 10)$. The curve is $\varphi(t) = f(x - t g) = 55 - 200 t + 550 t^2$. The thin solid line is the tangent $55 - 200 t$, and the dashed line is the Armijo line $55 - 100 t$ for $c = \frac12$. The accepted steps form the interval $[0, \frac{2}{11}]$. Backtracking from $t_0 = 1$ with $\beta = \frac12$ rejects $1$, $\frac12$ and $\frac14$, and accepts $\frac18$.
:::

## The steps are not too short

The Armijo condition by itself allows tiny steps. Backtracking prevents them, since it shrinks a step only after a failure, and a failure shows that the step was long.

::: proposition prop:gdes-armijo-step-bound (Backtracking finds a long enough step)
Let $f$ be L-smooth, $g = \nabla f(x) \ne 0$ and $c \in (0, 1)$.

1. Every step $t$ with $0 < t \le 2(1 - c)/L$ satisfies the Armijo condition for $d = -g$.
2. @alg:gdes-backtracking stops after finitely many reductions, and the step $t$ it returns satisfies
$$ t \ge \min \Big( t_0 , \frac{2 \beta (1 - c)}{L} \Big) . $$
For $c = \frac12$ the bound is $t \ge \min(t_0, \beta/L)$.
:::

::: proof
1. By @prop:gdes-one-step, $f(x - t g) \le f(x) - t (1 - Lt/2) \lVert g \rVert^2$. If $t \le 2(1 - c)/L$, then $Lt/2 \le 1 - c$, so $1 - Lt/2 \ge c$, and the Armijo condition holds.
2. The algorithm tries the steps $t_0, \beta t_0, \beta^2 t_0, \dots$. Since $\beta^j t_0 \to 0$, some trial is at most $2(1 - c)/L$, and by part 1 the loop stops at that trial or earlier. If it accepts $t_0$, the bound holds. Otherwise it accepts $t = \beta^j t_0$ with $j \ge 1$, and the trial $t/\beta$ before it failed. By part 1, $t/\beta > 2(1 - c)/L$, so $t > 2 \beta (1 - c)/L$.
:::

::: lean prop:gdes-armijo-step-bound
:::

The accepted step can be longer than $2/L$, since the curvature along the actual ray can be much less than $L$. On the valley with $\kappa = 10$ from $(10, 1)$, with $t_0 = 1$ and $\beta = c = \frac12$, the steps repeat the pattern $0.125, 0.5, 0.0625$, all at least $\beta/L = 0.05$ (`TestBacktracking`). The value falls below $10^{-3}$ at $k = 18$, against $52$ steps for the fixed step $1/L$.

::: theorem thm:gdes-backtracking (Rates with backtracking) {lean="none: Mathlib has no convergence rates for gradient methods with line search"}
Let $f$ be L-smooth, and run gradient descent with @alg:gdes-backtracking at each iterate, with $c = \frac12$, a trial step $t_0$ and a factor $\beta$. Let $t_{\min} = \min(t_0, \beta/L)$ and $g_k = \nabla f(x_k)$.

1. Every step satisfies $t_k \ge t_{\min}$ and $f(x_{k+1}) \le f(x_k) - \frac{t_{\min}}{2} \lVert g_k \rVert^2$.
2. If $f$ is bounded below by $f_{\inf}$, then
$$ \min_{0 \le j < k} \lVert g_j \rVert^2 \le \frac{2 \big( f(x_0) - f_{\inf} \big)}{t_{\min} \, k} . $$
3. If $f$ is $\mu$-strongly convex, then
$$ f(x_k) - f^* \le (1 - \mu t_{\min})^k \big( f(x_0) - f^* \big) . $$
4. If $f$ is convex and has a minimizer $x^*$, then
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2 t_{\min} \, k} . $$
:::

::: proof
1. The bound on $t_k$ is part 2 of @prop:gdes-armijo-step-bound with $c = \frac12$. The Armijo condition gives $f(x_{k+1}) \le f(x_k) - \frac{t_k}{2} \lVert g_k \rVert^2$, and $t_k \ge t_{\min}$.
2. Sum part 1 over $j = 0, \dots, k - 1$. The sum telescopes:
$$ \frac{t_{\min}}{2} \sum_{j = 0}^{k - 1} \lVert g_j \rVert^2 \le f(x_0) - f(x_k) \le f(x_0) - f_{\inf} . $$
The least of the $k$ terms is at most their mean.
3. By @eq:cvxf-pl, $\lVert g_k \rVert^2 \ge 2 \mu \big( f(x_k) - f^* \big)$. Put this into part 1 and subtract $f^*$:
$$ f(x_{k+1}) - f^* \le (1 - \mu t_{\min}) \big( f(x_k) - f^* \big) . $$
Here $0 < \mu t_{\min} \le \mu \beta / L < 1$, since $\mu \le L$. Induction on $k$ gives the claim.
4. The proof follows the proof of @thm:gdes-convex-rate, with care for the steps that change. It is @exr:gdes-backtracking-proof.
:::

When $t_0 \ge \beta/L$, the bounds are those of @thm:gdes-nonconvex-rate, @thm:gdes-strong-rate and @thm:gdes-convex-rate with $L$ replaced by $L/\beta$. For $\beta = \frac12$ at most a factor $2$ is lost, and no constant needs to be known. The number of trials at a step is at most $1 + \log_{1/\beta} (t_0/t_{\min})$. With a general $c$ the rates change only in their constants; @exr:gdes-armijo-rule follows Armijo's analysis [@armijo1966].

Boyd and Vandenberghe test backtracking on the function
$$ f(x, y) = e^{x + 3y - 0.1} + e^{x - 3y - 0.1} + e^{-x - 0.1} , $$
with $f^* = 2 \sqrt2 \, e^{-0.1}$ [@boyd2004, Section 9.3]. It is strongly convex and L-smooth on every bounded set, so the analysis of part 3 applies with the constants of a ball that holds the iterates and the trial points. From $(-1, 1)$ with $t_0 = 1$ and $\beta = c = \frac12$, the gap $f(x_k) - f^*$ is $6.6$ at $k = 0$, $7.9 \cdot 10^{-5}$ at $k = 10$ and $9.7 \cdot 10^{-14}$ at $k = 30$: a linear rate with the factor about $0.36$, as part 3 suggests.

## Other steps

J. Barzilai and J. Borwein proposed in 1988 a step that comes from the last two iterates [@barzilai1988]. With $s = x_k - x_{k-1}$ and $y = g_k - g_{k-1}$, the step is
$$ t_k = \frac{s^{\mathsf T} s}{s^{\mathsf T} y} . $$
On a quadratic $1/t_k$ is a Rayleigh quotient of $A$, the curvature along the last step. The step does not make $f$ fall at each step, and the rates of this chapter do not apply to it, but on many problems it is much faster. Methods that do not backtrack add to the Armijo condition a test that the slope $\varphi'(t)$ has risen enough; the two tests are the Wolfe conditions [@nocedal2006].

::: check chk:gdes-line-search
Let $f(x) = x^2$ on $\mathbb{R}$, $x_0 = 1$, $t_0 = 1$ and $\beta = c = \frac12$. Which trial steps does @alg:gdes-backtracking reject, and which does it accept? Give $x_1$, and compare the step with the bound of @prop:gdes-armijo-step-bound.
:::
