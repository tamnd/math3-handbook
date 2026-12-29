---
title: Short steps
---

A short-step [[path-following-method|path-following method]] keeps the decrement small at every step. Fix $\beta = 1/9$ and $\gamma = 5/36$. One step makes $t$ larger by a fixed factor and then makes one full Newton step for the new function $f_t$. The theorem says that the decrement is again at most $\beta$ after the step. So the method can run forever, and @prop:pfol-gap bounds the gap at each step.

::: theorem thm:pfol-short-step (Short steps) {lean="none: self-concordant barriers are not in Mathlib"}
Let $x \in \operatorname{int} Q$ and $t > 0$ with $\lambda_t(x) \le \beta = 1/9$. Put $\gamma = 5/36$ and
$$ t^+ = \Big( 1 + \frac{\gamma}{\beta + \sqrt{\nu}} \Big) t , \qquad x^+ = x - \varphi''(x)^{-1} \big( t^+ c + \varphi'(x) \big) . $$ {#eq:pfol-short-step}
Then $x^+ \in \operatorname{int} Q$ and $\lambda_{t^+}(x^+) \le \beta$. So from a pair $(x_0, t_0)$ with $\lambda_{t_0}(x_0) \le \beta$ the steps give pairs $(x_k, t_k)$ with $t_k = (1 + \gamma/(\beta + \sqrt{\nu}))^k t_0$ and
$$ \langle c, x_k \rangle - c^* \le \frac{41 \nu}{36 \, t_k} . $$
The gap is at most $\varepsilon$ for every $k \ge 9 \sqrt{\nu} \log \big( 41 \nu / (36 t_0 \varepsilon) \big)$.
:::

::: proof
Put $u = \gamma / (\beta + \sqrt{\nu})$. By the triangle inequality for the dual norm at $x$,
$$ \lambda_{t^+}(x) = \lVert t c + \varphi'(x) + u t c \rVert_x^* \le \lambda_t(x) + u \lVert t c \rVert_x^* . $$
In the proof of @prop:pfol-gap we saw $\lVert t c \rVert_x^* \le \beta + \sqrt{\nu}$. So $\lambda_{t^+}(x) \le \beta + \gamma = 1/4$. The point $x^+$ is the full Newton step for $f_{t^+}$ from $x$. By @thm:scbr-newton it lies in $\operatorname{int} Q$, and its decrement is at most $\big( \tfrac{1/4}{1 - 1/4} \big)^2 = 1/9$. This proves the first claim, and induction gives the pairs $(x_k, t_k)$. The bound on the gap is @prop:pfol-gap with $\beta = 1/9$.

For the count, $\log(1 + u) \ge u/(1 + u)$, and
$$ \frac{u}{1 + u} = \frac{5}{9 + 36 \sqrt{\nu}} \ge \frac{1}{9 \sqrt{\nu}} , $$
since $9 + 36 \sqrt{\nu} \le 45 \sqrt{\nu}$ for $\nu \ge 1$. So $\log(t_k / t_0) \ge k / (9 \sqrt{\nu})$. If $k \ge 9 \sqrt{\nu} \log(41 \nu / (36 t_0 \varepsilon))$, then $t_k \ge 41 \nu / (36 \varepsilon)$, and the gap is at most $\varepsilon$.
:::

The constants are not sacred. Any $\beta$ and $\gamma$ with $\big( (\beta + \gamma)/(1 - \beta - \gamma) \big)^2 \le \beta$ work, and the factor $9$ in the count changes with them. What matters is the form of the count: $O(\sqrt{\nu} \log(\nu / (t_0 \varepsilon)))$ Newton steps. The $\sqrt{\nu}$ comes from the estimate $\lVert t c \rVert_x^* \le \beta + \sqrt{\nu}$: near the path, the dual local norm of the cost vector $c$ is at most $(\beta + \sqrt{\nu})/t$. @exr:pfol-length turns this into a statement about the length of the path.

The program of this chapter makes the steps in a few lines. The function `Newton` returns the Newton step for $f_t$ and the decrement.

```go file=examples/C17/pathfollowing/pathfollowing.go region=short-step
growth := 1 + Gamma/(Beta+math.Sqrt(phi.Nu()))
for range k {
    t *= growth                            // the new target on the path
    d, before, err := Newton(phi, c, t, x) // before <= 1/4 by the theorem
    if err != nil {
        return nil, err
    }
    x = Axpy(x, 1, d) // one full Newton step
    _, after, err := Newton(phi, c, t, x)
    if err != nil {
        return nil, err
    }
    steps = append(steps, Step{T: t, Before: before, After: after, X: x})
}
```

::: example ex:pfol-three-steps (Three short steps)
Take the program of the volume with $\nu = 5$, and start at $x_0 = x(1) = (2.3598, 0.7567)$, where $\lambda_1(x_0) = 0$. The factor is $1 + (5/36)/(1/9 + \sqrt5) = 1.0592$. The program gives these decrements of $f_{t_k}$ before and after the Newton step:

| $k$ | $t_k$ | decrement before | decrement after |
|---|---|---|---|
| $1$ | $1.0592$ | $0.0843$ | $0.00429$ |
| $2$ | $1.1218$ | $0.0806$ | $0.00394$ |
| $3$ | $1.1882$ | $0.0816$ | $0.00407$ |

: Three short steps on the program of the volume. The theorem allows $1/4$ before and $1/9$ after. {#tbl:pfol-three-steps}

The decrement before the step is a third of what the theorem allows, and after the step it is about $25$ times smaller than $1/9$. The method wastes most of its room. @fig:pfol-tube shows $20$ such steps from $t = 1$ to $t = 3.16$.
:::

::: figure fig:pfol-tube {fig=c17-pfol-tube width=0.85}
Short steps on the program of the volume, near the corner $(3, 1)$. The shaded sets are the points with $\lambda_t \le 1/9$ for four of the values $t_k$. The dots are the $21$ points $x_0, \dots, x_{20}$. Each set holds several consecutive points.
:::

## Predictor and corrector steps

Practical methods use the room better. A predictor step moves along the tangent of the path, the direction $x'(t) = - \varphi''(x)^{-1} c$ of @sec:pfol-path. It makes $t$ as large as it can while the decrement for the new $t$ stays below a larger bound, such as $1/2$. Then corrector steps, which are Newton steps for the new $f_t$ with $t$ fixed, bring the decrement back below $1/9$. On the program of the volume each predictor step multiplies $t$ by about $1.6$, and two correctors follow each one (@fig:pfol-predictor). The three Newton systems of a round then do the work of about eight short steps. The search for the new $t$ costs one more system for each value that it tries.

::: figure fig:pfol-predictor {fig=c17-pfol-predictor width=0.85}
Three rounds of predictor and corrector steps from $x(1)$ on the program of the volume. The long arrows follow the tangent of the path until the decrement for the new $t$ reaches $1/2$. The short arrows are the two Newton steps that follow each of them.
:::

The analysis of such methods is longer, and we leave it out. Methods with long steps, in which $t$ grows by a large factor and several damped Newton steps follow, are often faster still. The method of Mehrotra is a predictor and corrector method for the primal and dual problems together [@mehrotra1992], and many solvers for linear programs build on it. @sec:pfol-primal-dual describes that setting.

::: check chk:pfol-short-step
(a) For $\nu = 100$, compute the factor $1 + \gamma/(\beta + \sqrt{\nu})$. (b) Check that $\beta = 1/9$ and $\gamma = 5/36$ satisfy $((\beta + \gamma)/(1 - \beta - \gamma))^2 \le \beta$ with equality. (c) Why may the method not take $\gamma$ so large that $\beta + \gamma \ge 1$?
:::
