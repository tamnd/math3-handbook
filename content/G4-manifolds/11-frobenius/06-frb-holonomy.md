---
title: "When Frobenius fails: parking a car"
---

A car on a flat lot has a position $(x, y)$, the middle of its rear axle, and a heading $\varphi$. Its configurations form the $3$-manifold $\mathbb{R}^2 \times S^1$. We use a simple model that can drive and can turn in place, like a wheelchair or a robot on two wheels. Driving is the field $V$, and steering is the field $S$:
$$ V = \cos\varphi \, \frac{\partial}{\partial x} + \sin\varphi \, \frac{\partial}{\partial y} , \qquad S = \frac{\partial}{\partial \varphi} . $$ {#eq:frb-car}
The wheels do not slide sideways, so the velocity of the car lies in the plane spanned by $V$ and $S$. This plane field is the kernel of $\theta = \sin\varphi \, dx - \cos\varphi \, dy$. A real car moves along combinations of $V$ and $S$ with a bounded turning rate, in the same plane field.

## The sideways motion

By @eq:vff-bracket-coordinates, with $S$ constant,
$$ [V, S] = -\frac{\partial V}{\partial \varphi} = \sin\varphi \, \frac{\partial}{\partial x} - \cos\varphi \, \frac{\partial}{\partial y} . $$ {#eq:frb-sideways}
This is the unit vector at a right angle to the heading, pointing to the right. It is the motion that the wheels forbid, since $\theta([V, S]) = 1$. So the plane field is not involutive. In fact $d\theta = \cos\varphi \, d\varphi \wedge dx + \sin\varphi \, d\varphi \wedge dy$ and $\theta \wedge d\theta = -dx \wedge dy \wedge d\varphi$, so $\theta$ is a contact form.

::: proposition prop:frb-parking (Parallel parking) {lean="none: this library has not stated it yet"}
From $p = (x, y, \varphi)$, the four moves drive $t$, steer $t$, drive $-t$, steer $-t$ end at $p + t^2 \, [V, S](p) + O(t^3)$. From $p = 0$ they end exactly at $\big( t(1 - \cos t), \, -t\sin t, \, 0 \big)$.
:::

::: proof
The flows are exact: driving for the time $t$ moves $(x, y, \varphi)$ to $(x + t\cos\varphi, \, y + t\sin\varphi, \, \varphi)$, and steering adds $t$ to $\varphi$. From $0$ the four moves give
$$ (t, 0, 0) , \quad (t, 0, t) , \quad (t - t\cos t, \, -t\sin t, \, t) , \quad (t - t\cos t, \, -t\sin t, \, 0) . $$
Since $t(1 - \cos t) = t^3/2 + O(t^5)$ and $t \sin t = t^2 + O(t^4)$, the gap is $(0, -t^2, 0) + O(t^3) = t^2 [V, S](0) + O(t^3)$. At a general point the first statement is @prop:vff-bracket-gap.
:::

So a short cycle of moves shifts the car sideways, by an amount of the second order in $t$. This is why parking in a tight space takes several moves back and forth: each cycle gains a little to the side. @fig:frb-parking draws one cycle.

::: figure fig:frb-parking {fig=g4-frb-parking width=1.0}
Parallel parking with the moves of @prop:frb-parking for $t = 0.8$. (a) The car in the plane at the start and after each of the four moves, with the path of the rear axle. It ends with the heading of the start, shifted by $t\sin t \approx 0.57$ to the right and by $t(1 - \cos t) \approx 0.24$ forward. (b) The same path in the configuration space with the coordinates $(x, y, \varphi)$, with the planes spanned by $V$ and $S$ at the corners. The dashed arrow joins the start to the end.
:::

::: algorithm alg:frb-parking (The gap of the parking moves)
Input: a configuration $p = (x, y, \varphi)$ and a time $t$.

1. Apply the exact flows of $V$, $S$, $-V$, $-S$ for the time $t$ in turn.
2. Subtract $p$ to get the gap, and compare the gap divided by $t^2$ with $[V, S](p)$ of @eq:frb-sideways.

Output: the gap, and the error of the quotient, which is $O(t)$.
:::

```go file=examples/G4/frobenius/frobenius.go region=parking
// Drive and Steer are the two motions of the car on R^2 x S^1 with the coordinates (x, y, phi):
// drive is V = cos phi d/dx + sin phi d/dy and steer is S = d/dphi.
func Drive(p []float64) []float64 { return []float64{math.Cos(p[2]), math.Sin(p[2]), 0} }

// Steer turns the car in place.
func Steer(p []float64) []float64 { return []float64{0, 0, 1} }

// DriveFlow and SteerFlow are the exact flows of the two fields.
func DriveFlow(p []float64, t float64) []float64 {
    return []float64{p[0] + t*math.Cos(p[2]), p[1] + t*math.Sin(p[2]), p[2]}
}

// SteerFlow turns the car by the angle t.
func SteerFlow(p []float64, t float64) []float64 { return []float64{p[0], p[1], p[2] + t} }

// Park returns the gap of the four moves drive t, steer t, drive -t, steer -t from p. By @prop:vff-bracket-gap it
// is t^2 [V, S](p) + O(t^3), and [V, S] = sin phi d/dx - cos phi d/dy is the sideways motion.
func Park(p []float64, t float64) []float64 {
    q := SteerFlow(DriveFlow(SteerFlow(DriveFlow(p, t), t), -t), -t)
    return []float64{q[0] - p[0], q[1] - p[1], q[2] - p[2]}
}

// Sideways returns [V, S](p) = (sin phi, -cos phi, 0).
func Sideways(p []float64) []float64 { return []float64{math.Sin(p[2]), -math.Cos(p[2]), 0} }
```

At $p = (0.3, -0.2, 0.7)$ the tests check that the error of the quotient stays below $2t$ and falls as $t$ halves, from $t = 0.1$ to $t = 0.025$. The heading returns exactly. From $0$ the gap matches the formula of @prop:frb-parking to $10^{-15}$.

## Chow's theorem

The bracket gave the car a third direction of motion, beyond $V$ and $S$. The following theorem says that brackets of enough order always let a curve tangent to a distribution reach every point.

::: theorem thm:frb-chow (Chow's theorem) {lean="none: the proof is long and is left to a later pass"}
Let $M$ be connected, and let $\mathcal{D}$ be a distribution on $M$ such that at each point $p$ the values at $p$ of the fields in $\mathcal{D}$ and of their iterated brackets span $T_pM$. Then any two points of $M$ are joined by a piecewise smooth curve tangent to $\mathcal{D}$.
:::

This is **Chow's theorem**, which we state without proof [@chow1939]. Rashevsky proved it independently a year earlier [@rashevsky1938]. The condition is the opposite of involutivity, where the brackets add nothing and the curves tangent to $\mathcal{D}$ stay in one leaf. For the car, $V$, $S$ and $[V, S]$ span the tangent space at each point, so every configuration can be reached from every other.

For the contact planes of @sec:frb-plane-fields the frame $X$, $Y$ and the bracket $-\partial/\partial z$ span, so Chow's theorem applies there too. Here we can see the curves. A curve tangent to $\ker(dz - y \, dx)$ has $dz = y \, dx$. So it is determined by its shadow in the plane of $(x, y)$ and its starting height. If the shadow is a closed loop, the height changes by $\oint y \, dx$, which by Green's theorem is minus the area enclosed by a loop that turns counterclockwise. To rise by $h$ from $(0, 0, 0)$, follow any closed loop with the clockwise area $h$.

::: check chk:frb-holonomy
1. Compute the gap of the four flows of $X$ and $Y$ of @eq:frb-contact-frame from a point $(x, y, z)$.
2. Lift the unit circle, traversed once counterclockwise from $(1, 0)$, to a curve tangent to $\ker(dz - y \, dx)$ from $(1, 0, 0)$. Where does it end?
3. Compute $[S, [V, S]]$ and $[V, [V, S]]$ for the car.
:::
