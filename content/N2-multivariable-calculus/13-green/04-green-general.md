---
title: The general theorem
---

So far the region came first, and its boundary followed. In many problems a closed curve comes first, and we ask about the region that it encloses. For this the curve must not cross itself.

::: definition def:simple-closed-curve (Simple closed curve)
A **simple closed curve** is a curve $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$ with $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$ that is injective on $[a, b)$.
:::

::: lean def:simple-closed-curve
:::

A circle, the boundary of a rectangle and the boundary of a convex polygon are simple closed curves. A figure eight is a closed curve but not a simple one, since it passes through its centre twice.

It seems clear that a simple closed curve cuts the plane into an inside and an outside. For a general continuous curve this is a hard theorem.

::: theorem thm:jordan-curve (Jordan curve theorem)
Let $C$ be the trace of a simple closed curve in $\mathbb{R}^2$. Then $\mathbb{R}^2 \setminus C$ is the union of two disjoint open sets that are path connected, the [inside]{.idx} of $C$, which is bounded, and the [outside]{.idx} of $C$, which is not bounded. The curve $C$ is the boundary of each of them.
:::

We do not prove the **Jordan curve theorem**. For a polygon there is a short proof, which counts the crossings of a ray with the sides, and for a piecewise $C^1$ curve the proof is longer but uses no new ideas. For a continuous curve the proof needs the tools of topology.

With the inside of the curve in hand, we can state Green's theorem in its general form. The region $D$ is the inside of a curve together with the curve, and $\partial D$ is the curve run with $D$ on its left. Equivalently, the winding number of $\partial D$ around each point inside is $+1$ (@def:winding-number). A region can also have holes, each of them the inside of another simple closed curve.

::: theorem thm:green-general (Green's theorem)
Let $C_0, C_1, \dots, C_k$ be piecewise $C^1$ simple closed curves that do not meet, such that $C_1, \dots, C_k$ lie inside $C_0$ and each $C_i$ with $i \ge 1$ lies outside the other curves $C_j$ with $j \ge 1$. Let $D$ be the set of points that lie on $C_0$ or inside it, and do not lie inside any $C_i$ with $i \ge 1$. Let $\mathbf{F} = (P, Q)$ be of class $C^1$ on an open set that contains $D$. Then
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA , $$
where $\partial D$ consists of $C_0$ run counterclockwise and of $C_1, \dots, C_k$ run clockwise.
:::

When $D$ can be cut into finitely many elementary regions, the theorem is @prop:green-pieces. This covers the regions of this book and of nearly all applications. The general proof approximates $D$ by unions of small squares of a grid, as in @fig:green-circulation-cells, and controls the error near the boundary curve. We do not give it.

## The angle field

The theorem needs a field of class $C^1$ on all of $D$, holes excluded. The angle field of Chapter 12 shows what happens when this fails. It is
$$ \mathbf{A}(x, y) = \Big( \frac{-y}{x^2 + y^2}, \ \frac{x}{x^2 + y^2} \Big) \quad \text{on } \mathbb{R}^2 \setminus \{ \mathbf{0} \} . $$ {#eq:green-angle-field}
A short computation gives
$$ \frac{\partial}{\partial x} \frac{x}{x^2 + y^2} = \frac{y^2 - x^2}{(x^2 + y^2)^2} = \frac{\partial}{\partial y} \frac{-y}{x^2 + y^2} , $$
so $\operatorname{curl} \mathbf{A} = 0$. On the circle $C_r$ of radius $r$, run counterclockwise as $(r\cos t, r\sin t)$, we get $\mathbf{A} \cdot d\mathbf{r} = (\sin^2 t + \cos^2 t) \, dt$, so $\int_{C_r} \mathbf{A} \cdot d\mathbf{r} = 2\pi$. This does not contradict Green's theorem for the disc, because $\mathbf{A}$ is not defined at the centre. It is the reason why $\mathbf{A}$ is not a gradient field (@prop:angle-form-not-exact).

::: proposition prop:green-angle-field (Line integrals of the angle field)
Let $C$ be a piecewise $C^1$ simple closed curve that does not pass through the origin, run counterclockwise. Then $\int_C \mathbf{A} \cdot d\mathbf{r} = 0$ if the origin lies outside $C$, and $\int_C \mathbf{A} \cdot d\mathbf{r} = 2\pi$ if the origin lies inside $C$.
:::

::: proof
If the origin is outside $C$, then $\mathbf{A}$ is of class $C^1$ on an open set that contains $C$ and its inside. By @thm:green-general the line integral is the double integral of $\operatorname{curl} \mathbf{A} = 0$, so it is 0.

If the origin is inside $C$, the inside is an open set, so it contains a closed disc of some radius $r > 0$ around the origin. Let $D$ be the set of the points on $C$ or inside it that are not inside $C_{r/2}$. This is the region with one hole of @fig:green-hole, and $\mathbf{A}$ is of class $C^1$ on an open set that contains it. By @thm:green-general, with the inner circle run clockwise,
$$ \int_C \mathbf{A} \cdot d\mathbf{r} - \int_{C_{r/2}} \mathbf{A} \cdot d\mathbf{r} = \iint_D 0 \, dA = 0 . $$
So $\int_C \mathbf{A} \cdot d\mathbf{r} = \int_{C_{r/2}} \mathbf{A} \cdot d\mathbf{r} = 2\pi$.
:::

::: figure fig:green-hole {fig=n2-green-hole width=0.6}
A simple closed curve $C$ around the origin, run counterclockwise, and a small circle around the origin, run clockwise. The shaded region between them contains no point where the angle field fails to be defined, and its scalar curl is 0 there. So the line integrals of the angle field over the two curves, both run counterclockwise, are equal.
:::

The value $2\pi$ is $2\pi$ times the winding number of $C$ around the origin. @prop:green-angle-field says that a simple closed curve, run counterclockwise, winds once around each point of its inside and zero times around each point of its outside.

::: remark rem:green-simply-connected (Zero curl and conservative fields)
Let $\mathbf{F}$ be of class $C^1$ on an open set $U$ with $\operatorname{curl} \mathbf{F} = 0$. If $U$ contains the inside of each simple closed curve in $U$, then Green's theorem gives $\int_C \mathbf{F} \cdot d\mathbf{r} = 0$ for each piecewise $C^1$ simple closed curve $C$ in $U$. From this one can show that $\mathbf{F}$ is a gradient field. The plane without the origin fails the condition, and the angle field shows that the conclusion fails there too. In topology these open sets without holes are the sets in which each closed curve can be shrunk to a point.
:::

::: check chk:green-general
1. Let $C$ be the boundary of the square $[1, 3] \times [-1, 1]$, run counterclockwise. What is $\int_C \mathbf{A} \cdot d\mathbf{r}$? What is it for the boundary of the square $[-1, 1]^2$?
2. Let $C$ be the ellipse $x^2/9 + y^2 = 1$, run clockwise. What is $\int_C \mathbf{A} \cdot d\mathbf{r}$?
:::
