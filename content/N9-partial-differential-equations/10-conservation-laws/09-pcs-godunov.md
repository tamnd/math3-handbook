---
title: Godunov's scheme
---

How does one compute a solution with shocks for a general convex flux? We divide the line into cells $C_j = [jh, (j + 1)h]$ of length $h$, and the time into steps $\tau$. Let $U_j^k$ be an approximation of the mean of $u(\cdot, k\tau)$ over $C_j$. We start with the exact means of $g$. The balance @eq:pcs-balance on a cell says how the mean changes: by the flux through the two ends. So a scheme should have the form
$$ U_j^{k+1} = U_j^k - \frac\tau h \Big( F(U_j^k, U_{j+1}^k) - F(U_{j-1}^k, U_j^k) \Big) $$ {#eq:pcs-conservative}
with a function $F(a, b)$, the flux through the point between two cells with the values $a$ and $b$, where $F(a, a) = f(a)$. Such a scheme is called [conservative]{.idx}. What leaves one cell enters the next one.

This gives the right speed of shocks. Suppose that $U_j^k = u_-$ for all $j$ far to the left and $U_j^k = u_+$ far to the right. We add @eq:pcs-conservative over a long range of cells. All inner fluxes cancel, and the amount $h\sum_j U_j$ grows in one step by exactly $\tau(f(u_-) - f(u_+))$. A sharp front with the speed $s$ changes this amount by $\tau s(u_- - u_+)$. So in the mean the computed front has the speed @eq:pcs-speed, for every $h$.

A scheme that starts from the form $u_t + uu_x = 0$ fails. For $u \ge 0$ the upwind idea of @sec:pfo-upwind suggests
$$ U_j^{k+1} = U_j^k - \frac\tau h U_j^k \big( U_j^k - U_{j-1}^k \big) . $$ {#eq:pcs-wrong-scheme}
Take the data $1$ for $x < 0$ and $0$ for $x > 0$. Where $U_j^k = 0$, the new value is $0$, and where all values are $1$ nothing changes. So the jump never moves, for every $h$ and $\tau$. For the data $1.2$ and $0.4$ the front moves, but for $\tau = \frac h2$ it has the speed $0.692$ and not $0.8$, and smaller cells do not help. @fig:pcs-godunov shows this.

::: figure fig:pcs-godunov {fig=n9-pcs-godunov width=0.95}
Two schemes for Burgers' equation at the time $t = 2$ with $h = \frac{1}{20}$ and $\tau = \frac h2$. The line is the exact shock, the full dots are computed by Godunov's scheme and the open dots by @eq:pcs-wrong-scheme. (a) The data $1$ for $x < 0$ and $0$ for $x > 0$. (b) The data $1.2$ and $0.4$.
:::

## The flux from the Riemann problem

Which $F$ should we take? Godunov's idea is to solve the equation exactly for a short time [@godunov1959]. The function that is $U_j^k$ on each cell has a Riemann problem at each point between two cells. Its solution depends on $\frac xt$ only, so the value at the point is constant in time, and so is the flux. The **Godunov scheme** is @eq:pcs-conservative with
$$ F(a, b) = f(w) , \qquad w = \text{the value at } x = 0 \text{ of the solution with } u_- = a , \; u_+ = b . $$ {#eq:pcs-godunov-flux}
Let $f$ be strictly convex with $f'(u_*) = 0$, so $u_*$ is the minimum point. For $a > b$ the shock moves to the right if $f(a) > f(b)$ and to the left if $f(a) < f(b)$, so $f(w)$ is the larger one of $f(a)$ and $f(b)$. For $a < b$ the value $w$ is $a$, $u_*$ or $b$, if $u_* \le a$, $a \le u_* \le b$ or $b \le u_*$. In all cases
$$ F(a, b) = \max\Big( f(\max(a, u_*)) , \; f(\min(b, u_*)) \Big) . $$ {#eq:pcs-godunov-formula}
If $f' > 0$ everywhere, then $F(a, b) = f(a)$, and if $f' < 0$ everywhere, then $F(a, b) = f(b)$. These are the cases $u_* = -\infty$ and $u_* = \infty$, and the proof below contains them.

::: algorithm alg:pcs-godunov (One step of the Godunov scheme)
1. input: the values $U_j$, the ratio $\frac\tau h$, and $f$ with its minimum point $u_*$
2. for each point between two cells compute the flux $F(U_j, U_{j+1})$ by @eq:pcs-godunov-formula
3. replace each $U_j$ by $U_j - \frac\tau h (F(U_j, U_{j+1}) - F(U_{j-1}, U_j))$, with the old values on the right side
:::

```go file=examples/N9/conservation/conservation.go region=step
func (c Convex) Flux(a, b float64) float64 {
    return math.Max(c.F(math.Max(a, c.Low)), c.F(math.Min(b, c.Low)))
}

func (c Convex) Step(u []float64, mu float64) []float64 {
    n := len(u)
    v := make([]float64, n)
    left := c.Flux(u[0], u[0])
    for j := range v {
        right := c.Flux(u[j], u[min(j+1, n-1)])
        v[j] = u[j] - mu*(right-left)
        left = right
    }
    return v
}
```

::: proposition prop:pcs-godunov (Properties of the Godunov scheme) {lean="none: needs the monotonicity of the Godunov flux with the CFL condition and a total variation bound, a long computation not done here"}
Let $f$ be strictly convex, let $|U_j^0| \le B$ for all $j$, let $M$ be the number @eq:pcs-speed-bound, and let $\frac\tau h M \le 1$.

1. The scheme is monotone: if $V_j^0$ is a second set of data with $|V_j^0| \le B$ and $U_j^0 \le V_j^0$ for all $j$, then $U_j^k \le V_j^k$ for all $j$ and $k$. In particular all values stay between $\inf_j U_j^0$ and $\sup_j U_j^0$.
2. The [total variation]{.idx} $\sum_j |U_{j+1}^k - U_j^k|$ does not grow with $k$.
:::

::: proof
Let $\mu = \frac\tau h$. It is enough to treat one step.

Part 1. Since $f$ increases on $[u_*, \infty)$ and decreases on $(-\infty, u_*]$, formula @eq:pcs-godunov-formula shows that $F(a, b)$ is nondecreasing in $a$ and nonincreasing in $b$. So the new value $b - \mu(F(b, c) - F(a, b))$ does not decrease if $a$ or $c$ grows. Let $b$ grow from $b_1$ to $b_2$ on one side of $u_*$. If $b_1 \ge u_*$, then $F(a, b)$ stays constant, and $F(b, c)$ grows by at most $M(b_2 - b_1)$. If $b_2 \le u_*$, then $F(b, c)$ stays constant, and $F(a, b)$ falls by at most $M(b_2 - b_1)$. In both cases the new value does not decrease, because $\mu M \le 1$. If $b$ passes $u_*$, we use both steps. This proves the first claim. Constant values do not change in a step, and a comparison with the constants $\inf U_j^0$ and $\sup U_j^0$ gives the second one.

Part 2. For $a \ne b$ let $p(a, b) = \frac{f(a) - F(a, b)}{b - a}$ and $q(a, b) = \frac{f(b) - F(a, b)}{b - a}$, and $p = q = 0$ for $a = b$. Since $F(a, a) = f(a)$ and $F(b, b) = f(b)$, part 1 gives $p, q \ge 0$. We have $p + q \le M$: if $F(a, b)$ is one of $f(a)$, $f(b)$, then $p + q = \frac{|f(b) - f(a)|}{|b - a|}$. Otherwise $a < u_* < b$ and $F(a, b) = f(u_*)$, and then $(b - a)(p + q) = (f(a) - f(u_*)) + (f(b) - f(u_*)) \le M(b - a)$.

Let $d_j = U_{j+1} - U_j$, $p_j = p(U_j, U_{j+1})$ and $q_j = q(U_j, U_{j+1})$. We insert $f(U_j)$ between the two fluxes, and the new value is $U_j + \mu p_jd_j - \mu q_{j-1}d_{j-1}$. The new differences are
$$ d_j' = \big( 1 - \mu(p_j + q_j) \big) d_j + \mu p_{j+1}d_{j+1} + \mu q_{j-1}d_{j-1} . $$
All coefficients are $\ge 0$. We take absolute values and add over $j$. In the sum $|d_j|$ has the coefficient $1 - \mu(p_j + q_j) + \mu p_j + \mu q_j = 1$. So $\sum |d_j'| \le \sum |d_j|$.
:::

The condition $\frac\tau h M \le 1$ is the one of Chapter 2, with the largest speed $M$ in place of $b$. In one step a wave crosses at most one cell.

The scheme also contracts the distance $h\sum_j |U_j - V_j|$, like the solutions in @thm:pcs-kruzkov (@exr:pcs-l1-scheme). For the data $1$ on $[0, 1]$ at the time $t = 4$ the program puts the shock within two cells of $2\sqrt2$. The error in the mean falls a little more slowly than $h$ (@exr:pcs-order). Convergence proofs for such schemes are in [@leveque2002].

Godunov made his scheme for the equations of a gas, a system of conservation laws for the density, the momentum and the energy. There shocks and fans exist too, but no comparison of solutions, and the theory is different. It is the subject of N22.

::: check chk:pcs-godunov
1. Compute one step of the Godunov scheme for Burgers' equation with $\frac\tau h = \frac12$ and the values $\dots, 1, 1, 0, 0, \dots$
2. What is $F(-1, 1)$ for $f(u) = \frac12 u^2$? And $F(1, -1)$?
3. Which part of @prop:pcs-godunov excludes the swings that @fig:pfo-upwind shows for the centered scheme?
:::
