---
title: Barriers and the central path
---

A penalty lets the iterates leave the feasible set and pulls them back. A barrier keeps them inside: it adds a term that is finite inside the set and grows without bound at its boundary. Take the problem @eq:kkt-problem with inequality constraints only,
$$ \text{minimize } f(x) \quad \text{subject to} \quad g_i(x) \le 0 \ (i = 1, \dots, m) , $$ {#eq:ipm-problem}
with $f$ and $g_i$ convex and twice differentiable. Assume Slater's condition (@def:kkt-slater): the set $D^\circ = \{ x : g_i(x) < 0 \text{ for all } i \}$ is not empty. Equality constraints $Ax = b$ can be added, and they stay as constraints of each subproblem.

::: definition def:ipm-log-barrier (Logarithmic barrier)
The **logarithmic barrier** of the constraints of @eq:ipm-problem is
$$ \varphi(x) = - \sum_{i=1}^m \log \big( -g_i(x) \big) \quad \text{for } x \in D^\circ , $$
and $\varphi(x) = +\infty$ for other $x$. For a polyhedron $Ax \le b$ with the rows $a_i^{\mathsf T}$ of $A$, it is $\varphi(x) = -\sum_i \log (b_i - a_i^{\mathsf T} x)$.
:::

::: lean def:ipm-log-barrier
:::

The number $s_i = b_i - a_i^{\mathsf T} x$ is the slack of the constraint $i$. As $x$ moves to a point of the boundary, some slack goes to $0$, and $\varphi(x) \to +\infty$.

::: proposition prop:ipm-barrier-convex (The barrier is convex) {lean="none: the Hessian formulas and the test for strict convexity need second derivatives in several variables, which Mathlib does not give in matrix form"}
1. If each $g_i$ is convex, then $\varphi$ is convex on $D^\circ$, with
$$ \nabla \varphi = \sum_{i=1}^m \frac{\nabla g_i}{-g_i} , \qquad \nabla^2 \varphi = \sum_{i=1}^m \frac{\nabla g_i \nabla g_i^{\mathsf T}}{g_i^2} + \sum_{i=1}^m \frac{\nabla^2 g_i}{-g_i} . $$
2. For a polyhedron, $\nabla^2 \varphi(x) = A^{\mathsf T} S^{-2} A$ with $S = \operatorname{diag}(s_1, \dots, s_m)$, and $\varphi$ is strictly convex exactly when $A$ has rank $n$.
:::

::: proof
1. The function $u \mapsto -\log(-u)$ is convex and increasing on $(-\infty, 0)$, so each term is convex by the composition rules (@prop:cvxf-composition). The formulas follow from the chain rule. 2. Here $\nabla g_i = a_i$ and $\nabla^2 g_i = 0$, so $v^{\mathsf T} \nabla^2 \varphi(x) v = \sum_i (a_i^{\mathsf T} v)^2 / s_i^2$. This is zero exactly when $Av = 0$.
:::

For the interval $[0, 1]$, written as $-x \le 0$ and $x - 1 \le 0$, the barrier is $\varphi(x) = -\log x - \log(1 - x)$. Its minimizer $\frac12$ is the point farthest from both ends in the sense of the logarithm.

## The central path

The barrier method replaces @eq:ipm-problem by the problem of minimizing $t f + \varphi$, for a parameter $t > 0$. A small $t$ stresses the barrier and a large $t$ the objective.

::: definition def:ipm-central-path (Central path)
For $t > 0$ let $x^*(t)$ be the minimizer of $t f + \varphi$, when it exists and is unique. The curve $t \mapsto x^*(t)$ is the **central path** of @eq:ipm-problem. The minimizer of $\varphi$, when it exists, is the analytic centre of $D^\circ$.
:::

::: lean def:ipm-central-path
:::

For "minimize $x$ on $[0, 1]$" the condition $t - 1/x + 1/(1 - x) = 0$ is the equation $t x^2 - (t + 2) x + 1 = 0$, whose root in $(0, 1)$ is
$$ x^*(t) = \frac{t + 2 - \sqrt{t^2 + 4}}{2t} . $$
So $x^*(1) = (3 - \sqrt5)/2 \approx 0.382$, $x^*(4) \approx 0.191$ and $x^*(16) \approx 0.0586$, and $x^*(t) \approx 1/t$ for large $t$ (`TestBarrierInterval`). @fig:ipm-barrier shows the functions $t x + \varphi(x)$.

::: figure fig:ipm-barrier {fig=c4-ipm-barrier width=0.8}
The barrier $\varphi(x) = -\log x - \log(1 - x)$ of $[0, 1]$, in grey, and the functions $t x + \varphi(x)$ for $t = 1$, $4$ and $16$. The points mark their minimizers $x^*(t) \approx 0.382$, $0.191$ and $0.0586$, which move to the solution $0$ as $t$ grows.
:::

::: proposition prop:ipm-central-path-exists (The central path of a bounded polyhedron) {lean="none: the existence of the minimizer needs a long argument on the growth of the barrier near the boundary"}
Let $P = \{ x : Ax \le b \}$ be bounded, with a point where $Ax < b$. Then for every $c \in \mathbb{R}^n$ and $t > 0$ the function $t \langle c, x \rangle + \varphi(x)$ has exactly one minimizer. So the central path of "minimize $\langle c, x \rangle$ on $P$" exists, and so does the analytic centre.
:::

::: proof
If $Ad = 0$ with $d \ne 0$, then $P$ contains the line through a point of $P$ in the direction $d$, and $P$ is not bounded. So $A$ has rank $n$, and $F = t \langle c, \cdot \rangle + \varphi$ is strictly convex by @prop:ipm-barrier-convex. It has at most one minimizer. Let $x_0$ be a point with $Ax_0 < b$. The linear term is bounded on the compact set $P$, and $\varphi \to +\infty$ at the boundary of $P$. So the set $\{ x : F(x) \le F(x_0) \}$ stays away from the boundary, it is closed and bounded, and $F$ attains its minimum on it.
:::

The same proof works for convex $f$ and $g_i$ when the feasible set is bounded and $t f + \varphi$ is strictly convex. @fig:ipm-central-path shows the central path of a linear program in the plane.

::: figure fig:ipm-central-path {fig=c4-ipm-central-path width=1}
The central path of "minimize $-(x + y)$ subject to $x, y \ge 0$, $x + 2y \le 4$ and $3x + y \le 6$". It starts at the analytic centre near $(0.683, 0.724)$ and ends at the solution $(\frac85, \frac65)$. The closed curves are the level curves $t f + \varphi = \min (t f + \varphi) + d$ for $d = 0.5$, $2$ and $5$, around the point $x^*(t)$, for $t = 1$, $4$ and $16$.
:::

## The gap on the central path

Each point of the central path comes with a point of the dual problem of Chapter 4, and so with a bound on its own error.

::: theorem thm:ipm-central-path-gap (The gap on the central path)
Let $f$ and $g_i$ be convex and differentiable, and let $x^*(t)$ minimize $t f + \varphi$. Put $\lambda_i^*(t) = -1/\big(t \, g_i(x^*(t))\big)$. Then $\lambda^*(t) > 0$, its value of the dual function @eq:ldual-dual-function is
$$ q(\lambda^*(t)) = f(x^*(t)) - \frac{m}{t} , $$
and $f(x^*(t)) - p^* \le m/t$.
:::

::: lean thm:ipm-central-path-gap
:::

The plan of the proof has three steps, and @exr:ipm-central-path-gap-proof asks for the details, with equality constraints added.

1. The gradient of $t f + \varphi$ is $0$ at $x^*(t)$. Divide it by $t$: $\nabla f + \sum_i \lambda_i^*(t) \nabla g_i = 0$ there.
2. The Lagrange function $f + \sum_i \lambda_i^*(t) g_i$ is convex with a zero gradient at $x^*(t)$, so $x^*(t)$ minimizes it, and $q(\lambda^*(t)) = f(x^*(t)) + \sum_i \lambda_i^*(t) g_i(x^*(t)) = f(x^*(t)) - m/t$.
3. Weak duality (@thm:ldual-weak) gives $q(\lambda^*(t)) \le p^*$.

The pair $(x^*(t), \lambda^*(t))$ satisfies the KKT conditions @eq:kkt-conditions, except that complementary slackness $\lambda_i g_i = 0$ is relaxed to $\lambda_i g_i = -1/t$. As $t \to \infty$, the relaxed conditions approach the true ones. For "minimize $x$ on $[0, 1]$" the bound is $2/t$. For the program of @fig:ipm-central-path it is $4/t$, and the figure program checks that the gap of the pair $(x^*(t), \lambda^*(t))$ equals $4/t$.

## The barrier method

The bound $m/t$ suggests the method: center for some $t$, raise $t$ by a factor, and center again from the last point.

::: algorithm alg:ipm-barrier (Barrier method) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: a strictly feasible $x$, a first parameter $t_0 > 0$, a factor $\kappa > 1$ and a tolerance $\varepsilon > 0$.
1. set $t = t_0$
2. repeat:
3. | centering: minimize $t f + \varphi$ by damped Newton from $x$, and set $x$ to the minimizer
4. | if $m/t < \varepsilon$: return $x$
5. | set $t = \kappa t$
:::

The function `Barrier` in `examples/C4/interior/` has the loop body

```go file=examples/C4/interior/barrier.go region=barrier
tr := newton.Damped(Centering(f, g, t), x, 0.01, 0.5, 1e-5, 500) // centering step
x = tr.X
out = append(out, Center{t, x, m / t, len(tr.Steps)})
if m/t < eps { // the duality gap is at most m/t
    return out
}
t *= kappa
```

The centering stops when $\frac12 \lambda(x)^2 \le 10^{-5}$, with the Newton decrement of @def:qnwt-decrement. The damped Newton method never leaves $D^\circ$, since $\varphi = +\infty$ outside and backtracking shortens each step that would leave it.

::: corollary cor:ipm-barrier-count (The number of centering steps) {lean="none: the claim is about runs of the barrier method, which has no Lean version in Mathlib"}
Let each centering of @alg:ipm-barrier be exact, and let $m / (t_0 \varepsilon) \ge 1$. Then the method stops after $k + 1$ centering steps, where $k$ is the least integer with $m/(t_0 \kappa^k) < \varepsilon$, that is $k = \lfloor \log(m/(t_0 \varepsilon)) / \log \kappa \rfloor + 1$. The point it returns has $f(x) - p^* < \varepsilon$.
:::

::: proof
After the centering number $j + 1$ the parameter is $t_0 \kappa^j$, and the test of step 4 compares $m/(t_0 \kappa^j)$ with $\varepsilon$. The bound on $f(x) - p^*$ is @thm:ipm-central-path-gap.
:::

For "minimize $x$ on $[0, 1]$" from $t_0 = 1$, with $\kappa = 2$ and $\varepsilon = 10^{-3}$, the corollary gives $k = \lfloor \log_2 2000 \rfloor + 1 = 11$, and the method takes $12$ centering steps (`TestBarrierInterval`). The count of centering steps falls as $\kappa$ grows, but each centering starts farther from its target and needs more Newton steps. @sec:ipm-self-concordance bounds the Newton steps of one centering, and @exr:ipm-barrier-counts-compute measures the trade-off.

The method needs a strictly feasible start. When none is known, a first phase solves "minimize $s$ subject to $g_i(x) \le s$" from any $x$ and a large $s$, and stops as soon as $s < 0$ [@boyd2004, Section 11.4].

::: check chk:ipm-barrier
For "minimize $x + y$ subject to $\lvert x \rvert \le 1$ and $\lvert y \rvert \le 1$", written with $m = 4$ inequalities, find the central path $x^*(t)$. Check the bound $f(x^*(t)) - p^* \le 4/t$ at $t = 1$, and show that $x^*(t) + (1, 1)$ is about $(1/t, 1/t)$ for large $t$.
:::
