---
title: Phase portraits
---

In this chapter $W$ is an open set in $\mathbb{R}^2$ and $\mathbf{f} = (f, g) \colon W \to \mathbb{R}^2$ is of class $C^1$. We study the autonomous system
$$ x' = f(x, y) , \qquad y' = g(x, y) . $$ {#eq:phpl-system}
Through each point of $W$ passes exactly one orbit (@def:exu-orbit), and two orbits are equal or disjoint (@prop:exu-orbits-disjoint). The phase portrait of the system is the picture of $W$ cut into its orbits. This section shows how to sketch it by hand and how a program draws it.

## Three kinds of orbits

Let $\mathbf{x}$ be a maximal solution of @eq:phpl-system. If $\mathbf{x}$ is constant, its orbit is an equilibrium, a point $\mathbf{p}$ with $\mathbf{f}(\mathbf{p}) = \mathbf{0}$. If $\mathbf{x}(t_1) = \mathbf{x}(t_2)$ for some $t_1 < t_2$ and $\mathbf{x}$ is not constant, then by @exr:exu-periodic the solution is periodic and its orbit is a closed curve. Otherwise $\mathbf{x}$ is injective, and its orbit is a curve that never returns to a point it has passed. So there are three kinds of orbits: points, closed curves and injective curves. A closed orbit cannot shrink to a point or cross itself, since the field does not vanish on it.

In the plane a closed orbit is a strong constraint. It is a simple closed curve, so by the Jordan curve theorem (@thm:jordan-curve) it cuts the plane into an inside and an outside. An orbit that starts inside stays inside, since it cannot cross the closed orbit. This is the reason why planar systems are much simpler than systems in $\mathbb{R}^3$, and it is behind most results of this chapter and the next.

## Drawing a portrait by hand

A sketch of the portrait follows five steps.

1. Find the equilibria, the solutions of $f(x, y) = 0$ and $g(x, y) = 0$.
2. Find the type of each equilibrium $\mathbf{p}$ from the Jacobian matrix $D\mathbf{f}(\mathbf{p})$ by @thm:lsys-classification. Near a saddle, a node or a focus the portrait looks like that of the linear system $\mathbf{u}' = D\mathbf{f}(\mathbf{p}) \mathbf{u}$, as Chapter 9 proves. A center of the linear system can turn into a spiral, so for it the linear type decides nothing.
3. Draw the nullclines, the curves $f = 0$, where the field is vertical, and $g = 0$, where it is horizontal. @sec:phpl-nullclines treats them.
4. In each region between the nullclines, find the signs of $f$ and $g$, and mark the direction of the field.
5. Find the special orbits: invariant lines, closed orbits from a first integral, and the orbits that enter or leave each saddle.

The orbits of the last step have a name. An orbit that tends to a saddle as $t \to \infty$ or as $t \to -\infty$, other than the saddle itself, is a **separatrix**. A saddle has four of them, two that come in along the eigenvector of the negative eigenvalue and two that leave along the eigenvector of the positive one. Chapter 9 proves this with the stable manifold theorem. The separatrices separate orbits that behave in different ways, as the accent curves of @fig:phpl-opening separate swings from rotations.

::: example ex:phpl-duffing (A damped double well)
Consider the Duffing equation $x'' + \frac14 x' = x - x^3$, the motion of a ball in a valley with two wells and friction. As a system it is
$$ x' = y , \qquad y' = x - x^3 - \tfrac14 y . $$ {#eq:phpl-duffing}
Step 1: $y = 0$ and $x - x^3 = 0$ give the equilibria $(0, 0)$ and $(\pm 1, 0)$. Step 2: the Jacobian matrix is $\begin{pmatrix} 0 & 1 \\ 1 - 3x^2 & -\frac14 \end{pmatrix}$. At $(0, 0)$ its determinant is $-1$, so the origin is a saddle, with the eigenvalues $0.883$ and $-1.133$. At $(\pm 1, 0)$ the trace is $-\frac14$ and the determinant is $2$, so both are stable foci, with the eigenvalues $-0.125 \pm 1.409 i$. Step 3: the nullcline of $x'$ is the axis $y = 0$, and that of $y'$ is the cubic $y = 4(x - x^3)$. Step 4: above the axis $x$ increases and below it $x$ decreases; above the cubic $y$ decreases and below it $y$ increases. Step 5: the energy $E = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ satisfies $\frac{d}{dt} E = -\frac14 y^2 \le 0$, so it decreases along each orbit. The two separatrices that enter the saddle divide the plane into the orbits that end at $(1, 0)$ and those that end at $(-1, 0)$.
:::

The friction makes every orbit lose energy, and the separatrices into the saddle wind out between the two families. A sketch by hand can show this only roughly. @fig:phpl-duffing shows the portrait drawn by the program below.

## A portrait drawn by a program

A program draws a portrait by following orbits from many initial points. It must stop each orbit at some time. An orbit that leaves the window no longer matters, and an orbit that approaches an equilibrium moves slower and slower and would use many steps for nothing.

::: algorithm alg:phpl-portrait (A phase portrait from a grid)
1. input: the field $\mathbf{f}$, a window $[x_0, x_1] \times [y_0, y_1]$, the grid sizes $n_x$, $n_y$, a step $h > 0$, a number $N$ of steps and a speed $\varepsilon > 0$
2. for each center $\mathbf{p}$ of a cell of the $n_x$ by $n_y$ grid of the window:
3. $\quad$ follow the solution from $\mathbf{p}$ with $N$ steps of @alg:foe-rk4 of size $-h$, and stop before a step at a point where $\lVert \mathbf{f} \rVert < \varepsilon$ and after a step that leaves the window
4. $\quad$ do the same with the step $h$
5. $\quad$ join the two pieces, the backward one reversed, into one polyline
6. return the polylines
:::

The Go package `phase` of this volume has the method as `Portrait`. Step 3 is the function `Orbit`, with these lines.

```go file=examples/N4/phase/phase.go region=orbit
pts := [][2]float64{p}
y := []float64{p[0], p[1]}
for k := 0; k < n; k++ {
    v := f(0, y)
    if math.Hypot(v[0], v[1]) < eps {
        break // near an equilibrium
    }
    y = rk.RK4(f, 0, y, h)
    if !b.Contains(y) {
        break // left the frame
    }
    pts = append(pts, [2]float64{y[0], y[1]})
}
return pts
```

The test of the speed does not prove that the orbit tends to an equilibrium. It only says that the orbit is slow, and the program leaves the conclusion to the reader of the picture.

::: figure fig:phpl-duffing {fig=n4-phpl-duffing width=1.0}
The portrait of the damped Duffing system @eq:phpl-duffing on $[-2, 2] \times [-1.6, 1.6]$. Orbits from a grid (grey) spiral into the foci $(\pm 1, 0)$ (dots). The two separatrices that enter the saddle $(0, 0)$ (accent) wind between the orbits that end at $(1, 0)$ and those that end at $(-1, 0)$. The two that leave the saddle (dashed) end at the foci.
:::

::: pitfall pit:phpl-grid-misses (A grid misses the separatrices)
Orbits from a grid almost never start on a separatrix, since a separatrix is a curve and the grid points miss it. The picture then shows two families of orbits with a gap between them, and the reader must guess the boundary. Compute the separatrices on their own: start at $\mathbf{p} \pm \delta \mathbf{v}$ for a saddle $\mathbf{p}$, a small $\delta$ and an eigenvector $\mathbf{v}$ of $D\mathbf{f}(\mathbf{p})$. Follow the orbit forward for the eigenvector of the positive eigenvalue and backward for the negative one.
:::

::: check chk:phpl-portraits
1. Find the equilibria of $x' = y$, $y' = -x + x^2$ and their types.
2. Can an orbit of a planar system be a figure eight that passes twice through one point where $\mathbf{f} \ne \mathbf{0}$?
3. In @ex:phpl-duffing, in which direction does the field point at the point $(\frac12, 1)$?
:::
