---
title: Twist maps
---

For $K = 0$ the map $T_0(\theta, r) = (\theta + r, r)$ keeps every circle $r = c$ and turns it by the angle $c$. Circles of larger $r$ turn faster, so a radial segment is tilted, more at each step. @fig:apm-twist shows this, and that a small $K$ bends the images without changing the direction of the tilt.

::: figure fig:apm-twist {fig=n10-apm-twist panels=2 width=1.0}
The segment $V$ from $(1, 0.4)$ to $(1, 2.4)$ and its images $T_K V$ and $T_K^2 V$ on the plane. (a)~$K = 0$: the images are straight and lean to the right, the second twice as much. (b)~$K = 0.97$: the images are curved, but along each the angle still grows with $r$, so each meets each vertical line at most once.
:::

::: definition def:apm-twist-map (Twist map)
Let $I$ be an interval. A **twist map** of the cylinder $\mathbb{S} \times I$ is an area-preserving map whose lift $F(\theta, r) = (\theta', r')$ satisfies $\partial\theta' / \partial r > 0$ at every point. If $I$ is closed, $F$ also maps each boundary line $r = c$ of $\mathbb{R} \times I$ onto itself.
:::

The condition says that $\theta'$ grows along every radial segment, which is what @fig:apm-twist shows.

::: definition def:apm-standard-map (Standard map)
For $K \in \mathbb{R}$ the **standard map** is the map $T_K$ of @eq:apm-standard, on the cylinder $\mathbb{S} \times \mathbb{R}$ or on the torus $\mathbb{S} \times \mathbb{S}$.
:::

By @eq:apm-jacobian, $\partial\theta'/\partial r = 1$, so $T_K$ is a twist map of the cylinder. The name is due to Chirikov [@chirikov1979], who showed that many systems reduce to it near a resonance. @fig:apm-standard shows how its phase portrait changes with $K$.

::: figure fig:apm-standard {fig=n10-apm-standard panels=3 width=1.0}
The standard map on the torus for $K = 0.5$, $0.97$ and $2$. Of $20$ orbits of $800$ steps, those along which a tangent vector grows slowly are dark: $19$, $11$ and $9$ of them. The light cells of a grid of $90$ by $90$ are visited by the orbit of $(0.001, 0.001)$ in $10^5$ steps. They fill less than $5$ per cent of the cells at $K = 0.5$ and more than half at $K = 2$.
:::

## Generating functions

Two angles determine an orbit segment. Given $\theta$ and $\theta'$ of the lift, the formula of $T_K$ gives back $r' = \theta' - \theta$ and $r = \theta' - \theta - K\sin\theta$. With
$$ h(\theta, \theta') = \tfrac12 (\theta' - \theta)^2 - K\cos\theta $$ {#eq:apm-standard-h}
these read $r = -\partial_1 h(\theta, \theta')$ and $r' = \partial_2 h(\theta, \theta')$, where $\partial_1$ and $\partial_2$ are the partial derivatives in the two variables. A function with this property is a generating function of the map.

::: theorem thm:apm-generating-function (Generating functions)
Let $h$ be of class $C^2$ on an open set of pairs $(x, x')$ with $\partial_1 \partial_2 h < 0$. Suppose that $F(x, y) = (x', y')$ is defined by
$$ y = -\partial_1 h(x, x') , \qquad y' = \partial_2 h(x, x') . $$ {#eq:apm-generating}

1. $\det DF = 1$, so $F$ keeps area where it is injective, and $\partial x'/\partial y = -1/\partial_1\partial_2 h > 0$.
2. A sequence $(x_k, y_k)$ with $y_k = -\partial_1 h(x_k, x_{k+1})$ for all $k$ is an orbit of $F$ if and only if
$$ \partial_2 h(x_{k-1}, x_k) + \partial_1 h(x_k, x_{k+1}) = 0 \quad \text{for every } k . $$ {#eq:apm-euler-lagrange}
:::

::: proof
1. Write $h_{ij}$ for the second derivatives at $(x, x')$. Differentiating $y = -\partial_1 h(x, x')$ with $x$ or $y$ fixed gives $\partial x'/\partial y = -1/h_{12}$ and $\partial x'/\partial x = -h_{11}/h_{12}$. Then $y' = \partial_2 h(x, x')$ gives $\partial y'/\partial y = -h_{22}/h_{12}$ and $\partial y'/\partial x = h_{12} - h_{11}h_{22}/h_{12}$. The determinant of $DF$ is
$$ \frac{h_{11}h_{22}}{h_{12}^2} + \frac{1}{h_{12}} \Big( h_{12} - \frac{h_{11}h_{22}}{h_{12}} \Big) = 1 . $$
2. The sequence is an orbit when $y_k = \partial_2 h(x_{k-1}, x_k)$, the second half of @eq:apm-generating for the step from $k - 1$ to $k$. Since $y_k = -\partial_1 h(x_k, x_{k+1})$, this is @eq:apm-euler-lagrange.
:::

Condition 2 says that the sum $\sum_{k=a}^{b-1} h(x_k, x_{k+1})$ has a critical point in each of $x_{a+1}, \dots, x_{b-1}$, with the end points held fixed. So orbits are the critical points of a discrete action, as in the variational principle of mechanics. For the standard map $\partial_1\partial_2 h = -1$, and @eq:apm-euler-lagrange becomes
$$ \theta_{k+1} - 2\theta_k + \theta_{k-1} = K\sin\theta_k , $$ {#eq:apm-lagrange}
a discrete form of the pendulum equation $\theta'' = K\sin\theta$. An orbit is a sequence of angles, and the radii follow as $r_k = \theta_k - \theta_{k-1}$.

## Periodic orbits as critical points

An orbit of the lift has the type $p/q$, with $q \ge 1$ and $p$ an integer, if $\theta_{k+q} = \theta_k + 2\pi p$ and $r_{k+q} = r_k$ for all $k$. It gives a periodic orbit of period $q$ on the cylinder, along which the angle makes $p$ turns. Such orbits are the critical points of
$$ W(\theta_0, \dots, \theta_{q-1}) = \sum_{k=0}^{q-1} h(\theta_k, \theta_{k+1}) , \qquad \theta_q = \theta_0 + 2\pi p . $$ {#eq:apm-action}
Indeed $h(\theta + 2\pi, \theta' + 2\pi) = h(\theta, \theta')$, so $\partial W/\partial\theta_k = 0$ is @eq:apm-lagrange at $k$, also for $k = 0$.

The function $W$ does not change when every $\theta_k$ grows by $2\pi$, and $W \ge \frac12 \sum (\theta_{k+1} - \theta_k)^2 - q|K|$. So $W$ tends to $+\infty$ when the angles spread apart, and it attains a minimum. The standard map has a periodic orbit of type $p/q$ for every $p$ and every $q \ge 1$. A second critical point of $W$, of saddle type, gives a second orbit. For $K = 0.8$ and the type $1/3$ the minimum is the orbit through $\theta = 0$, which is hyperbolic, and the saddle is the orbit through $\theta = \pi$, which is elliptic (@fig:apm-birkhoff).

The function `PeriodicOrbit` of the package `symplectic` finds such orbits by Newton's method on @eq:apm-lagrange, from the angles $c + 2\pi pk/q$ with $c = 0$ or $c = \pi$. Its matrix is the Hessian of $W$, tridiagonal with corners: $2 + K\cos\theta_k$ on the diagonal and $-1$ beside it.

::: algorithm alg:apm-standard-map (Orbits of the standard map)
1. input: $K$, a start $(\theta, r)$ and the number of steps $n$
2. $M \leftarrow I$; reduce $\theta$ and $r$ modulo $2\pi$
3. repeat $n$ times: $M \leftarrow DT_K(\theta) \, M$ by @eq:apm-jacobian; $r \leftarrow r + K\sin\theta$; $\theta \leftarrow \theta + r$; reduce both modulo $2\pi$ and record $(\theta, r)$
4. output the points and $M = DT_K^n$ at the start, whose determinant must be $1$
:::

The function `Orbit` follows the algorithm. The product $M$ is the derivative of $T_K^n$ by the chain rule, and it serves as a test of the arithmetic.

```go file=examples/N10/symplectic/symplectic.go region=standard
pts := make([][2]float64, 0, n+1)
M := Identity
theta, r = Mod2Pi(theta), Mod2Pi(r)
pts = append(pts, [2]float64{theta, r})
for k := 0; k < n; k++ {
    M = Jacobian(K, theta).Mul(M) // the chain rule
    theta, r = Standard(K, theta, r)
    theta, r = Mod2Pi(theta), Mod2Pi(r) // the map has period 2 pi in both
    pts = append(pts, [2]float64{theta, r})
}
return pts, M
```

For $K = 0.97$ and $50$ steps from $(1, 2)$ the largest entry of $M$ has the size $8.58$, and $\det M = 0.999999999999943$. The determinant drifts from $1$ only by rounding, since each factor has determinant $1$ exactly.

::: check chk:apm-twist
1. Is $(\theta, r) \mapsto (\theta - r, r)$ a twist map in the sense of @def:apm-twist-map? Is its inverse?
2. Find a generating function for $T_0$, and the orbits of $T_0$ from @eq:apm-euler-lagrange.
3. Find the orbits of type $0/1$ and $1/1$ of $T_K$ on the cylinder, for $0 < K < 2\pi$.
:::
