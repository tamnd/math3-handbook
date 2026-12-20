---
title: Green's theorem for a rectangle
---

In this chapter a vector field in the plane is a map $\mathbf{F} = (P, Q)$ from an open set $U \subseteq \mathbb{R}^2$ to $\mathbb{R}^2$. We recall the line integral of Chapter 12. If $\boldsymbol{\gamma}(t) = (x(t), y(t))$ for $a \le t \le b$ is a piecewise $C^1$ curve in $U$ and $\mathbf{F}$ is continuous, then
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} P \, dx + Q \, dy = \int_a^b \big( P(\boldsymbol{\gamma}(t)) \, x'(t) + Q(\boldsymbol{\gamma}(t)) \, y'(t) \big) \, dt . $$ {#eq:green-line-integral}
By @thm:line-integral-reparametrization this number does not change under a reparametrization that keeps the direction, and it changes its sign when we run the curve backwards. A curve made of several pieces has the sum of the integrals over the pieces. We also write $\int_{\boldsymbol{\gamma}} P \, dx$ for the integral with $Q = 0$, and $\int_{\boldsymbol{\gamma}} Q \, dy$ for the integral with $P = 0$.

## Orientation of the boundary

The boundary of an interval $[a, b]$ is the pair of points $a$ and $b$, and the fundamental theorem of calculus gives them the signs $+$ and $-$. The boundary of a region of the plane is a curve, and the sign becomes a direction on the curve.

::: definition def:positively-oriented-boundary (Positively oriented boundary)
Let $D \subseteq \mathbb{R}^2$ be a closed and bounded set whose boundary is the union of finitely many piecewise $C^1$ closed curves that do not meet. A direction on each of these curves is a **positively oriented boundary** of $D$ if $D$ lies to the left of each curve. That is, at each point $\mathbf{p}$ of a curve where its velocity $\mathbf{v}$ exists and is not $\mathbf{0}$, the points $\mathbf{p} + s(-v_2, v_1)$ lie in $D$ for all small $s > 0$. We write $\partial D$ for the boundary with this direction, and $\int_{\partial D}$ for the sum of the line integrals over its curves.
:::

The vector $(-v_2, v_1)$ is $\mathbf{v}$ turned by a quarter turn counterclockwise. So if you walk along a positively oriented boundary, the region is on your left hand. For a disc this means that the circle runs counterclockwise. For an annulus the outer circle runs counterclockwise and the inner circle runs clockwise, as we see in @sec:green-pieces.

For the rectangle $R = [a, b] \times [c, d]$ the positively oriented boundary has four sides:

1. the bottom side from $(a, c)$ to $(b, c)$;
2. the right side from $(b, c)$ to $(b, d)$;
3. the top side from $(b, d)$ to $(a, d)$;
4. the left side from $(a, d)$ to $(a, c)$.

## The scalar curl

::: definition def:scalar-curl (Scalar curl)
Let $\mathbf{F} = (P, Q)$ be a vector field of class $C^1$ on an open set $U \subseteq \mathbb{R}^2$. The **scalar curl** of $\mathbf{F}$ is the function
$$ \operatorname{curl} \mathbf{F} = \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \quad \text{on } U . $$
:::

For $\mathbf{F} = (-y, x)$ we get $\operatorname{curl} \mathbf{F} = 1 - (-1) = 2$. This field turns around the origin counterclockwise. For a gradient field $\mathbf{F} = \nabla f$ with $f$ of class $C^2$ we get $\operatorname{curl} \mathbf{F} = f_{yx} - f_{xy} = 0$ by the symmetry of the second derivatives. In @sec:green-flux we see that the scalar curl measures how much the field turns around each point.

## The theorem for a rectangle

::: theorem thm:green-rectangle (Green's theorem for a rectangle)
Let $R = [a, b] \times [c, d]$, let $U$ be an open set that contains $R$, and let $\mathbf{F} = (P, Q)$ be a vector field of class $C^1$ on $U$. Then
$$ \int_{\partial R} P \, dx + Q \, dy = \iint_R \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$ {#eq:green-formula}
:::

::: lean thm:green-rectangle
:::

The formula @eq:green-formula is **Green's theorem**. We prove it here for a rectangle and extend it to other regions in the next sections. @fig:green-rectangle shows the four sides and the idea of the proof.

::: proof
We prove the two formulas
$$ \int_{\partial R} P \, dx = -\iint_R \frac{\partial P}{\partial y} \, dA , \qquad \int_{\partial R} Q \, dy = \iint_R \frac{\partial Q}{\partial x} \, dA , $$ {#eq:green-two-halves}
and add them.

For the first formula we compute the line integral side by side. On the right side and the left side, $x$ is constant, so $x'(t) = 0$ and the integral of $P \, dx$ is 0. The bottom side is $t \mapsto (t, c)$ for $a \le t \le b$, so it gives $\int_a^b P(t, c) \, dt$. The top side runs from $(b, d)$ to $(a, d)$, the reverse of $t \mapsto (t, d)$, so it gives $-\int_a^b P(t, d) \, dt$. Thus
$$ \int_{\partial R} P \, dx = -\int_a^b \big( P(x, d) - P(x, c) \big) \, dx . $$
For each fixed $x$, the function $y \mapsto P(x, y)$ has the continuous derivative $\partial P / \partial y$ on $[c, d]$. So by the fundamental theorem of calculus (@thm:ftc-second), $P(x, d) - P(x, c) = \int_c^d \partial P / \partial y \, (x, y) \, dy$. The function $\partial P / \partial y$ is continuous on $R$, so Fubini's theorem (@thm:fubini-box) turns the iterated integral into the double integral:
$$ \int_{\partial R} P \, dx = -\int_a^b \int_c^d \frac{\partial P}{\partial y}(x, y) \, dy \, dx = -\iint_R \frac{\partial P}{\partial y} \, dA . $$

For the second formula the roles change. On the bottom side and the top side $y$ is constant, so $Q \, dy$ gives 0. The right side gives $\int_c^d Q(b, y) \, dy$, and the left side runs downwards and gives $-\int_c^d Q(a, y) \, dy$. With the fundamental theorem in $x$ and Fubini's theorem in the other order,
$$ \int_{\partial R} Q \, dy = \int_c^d \big( Q(b, y) - Q(a, y) \big) \, dy = \int_c^d \int_a^b \frac{\partial Q}{\partial x}(x, y) \, dx \, dy = \iint_R \frac{\partial Q}{\partial x} \, dA . $$
The two signs differ because the bottom side, where $y$ is small, runs in the direction of increasing $x$, while the right side, where $x$ is large, runs in the direction of increasing $y$.
:::

::: figure fig:green-rectangle {fig=n2-green-rectangle width=0.75}
The rectangle $R = [a, b] \times [c, d]$ and its positively oriented boundary, with one arrow on each side. A vertical strip at $x$ meets the bottom side at $(x, c)$ and the top side at $(x, d)$. Along the strip the fundamental theorem gives $P(x, d) - P(x, c) = \int_c^d P_y(x, y) \, dy$.
:::

The proof needs $\mathbf{F}$ to be of class $C^1$ on an open set that contains $R$. Then the partial derivatives exist also on the sides of $R$, and they are continuous on $R$, so their integrals exist.

::: example ex:green-rectangle-check (Both sides of the formula)
Let $R = [0, 2] \times [0, 1]$ and $\mathbf{F} = (y^2, 3xy)$. Then $\operatorname{curl} \mathbf{F} = 3y - 2y = y$, and
$$ \iint_R y \, dA = \int_0^2 \int_0^1 y \, dy \, dx = 2 \cdot \tfrac{1}{2} = 1 . $$
Now the line integral. On the bottom side $y = 0$, so $P = 0$ and $dy = 0$, and the side gives 0. The right side is $(2, t)$ for $0 \le t \le 1$ and gives $\int_0^1 Q(2, t) \, dt = \int_0^1 6t \, dt = 3$. The top side runs from $(2, 1)$ to $(0, 1)$ with $y = 1$, so it gives $\int_2^0 1 \, dx = -2$. On the left side $x = 0$, so $Q = 0$ and $dx = 0$. The sum is $0 + 3 - 2 + 0 = 1$, as Green's theorem says.
:::

::: example ex:green-rotation-field (The rotation field)
Let $\mathbf{F} = (-y, x)$, so that $\operatorname{curl} \mathbf{F} = 2$. For each rectangle $R$, Green's theorem gives
$$ \int_{\partial R} -y \, dx + x \, dy = 2 \operatorname{area}(R) . $$
The line integral of the rotation field around a rectangle is twice the area. In @sec:green-area we use this to compute areas.
:::

::: check chk:green-rectangle
1. Compute $\int_{\partial R} x y \, dx + x^2 \, dy$ for $R = [0, 1] \times [0, 3]$ by Green's theorem.
2. Write down the positively oriented boundary of $[-1, 1] \times [0, 2]$ as four segments, each with its start and end point.
:::
