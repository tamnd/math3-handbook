---
title: Computing geodesics
---

A program for geodesics solves two problems. In the first, a point and a velocity are given, and you follow the geodesic. In the second, two points are given, and you look for the velocity that leads from one to the other. The package is `examples/G8/geodesics`.

## The flow

::: algorithm alg:rgeo-flow (Geodesic flow)
Input: a metric $g$, a point $x$, a vector $v$, a time $t$ and a number $n$ of steps.

1. Let $a(x, v)^k = -\Gamma^k_{ij}(x) \, v^i v^j$, with the Christoffel symbols of @alg:lcc-christoffel.
2. In each step of length $h = t/n$, apply the rule of Runge and Kutta to $\dot{x} = v$, $\dot{v} = a(x, v)$, the system @eq:rgeo-geodesic-field.
3. Return $x$ and $v$ after $n$ steps. For $t = 1$ the point is $\exp_x(v)$.
:::

```go file=examples/G8/geodesics/geodesics.go region=flow
// acceleration returns the second derivative of the coordinates of a geodesic: a^k = -G^k_ij v^i v^j.
func acceleration(g Metric, x, v []float64) []float64 {
    a := make([]float64, len(x))
    for k, Gk := range connection.Christoffel(g, x) {
        for i := range Gk {
            for j := range Gk[i] {
                a[k] -= Gk[i][j] * v[i] * v[j]
            }
        }
    }
    return a
}

// Flow follows the geodesic with the point x and the velocity v at the time 0. It returns the point and the
// velocity at the time t, by n steps of order 4.
func Flow(g Metric, x, v []float64, t float64, n int) ([]float64, []float64) {
    h := t / float64(n)
    for range n {
        a1 := acceleration(g, x, v)
        v2 := plus(v, h/2, a1)
        a2 := acceleration(g, plus(x, h/2, v), v2)
        v3 := plus(v, h/2, a2)
        a3 := acceleration(g, plus(x, h/2, v2), v3)
        v4 := plus(v, h, a3)
        a4 := acceleration(g, plus(x, h, v3), v4)
        x = plus(x, h/6, plus(plus(v, 2, v2), 1, plus(v4, 2, v3)))
        v = plus(v, h/6, plus(plus(a1, 2, a2), 1, plus(a4, 2, a3)))
    }
    return x, v
}
```

Three tests use facts of this chapter.

- On the sphere the exact geodesic is a great circle. At the time $3$, the distance to it is $1.9 \cdot 10^{-8}$ with $100$ steps and $1.2 \cdot 10^{-9}$ with $200$ steps. When you halve the step, the error falls by a factor near $16$.
- On the ellipsoid with three different axes, the speed is constant. For one geodesic it is $0.747155051797$ at the time $0$, and it has the same twelve digits at the time $10$.
- On the torus of @fig:rgeo-clairaut, the number $f(r)^2 \, \theta'$ of @prop:rgeo-killing-clairaut stays constant with an error below $10^{-9}$. For $c = 1.5$ and $c = 2.5$, the smallest distance from the axis is $c$, up to $10^{-3}$.

## Shooting

Let $p$ and $q$ be points of one chart. The equation $\exp_p(v) = q$ is a system of $n$ equations for the $n$ components of $v$. The method of shooting solves it by the steps of Newton.

::: algorithm alg:rgeo-shooting (Shooting)
Input: a metric $g$, points $p$ and $q$, and a first vector $v$.

1. Compute $y = \exp_p(v)$ by @alg:rgeo-flow. Stop if $|q - y|$ is small.
2. Compute the derivative $D$ of $\exp_p$ at $v$ from the points $\exp_p(v \pm \varepsilon e_j)$.
3. Solve $D w = q - y$. Halve $w$ until $\exp_p(v + w)$ is closer to $q$ than $y$. Give up if this needs more than four halvings.
4. Replace $v$ by $v + w$ and go to step 1.
:::

```go file=examples/G8/geodesics/geodesics.go region=shooting
// Shoot looks for a vector v at p with exp_p(v) = q, by Newton steps that start from the vector v. A step is halved
// until it brings the end point closer to q. Shoot stops when the distance |exp_p(v) - q| in the coordinates is at
// most tol. It returns the last vector and these distances, one for each step.
func Shoot(g Metric, p, q, v []float64, n, steps int, tol float64) ([]float64, []float64) {
    miss := func(v []float64) []float64 { y, _ := Flow(g, p, v, 1, n); return plus(q, -1, y) }
    m := miss(v)
    misses := []float64{norm(m)}
    for len(misses) <= steps && norm(m) > tol {
        w, s := solve(derivative(miss, v), m), 1.0
        next := miss(plus(v, s, w))
        for !(norm(next) < norm(m)) {
            if s /= 2; s < 0.05 {
                return v, misses
            }
            next = miss(plus(v, s, w))
        }
        v, m = plus(v, s, w), next
        misses = append(misses, norm(m))
    }
    return v, misses
}
```

@fig:rgeo-shooting shows an example on the ellipsoid. The first vector is $q - p$ in the coordinates. The distances of the end points from $q$ are

| Step | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Miss | $4.4 \cdot 10^{-1}$ | $1.1 \cdot 10^{-1}$ | $1.5 \cdot 10^{-2}$ | $2.5 \cdot 10^{-4}$ | $5.2 \cdot 10^{-8}$ | $4.3 \cdot 10^{-15}$ |

From step 2 on, the number of correct digits about doubles in each step.

::: figure fig:rgeo-shooting {fig=g8-rgeo-shooting width=1.0}
Shooting on the ellipsoid with the half axes $2$, $1.5$ and $1$, from $p = (1.2, 0.2)$ to $q = (1.9, 1.7)$ in the coordinates $(\varphi, \theta)$. (a) The geodesics of steps $0$, $1$ and $2$ (grey) and of the last step. The last one almost covers the curve of step $2$. (b) The same curves in the coordinates. The last vector is $v = (-0.2002, 1.8988)$, and the geodesic has the length $2.7215$.
:::

The half-plane is a test, because @eq:rmet-half-space-distance gives the distance. From $(0, 1)$ to $(1, 1)$ the program finds the length $0.9624236501$. The exact value $\operatorname{arcosh} \frac32$ has the same ten digits.

::: pitfall pit:rgeo-shooting
Shooting finds a geodesic from $p$ to $q$, not always a shortest one. The first vector decides which. On the ellipsoid of @fig:rgeo-shooting, the program also looks for a geodesic to the coordinates $(1.9, 1.7 - 2\pi)$ of the same point. The one that it finds goes around the other side of the surface and has the length $7.3499$. If the points are closer than $\operatorname{inj}(p)$, then the vector with $|v| < \operatorname{inj}(p)$ gives the shortest curve (@thm:rgeo-locally-shortest). At a vector where the derivative of $\exp_p$ is not invertible, step 3 can fail. Chapter 5 studies these vectors.
:::

::: check chk:rgeo-computing
1. Why does the test on the ellipsoid use $|\gamma'|$ and not the Euclidean length of $(\dot{x}^1, \dot{x}^2)$?
2. How many times does the program follow a geodesic in one step of @alg:rgeo-shooting in dimension $n$, if the step is not halved?
3. What does shooting do in $\mathbb{R}^n$ with the coordinates $x^i$?
:::
