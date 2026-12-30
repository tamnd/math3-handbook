---
title: Separate generations
---

Many insects and fish breed once a year, and the adults die before the young grow up. Then the natural record is a sequence: $x_n$ is the size of generation $n$, and $x_{n+1} = F(x_n)$ for a map $F$. Does a falling per capita growth rate still give a stable size, as it does for @thm:popu-carrying-capacity?

## Two maps

::: definition def:popu-maps (Beverton-Holt and Ricker maps) {lean="none: definitions of two maps, with no statement to check"}
Let $R > 0$, $M > 0$ and $r > 0$. The **Beverton-Holt map** is
$$ B(x) = \frac{R x}{1 + x/M} , $$ {#eq:popu-beverton-holt}
and the **Ricker map** is
$$ f(x) = x \, e^{r(1 - x)} . $$ {#eq:popu-ricker}
:::

In both maps the number of young per adult falls as the number of adults rises. In the Beverton-Holt map it falls to $0$ slowly, as $RM/x$, so a larger generation always has more young. In the Ricker map it falls to $0$ exponentially, so a large generation has few young. Ricker studied the relation between a stock of fish and the number of young that it produces [@ricker1954]. The Ricker map has its capacity scaled to $1$; the map $x e^{r(1 - x/K)}$ becomes @eq:popu-ricker for $x/K$.

::: proposition prop:popu-beverton-holt (The Beverton-Holt map is tame) {lean="none: the proof is a linear recurrence for 1/x; Mathlib has geometric sequences, but not this map"}
Let $x_0 > 0$ and $x_{n+1} = B(x_n)$. If $R > 1$, then $x_n$ tends monotonically to $M(R - 1)$. If $R \le 1$, then $x_n \to 0$.
:::

::: proof
All $x_n$ are positive. Put $u_n = 1/x_n$. Then
$$ u_{n+1} = \frac{1 + x_n/M}{R x_n} = \frac{u_n}{R} + \frac{1}{RM} . $$
If $R > 1$, this affine recurrence has the fixed point $u^* = 1/(M(R - 1))$, and $u_n - u^* = R^{-n} (u_0 - u^*)$. So $u_n$ tends monotonically to $u^*$, and $x_n$ tends monotonically to $1/u^* = M(R - 1)$. If $R = 1$, then $u_n = u_0 + n/M \to \infty$. If $R < 1$, then $u_{n+1} \ge u_n/R$, so $u_n \ge R^{-n} u_0 \to \infty$. In both cases $x_n \to 0$.
:::

::: example ex:popu-beverton-holt (Four years of a Beverton-Holt population)
Take $R = 2$, $M = 100$ and $x_0 = 10$. Then $x_1 = 20/1.1 = 18.18$, $x_2 = 30.77$, $x_3 = 47.06$ and $x_4 = 64.00$. The limit is $M(R - 1) = 100$, and the distance of $1/x_n$ to $1/100$ halves each year.
:::

## The Ricker map up to r = 2

The fixed point $1$ of the Ricker map has $f'(1) = 1 - r$. For $0 < r < 2$ this lies in $(-1, 1)$, so $1$ is an [[attracting-fixed-point|attracting fixed point]]. That is a local fact. The theorem below says that every positive orbit tends to $1$, also at the border value $r = 2$, where $f'(1) = -1$ and the local test says nothing. The proof traps the orbit between the lines $y = x$ and $y = 2 - x$ (@fig:popu-ricker).

::: lemma lem:popu-ricker-wedge (The wedge) {lean="none: Mathlib has the series of the proof as Real.hasSum_log_sub_log_of_abs_lt_one, but not the lemma; its case r = 2 for x < 1 is the Lean exercise @exr:popu-lean"}
Let $0 < r \le 2$. Then $x < f(x) < 2 - x$ for $0 < x < 1$, and $2 - x < f(x) < x$ for $1 < x < 2$.
:::

::: proof
For $x \ne 1$, $f(x) > x$ exactly when $x < 1$, since $e^{r(1 - x)} > 1$ exactly then. For the other bound, put $y = \lvert 1 - x \rvert \in (0, 1)$. The power series of the logarithm gives
$$ \ln \frac{1 + y}{1 - y} = 2 \Big( y + \frac{y^3}{3} + \frac{y^5}{5} + \cdots \Big) > 2y \ge r y . $$ {#eq:popu-artanh}
If $x = 1 - y < 1$, then $f(x) < 2 - x$ means $(1 - y) e^{ry} < 1 + y$, that is, $ry < \ln((1 + y)/(1 - y))$, which is @eq:popu-artanh. If $x = 1 + y > 1$, then $f(x) > 2 - x$ means $(1 + y) e^{-ry} > 1 - y$, that is, $ry < \ln((1 + y)/(1 - y))$ again.
:::

::: theorem thm:popu-ricker (Global stability of the Ricker map) {lean="none: Mathlib has the tools for the lemma and for limits of sequences, but not this theorem"}
Let $0 < r \le 2$. For every $x_0 > 0$ the orbit $x_{n+1} = f(x_n)$ of the Ricker map tends to $1$.
:::

::: proof
All $x_n$ are positive. First, some $x_N$ lies in $(0, 2)$. Otherwise $x_n \ge 2$ for all $n$, and since $f(x) < x$ for $x > 1$, the orbit decreases to a limit $L \ge 2$. By continuity $f(L) = L$, but the only positive fixed point of $f$ is $1$. This is false.

Put $V(x) = \lvert x - 1 \rvert$. By @lem:popu-ricker-wedge, $f$ maps $(0, 2)$ into $(0, 2)$, and $V(f(x)) < V(x)$ for $x \in (0, 2)$, $x \ne 1$. If some $x_n = 1$, the orbit stays at $1$. Otherwise the numbers $V(x_n)$ for $n \ge N$ decrease, so they have a limit $v \ge 0$, and with $d = V(x_N) < 1$ all $x_n$ for $n \ge N$ lie in the compact interval $[1 - d, 1 + d] \subset (0, 2)$. Take a subsequence $x_{n_k} \to p$ in this interval. Then $V(p) = v$, and $x_{n_k + 1} = f(x_{n_k}) \to f(p)$ by continuity, so $V(f(p)) = v$ too. If $p \ne 1$, then $V(f(p)) < V(p)$, which is false. So $p = 1$, $v = 0$, and $x_n \to 1$.
:::

The function $V$ in this proof is a discrete [[lyapunov-function|Lyapunov function]]: it falls along every orbit in $(0, 2)$, and the compactness argument turns a falling $V$ into convergence. The same argument proves @prop:popu-beverton-holt with $V(x) = \lvert 1/x - 1/(M(R-1)) \rvert$.

::: figure fig:popu-ricker {fig=c23-popu-ricker width=0.6}
The Ricker map for $r = 1.5$ and $r = 2$, with the diagonal $y = x$ and the line $y = 2 - x$ (dashed). Both graphs stay in the wedge between the two lines, as @lem:popu-ricker-wedge says; the graph for $r = 2$ touches the dashed line at $(1, 1)$. The cobweb follows the orbit of $0.2$ for $r = 1.5$.
:::

::: example ex:popu-ricker (Three growth rates)
For $r = 1.5$ the orbit of $0.2$ is $0.664$, $1.099$, $0.947$, $1.025$, $0.987$, and so on, with $x_{10} = 1.0004$. The error shrinks by about the factor $\lvert f'(1) \rvert = 0.5$ per step.

For $r = 2$ the orbit of $0.5$ starts with $1.359$, $0.663$, $1.301$, $0.713$, and $x_{10} = 0.7825$. The orbit still tends to $1$, as the theorem says, but slowly: $\lvert x_{100} - 1 \rvert = 0.083$ and $\lvert x_{1000} - 1 \rvert = 0.027$. With multiplier $-1$ the error falls like a power of $n$, not geometrically.

For $r = 2.3$ the fixed point repels, since $f'(1) = -1.3$. A $2$-cycle $\{p, q\}$ has $q = p e^{r(1-p)}$ and $p = q e^{r(1-q)}$. Multiplying the two gives $e^{r(2 - p - q)} = 1$, so $p + q = 2$. With $p = 1 - y$, the condition becomes $\ln((1 + y)/(1 - y)) = ry$, which has the root $y = 0.5922$. So the cycle is $\{0.4078, 1.5922\}$, with the multiplier $f'(p) f'(q) = -0.165$, and it attracts.
:::

The cycle at $r = 2.3$ is born at $r = 2$ by a [[flip-bifurcation|flip bifurcation]]. Put $x = 1 + \xi$ and $r = 2 + \mu$. At $\mu = 0$,
$$ (1 + \xi) e^{-2\xi} - 1 = -\xi + 0 \cdot \xi^2 + \frac23 \xi^3 + O(\xi^4) , $$
so in @eq:bif-flip-coefficient $f_{xx} = 0$, $f_{xxx} = 4$ and $c = 2/3 > 0$. The multiplier $\lambda(\mu) = -1 - \mu$ has $\lambda'(0) = -1$. By @thm:bif-flip, for small $\mu > 0$ there is exactly one $2$-cycle near $1$, with $\xi^2 \approx 3\mu/2$ and multiplier $1 - 4\mu(1 + o(1))$, and it attracts. At $\mu = 0.3$ these predictions give $\lvert \xi \rvert \approx 0.67$ and the multiplier $-0.2$, against the true $0.592$ and $-0.165$.

::: pitfall pit:popu-ricker-local (A local test at the border)
At $r = 2$ the multiplier at $1$ is $-1$, and the test by $\lvert f'(1) \rvert < 1$ fails. One might conclude that the fixed point is unstable, or that nothing can be said. Both are wrong: @thm:popu-ricker covers $r = 2$. Conversely, for $r$ slightly above $2$, the multiplier is close to $-1$, yet the fixed point repels, and the orbits near it move out towards the $2$-cycle.
:::

::: check chk:popu-generations
1. Find the limit of the Beverton-Holt map with $R = 3$ and $M = 50$, and say whether the orbit of $x_0 = 200$ increases or decreases.
2. Compute $f(0.5)$ and $f(1.5)$ for the Ricker map with $r = 2$, and check that both lie in the wedge of @lem:popu-ricker-wedge.
3. For which $r$ is the fixed point $1$ of the Ricker map attracting by the test $\lvert f'(1) \rvert < 1$?
:::
