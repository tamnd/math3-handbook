---
title: Total differential equations
---

Look for a function $u(x, y)$ with $u_x = yu$, $u_y = xu$ and $u(0, 0) = 1$. Along the $x$-axis $u_x = 0 \cdot u$, so $u(x, 0) = 1$. Along the line through $(x, 0)$ parallel to the $y$-axis, $u_y = xu$ gives $u(x, y) = e^{xy}$. This function also satisfies $u_x = y e^{xy} = yu$, so it solves both equations. For the contact planes the same method failed in @sec:frb-plane-fields: the two orders gave different values. This section explains the difference.

## The compatibility condition

Let $f$ and $g$ be smooth on an open set $W \subseteq \mathbb{R}^3$. A total differential equation is the system
$$ \frac{\partial u}{\partial x} = f(x, y, u) , \qquad \frac{\partial u}{\partial y} = g(x, y, u) . $$ {#eq:frb-total}
A solution through $(x_0, y_0, u_0) \in W$ is a smooth $u$ near $(x_0, y_0)$ with $u(x_0, y_0) = u_0$ that satisfies @eq:frb-total. Its graph is a surface whose tangent planes are the planes of
$$ \theta = du - f \, dx - g \, dy . $$
Conversely, an integral surface of $\ker\theta$ is a graph near each of its points, since $\partial/\partial u$ does not lie in $\ker\theta$. So solutions are integral surfaces. If $u$ solves @eq:frb-total, then the chain rule gives $u_{xy} = f_y + f_u u_y$ and $u_{yx} = g_x + g_u u_x$. These must agree, so
$$ f_y + f_u \, g = g_x + g_u \, f . $$ {#eq:frb-compatibility}

::: proposition prop:frb-total-equation (Total equations) {lean="none: the proof needs the Frobenius theorem, which Mathlib does not have"}
The system @eq:frb-total has a solution through each point of $W$ if and only if @eq:frb-compatibility holds on $W$. The solution through a point is unique near the point.
:::

::: proof
If there is a solution through $(x_0, y_0, u_0)$, the computation above gives @eq:frb-compatibility at that point. Conversely, compute with $df = f_x dx + f_y dy + f_u du$ and the same for $g$:
$$ d\theta = -df \wedge dx - dg \wedge dy , \qquad \theta \wedge d\theta = \big( f_y + f_u g - g_x - g_u f \big) \, dx \wedge dy \wedge du . $$
So @eq:frb-compatibility says $\theta \wedge d\theta = 0$, and $\ker\theta$ is involutive by @prop:frb-form-criterion. By @thm:frb-frobenius there is an integral surface through each point, which is the graph of a solution.

Uniqueness: on the segment from $(x_0, y_0)$ to $(x, y_0)$ a solution satisfies the ordinary equation $u' = f(t, y_0, u)$, and on the segment from $(x, y_0)$ to $(x, y)$ it satisfies $u' = g(x, t, u)$. Both have unique solutions with given initial values, so $u(x, y)$ is determined.
:::

The proof of uniqueness is also a method: solve along $x$, then along $y$. When @eq:frb-compatibility fails, the result depends on the order. The package `examples/G4/frobenius` follows the plane field in both orders, with the Runge-Kutta flows of Chapter 5.

```go file=examples/G4/frobenius/frobenius.go region=surface
// Slope is the right side f(x, y, u) or g(x, y, u) of the total equation u_x = f, u_y = g.
type Slope func(x, y, u float64) float64

// lift returns the field (1, 0, f) or (0, 1, g) on R^3 whose integral curves run along x or along y and stay
// tangent to the plane field du = f dx + g dy.
func lift(h Slope, alongX bool) flow.Field {
    return func(p []float64) []float64 {
        v := h(p[0], p[1], p[2])
        if alongX {
            return []float64{1, 0, v}
        }
        return []float64{0, 1, v}
    }
}

// SolveXY returns u(a, b) from u(0, 0) = u0 by following the plane field first along the x-axis to (a, 0) and then
// along the line x = a to (a, b), with n Runge-Kutta steps on each leg.
func SolveXY(f, g Slope, u0, a, b float64, n int) float64 {
    p := flow.Flow(lift(f, true), []float64{0, 0, u0}, a, n)
    return flow.Flow(lift(g, false), p, b, n)[2]
}

// SolveYX returns u(a, b) by following the plane field first along the y-axis and then along the line y = b.
func SolveYX(f, g Slope, u0, a, b float64, n int) float64 {
    p := flow.Flow(lift(g, false), []float64{0, 0, u0}, b, n)
    return flow.Flow(lift(f, true), p, a, n)[2]
}
```

For $u_x = yu$, $u_y = xu$ both orders give $u(1, 0.5) = e^{0.5} \approx 1.6487$ to $10^{-10}$, with $200$ steps on each leg. For the contact planes, $z_x = y$ and $z_y = 0$, the condition reads $1 = 0$. Along $x$ first, the program gives $z(a, b) = 0$, and along $y$ first it gives $z(a, b) = ab$. @fig:frb-total-equation shows the solution surface of the first example.

::: figure fig:frb-total-equation {fig=g4-frb-total-equation width=1.0}
The solution $u = e^{xy}$ of $u_x = yu$, $u_y = xu$ through $(0, 0, 1)$. (a) The surface over $\lvert x \rvert, \lvert y \rvert \le 1$, with small squares of the planes $du = yu \, dx + xu \, dy$ at a few points, which are tangent to the surface. (b) The two paths of the method from $(0, 0, 1)$ to the point over $(1, 0.5)$: along $x$ then $y$, and along $y$ then $x$. Both end at the height $e^{0.5}$.
:::

## Exact forms

When $f$ and $g$ do not depend on $u$, the system says $du = \omega$ for the $1$-form $\omega = f \, dx + g \, dy$ in the plane. The condition @eq:frb-compatibility becomes $f_y = g_x$, that is, $d\omega = 0$. So @prop:frb-total-equation says that a closed $1$-form is exact near each point. On a star-shaped open set the Poincaré lemma (@thm:drc-poincare-lemma) gives more: a solution on the whole set, the ray integral @eq:drc-ray-primitive. On $\mathbb{R}^2 \setminus \{0\}$ the angle form is closed and has local primitives, but no global one. The Frobenius theorem is local, and the passage from local to global is the subject of Chapter 10.

::: check chk:frb-pde
1. Is the system $u_x = u$, $u_y = x$ compatible?
2. Solve $u_x = 2x$, $u_y = 2y$ with $u(0, 0) = 0$ by the ray integral.
3. Solve $u_x = u$, $u_y = 0$ with $u(0, 0) = 2$ by the method of the proof.
:::
