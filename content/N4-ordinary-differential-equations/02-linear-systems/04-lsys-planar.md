---
title: Planar linear systems
---

For a system in the plane, $\mathbf{x}' = A\mathbf{x}$ with a real $2 \times 2$ matrix $A$, we can draw all solutions in one picture. Each solution $\mathbf{x}(t)$ traces a curve in the plane, its orbit, and an arrow on the curve shows the direction of time. The **phase portrait** of the system is the plane with a selection of orbits that shows the behaviour of all of them. A1 drew four such portraits (@fig:phase-gallery). This section names them, adds the cases that A1 left out, and proves that the trace and the determinant decide which picture we get.

The orbits do not cross. If two orbits met at a point $\mathbf{p}$, with $\mathbf{x}(t_1) = \mathbf{y}(t_2) = \mathbf{p}$, then $t \mapsto \mathbf{y}(t + t_2 - t_1)$ would be a solution with the value $\mathbf{p}$ at $t_1$, and by @thm:lsys-exp-solution it equals $\mathbf{x}$. So the two orbits are the same curve. The origin is always an equilibrium, and if $\det A \ne 0$ it is the only one.

## The four types

Let $\lambda_1$ and $\lambda_2$ be the eigenvalues of $A$, and assume $\det A = \lambda_1 \lambda_2 \ne 0$.

::: definition def:lsys-saddle (Saddle)
The equilibrium $\mathbf{0}$ of $\mathbf{x}' = A\mathbf{x}$ is a **saddle** if the eigenvalues are real with $\lambda_1 < 0 < \lambda_2$.
:::

::: lean def:lsys-saddle
:::

For a saddle, let $\mathbf{v}_1$ and $\mathbf{v}_2$ be eigenvectors. The solutions on the line of $\mathbf{v}_1$ go to $\mathbf{0}$, and those on the line of $\mathbf{v}_2$ go away from it. In the coordinates $\mathbf{x} = y_1 \mathbf{v}_1 + y_2 \mathbf{v}_2$ the solutions are $y_1 = c_1 e^{\lambda_1 t}$ and $y_2 = c_2 e^{\lambda_2 t}$, so $|y_1|^{\lambda_2} |y_2|^{-\lambda_1} = |c_1|^{\lambda_2} |c_2|^{-\lambda_1}$ is constant along each solution. The orbits off the two lines are curves like hyperbolas: they come in along the line of $\mathbf{v}_1$ and leave along the line of $\mathbf{v}_2$. @fig:lsys-saddle shows them.

::: figure fig:lsys-saddle {fig=n4-lsys-saddle width=0.55}
The phase portrait of the saddle $\mathbf{x}' = A\mathbf{x}$ with $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$, eigenvalues $3$ and $-1$. The eigenlines (accent) carry the solutions that go straight out along $(1, 2)$ and straight in along $(1, -2)$. All other orbits come in near the stable line and leave near the unstable line.
:::

::: definition def:lsys-node (Node)
The equilibrium $\mathbf{0}$ is a **node** if the eigenvalues are real and of the same sign. It is a stable node if both are negative and an unstable node if both are positive. A node with $\lambda_1 = \lambda_2$ is a [star node]{.idx} if $A = \lambda_1 I$, and a [degenerate node]{.idx} otherwise.
:::

::: lean def:lsys-node
:::

Take a stable node with $\lambda_1 < \lambda_2 < 0$ and eigenvectors $\mathbf{v}_1$ and $\mathbf{v}_2$. In the solution $c_1 e^{\lambda_1 t}\mathbf{v}_1 + c_2 e^{\lambda_2 t}\mathbf{v}_2$, both terms decay, and the first decays faster. If $c_2 \ne 0$, then
$$ \frac{\mathbf{x}(t)}{e^{\lambda_2 t}} = c_1 e^{(\lambda_1 - \lambda_2)t}\mathbf{v}_1 + c_2 \mathbf{v}_2 \to c_2 \mathbf{v}_2 , $$
so the solution enters $\mathbf{0}$ tangent to the line of $\mathbf{v}_2$, the eigenvector of the slower decay. Only the two solutions on the line of $\mathbf{v}_1$ come in along $\mathbf{v}_1$. For a star node all solutions are $e^{\lambda t}\mathbf{x}_0$ and the orbits are rays. For a degenerate node, @ex:lsys-double and @fig:lsys-jordan-shear show that the solutions turn and enter along the one eigenline. @fig:lsys-nodes shows the three kinds.

::: figure fig:lsys-nodes {fig=n4-lsys-nodes width=1}
Three stable nodes. (a) $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ with eigenvalues $-1$ and $-3$: the orbits enter tangent to the slow eigenline $(1, 1)$. (b) The star node $A = -I$: the orbits are rays. (c) The degenerate node $A = \begin{bmatrix} -1 & 1 \\ 0 & -1 \end{bmatrix}$: one eigenline, and the orbits turn to enter along it.
:::

::: definition def:lsys-focus (Focus)
The equilibrium $\mathbf{0}$ is a **focus**, or spiral point, if the eigenvalues are $a \pm ib$ with $b \ne 0$ and $a \ne 0$. It is stable if $a < 0$ and unstable if $a > 0$.
:::

::: lean def:lsys-focus
:::

::: definition def:lsys-center (Center)
The equilibrium $\mathbf{0}$ is a **center** if the eigenvalues are $\pm ib$ with $b \ne 0$.
:::

::: lean def:lsys-center
:::

By @prop:lsys-real-pair, in the coordinates of the basis $(\mathbf{u}, \mathbf{w})$ each solution is $e^{at}$ times a rotation at the angular speed $b$. So in these coordinates the orbits of a focus are logarithmic spirals $r = r_0 e^{-(a/b)\theta}$, and the orbits of a center are circles. In the original coordinates the circles become ellipses and the spirals are distorted, as @fig:lsys-spirals shows. A spiral still winds around $\mathbf{0}$ infinitely often, and an ellipse is still a closed orbit: each solution of a center is periodic with the period $2\pi/b$.

The direction of rotation can be read from $A$ directly. In polar coordinates the angle of a solution changes at the rate
$$ \theta' = \frac{x_1 x_2' - x_2 x_1'}{x_1^2 + x_2^2} = \frac{a_{21} x_1^2 + (a_{22} - a_{11}) x_1 x_2 - a_{12} x_2^2}{x_1^2 + x_2^2} . $$
The quadratic form in the numerator has the discriminant $(a_{22} - a_{11})^2 + 4a_{12}a_{21} = T^2 - 4D$, in the notation of the next part, and this is negative for a focus and a center. So the form has one sign on the whole plane without $\mathbf{0}$, the sign of its value $a_{21}$ at $(1, 0)$. The rotation is counterclockwise if $a_{21} > 0$ and clockwise if $a_{21} < 0$.

::: figure fig:lsys-spirals {fig=n4-lsys-spirals width=0.75}
(a) The stable focus $A = \begin{bmatrix} -1 & -4 \\ 1 & -1 \end{bmatrix}$ of @ex:lsys-spiral-exp, eigenvalues $-1 \pm 2i$. The orbits wind counterclockwise into $\mathbf{0}$, since $a_{21} = 1 > 0$. (b) The center $A = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$, eigenvalues $\pm 2i$. The orbits are the ellipses $4x_1^2 + x_2^2 = \text{const}$, run clockwise.
:::

## The trace-determinant plane

The characteristic polynomial of $A$ is $x^2 - Tx + D$ with $T = \operatorname{tr} A$ and $D = \det A$. Its roots are
$$ \lambda_{1,2} = \frac{T}{2} \pm \sqrt{\frac{T^2}{4} - D} , $$ {#eq:lsys-eigen-td}
so the two numbers $T$ and $D$ fix the eigenvalues and hence the type of the equilibrium. The **trace-determinant plane** is the plane with the coordinates $(T, D)$, in which each $2 \times 2$ matrix is a point.

::: theorem thm:lsys-classification (Classification of planar systems)
Let $A$ be a real $2 \times 2$ matrix with $T = \operatorname{tr} A$ and $D = \det A \ne 0$. The equilibrium $\mathbf{0}$ of $\mathbf{x}' = A\mathbf{x}$ is

1. a saddle if $D < 0$;
2. a node if $0 < D < T^2/4$, and a star node or a degenerate node if $D = T^2/4$;
3. a focus if $D > T^2/4$ and $T \ne 0$;
4. a center if $D > 0$ and $T = 0$.

In the cases 2 and 3 the equilibrium is stable when $T < 0$ and unstable when $T > 0$. All solutions tend to $\mathbf{0}$ as $t \to \infty$ exactly when $T < 0$ and $D > 0$.
:::

::: proof
The product of the eigenvalues is $D$ and their sum is $T$. If $T^2/4 - D \ge 0$, the eigenvalues are real by @eq:lsys-eigen-td. Then $D < 0$ means opposite signs, a saddle, and $D > 0$ means equal signs, a node, whose sign is the sign of $T$; the eigenvalues are equal exactly when $D = T^2/4$. If $T^2/4 - D < 0$, then $D > 0$ and the eigenvalues are $T/2 \pm ib$ with $b \ne 0$: a focus if $T \ne 0$ and a center if $T = 0$, stable when $T < 0$. These cases cover all $(T, D)$ with $D \ne 0$. The last statement is @cor:dyn-trace-det; it also follows from the descriptions above, since the solutions tend to $\mathbf{0}$ for stable nodes and foci, and not for saddles, unstable types or centers.
:::

::: lean thm:lsys-classification
:::

@fig:lsys-trace-det draws the classification. The line $D = 0$ and the parabola $D = T^2/4$ cut the plane into regions, and the positive $D$ axis carries the centers.

::: figure fig:lsys-trace-det {fig=n4-lsys-trace-det width=1}
The trace-determinant plane. Below the axis $D = 0$ lie the saddles. Above it, the parabola $D = T^2/4$ (accent) separates the nodes (outside) from the foci (inside), and the half-axis $T = 0$, $D > 0$ carries the centers. The left half is stable, the right half unstable. A small portrait sits in each region.
:::

A point in the open regions of the plane stays in its region when the entries of $A$ change a little, since $T$ and $D$ depend continuously on the entries. So saddles, nodes with distinct eigenvalues and foci keep their type under small changes. A center does not: a small change of $A$ makes $T \ne 0$, and the closed orbits open into spirals. Neither do the star and degenerate nodes on the parabola. Chapter 10 returns to this point, because it decides when a nonlinear system near an equilibrium looks like its linear part.

## The degenerate cases

If $D = 0$, then $0$ is an eigenvalue and the kernel of $A$ is a line or the whole plane of equilibria. If $A = 0$ every point is an equilibrium. If $A \ne 0$ and $T \ne 0$, the other eigenvalue is $T$ with an eigenvector $\mathbf{v}$, and the solutions are $\mathbf{x}(t) = \mathbf{p} + c e^{Tt}\mathbf{v}$ with $\mathbf{p}$ in the kernel. They run on parallel lines toward the line of equilibria if $T < 0$, and away from it if $T > 0$. If $A \ne 0$ and $T = D = 0$, then $A^2 = 0$, the solutions are $\mathbf{x}_0 + tA\mathbf{x}_0$, and the picture is the shear of @fig:lsys-jordan-shear.

## Classifying by program

The classification is a few comparisons. The program below returns the type and whether all solutions tend to $\mathbf{0}$. It treats values within a tolerance $\varepsilon$ of the line, the parabola or the axis as on it. Computed traces and determinants carry rounding errors, and a test for exact equality would almost never report a center.

::: algorithm alg:lsys-classify (The type of a planar system)
1. $\Delta \gets T^2 - 4D$
2. if $|D| \le \varepsilon$: return degenerate
3. if $D < 0$: return saddle
4. if $|T| \le \varepsilon$: return center
5. if $|\Delta| \le \varepsilon$: return degenerate or star node, stable if $T < 0$
6. if $\Delta > 0$: return node, stable if $T < 0$
7. return focus, stable if $T < 0$
:::

```go file=examples/N4/linear/linear.go region=classify
disc := tr*tr - 4*det
switch {
case math.Abs(det) <= eps:
    return Degenerate, false
case det < 0:
    return Saddle, false
case math.Abs(tr) <= eps:
    return Center, false
case math.Abs(disc) <= eps:
    return DegenerateNode, tr < 0
case disc > 0:
    return Node, tr < 0
default:
    return Focus, tr < 0
}
```

::: pitfall pit:lsys-portrait-not-graph
A phase portrait does not show time. Two solutions on the same spiral can be far apart in time, and the length of an arc says nothing about how long the solution takes to run along it. To see the time, plot the coordinates against $t$, as in @fig:lsys-opening.
:::

::: check chk:lsys-planar
1. Classify $\mathbf{x}' = A\mathbf{x}$ for $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and for $A = \begin{bmatrix} -1 & 2 \\ -2 & -1 \end{bmatrix}$.
2. For which $c \ge 0$ is the spring $y'' + cy' + y = 0$ a focus, a node or a center?
3. A saddle has the eigenvalues $-1$ and $2$. Along which eigenline do the orbits leave a neighbourhood of $\mathbf{0}$?
:::
