---
title: Choosing the step
---

@thm:dep-global-error says how the error falls with the step, but its constants $C$ and $\Lambda$ are not known in practice, and the bound is often far too large. A program needs another way to choose the step. It estimates the local error of each step from the computed values, and it makes the step small where the solution changes fast and long where it changes slowly. This section builds such a solver from a pair of Runge-Kutta methods.

## Two steps against one

The first idea compares two computations of the same step. Let a method of order $p$ have the local error $\boldsymbol{\tau} \approx \mathbf{C} h^{p+1}$, where $\mathbf{C}$ depends on the point but changes little over a step. One step of size $2h$ from $\mathbf{y}_k$ gives a value $\mathbf{u}$ with the error about $\mathbf{C} (2h)^{p+1}$. Two steps of size $h$ give a value $\mathbf{w}$ with the error about $2\mathbf{C} h^{p+1}$, the sum of two local errors. The difference is
$$ \mathbf{u} - \mathbf{w} \approx \mathbf{C} h^{p+1} \big( 2^{p+1} - 2 \big) , \qquad \text{so} \qquad \text{error of } \mathbf{w} \approx \frac{\mathbf{u} - \mathbf{w}}{2^p - 1} . $$
The two computations give an estimate of the error at the cost of one extra step. The estimate is not a bound. It rests on the assumption that the term $\mathbf{C} h^{p+1}$ dominates, which holds for small $h$ and a smooth solution.

## Embedded pairs

A cheaper estimate uses two methods that share their slopes. Let the slopes $\mathbf{s}_1, \dots, \mathbf{s}_s$ be as in @sec:dep-one-step, and let two rows of weights $b_i$ and $\hat b_i$ give two methods
$$ \mathbf{z} = \mathbf{y}_k + h \sum_i b_i \mathbf{s}_i \quad (\text{order } p + 1) , \qquad \hat{\mathbf{z}} = \mathbf{y}_k + h \sum_i \hat b_i \mathbf{s}_i \quad (\text{order } p) . $$
The local error of $\hat{\mathbf{z}}$ is of the size $h^{p+1}$, and that of $\mathbf{z}$ of the size $h^{p+2}$. So $\mathbf{z} - \hat{\mathbf{z}}$ estimates the local error of $\hat{\mathbf{z}}$, and the estimate costs no extra evaluation of $\mathbf{f}$. Such a pair of methods is called an embedded pair.

Dormand and Prince found a pair of the orders $5$ and $4$ with seven slopes [@dormand1980]. Its last slope is $\mathbf{f}$ at the new point, so it is the first slope of the next step, and a step costs six evaluations. The solver below continues with the value $\mathbf{z}$ of order $5$, although the estimate belongs to the method of order $4$. In practice this works well, and the estimate is then cautious.

## The solver

The solver keeps a tolerance $\mathrm{tol}$, such as $10^{-6}$, and accepts a step when the estimate is at most $\mathrm{tol}$. We measure the estimate in a mixed form,
$$ \mathrm{est} = \max_i \frac{|z_i - \hat z_i|}{1 + |y_i|} , $$ {#eq:dep-est}
which is an absolute error for small coordinates and a relative error for large ones. If a step is accepted, the solver moves on. If not, it tries again from the same point with a smaller step. In both cases it chooses the next step from the estimate. Since $\mathrm{est} \approx c h^5$, the step $h (\mathrm{tol}/\mathrm{est})^{1/5}$ would give $\mathrm{est} = \mathrm{tol}$. A safety factor $0.9$ and limits on the change keep the steps from swinging.

::: definition def:dep-adaptive (Adaptive step size)
A solver uses an **adaptive step size** when it chooses the size of each step from an estimate of the error of the step, so that the estimate stays below a given tolerance.
:::

::: algorithm alg:dep-adaptive (A solver with adaptive steps)
1. input: the field $\mathbf{f}$, the interval $[t_0, T]$, the value $\mathbf{y}_0$, the tolerance $\mathrm{tol}$ and a first step $h$
2. set $t = t_0$ and $\mathbf{y} = \mathbf{y}_0$
3. while $t < T$:
4. $\quad$ if $t + h \ge T$, set $h = T - t$
5. $\quad$ compute $\mathbf{z}$, $\hat{\mathbf{z}}$ by the pair and $\mathrm{est}$ by @eq:dep-est
6. $\quad$ if $\mathrm{est} \le \mathrm{tol}$, set $t = t + h$ and $\mathbf{y} = \mathbf{z}$, and record $(t, \mathbf{y})$
7. $\quad$ set $h = h \cdot \min\big(5, \max\big(0.2, \, 0.9 (\mathrm{tol}/\mathrm{est})^{1/5}\big)\big)$
8. return the recorded points
:::

The step of the pair is the function `DP54` of the package `rk`, in `examples/N4/rk/adaptive.go`. It computes the seven slopes from the coefficients of Dormand and Prince, the two weighted sums and the estimate, and for clarity it does not reuse the last slope. The solver `Adaptive` is the loop of @alg:dep-adaptive. It also counts the rejected steps, and it ends exactly at $T$.

```go file=examples/N4/rk/adaptive.go region=adaptive
t, y, h := t0, append([]float64(nil), y0...), h0
ts, ys := []float64{t}, [][]float64{y}
rejected := 0
for t < t1 {
    last := t+h >= t1
    if last {
        h = t1 - t
    }
    z, est := DP54(f, t, y, h)
    if est <= tol {
        t, y = t+h, z
        if last {
            t = t1
        }
        ts, ys = append(ts, t), append(ys, y)
    } else {
        rejected++
    }
    fac := 0.9 * math.Pow(est/tol, -0.2)
    h *= math.Min(5, math.Max(0.2, fac))
}
return ts, ys, rejected
```

The solver controls the local errors, not the global error. Its user asks for a tolerance and hopes that the global error is of a similar size. For the spring $x' = v$, $v' = -x$ over five turns, from $(1, 0)$ to the time $10\pi$ with the first step $0.1$, the program gives these numbers.

| tolerance | steps | rejected | error at $10\pi$ |
| --- | --- | --- | --- |
| $10^{-3}$ | 33 | 0 | $1.2 \cdot 10^{-2}$ |
| $10^{-4}$ | 52 | 9 | $9.7 \cdot 10^{-4}$ |
| $10^{-6}$ | 124 | 0 | $1.0 \cdot 10^{-5}$ |
| $10^{-8}$ | 309 | 0 | $1.0 \cdot 10^{-7}$ |
| $10^{-10}$ | 775 | 1 | $1.0 \cdot 10^{-9}$ |

The global error is about $10$ times the tolerance in each row, so the tolerance controls it well here. The number of steps grows like $\mathrm{tol}^{-1/5}$: from $10^{-6}$ to $10^{-8}$ it grows by the factor $309/124 \approx 2.5$, and $100^{1/5} \approx 2.5$. A solution that grows the errors, as in @sec:dep-sensitive, breaks the link between the tolerance and the global error.

## Where the steps go

On the spring the solution is equally smooth everywhere, and the steps are nearly equal. The solver earns its cost on solutions with fast and slow parts. @fig:dep-adaptive shows a body in the field of a sun at the origin, with the equations
$$ \mathbf{x}'' = -\frac{\mathbf{x}}{\lVert \mathbf{x} \rVert^3} $$
in the plane. With the start $(-1.8, 0)$ and the velocity $(0, -\tfrac13)$ the orbit is an ellipse of eccentricity $0.8$ with the period $2\pi$. Far from the sun the body moves slowly, and near the sun, at the distance $0.2$, it turns fast. With the tolerance $10^{-6}$ the solver takes $46$ steps over one period. The steps range from $0.49$ far from the sun to $0.015$ at the time $\pi$, near the sun. All $16$ rejected steps come on the way in, between the times $1.5$ and $3.1$, where each step must be shorter than the last. After one period the error is below $10^{-4}$. Equal steps short enough for the turn near the sun would need $2\pi/0.015 \approx 420$ steps.

::: figure fig:dep-adaptive {fig=n4-dep-adaptive width=0.85}
An adaptive solver on an orbit with a sharp turn. The orbit of $\mathbf{x}'' = -\mathbf{x}/\lVert \mathbf{x} \rVert^3$ from $(-1.8, 0)$ with the velocity $(0, -\tfrac13)$, an ellipse of eccentricity $0.8$, solved with the tolerance $10^{-6}$. The dots are the accepted points, which crowd together near the sun at the origin. The step sizes against the time, on a logarithmic scale, fall from about $0.5$ to $0.015$ at the time $\pi$ and rise again.
:::

## When the steps stay small

Small steps do not always mean that the solution changes fast. Consider
$$ y' = -50 \big( y - \cos t \big) , \qquad y(0) = 0 , $$ {#eq:dep-stiff}
on $[0, 1]$. Each solution approaches the slow curve $y \approx \cos t$ within a time of about $0.1$, and after that it follows the curve, which changes slowly. With the tolerance $10^{-6}$ the solver starts with steps of about $0.004$ for the fast approach and later takes steps up to $0.025$. It needs $53$ steps.

With the tolerance $10^{-3}$ the steps on $[0.5, 1]$ should be long, since the solution is close to $\cos t$ there. But the solver takes steps of about $0.057$ on average there, and never more than $0.071$. The reason is the linear part $-50y$. For $y' = \lambda y$ one step of the order $5$ method multiplies $y$ by a polynomial $R(h\lambda)$. For real $h\lambda < 0$, $|R(h\lambda)| \le 1$ only as long as $h\lambda \ge -3.3$. A longer step makes errors grow from step to step, the estimate then grows, and the solver cuts the step. So the step stays near $3.3/50 \approx 0.066$, whatever the tolerance. An equation of this kind, where stability and not accuracy limits the step, is called stiff. Volume C1 treats such equations and the implicit methods that solve them.

::: check chk:dep-step-control
1. One step of size $2h$ and two steps of size $h$ of Heun's method differ by $3 \cdot 10^{-6}$. Estimate the error of the two steps.
2. A step of the solver had the estimate $\mathrm{est} = 32\, \mathrm{tol}$. Is it accepted, and what step does the solver try next?
3. Why does the solver of this section take short steps on $[0.5, 1]$ for @eq:dep-stiff?
:::
