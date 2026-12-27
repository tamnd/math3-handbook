---
title: Fixed point iteration
---

The equation $x^3 + x - 1 = 0$ has one real root $p \approx 0.6823$. Written as $x(1 + x^2) = 1$, the equation says that the root is a fixed point of $g(x) = 1/(1 + x^2)$ in the sense of @def:int-fixed-point. The simplest method for $x = g(x)$ feeds each output back in: $x_{n+1} = g(x_n)$. From $x_0 = 0$ this gives the table below.

| $n$ | $x_n$ | $x_n - p$ |
| --- | --- | --- |
| 0 | $0$ | $-6.8 \cdot 10^{-1}$ |
| 1 | $1$ | $3.2 \cdot 10^{-1}$ |
| 4 | $0.6097560976$ | $-7.3 \cdot 10^{-2}$ |
| 10 | $0.6775383809$ | $-4.8 \cdot 10^{-3}$ |
| 30 | $0.6823272534$ | $-5.5 \cdot 10^{-7}$ |

The errors change sign, and each error is about $0.64$ times the one before. The same root is a fixed point of $h(x) = 1 - x^3$, but the iteration of $h$ from $x_0 = 0.5$ gives $0.875$, $0.330$, $0.964$, $0.104$, and after eight steps it alternates between $0$ and $1$. The difference is the slope near $p$: $g'(p) \approx -0.635$, and $h'(p) = -3p^2 \approx -1.397$.

The cobweb diagram of @fig:num-cobweb shows why. From the point $(x_n, x_n)$ on the diagonal, go vertically to the graph at $(x_n, g(x_n))$, then horizontally back to the diagonal at $(x_{n+1}, x_{n+1})$. If the graph is less steep than the diagonal near the fixed point, the path closes in on it; if it is steeper, the path moves away.

::: figure fig:num-cobweb {fig=n1-cobweb width=0.85}
Cobweb diagrams. (a) The map $g(x) = 1/(1 + x^2)$ from $x_0 = 0$: the slope of $g$ near the fixed point $p$ lies between $-1$ and $0$, and the path spirals in. (b) The map $g(x) = (x^2 + 2)/3$ has the fixed points 1 and 2, with $g'(1) = 2/3$ and $g'(2) = 4/3$. From $1.7$ the path is a staircase down to 1; from $2.1$ it climbs away from 2.
:::

::: definition def:contraction (Contraction)
Let $I$ be an interval. A function $g : I \to I$ is a **contraction** if there is a constant $L$ with $0 \le L < 1$ and
$$ \lvert g(x) - g(y) \rvert \le L \lvert x - y \rvert \qquad \text{for all } x, y \in I . $$ {#eq:num-contraction}
The number $L$ is a contraction constant of $g$.
:::

::: lean def:contraction
:::

Both conditions matter. The map $x + 1/x$ on $[1, \infty)$ shrinks all distances, but by factors that tend to 1, and it has no fixed point.

::: example ex:num-contraction (A contraction)
Take $g(x) = 1/(1 + x^2)$ on $I = [\tfrac12, 1]$. It decreases from $g(\tfrac12) = 0.8$ to $g(1) = 0.5$, so $g(I) \subseteq I$. The largest value of $\lvert g'(x) \rvert = 2x/(1 + x^2)^2$ on $I$ is $3\sqrt 3/8 \approx 0.6495$, at $x = 1/\sqrt 3$. By @prop:num-derivative-contraction below, $g$ is a contraction on $I$ with $L = 0.65$.
:::

::: theorem thm:contraction-fixed-point (Contraction mapping theorem on an interval)
Let $I$ be a closed interval and $g : I \to I$ a contraction with the constant $L$. Then:

1. $g$ has exactly one fixed point $p$ in $I$;
2. for each $x_0 \in I$ the sequence $x_{n+1} = g(x_n)$ converges to $p$;
3. the a priori bound $\lvert x_n - p \rvert \le \dfrac{L^n}{1 - L} \lvert x_1 - x_0 \rvert$ holds for all $n$;
4. the a posteriori bound $\lvert x_n - p \rvert \le \dfrac{L}{1 - L} \lvert x_n - x_{n-1} \rvert$ holds for all $n \ge 1$.
:::

::: proof
For $n \ge 1$, @eq:num-contraction gives $\lvert x_{n+1} - x_n \rvert = \lvert g(x_n) - g(x_{n-1}) \rvert \le L \lvert x_n - x_{n-1} \rvert$, and by induction $\lvert x_{n+1} - x_n \rvert \le L^n \lvert x_1 - x_0 \rvert$. By @prop:cpl-geometric-steps with $C = \lvert x_1 - x_0 \rvert$ and $r = L$, the sequence has a limit $p$, and $\lvert x_n - p \rvert \le L^n \lvert x_1 - x_0 \rvert / (1 - L)$. This is part 3.

The interval $I$ is closed, so its end points bound all $x_n$, and @prop:limit-preserves-le gives $p \in I$. A contraction is continuous: given $\varepsilon > 0$, take $\delta = \varepsilon$. So @cor:cont-sequential gives $g(x_n) \to g(p)$. But $g(x_n) = x_{n+1} \to p$, and a limit is unique, so $g(p) = p$. This gives part 2 and the existence in part 1. If $q \in I$ is a second fixed point, then $\lvert p - q \rvert = \lvert g(p) - g(q) \rvert \le L \lvert p - q \rvert$, and $L < 1$ forces $p = q$.

For part 4, $\lvert x_n - p \rvert = \lvert g(x_{n-1}) - g(p) \rvert \le L \lvert x_{n-1} - p \rvert \le L \lvert x_{n-1} - x_n \rvert + L \lvert x_n - p \rvert$. Move the last term to the left side and divide by $1 - L$.
:::

::: lean thm:contraction-fixed-point
:::

The a priori bound tells us before the computation how many steps are enough. The a posteriori bound uses the last step, so it is a stopping rule. For $g(x) = 1/(1 + x^2)$ on $[\tfrac12, 1]$ from $x_0 = \tfrac12$ we have $\lvert x_1 - x_0 \rvert = 0.3$, and the a priori bound with $L = 0.65$ is below $10^{-6}$ for $n \ge 32$. The a posteriori bound falls below $10^{-6}$ at $n = 31$, and the true error is below $10^{-6}$ from $n = 27$ on.

The constant $L$ can come from the mean value theorem.

::: proposition prop:num-derivative-contraction (A derivative bound gives a contraction)
Let $g$ be continuous on an interval $I$ and differentiable at the interior points of $I$, with $\lvert g'(x) \rvert \le L$ there. Then $\lvert g(x) - g(y) \rvert \le L \lvert x - y \rvert$ for all $x, y \in I$. If also $L < 1$ and $g(I) \subseteq I$, then $g$ is a contraction on $I$.
:::

::: proof
For $x < y$ in $I$, @thm:mean-value gives a $\xi \in (x, y)$ with $g(y) - g(x) = g'(\xi)(y - x)$, so $\lvert g(y) - g(x) \rvert \le L (y - x)$.
:::

::: lean prop:num-derivative-contraction
:::

Near a fixed point, the slope at the fixed point is enough.

::: corollary cor:num-local-fixed-point (Attracting fixed points)
Let $g$ be differentiable on an open interval around a fixed point $p$, with $g'$ continuous at $p$ and $\lvert g'(p) \rvert < 1$. Then there is an $r > 0$ such that for every $x_0 \in [p - r, p + r]$ the iteration $x_{n+1} = g(x_n)$ stays in this interval and converges to $p$. If $g'(p) \ne 0$, the convergence is linear and $(x_{n+1} - p)/(x_n - p) \to g'(p)$ whenever $x_n \ne p$ for all $n$.
:::

::: proof
Put $L = (1 + \lvert g'(p) \rvert)/2 < 1$. By continuity of $g'$ at $p$ there is an $r > 0$ with $\lvert g'(x) \rvert \le L$ for $\lvert x - p \rvert \le r$. On $I = [p - r, p + r]$, @prop:num-derivative-contraction gives $\lvert g(x) - p \rvert = \lvert g(x) - g(p) \rvert \le L \lvert x - p \rvert \le r$, so $g(I) \subseteq I$, and $g$ is a contraction on $I$. @thm:contraction-fixed-point gives the convergence. For the ratio, the mean value theorem gives $x_{n+1} - p = g(x_n) - g(p) = g'(\xi_n)(x_n - p)$ with $\xi_n$ between $x_n$ and $p$. Since $\xi_n \to p$, continuity of $g'$ gives $g'(\xi_n) \to g'(p)$.
:::

::: lean cor:num-local-fixed-point
:::

In the table the error ratios tend to $g'(p) \approx -0.635$. If $\lvert g'(p) \rvert > 1$, the mean value theorem gives $\lvert x_{n+1} - p \rvert > \lvert x_n - p \rvert$ for $x_n \ne p$ near $p$, and $p$ repels the iterates. This is the case of $h(x) = 1 - x^3$, and of the fixed point 2 in @fig:num-cobweb.

::: algorithm alg:fixed-point (Fixed point iteration)
1. given $g$, a contraction constant $L$ of $g$ on a closed interval $I$, a start $x \in I$, a tolerance $\tau > 0$ and a step limit $N$
2. for $n = 1, 2, \ldots, N$
3. | set $y = g(x)$ and $B = L \lvert y - x \rvert / (1 - L)$
4. | set $x = y$
5. | if $B \le \tau$ then return $x$ and $B$
6. report that the limit $N$ was reached
:::

::: lean alg:fixed-point
:::

By part 4 of @thm:contraction-fixed-point, the returned $x$ is within $B \le \tau$ of the fixed point, up to rounding. In the Go version the caller promises the hypotheses on $g$ and $L$.

```go file=examples/N1/fixedpoint/fixedpoint.go region=iterate
x = x0
for n = 1; n <= maxSteps; n++ {
    next := g(x)
    bound = L / (1 - L) * math.Abs(next-x) // |next - p| <= bound
    x = next
    if bound <= tol {
        return x, bound, n, nil
    }
}
```

For $g(x) = 1/(1 + x^2)$, $L = 0.65$, $x_0 = 1$ and the tolerance $10^{-6}$, the example test prints this result and the a priori count.

```text
x = 0.6823279450 after 32 steps, |x - p| <= 6.7e-07
a priori steps: 33
```

The true error is $1.4 \cdot 10^{-7}$.

::: pitfall pit:num-fixed-point-form (The form of the equation matters)
One equation has many fixed point forms: for $x^3 + x - 1 = 0$ the form $x = 1/(1 + x^2)$ works and $x = 1 - x^3$ fails. Before iterating, find an interval that $g$ maps into itself and bound $\lvert g' \rvert$ on it. With $L$ close to 1, small steps do not mean a small error: the factor $L/(1 - L)$ in the a posteriori bound is large.
:::

::: check chk:num-fixed-point
1. Show that $g(x) = \cos x$ maps $[0, 1]$ into itself and is a contraction there. Give a constant $L$.
2. For a contraction with $L = 0.9$ and $\lvert x_1 - x_0 \rvert = 1$, how many steps does the a priori bound ask for to reach $10^{-6}$?
3. Find the fixed points of $g(x) = x^2$. Which of them attracts the iteration, and which repels it?
:::
