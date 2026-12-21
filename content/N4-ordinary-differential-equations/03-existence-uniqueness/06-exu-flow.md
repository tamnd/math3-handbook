---
title: The flow
---

N2 called a curve whose velocity is a given vector field a flow line (@def:flow-line). For a field that does not depend on time, the theorems of this chapter say that each point lies on exactly one maximal flow line. Moving every point along its flow line for the same time gives a map of the space into itself. This section studies these maps.

## Autonomous systems

Let $W \subseteq \mathbb{R}^n$ be open, and let $\mathbf{f} \colon W \to \mathbb{R}^n$ be locally Lipschitz. The system
$$ \mathbf{x}' = \mathbf{f}(\mathbf{x}) $$ {#eq:exu-autonomous}
is autonomous, as in Chapter 1: the right side does not depend on $t$. It is a system on $U = \mathbb{R} \times W$, and the right side is locally Lipschitz there. As for one equation, a shift in time maps solutions to solutions: if $\mathbf{x}$ solves @eq:exu-autonomous on $J$, then $t \mapsto \mathbf{x}(t + s)$ solves it on $J - s$. A shift of a maximal solution is maximal. So the maximal solution with $\mathbf{x}(t_0) = \boldsymbol{\xi}$ is the shift by $t_0$ of the one with $\mathbf{x}(0) = \boldsymbol{\xi}$, and it is enough to start at time $0$.

::: definition def:exu-flow (The flow)
For $\boldsymbol{\xi} \in W$ let $J(\boldsymbol{\xi})$ be the maximal interval of the solution of @eq:exu-autonomous with $\mathbf{x}(0) = \boldsymbol{\xi}$, and let $\varphi_t(\boldsymbol{\xi})$ be the value of this solution at the time $t \in J(\boldsymbol{\xi})$. The map $(t, \boldsymbol{\xi}) \mapsto \varphi_t(\boldsymbol{\xi})$, on the set $\Omega$ of the pairs with $\boldsymbol{\xi} \in W$ and $t \in J(\boldsymbol{\xi})$, is the **flow** of @eq:exu-autonomous. The map $\varphi_t$ is the time-$t$ map.
:::

::: lean def:exu-flow
:::

So $t \mapsto \varphi_t(\boldsymbol{\xi})$ is the maximal solution through $\boldsymbol{\xi}$, and $\boldsymbol{\xi} \mapsto \varphi_t(\boldsymbol{\xi})$ moves all points by the time $t$. The time-$t$ map is defined on the points $\boldsymbol{\xi}$ with $t \in J(\boldsymbol{\xi})$. When all solutions exist for all time, $\Omega = \mathbb{R} \times W$, and each $\varphi_t$ is defined on all of $W$.

::: example ex:exu-flow-quadratic (The flow of $x' = x^2$)
For $x' = x^2$ on $W = \mathbb{R}$, @ex:exu-quadratic-maximal gives
$$ \varphi_t(\xi) = \frac{\xi}{1 - t\xi} , \qquad J(\xi) = \begin{cases} (-\infty, 1/\xi) & \xi > 0 , \\ \mathbb{R} & \xi = 0 , \\ (1/\xi, \infty) & \xi < 0 . \end{cases} $$
For $t > 0$ the time-$t$ map is defined on $(-\infty, 1/t)$, and it maps this interval onto $(-1/t, \infty)$. A direct computation gives $\varphi_s(\varphi_t(\xi)) = \xi/(1 - (s + t)\xi) = \varphi_{s + t}(\xi)$ wherever both sides are defined.
:::

## The group property

::: theorem thm:exu-flow (The flow property)
Let $\mathbf{f} \colon W \to \mathbb{R}^n$ be locally Lipschitz, with the flow $\varphi$. Then:

1. $\varphi_0(\boldsymbol{\xi}) = \boldsymbol{\xi}$ for all $\boldsymbol{\xi} \in W$.
2. Let $\boldsymbol{\xi} \in W$ and $s \in J(\boldsymbol{\xi})$. Then $J(\varphi_s(\boldsymbol{\xi})) = J(\boldsymbol{\xi}) - s$, and
$$ \varphi_t(\varphi_s(\boldsymbol{\xi})) = \varphi_{t + s}(\boldsymbol{\xi}) \qquad \text{for all } t \in J(\boldsymbol{\xi}) - s . $$ {#eq:exu-group}
3. If $J(\boldsymbol{\xi}) = \mathbb{R}$ for all $\boldsymbol{\xi} \in W$, then each $\varphi_t$ is a bijection of $W$ onto itself, with the inverse $\varphi_{-t}$.
:::

::: proof
Part 1 is the initial condition. For part 2, let $\boldsymbol{\eta} = \varphi_s(\boldsymbol{\xi})$. The map $\mathbf{y}(t) = \varphi_{t + s}(\boldsymbol{\xi})$ is a shift of the maximal solution through $\boldsymbol{\xi}$, so it is a maximal solution, on $J(\boldsymbol{\xi}) - s$. Its value at $t = 0$ is $\boldsymbol{\eta}$. By @thm:exu-maximal there is only one maximal solution with $\mathbf{x}(0) = \boldsymbol{\eta}$, so $\mathbf{y}$ is it. So its interval $J(\boldsymbol{\xi}) - s$ is $J(\boldsymbol{\eta})$, and $\varphi_t(\boldsymbol{\eta}) = \mathbf{y}(t) = \varphi_{t + s}(\boldsymbol{\xi})$.

For part 3, part 2 with $t = -s$ gives $\varphi_{-s}(\varphi_s(\boldsymbol{\xi})) = \varphi_0(\boldsymbol{\xi}) = \boldsymbol{\xi}$ for all $s$ and $\boldsymbol{\xi}$. With $-s$ in place of $s$ also $\varphi_s(\varphi_{-s}(\boldsymbol{\xi})) = \boldsymbol{\xi}$. So $\varphi_s$ and $\varphi_{-s}$ are inverse maps of $W$.
:::

When all solutions exist for all time, the maps $\varphi_t$ form a group under composition, and $t \mapsto \varphi_t$ turns the sum of times into the composition of maps. For the linear system $\mathbf{x}' = A\mathbf{x}$ of Chapter 2 the flow is $\varphi_t(\boldsymbol{\xi}) = e^{tA}\boldsymbol{\xi}$, and @eq:exu-group is the rule $e^{(t + s)A} = e^{tA}e^{sA}$ of @eq:lsys-group.

The flow of the reversed field is the flow backward in time. If $\mathbf{x}$ solves $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, then $\mathbf{y}(t) = \mathbf{x}(-t)$ solves $\mathbf{y}' = -\mathbf{f}(\mathbf{y})$. So the flow $\psi$ of $-\mathbf{f}$ is $\psi_t = \varphi_{-t}$, on the reflected intervals. A statement about $t \to \omega_+$ for the field $-\mathbf{f}$ is a statement about $t \to \omega_-$ for $\mathbf{f}$, and we often prove only one of the two.

Chapter 4 proves that the set $\Omega$ is open and that $\varphi$ is continuous on it, and of class $C^1$ when $\mathbf{f}$ is. For a field with a global Lipschitz constant $L$ the continuity follows from @thm:cmap-dependence: two solutions that start at $\boldsymbol{\xi}$ and $\boldsymbol{\eta}$ satisfy $\lVert \varphi_t(\boldsymbol{\xi}) - \varphi_t(\boldsymbol{\eta}) \rVert \le e^{L|t|} \lVert \boldsymbol{\xi} - \boldsymbol{\eta} \rVert$. @fig:exu-flow-map shows a time-$t$ map of the pendulum: it moves a disc of initial states and deforms it, but it keeps its area.

::: figure fig:exu-flow-map {fig=n4-exu-flow-map width=0.85}
The flow of the pendulum $x_1' = x_2$, $x_2' = -\sin x_1$ carries the disc of radius $0.3$ about $(0, 1.5)$ (grey) to its images at the times $1$, $2$ and $3$ (blue, orange, green). The thin curves are the orbits of the centre and of two points of the edge. The points near the separatrix through $(\pm\pi, 0)$ move more slowly than the others, so the disc is drawn out along the orbits. The four regions have the same area, as Chapter 4 proves with Liouville's formula.
:::

The figure was computed with the following algorithm, which the later chapters use for their phase portraits. It applies the time-$t$ map to a grid of initial points, or to the points of a curve, by the classical Runge-Kutta method (@alg:foe-rk4).

::: algorithm alg:exu-flow-grid (The time-$t$ map on a grid)
1. given a planar field $\mathbf{f}$, a time $t$, a number $n$ of steps, a radius $R$, and the grid points $\mathbf{p}_{ij} = (x_0 + i\,\Delta x, \, y_0 + j\,\Delta y)$
2. set $h = t/n$
3. for each grid point $\mathbf{p}_{ij}$
4. | set $\mathbf{q} = \mathbf{p}_{ij}$
5. | repeat $n$ times: replace $\mathbf{q}$ by one step of @alg:foe-rk4 of size $h$ for $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, and stop with "escaped" if $\lVert \mathbf{q} \rVert > R$
6. | record $\mathbf{q}$ as the approximation of $\varphi_t(\mathbf{p}_{ij})$
7. return the recorded points
:::

A negative $t$ gives a negative step and the backward flow. The test in step 5 matters because $\varphi_t(\mathbf{p})$ need not exist: by @cor:exu-blowup-strip the norm of a solution with $\omega_+ < t$ grows without bound, and the radius $R$ catches it. The test can not prove a blow-up, and a solution that is only large is reported as escaped as well.

```go file=examples/N4/flow/flow.go region=map
h := t / float64(n)
q = append([]float64(nil), p...)
for k := 0; k < n; k++ {
    q = rk.RK4(f, float64(k)*h, q, h)
    if norm(q) > r || math.IsNaN(norm(q)) {
        return q, false
    }
}
return q, true
```

The tests of the program check the rotation $x' = -y$, $y' = x$, whose time-$t$ map is the rotation by the angle $t$. They also check the group property @eq:exu-group for the pendulum, and the escape of an orbit of $x' = x^2$ before the blow-up time.

## Orbits

::: definition def:exu-orbit (Orbit)
The **orbit** of a point $\boldsymbol{\xi} \in W$ is the set $\{ \varphi_t(\boldsymbol{\xi}) : t \in J(\boldsymbol{\xi}) \}$ of the points of its maximal solution. The parts with $t \ge 0$ and with $t \le 0$ are the forward and the backward orbit.
:::

::: lean def:exu-orbit
:::

The orbit forgets the time: it is the image of the solution, not its graph. The graph lies in $\mathbb{R} \times W$, and the orbit lies in $W$. In the plane, the phase portraits of Chapter 2 show orbits, with an arrow for the direction of time. An equilibrium, a point with $\mathbf{f}(\boldsymbol{\xi}) = \mathbf{0}$, has the constant solution, and its orbit is the single point $\boldsymbol{\xi}$.

::: proposition prop:exu-orbits-disjoint (Orbits do not cross)
Two orbits of @eq:exu-autonomous are equal or disjoint. In particular, an orbit that is not an equilibrium never reaches an equilibrium in finite time.
:::

::: proof
Let the orbits of $\boldsymbol{\xi}$ and $\boldsymbol{\eta}$ share a point: $\varphi_s(\boldsymbol{\xi}) = \varphi_r(\boldsymbol{\eta})$. By @thm:exu-flow the orbit of the point $\boldsymbol{\zeta} = \varphi_s(\boldsymbol{\xi})$ is $\{ \varphi_{t + s}(\boldsymbol{\xi}) : t \in J(\boldsymbol{\xi}) - s \}$, which is the orbit of $\boldsymbol{\xi}$. In the same way it is the orbit of $\boldsymbol{\eta}$. If the orbit of $\boldsymbol{\xi}$ contains an equilibrium $\mathbf{p}$, then it is the orbit of $\mathbf{p}$, which is $\{\mathbf{p}\}$, so $\boldsymbol{\xi} = \mathbf{p}$.
:::

The proposition is the reason why orbits in a portrait never cross. A solution can tend to an equilibrium as $t \to \infty$, as the solutions of a stable node do, but it can not reach it. For a system that is not autonomous the images of two solutions in $\mathbb{R}^n$ can cross, since two solutions can pass through one point at different times with different velocities. Only their graphs in $\mathbb{R} \times \mathbb{R}^n$ stay apart.

## Invariant sets

::: definition def:exu-invariant (Invariant set)
A set $S \subseteq W$ is an **invariant set** of @eq:exu-autonomous if the orbit of each point of $S$ lies in $S$: $\varphi_t(\boldsymbol{\xi}) \in S$ for all $\boldsymbol{\xi} \in S$ and $t \in J(\boldsymbol{\xi})$. It is positively invariant if this holds for $t \ge 0$.
:::

::: lean def:exu-invariant
:::

Each orbit is invariant, and so is each union of orbits. An equilibrium is invariant, and so is the set of the points whose solutions tend to it as $t \to \infty$. The complement of an invariant set is invariant, since orbits are equal or disjoint. For the linear saddle of Chapter 2 the two eigenlines are invariant, and the four open quadrants between them are invariant too. For the models of two populations in Chapters 9 and 11 the open quadrant $x > 0$, $y > 0$ is invariant, and this says that the populations stay positive. Positive invariance is weaker. A closed disc into which the field points at each point of its edge is positively invariant (@exr:exu-sublevel): solutions can enter it but not leave it.

::: check chk:exu-flow
1. Find the flow of $x' = 1 + x^2$ on $\mathbb{R}$, and check @eq:exu-group.
2. Two solutions of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ pass through the same point, the first at the time $0$ and the second at the time $5$. How are the two solutions related?
3. For $x' = x(1 - x)$ on $\mathbb{R}$, list the orbits and say which intervals are invariant.
:::
