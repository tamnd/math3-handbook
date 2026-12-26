---
title: FISTA
---

A. Beck and M. Teboulle put the momentum of Nesterov's method (@def:nest-accelerated) around the proximal gradient step [@beck2009], and the rate $O(1/k^2)$ carries over.

## The method

::: definition def:prox-fista (FISTA)
Let $F = f + g$ be as in @eq:prox-composite, and let $x_0 \in \operatorname{dom} g$. **FISTA** starts from $y_0 = x_0$ and $t_0 = 1$, and for $k = 0, 1, 2, \dots$ sets
$$ x_{k+1} = \operatorname{prox}_{g/L} \Big( y_k - \frac1L \nabla f(y_k) \Big) , \qquad t_{k+1} = \frac{1 + \sqrt{1 + 4 t_k^2}}{2} , \qquad y_{k+1} = x_{k+1} + \frac{t_k - 1}{t_{k+1}} \big( x_{k+1} - x_k \big) . $$ {#eq:prox-fista}
:::

::: lean def:prox-fista
:::

The name stands for the fast iterative shrinkage-thresholding algorithm. With $g = 0$ it is @eq:nest-agd. For the lasso, the first line is the step @eq:prox-ista taken at $y_k$. So a step of FISTA costs the same products with $A$ and $A^{\mathsf T}$ as a step of ISTA, plus $O(n)$ for the momentum.

::: theorem thm:prox-fista-rate (Rate of FISTA) {lean="none: Mathlib has no convergence rates for accelerated methods"}
Let $f$ be convex and L-smooth, let $g$ be proper, convex and closed, and let $x^*$ minimize $F = f + g$. Then the iterates of @eq:prox-fista satisfy, for $k \ge 1$,
$$ F(x_k) - F^* \le \frac{2L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} . $$ {#eq:prox-fista-rate}
:::

::: proof
The proof of @prop:nest-lyapunov uses $f$ only through the inequality @eq:nest-basic, for the step $y^+ = y - \nabla f(y)/L$ and all $x$. For the step $y^+ = \operatorname{prox}_{g/L}(y - \nabla f(y)/L)$, the inequality @eq:prox-basic is the same with $F$ in place of $f$. The rest of that proof uses only the updates of $t_k$ and $y_k$, which @eq:prox-fista shares with @eq:nest-agd. So the energy $E_k$ of @eq:nest-energy, with $v_k = F(x_k) - F^*$, does not increase, and $E_1 \le \lVert x_0 - x^* \rVert^2$. The proof of @thm:nest-convex-rate then gives @eq:prox-fista-rate.
:::

By the lower bound of @thm:nest-lower-convex, since $g = 0$ is in the class, no method of the model of Chapter 7 can do better than the order $1/k^2$ on this class.

Like Nesterov's method, FISTA is not a descent method: the values $F(x_k)$ can go up. Adaptive restart (@alg:nest-restart) drops the momentum at each step where the value rises.

::: algorithm alg:prox-fista (FISTA with adaptive restart) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, the operator $\operatorname{prox}_{\lambda g}$, the constant $L$, a start $x_0$ and a count of steps $n$.
1. set $x = y = x_0$ and $t = 1$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $x^+ = \operatorname{prox}_{g/L}(y - \nabla f(y)/L)$
4. | if $F(x^+) > F(x)$: set $t = 1$ and $y = x^+$
5. | else: set $t^+ = (1 + \sqrt{1 + 4t^2})/2$, $y = x^+ + \frac{t - 1}{t^+} (x^+ - x)$ and $t = t^+$
6. | set $x = x^+$
7. return $x$
:::

Without line 4 this is FISTA. In the function `FISTA` the branch reads

```go file=examples/C4/proximal/proximal.go region=fista
if restart && fn > tr.F[len(tr.F)-1] { // F went up: forget the momentum
    tr.Restarts = append(tr.Restarts, k)
    t = 1
    copy(y, next)
} else {
    tn := (1 + math.Sqrt(1+4*t*t)) / 2
    m := (t - 1) / tn // the momentum of Nesterov's method
    for i := range y {
        y[i] = next[i] + m*(next[i]-x[i])
    }
    t = tn
}
```

The rate @eq:prox-fista-rate is not proved for the restarted method, but the restart adapts it to strong convexity near the solution.

## A lasso with 200 variables

Let $A$ be a $50 \times 200$ matrix with random entries, $x^\circ$ a vector with $10$ entries equal to $\pm 1$ and the rest $0$, and $b = A x^\circ + 0.01 e$ with a small random $e$. The lasso @eq:prox-lasso with $\lambda = 0.1 \lambda_{\max} = 0.0600695$ has $L = \lVert A \rVert^2 = 2.84047$ and the minimum value $F^* = 0.5290037$. Its solution $x^*$ has $25$ nonzero entries and $\lVert x^* \rVert = 2.24875$. The equations $Ax = b$ have a solution set of dimension $150$, and the 1-norm term picks one sparse point near this set.

@fig:prox-ista-fista compares the three methods from $x_0 = 0$. All three stay far below their bounds. ISTA converges linearly in the end. Near the solution its iterates keep the same $25$ nonzero entries, the $25$ columns of $A$ that belong to them are linearly independent, and so $f$ is strongly convex on these coordinates. FISTA is faster but does not use that strong convexity, and its gap oscillates. Restart removes the waves and keeps the speed (`TestLassoCounts`).

::: figure fig:prox-ista-fista {fig=c4-prox-ista-fista width=1}
The gap $F(x_k) - F^*$ on the lasso with $200$ variables and $50$ equations, from $x_0 = 0$ with the step $1/L$, on a logarithmic scale against $k$. The dashed lines are the bounds $L \lVert x^* \rVert^2/(2k)$ of @thm:prox-gradient-rate and $2L \lVert x^* \rVert^2/(k + 1)^2$ of @thm:prox-fista-rate. The dots mark the first $k$ with a gap below $10^{-6}$ (dotted line): $k = 602$ for ISTA, $139$ for FISTA and $80$ for FISTA with restart. FISTA rises and falls in waves. The first restart comes at the step from $x_{51}$ to $x_{52}$, and the restarted method reaches $10^{-12}$ at $k = 151$.
:::

The weight matters. With $\lambda = 0.05 \lambda_{\max}$ the three methods need $880$, $155$ and $97$ steps, and with $\lambda = 0.2 \lambda_{\max}$ they need $193$, $80$ and $58$. Here a smaller weight makes all three methods slower, and @exr:prox-lasso-counts looks for the reason.

When $L$ is unknown, FISTA takes the backtracking of @alg:prox-ista at the point $y_k$. The constant must not decrease from step to step, since the proof of @prop:nest-lyapunov uses one $L$ for all steps. Then @eq:prox-fista-rate holds with $\max(L_0, \eta L)$ in place of $L$ [@beck2009, Section 4].

::: check chk:prox-fista
Compute $t_1$ and $t_2$ of @eq:prox-fista and the momentum coefficients $(t_0 - 1)/t_1$ and $(t_1 - 1)/t_2$. For the lasso with $A = I$, show that FISTA from any $x_0$ reaches the solution at $k = 1$ and then stays there.
:::
