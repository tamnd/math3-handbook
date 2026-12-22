---
title: "Kirchhoff's formula"
---

## The formula

Let $n = 3$ and $c = 1$. By @cor:pwv-string the function $v = rM_u$ moves like a string with the data $rM_g$ and $rM_h$. d'Alembert's formula gives $v$, and $v_r(0, t)$ is $u(x, t)$. This tells us what $u$ must be. The theorem says that the result is a solution. N8 states the formula (@eq:fpde-kirchhoff) and proves it only for Schwartz functions, in an exercise.

::: theorem thm:pwv-kirchhoff (Kirchhoff's formula) {lean="none: Mathlib has no spherical means and no surface integrals on spheres in R^3 with derivatives in the radius"}
Let $g \in C^3(\mathbb{R}^3)$ and $h \in C^2(\mathbb{R}^3)$. For $x \in \mathbb{R}^3$ and $t \ge 0$ put
$$ u(x, t) = \frac{\partial}{\partial t} \big( t \, M_g(x, t) \big) + t \, M_h(x, t) . $$ {#eq:pwv-kirchhoff}

1. The function $u$ is of class $C^2$ on $\mathbb{R}^3 \times [0, \infty)$, and it solves $u_{tt} = \Delta u$ with $u(x, 0) = g(x)$ and $u_t(x, 0) = h(x)$.
2. Let $T > 0$. On $\mathbb{R}^3 \times [0, T]$ there is no other solution of class $C^2$ with these data.
3. For $t > 0$
$$ u(x, t) = \frac{1}{4\pi t^2} \int_{\partial B(x, t)} \Big( g(y) + \nabla g(y) \cdot (y - x) + t \, h(y) \Big) \, dS(y) . $$ {#eq:pwv-kirchhoff-surface}
:::

The formula in its two forms is **Kirchhoff's formula**.

::: proof
The plan: we show that $tM_h$ solves the equation, then that $\partial_t(tM_g)$ does, then we check the two initial values. Uniqueness is d'Alembert's formula for the function $rM$.

*Step 1: the function $tM_w$.* Let $w \in C^k(\mathbb{R}^3)$ with $k \ge 2$ and $N_w(x, t) = tM_w(x, t)$. By @prop:pwv-epd it is of class $C^k$ on $\mathbb{R}^3 \times \mathbb{R}$. With $M = M_w$ and @eq:pwv-darboux for $n = 3$,
$$ \partial_t^2 N_w = 2M_t + tM_{tt} = t \Big( M_{tt} + \frac2t M_t \Big) = t \, \Delta_x M = \Delta_x N_w \qquad (t \ne 0) . $$
Both ends are continuous in $t$, so the equation holds at $t = 0$ too, where both ends are $0$. So $N_h$ is of class $C^2$ and solves the equation.

*Step 2: the function $\partial_t N_g$.* Since $g \in C^3$, $N_g$ is of class $C^3$ and $\partial_t N_g$ is of class $C^2$. We may exchange derivatives up to the order $3$, so $\partial_t^2 (\partial_t N_g) = \partial_t \Delta N_g = \Delta (\partial_t N_g)$. Hence $u = \partial_t N_g + N_h$ is of class $C^2$ and solves the equation.

*Step 3: the initial values.* For $w = g$ and $w = h$ we have $\partial_t N_w = M_w + t \, \partial_t M_w$, which is $w(x)$ at $t = 0$. Also $N_w(x, 0) = 0$, and $\partial_t^2 N_w(x, 0) = 0$ by Step 1. Hence
$$ \begin{aligned} u(x, 0) &= \partial_t N_g(x, 0) + N_h(x, 0) = g(x) + 0 , \\ u_t(x, 0) &= \partial_t^2 N_g(x, 0) + \partial_t N_h(x, 0) = 0 + h(x) . \end{aligned} $$

*Step 4: uniqueness.* Let $w$ be the difference of two solutions, and fix $x$. By @cor:pwv-string the function $v(r, t) = rM_w(x, r, t)$ is of class $C^2$ on $\mathbb{R} \times [0, T]$ and solves $v_{tt} = v_{rr}$ with the data $0$. By part 2 of @thm:pwv-dalembert, $v = 0$. So $w(x, t) = v_r(0, t) = 0$.

*Step 5: the surface integral.* We have $M_g(x, t) = \frac{1}{4\pi} \int_{S^2} g(x + tz) \, d\sigma(z)$, and we may differentiate under the integral. So $\partial_t (tM_g)$ is the mean over $S^2$ of $g(x + tz) + t \nabla g(x + tz) \cdot z$. Put $y = x + tz$. Then $tz = y - x$ and $dS(y) = t^2 \, d\sigma(z)$.
:::

Again no condition on the growth of $u$ was needed. The reason is in Step 4. The value $v(r, t)$ for small $r$ uses the data $v(s, 0)$ for $|s| \le r + t$ only, so the value $w(x, t)$ uses the data in the ball $\bar B(x, t)$ only. What $w$ does far away has no time to reach $x$. For the heat equation, with its infinite speed, Chapter 5 needed such a condition.

For the speed $c$, @eq:pwv-scale gives
$$ u(x, t) = \frac{\partial}{\partial t} \big( t \, M_g(x, ct) \big) + t \, M_h(x, ct) . $$ {#eq:pwv-kirchhoff-speed}

The data here must have one derivative more than in d'Alembert's theorem, since the formula contains $\nabla g$. @sec:pwv-focus shows that the third derivatives of $g$ cannot be dropped from the hypothesis. With @eq:pwv-kirchhoff-surface we also see how $u$ depends on the data:
$$ |u(x, t)| \le \sup |g| + t \sup |\nabla g| + t \sup |h| . $$ {#eq:pwv-kirchhoff-bound}

::: example ex:pwv-plane-wave (Plane waves)
Let $e \in \mathbb{R}^3$ be a unit vector and $F \in C^3(\mathbb{R})$. The function $u = F(x \cdot e - t)$ is constant on planes orthogonal to $e$ and moves in the direction $e$. We have $u_{tt} = F''$ and $\Delta u = |e|^2 F''$, so it is the solution for $g(x) = F(x \cdot e)$ and $h(x) = -F'(x \cdot e)$. By uniqueness the formula must give it. For $F = \cos$ and $x = 0$ it says that the mean of $\cos(tz_1) - tz_1 \sin(tz_1) + t \sin(tz_1)$ over the sphere is $\cos t$. The last term is odd in $z_1$ and has the mean $0$. The others have the mean $\frac{d}{dt} \big( t \cdot \frac{\sin t}{t} \big) = \cos t$.
:::

## A sound from a ball

::: example ex:pwv-sound (A sound from the unit ball)
Let $g = 0$, and let $h = 1$ on the unit ball $B(0, 1)$ and $h = 0$ elsewhere. This is not a function of class $C^2$, so we first say what the formula means. For $t > 0$ let $u(x, t) = tM_h(x, t)$. Take $h_k \in C^2(\mathbb{R}^3)$ with $0 \le h_k \le 1$ and $h_k(y) \to h(y)$ for $|y| \ne 1$. If $\partial B(x, t)$ is not the unit sphere itself, it meets the unit sphere in at most a circle, which has the area $0$. By dominated convergence $tM_{h_k}(x, t) \to tM_h(x, t)$. So $u$ is the limit of the solutions for $h_k$ at each point except $x = 0$, $t = 1$.

Now $u(x, t)$ is $t$ times the part of the sphere $\partial B(x, t)$ that lies in the unit ball. Let $d = |x| > 0$, and let $\theta$ be the angle at $x$ between $y - x$ and $-x$ (@fig:pwv-kirchhoff). Then $|y|^2 = d^2 + t^2 - 2dt \cos\theta$, and $|y| < 1$ means $\cos \theta > \frac{d^2 + t^2 - 1}{2dt}$. The part of a sphere with $\cos \theta > \kappa$ has the share $\frac{1 - \kappa}{2}$ of the area, for $|\kappa| \le 1$. Hence
$$ u(x, t) = \frac t2 \Big( 1 - \frac{d^2 + t^2 - 1}{2dt} \Big) = \frac{1 - (d - t)^2}{4d} \qquad \text{if } |d - t| \le 1 \le d + t . $$ {#eq:pwv-sound}
For $d > 1$ the value is $0$ at all other times. At the distance $d = 5$ the sound begins at $t = 4$ and ends at $t = 6$. At $t = 5$ it has its largest value $u = \frac{1}{20} = 0.05$.
:::

::: figure fig:pwv-kirchhoff {fig=n9-pwv-kirchhoff width=0.8}
A cut through the point $x$ at the distance $5$ from the center of the unit ball. The part of the sphere $\partial B(x, 5)$ inside the ball has the share $\frac{1 - 0.98}{2} = 0.01$ of the area. So $u(x, 5) = 5 \cdot 0.01 = 0.05$.
:::

## Kirchhoff's formula by quadrature

For general data we compute the mean over the sphere with a product rule: Gauss points in the height $z_3$, and equal steps in the angle around the third axis.

::: algorithm alg:pwv-kirchhoff (Kirchhoff's formula on a computer)
Input: $g$, $\nabla g$, $h$, a point $x$, a time $t > 0$ and a number $m$. Output: an approximation of $u(x, t)$ for $c = 1$.

1. Take the nodes $a_1, \dots, a_m$ and the weights $w_1, \dots, w_m$ of the Gauss-Legendre rule on $[-1, 1]$, with $\sum_i w_i = 2$.
2. For $1 \le i \le m$ and $0 \le j < 2m$ let $z = \big( \sqrt{1 - a_i^2} \cos \frac{j\pi}{m}, \, \sqrt{1 - a_i^2} \sin \frac{j\pi}{m}, \, a_i \big)$ and $y = x + tz$.
3. Return the sum of $\frac{w_i}{4m} \big( g(y) + t \nabla g(y) \cdot z + t \, h(y) \big)$ over all $i$ and $j$.
:::

In the program the function `laplace.Mean` of Chapter 3 does the first two steps.

```go file=examples/N9/wave/wave.go region=kirchhoff
// Kirchhoff returns u(x, t) in R^3 for the data g and h, with the gradient
// of g, by a rule with m heights and 2m angles.
func Kirchhoff(g func(Point) float64, grad func(Point) Point,
    h func(Point) float64, x Point, t float64, m int) float64 {
    return laplace.Mean(func(y Point) float64 {
        d := grad(y)
        s := g(y) + t*h(y)
        for i := range y {
            s += d[i] * (y[i] - x[i])
        }
        return s
    }, x, t, m)
}
```

For the plane wave $\cos(x \cdot e - t)$ with $e = \frac13 (1, 2, 2)$ at $x = (0.3, -0.2, 0.5)$ and $t = 2$, the rule with $m = 12$ has an error below $10^{-9}$. For the sound of @ex:pwv-sound the integrand jumps, and the rule is slow. At $x = (0, 0, 5)$ and $t = 5$ the rule with $m = 400$ gives $0.0489$ instead of $0.05$.

::: check chk:pwv-kirchhoff
1. Use @eq:pwv-kirchhoff for $g = 0$ and $h(x) = |x|^2$. Check the equation and the data.
2. In Step 3 of the proof, why is $\partial_t^2 N_g = 0$ at $t = 0$?
3. In @ex:pwv-sound find $u(0, t)$ for $t \ne 1$. Where is $u$ not continuous?
:::
