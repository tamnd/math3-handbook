---
title: Error estimation and step size control
---

A fixed step is a poor choice when the solution changes its speed. A satellite near a planet moves fast and turns sharply, and far away it drifts slowly. A step small enough for the fast part wastes work on the slow part. A good program chooses the step as it goes, so that each step makes an error close to a tolerance that the user gives. For this it needs an estimate of the local error that costs little.

## Two estimates

The first way repeats a step. From $(t_n, y_n)$ make one step of size $h$, with the result $y_h$, and two steps of size $h/2$, with the result $w$. If the local error of a method of order $p$ is $C h^{p + 1}$ with a smooth $C$, then
$$ y(t_n + h) - w \approx \frac{w - y_h}{2^{p} - 1} . $$ {#eq:osm-half-steps}
@exr:osm-half-steps derives this. The estimate is reliable, but it costs a second computation of the step.

The second way uses two Runge-Kutta methods that share their stages. An **embedded pair** is a pair of explicit Runge-Kutta methods with the same $c$ and $A$, and two weight vectors $b$ and $\hat b$, of the orders $p$ and $q = p - 1$. The two results
$$ y_{n + 1} = y_n + h \sum_i b_i k_i , \qquad \hat y_{n + 1} = y_n + h \sum_i \hat b_i k_i $$
cost the same slopes, and their difference $h \sum_i (b_i - \hat b_i) k_i$ costs no new evaluation of $f$.

::: theorem thm:osm-embedded-estimate (The error estimate of an embedded pair)
Let $y_{n + 1}$ and $\hat y_{n + 1}$ come from methods of the orders $p$ and $q < p$, both started from $y_n = y(t_n)$, and let $\hat\tau_{n + 1} = y(t_{n + 1}) - \hat y_{n + 1}$ be the local error of the method of order $q$. Then
$$ y_{n + 1} - \hat y_{n + 1} = \hat\tau_{n + 1} + O(h^{p + 1}) . $$
:::

::: proof
The difference is $(y(t_{n + 1}) - \hat y_{n + 1}) - (y(t_{n + 1}) - y_{n + 1}) = \hat\tau_{n + 1} - \tau_{n + 1}$, and $\tau_{n + 1} = O(h^{p + 1})$ by the order of the first method.
:::

So the difference estimates the error of the lower order result, which is of size $h^{q + 1}$. Programs nevertheless continue with the higher order result $y_{n + 1}$, whose error is smaller still. This is called [local extrapolation]{.idx}. The estimate is then pessimistic for small $h$, which is on the safe side.

## The Dormand-Prince pair

The pair of J. R. Dormand and P. J. Prince [@dormand1980] has 7 stages, the order $p = 5$ for $b$ and the order $q = 4$ for $\hat b$:
$$ \begin{array}{c|ccccccc} 0 & & & & & & & \\ \frac{1}{5} & \frac{1}{5} & & & & & & \\ \frac{3}{10} & \frac{3}{40} & \frac{9}{40} & & & & & \\ \frac{4}{5} & \frac{44}{45} & -\frac{56}{15} & \frac{32}{9} & & & & \\ \frac{8}{9} & \frac{19372}{6561} & -\frac{25360}{2187} & \frac{64448}{6561} & -\frac{212}{729} & & & \\ 1 & \frac{9017}{3168} & -\frac{355}{33} & \frac{46732}{5247} & \frac{49}{176} & -\frac{5103}{18656} & & \\ 1 & \frac{35}{384} & 0 & \frac{500}{1113} & \frac{125}{192} & -\frac{2187}{6784} & \frac{11}{84} & \\ \hline b & \frac{35}{384} & 0 & \frac{500}{1113} & \frac{125}{192} & -\frac{2187}{6784} & \frac{11}{84} & 0 \\ \hat b & \frac{5179}{57600} & 0 & \frac{7571}{16695} & \frac{393}{640} & -\frac{92097}{339200} & \frac{187}{2100} & \frac{1}{40} \end{array} $$ {#eq:osm-dopri}
The last row of $A$ equals $b$, so the last stage value is $y_{n + 1}$ itself, and $k_7 = f(t_{n + 1}, y_{n + 1})$ is the first slope of the next step. This trick, [first same as last]{.idx}, makes the cost 6 evaluations per accepted step, the least possible for order 5 by @prop:osm-butcher-barrier. Dormand and Prince chose the free coefficients so that the error constants of the order 5 method are small, since this is the result that the program keeps.

## Choosing the step

Let $\mathrm{tol}$ be the tolerance. The program divides each component of the estimate by the scale $\mathrm{sc}_i = \mathrm{tol} \, (1 + \max(\lvert y_{n, i} \rvert, \lvert y_{n + 1, i} \rvert))$, so $\mathrm{tol}$ acts as an absolute tolerance for small components and as a relative one for large components. It measures the result in the root mean square norm:
$$ \mathrm{err} = \Big( \frac{1}{n} \sum_{i = 1}^{n} \Big( \frac{y_{n + 1, i} - \hat y_{n + 1, i}}{\mathrm{sc}_i} \Big)^{2} \Big)^{1/2} . $$
If $\mathrm{err} \le 1$ the step is accepted, and otherwise it is rejected and repeated with a smaller step. In both cases the next step size comes from the model $\mathrm{err} \approx C h^{q + 1}$. The step $h_{\mathrm{new}}$ with $C h_{\mathrm{new}}^{q + 1} = 1$ is $h \, \mathrm{err}^{-1/(q + 1)}$, and the program uses
$$ h_{\mathrm{new}} = h \cdot \min\big( 5, \; \max\big( 0.2, \; 0.9 \cdot \mathrm{err}^{-1/(q + 1)} \big) \big) . $$ {#eq:osm-step-formula}
The factor $0.9$ aims a little below the tolerance, so that the next step is not rejected by a small change in $C$. The bounds $0.2$ and $5$ keep the step from changing too fast, since the model is only true for small changes of $h$. After a rejected step the step does not grow. This is **step size control**. Here is the core of the Go program, with $q + 1 = 5$:

```go file=examples/C1/ode/ode.go region=dopri
err := 0.0
for m := 0; m < n; m++ {
    e := 0.0 // the difference of the values of order 5 and order 4
    for j := 0; j < 7; j++ {
        e += h * (dpB5[j] - dpB4[j]) * k[j][m]
    }
    sc := tol * (1 + math.Max(math.Abs(y[m]), math.Abs(z[m])))
    err += (e / sc) * (e / sc)
}
err = math.Sqrt(err / float64(n)) // the estimate divided by the tolerance
hnew := h * math.Min(facmax, math.Max(facmin, fac*math.Pow(1/err, 0.2)))
if err <= 1 { // accept the step
    t, y = t+h, z
    r.T, r.Y = append(r.T, t), append(r.Y, z)
    k[0] = k[6] // the first slope of the next step costs nothing
} else {
    r.Rejected++
    hnew = math.Min(hnew, h) // do not grow after a rejection
}
h = hnew
```

## The Arenstorf orbit

A spacecraft of negligible mass moves in the plane of the earth and the moon. In coordinates that turn with the two bodies, with the earth at $(-\mu, 0)$ and the moon at $(\nu, 0)$, $\nu = 1 - \mu$, its position satisfies
$$ \begin{aligned} y_1'' &= y_1 + 2 y_2' - \nu \frac{y_1 + \mu}{D_1} - \mu \frac{y_1 - \nu}{D_2} , & D_1 &= ((y_1 + \mu)^{2} + y_2^{2})^{3/2} , \\ y_2'' &= y_2 - 2 y_1' - \nu \frac{y_2}{D_1} - \mu \frac{y_2}{D_2} , & D_2 &= ((y_1 - \nu)^{2} + y_2^{2})^{3/2} , \end{aligned} $$ {#eq:osm-arenstorf}
with $\mu = 0.012277471$. R. Arenstorf found periodic orbits of this problem. With $y(0) = (0.994, 0)$ and $y'(0) = (0, -2.00158510637908)$ the orbit closes after the period $T = 17.0652165601580$ [@hairer1993, Section II.0]. As a first order system it lives in $\mathbb{R}^{4}$.

@fig:osm-arenstorf shows the orbit and the steps of the Dormand-Prince pair with $\mathrm{tol} = 10^{-6}$. The program needs 134 accepted steps and 40 rejected ones, 1,045 evaluations of $f$ in all. The steps crowd near the moon, where the craft turns sharply. Of the 134 steps, 35 start within the distance 0.1 of the moon, but they cover only 1.7 percent of the period.

::: figure fig:osm-arenstorf {fig=c1-osm-arenstorf width=0.9}
The Arenstorf orbit over one period, in coordinates that turn with the earth (left dot) and the moon (right dot). The curve is computed by the Dormand-Prince pair with $\mathrm{tol} = 10^{-12}$. The points are the 135 points that the pair accepts with $\mathrm{tol} = 10^{-6}$: dense near the moon, sparse on the large loops.
:::

@fig:osm-step-sizes shows the step sizes against $t$. With $\mathrm{tol} = 10^{-6}$ the step is between $0.09$ and $0.3$ on the large loops, and it dips at each pass near the earth. Near the moon, at the start and the end of the period, it falls to about $10^{-3}$. The largest step is more than 200 times the smallest. The rejections come where the step has to fall quickly: at the dips, and near the moon at the end. With $\mathrm{tol} = 10^{-10}$ the curve has the same shape, shifted down by a factor of about 6, and there are no rejections. The factor 6 is close to $10^{4/5} = 6.3$, as the model $\mathrm{err} \approx C h^{5}$ predicts.

::: figure fig:osm-step-sizes {fig=c1-osm-step-sizes width=0.8}
The step sizes chosen by the Dormand-Prince pair on the Arenstorf orbit, against $t$, on a logarithmic scale, with $\mathrm{tol} = 10^{-6}$ (black) and $\mathrm{tol} = 10^{-10}$ (accent). Hollow points mark the rejected steps of the first run. The steps are small at both ends of the period, near the moon, and dip at the passes near the earth.
:::

The control pays. @fig:osm-work compares the work and the error after one period of the Kepler problem with the eccentricity $0.8$, where the planet passes close to the sun. Euler's method still has an error near $0.5$ with a million evaluations. RK4 with a fixed step needs 16,384 evaluations for the error $1.5 \cdot 10^{-6}$. The Dormand-Prince pair reaches $3 \cdot 10^{-6}$ with 883 evaluations, about 18 times fewer for a similar error, and $1.5 \cdot 10^{-9}$ with 3,511.

::: figure fig:osm-work {fig=c1-osm-work width=0.8}
The error after one period of the Kepler problem with the eccentricity $0.8$, against the number of evaluations of $f$, on logarithmic scales. Euler's method and RK4 use fixed steps, and the Dormand-Prince pair uses $\mathrm{tol} = 10^{-3}, \dots, 10^{-12}$. The adaptive pair needs far fewer evaluations for the same error.
:::

::: pitfall pit:osm-tolerance
The tolerance controls the local error of each step, not the global error. The local errors are carried on and can grow, as in @thm:osm-convergence. On the oscillator $y_1' = y_2$, $y_2' = -y_1$ over $0 \le t \le 20$, the tests of the Go program find global errors up to 11 times $\mathrm{tol}$. To check a result, solve again with a tolerance 10 or 100 times smaller and compare.
:::

::: check chk:osm-step-control
1. Two half steps of RK4 give $w$, and one full step gives $y_h$, with $w - y_h = 3 \cdot 10^{-8}$. Estimate the error of $w$.
2. A step of the Dormand-Prince pair gives $\mathrm{err} = 32$. Is it accepted, and what is the next step size?
3. Why does the Dormand-Prince pair cost 6 and not 7 evaluations per accepted step?
:::
