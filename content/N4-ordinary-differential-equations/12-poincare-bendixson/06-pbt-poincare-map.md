---
title: The Poincaré map and stability of cycles
---

Poincaré reduced the study of a periodic orbit to the study of a map of a segment into itself. Follow the solutions that start on a transversal through a point of the orbit until they come back to the transversal. The map that sends each starting point to its return point has the point of the orbit as a fixed point, and its derivative there decides whether nearby solutions approach the orbit.

## The return map

Let $\Gamma$ be a periodic orbit of period $T$, let $\mathbf{p} \in \Gamma$, and let $L = \{ \mathbf{p} + s \mathbf{v} : |s| < \delta \}$ be a transversal through $\mathbf{p}$ with the normal $\mathbf{n}$, so that $\mathbf{n} \cdot \mathbf{f}(\mathbf{p}) > 0$. The function $G(t, \boldsymbol{\eta}) = \mathbf{n} \cdot (\varphi_t(\boldsymbol{\eta}) - \mathbf{p})$ is of class $C^1$ (@thm:dep-differentiable), with $G(T, \mathbf{p}) = 0$ and
$$ \partial_t G(T, \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\mathbf{p}) > 0 . $$
By the implicit function theorem (@thm:implicit-function) there is a function $\tau$ of class $C^1$ near $\mathbf{p}$ with $\tau(\mathbf{p}) = T$ and $G(\tau(\boldsymbol{\eta}), \boldsymbol{\eta}) = 0$. So the point $\varphi_{\tau(\boldsymbol{\eta})}(\boldsymbol{\eta})$ lies on the line through $L$, and it lies near $\mathbf{p}$ for $\boldsymbol{\eta}$ near $\mathbf{p}$.

::: definition def:pbt-poincare-map (Poincaré map)
The **Poincaré map**, or return map, of $\Gamma$ on $L$ is the function $P$ defined for small $|s|$ by
$$ \varphi_{\tau(\mathbf{p} + s \mathbf{v})}(\mathbf{p} + s \mathbf{v}) = \mathbf{p} + P(s) \, \mathbf{v} . $$
The number $\tau(\mathbf{p} + s \mathbf{v})$ is the *return time*.
:::

::: lean def:pbt-poincare-map
:::

The function $P$ is of class $C^1$, with $P(0) = 0$. For small $s$ the time $\tau$ is the first time $t > 0$ at which the solution meets $L$. Indeed, the orbit $\Gamma$ meets $L$ only at $\mathbf{p}$ (@prop:pbt-one-crossing). So $\varphi_t(\mathbf{p})$ stays at a positive distance from $L$ for $\varepsilon \le t \le T - \varepsilon$, and by continuity so does $\varphi_t(\boldsymbol{\eta})$ for $\boldsymbol{\eta}$ near $\mathbf{p}$. The fixed points of $P$ are the periodic orbits that cross $L$, and the iterates $P^k(s)$ are the successive crossings of a solution. By @thm:pbt-monotone the map is increasing: two solutions cannot exchange their order on $L$.

For @eq:pbt-polar with $L$ on the positive $x$ axis and $s = r - 1$, @eq:pbt-polar-solution gives
$$ P(s) = \big( 1 + ((1 + s)^{-2} - 1) e^{-4\pi} \big)^{-1/2} - 1 , \qquad P'(0) = e^{-4\pi} , $$
and the return time is $2\pi$ for every $s$. The derivative $P'(0)$ is tiny: one turn shrinks the distance to the circle by the factor $e^{-4\pi} \approx 3.5 \cdot 10^{-6}$.

## The derivative of the map

The derivative $P'(0)$ needs no knowledge of the solutions near $\Gamma$, only of $\Gamma$ itself.

::: theorem thm:pbt-cycle-stability (Stability of a cycle)
Let $\gamma(t) = \varphi_t(\mathbf{p})$ be a periodic solution of period $T$ and let $P$ be its Poincaré map on a transversal through $\mathbf{p}$. Then
$$ P'(0) = \exp \int_0^T \operatorname{div} \mathbf{f}(\gamma(t)) \, dt . $$ {#eq:pbt-multiplier}
If $P'(0) < 1$, every solution that starts near $\Gamma$ tends to $\Gamma$, and $\Gamma$ is an attracting limit cycle. If $P'(0) > 1$, $\Gamma$ is a repelling limit cycle.
:::

::: proof
Let $M = D_{\boldsymbol{\xi}} \varphi_T(\mathbf{p})$, the derivative of the flow with respect to the initial point. By @thm:dep-differentiable it is the value at $T$ of the solution of the variational equation $Y' = D\mathbf{f}(\gamma(t)) \, Y$ with $Y(0) = I$. By @ex:dep-variational-velocity, $\gamma'(t) = \mathbf{f}(\gamma(t))$ solves this equation, so $M \mathbf{f}(\mathbf{p}) = \mathbf{f}(\gamma(T)) = \mathbf{f}(\mathbf{p})$.

Let $\ell$ be the linear form with $\ell(\mathbf{v}) = 1$ and $\ell(\mathbf{f}(\mathbf{p})) = 0$; it exists since $\mathbf{v}$ and $\mathbf{f}(\mathbf{p})$ are independent. Then $P(s) = \ell(\varphi_{\tau(\boldsymbol{\eta})}(\boldsymbol{\eta}) - \mathbf{p})$ with $\boldsymbol{\eta} = \mathbf{p} + s \mathbf{v}$. By the chain rule,
$$ P'(0) = \ell \big( \mathbf{f}(\mathbf{p}) \, D\tau(\mathbf{p}) \mathbf{v} + M \mathbf{v} \big) = \ell(M \mathbf{v}) . $$
In the basis $\mathbf{f}(\mathbf{p})$, $\mathbf{v}$ the matrix of $M$ is therefore $\begin{pmatrix} 1 & \ast \\ 0 & P'(0) \end{pmatrix}$, and $\det M = P'(0)$. Liouville's formula (@thm:dep-liouville) gives $\det M = \exp \int_0^T \operatorname{tr} D\mathbf{f}(\gamma(t)) \, dt$, and the trace of $D\mathbf{f}$ is the divergence.

Let $P'(0) < 1$, and choose $k$ with $P'(0) < k < 1$. For small $|s|$, $|P(s)| \le k |s|$, so the iterates $P^j(s)$ tend to $0$ geometrically, and so does the distance from the crossing points to $\mathbf{p}$. Between two crossings the solution runs for a time close to $T$, and by the continuity of the flow it stays close to $\Gamma$. A solution that starts near $\Gamma$ meets $L$ near $\mathbf{p}$ within a time close to $T$, by the continuity of the flow and @lem:pbt-flow-box. So it tends to $\Gamma$. No other periodic orbit lies near $\Gamma$, since it would give a second fixed point of $P$. For $P'(0) > 1$ apply this to $-\mathbf{f}$, whose Poincaré map is $P^{-1}$.
:::

The number $P'(0)$ does not depend on the choice of $\mathbf{p}$ or $L$, since the right side of @eq:pbt-multiplier does not. The matrix $M$ is the monodromy matrix of the variational equation along $\gamma$, a linear system with $T$-periodic coefficients. Its eigenvalues are the Floquet multipliers of @def:lvar-floquet-multiplier, and the proof shows that they are $1$, from the direction along the orbit, and $P'(0)$. A periodic orbit is *hyperbolic* when $P'(0) \ne 1$.

For @eq:pbt-polar the divergence is $2 - 4r^2$, which is $-2$ on the unit circle, and @eq:pbt-multiplier gives $P'(0) = e^{-4\pi}$ again. For the annulus @eq:pbt-annulus the integral is $-14.066$, and for the van der Pol cycle with $\mu = 1$, where $\operatorname{div} \mathbf{f} = \mu (1 - x^2)$, it is $-7.059$, so $P'(0) \approx 8.6 \cdot 10^{-4}$ (@fig:pbt-poincare-map). A cycle that spends more time where the divergence is negative attracts faster. When $P'(0) = 1$ the test fails, as for the semistable cycle of @exr:pbt-semistable.

## Liénard's theorem

Liénard proved in 1928 that the van der Pol cycle is unique, for a class of equations that contains it. We state the result; [@hirsch2013, Chapter 12] give a proof that studies the map $\alpha \mapsto \beta$ of @sec:pbt-trapping with energy estimates like those of @prop:pbt-van-der-pol.

::: proposition prop:pbt-lienard (Liénard's theorem)
Consider $x'' + g(x) x' + h(x) = 0$, where $g$ and $h$ are of class $C^1$ on $\mathbb{R}$, $h$ is odd with $h(x) > 0$ for $x > 0$, and $g$ is even. Let $G(x) = \int_0^x g$, and suppose that $G$ has exactly one positive zero $a$, that $G < 0$ on $(0, a)$, and that $G$ is positive and increasing on $(a, \infty)$ with $G(x) \to \infty$. Then the system has exactly one periodic orbit, and it attracts every orbit other than the equilibrium $\mathbf{0}$.
:::

The van der Pol equation has $g(x) = \mu (x^2 - 1)$, $h(x) = x$, $G(x) = \mu (x^3/3 - x)$ and $a = \sqrt3$. So for every $\mu > 0$ its cycle is unique, and every solution other than $\mathbf{0}$ tends to it.

::: figure fig:pbt-poincare-map {fig=n4-pbt-poincare-map panels=2 width=1.0}
The Poincaré map of the van der Pol system with $\mu = 1$ on the positive $x$ axis, computed with @alg:pbt-poincare-map. (a) The graph of $P$ and the diagonal; the fixed point is $s^* = 2.0086$, with $P'(s^*) \approx 8.6 \cdot 10^{-4}$. The steps show the iterates from $s = 0.2$. (b) The corresponding orbit in the plane.
:::

## Computing the map

The map is computed by following solutions until they come back to the section. The return point is the zero of the function $\mathbf{n} \cdot (\mathbf{x} - \mathbf{p})$ along a step, and the secant method finds it by adjusting the size of the last step.

::: algorithm alg:pbt-poincare-map (One return to a section)
1. input: the field $\mathbf{f}$, a point $\mathbf{p}$ and a direction $\mathbf{v}$ of the section, a parameter $s$, a step $h > 0$ and a number $N$ of steps
2. $\mathbf{n} \leftarrow (-v_2, v_1)$, $g(\mathbf{x}) = \mathbf{n} \cdot (\mathbf{x} - \mathbf{p})$, $\mathbf{x} \leftarrow \mathbf{p} + s \mathbf{v}$, $t \leftarrow 0$
3. $\sigma \leftarrow$ the sign of $\mathbf{n} \cdot \mathbf{f}(\mathbf{x})$; if it is $0$, stop with an error
4. repeat $N$ times:
5. $\quad$ $\mathbf{y} \leftarrow$ one step of @alg:foe-rk4 of size $h$ from $\mathbf{x}$
6. $\quad$ if $\sigma g(\mathbf{x}) < 0 \le \sigma g(\mathbf{y})$: find $\theta \in (0, h]$ with $g = 0$ after a step of size $\theta$ from $\mathbf{x}$ by the secant method started at $0$ and $h$; return the parameter of the end point and the time $t + \theta$
7. $\quad$ $\mathbf{x} \leftarrow \mathbf{y}$, $t \leftarrow t + h$
8. stop with an error: no return
:::

The test in step 6 skips the start, where $g = 0$, and it counts only the crossings in the direction of the first one. The function `Return` of the Go package `poincare` follows the algorithm.

```go file=examples/N4/poincare/poincare.go region=return
x := c.Point(s)
fx := f(0, x)
sigma := -c.V[1]*fx[0] + c.V[0]*fx[1]
if sigma == 0 {
    return 0, 0, ErrTangent
}
sigma = math.Copysign(1, sigma)
t := 0.0
for k := 0; k < maxSteps; k++ {
    y := rk.RK4(f, 0, x, h)
    g0, g1 := sigma*c.side(x), sigma*c.side(y)
    if g0 < 0 && g1 >= 0 {
        // secant method for the step theta with side = 0
        a, b := 0.0, h
        ga, gb := g0, g1
        z := y
        for it := 0; it < 50 && math.Abs(gb) > 1e-14; it++ {
            th := b - gb*(b-a)/(gb-ga)
            z = rk.RK4(f, 0, x, th)
            a, ga = b, gb
            b, gb = th, sigma*c.side(z)
        }
        return c.coord(z), t + b, nil
    }
    x = y
    t += h
}
return 0, 0, ErrNoReturn
```

A fixed point of $P$ is a zero of $P(s) - s$, and the function `Cycle` finds it with the secant method. For the polar system the tests of the package recover $P(s)$ from the formula above to $10^{-8}$ and the multiplier $e^{-4\pi}$ to $0.1\%$. For the van der Pol system with $\mu = 1$ they find the cycle through $(2.0086, 0)$ with the period $6.6633$, and a difference quotient of $P$ gives $\log P'(s^*) \approx -7.06$, which agrees with the value $-7.059$ of @eq:pbt-multiplier.

## Relaxation oscillations

For small $\mu$ the van der Pol cycle is close to the circle of radius $2$, and its period is close to $2\pi$. For large $\mu$ it changes shape. In the Liénard plane write $y = \mu w$ and $F(x) = \mu \hat F(x)$ with $\hat F(x) = x^3/3 - x$. Then
$$ x' = \mu \big( w - \hat F(x) \big) , \qquad w' = -x / \mu . $$
Away from the curve $w = \hat F(x)$ the variable $x$ moves fast, at a speed of order $\mu$, while $w$ moves slowly, at a speed of order $1/\mu$. So the solution jumps horizontally to the curve and then creeps along one of its outer branches $|x| \ge 1$, until it reaches a knee at $x = \pm 1$ and jumps to the other branch. The jump from the knee $(1, -\frac23)$ lands at $x = -2$, since $\hat F(-2) = -\frac23$. On the branch $w = \hat F(x)$ we have $w' = (x^2 - 1) x' = -x/\mu$, so the time to creep from $x = 2$ to $x = 1$ is
$$ \mu \int_1^2 \frac{x^2 - 1}{x} \, dx = \mu \Big( \frac32 - \ln 2 \Big) . $$
The two branches give the period $T \approx (3 - 2\ln 2) \mu \approx 1.614 \mu$, and the amplitude stays close to $2$. Such slow build-ups with sudden releases are called *relaxation oscillations*; van der Pol used them to model the heartbeat. @fig:pbt-relaxation shows the cycle and the solution $x(t)$ for $\mu = 10$, where the computed period is $19.08$. The leading term $16.14$ misses by about $3$. The next term of the expansion is $7.014 \, \mu^{-1/3}$, which comes from the time spent near the knees, and it brings the estimate to $19.4$.

::: figure fig:pbt-relaxation {fig=n4-pbt-relaxation panels=2 width=1.0}
Relaxation oscillations of the van der Pol equation with $\mu = 10$. (a) The cycle (accent) in the plane of $x$ and $w = y / \mu$ follows the outer branches of the cubic $w = x^3/3 - x$ (dashed) and jumps across at the knees. (b) The solution $x(t)$ creeps and jumps, with the period $19.08$.
:::

::: check chk:pbt-poincare-map
1. A cycle has $P'(0) = 0.2$. Roughly how many turns does a nearby solution need to come $10^{-6}$ times as close?
2. What is $\int_0^T \operatorname{div} \mathbf{f}(\gamma(t)) \, dt$ for a closed orbit of a Hamiltonian system $\mathbf{x}' = J \nabla H$?
3. Compute the period predicted by $(3 - 2\ln 2)\mu$ for $\mu = 5$, and compare it with the computed $11.61$.
:::
