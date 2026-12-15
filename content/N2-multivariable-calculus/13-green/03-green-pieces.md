---
title: Regions cut into pieces
---

Many regions are not elementary, but we can cut them into finitely many elementary pieces. An L-shaped region is the union of two rectangles, and an annulus is the union of four quarters. Green's theorem holds for each piece, and we add the results.

::: proposition prop:green-pieces (Green's theorem for a region cut into pieces)
Let $D$ be a closed and bounded set whose boundary is the union of finitely many piecewise $C^1$ closed curves that do not meet. Suppose that $D = D_1 \cup \dots \cup D_k$, where each $D_i$ is an elementary region and two pieces meet at most in finitely many piecewise $C^1$ curves of their boundaries. Let $\mathbf{F} = (P, Q)$ be of class $C^1$ on an open set that contains $D$. Then
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$
:::

::: proof
By @thm:green-elementary for each piece and by adding,
$$ \sum_{i=1}^k \int_{\partial D_i} P \, dx + Q \, dy = \sum_{i=1}^k \iint_{D_i} \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$
Two pieces meet in a set of content zero, so the right side is the double integral over $D$ by @prop:volume-additive.

Now look at the left side. The boundary of each piece $D_i$ consists of arcs of two kinds. An outer arc lies on the boundary of $D$, and an inner arc is shared with another piece $D_j$. Near a point of an inner arc, $D_i$ lies on one side and $D_j$ on the other side. Each piece lies to its own left, so $\partial D_i$ and $\partial D_j$ run along the arc in opposite directions, as in @fig:green-cancellation. By @thm:line-integral-reparametrization the two line integrals over the arc cancel. What remains are the outer arcs, each with $D$ on its left. Together they form $\partial D$ with its positive orientation, so the left side is $\int_{\partial D} P \, dx + Q \, dy$.
:::

::: figure fig:green-cancellation {fig=n2-green-cancellation width=0.85}
An L-shaped region $D$ cut into two rectangles $D_1$ and $D_2$ by a dashed segment. The boundary of $D_1$ runs up the dashed segment, and the boundary of $D_2$ runs down it. The two line integrals over the segment cancel, and the outer arrows form the boundary of $D$.
:::

## An annulus

Let $A = \{ \mathbf{x} \in \mathbb{R}^2 : 1 \le \lVert \mathbf{x} \rVert \le 2 \}$. The two axes cut $A$ into four quarters, and each quarter is an elementary region. For example, the quarter in the first quadrant is the region between the graphs of $\varphi_1$ and $\varphi_2(x) = \sqrt{4 - x^2}$ for $0 \le x \le 2$, where $\varphi_1(x) = \sqrt{1 - x^2}$ for $x \le 1$ and $\varphi_1(x) = 0$ for $x \ge 1$.

The region lies to the left of its boundary. On the outer circle this means counterclockwise. On the inner circle the region lies outside the circle, so the inner circle runs clockwise. @fig:green-annulus shows this. Write $C_r$ for the circle of radius $r$ around the origin, run counterclockwise. Then for a field $\mathbf{F}$ of class $C^1$ on an open set that contains $A$,
$$ \int_{C_2} \mathbf{F} \cdot d\mathbf{r} - \int_{C_1} \mathbf{F} \cdot d\mathbf{r} = \iint_A \operatorname{curl} \mathbf{F} \, dA . $$ {#eq:green-annulus}

::: figure fig:green-annulus {fig=n2-green-annulus width=0.6}
The annulus $1 \le \lVert \mathbf{x} \rVert \le 2$ cut into four quarters by dashed segments on the axes. The outer circle runs counterclockwise and the inner circle runs clockwise, so the annulus is on the left of both. On each dashed segment the boundaries of the two quarters run in opposite directions.
:::

::: example ex:green-annulus-field (A field on an annulus)
Let $\mathbf{F} = (-y^3, x^3)$, so that $\operatorname{curl} \mathbf{F} = 3x^2 + 3y^2$. In polar coordinates the right side of @eq:green-annulus is
$$ \int_0^{2\pi} \int_1^2 3r^2 \cdot r \, dr \, d\theta = 2\pi \cdot \frac{3}{4} (2^4 - 1) = \frac{45\pi}{2} . $$
On $C_r$, parametrized by $(r\cos t, r\sin t)$, the line integral is
$$ \int_0^{2\pi} \big( r^4 \sin^4 t + r^4 \cos^4 t \big) \, dt = r^4 \cdot \frac{3\pi}{2} , $$
since $\int_0^{2\pi} \cos^4 t \, dt = \int_0^{2\pi} \sin^4 t \, dt = 3\pi/4$. So the left side is $16 \cdot 3\pi/2 - 3\pi/2 = 45\pi/2$.
:::

The formula @eq:green-annulus has a useful consequence. If $\operatorname{curl} \mathbf{F} = 0$ on the annulus, the line integrals over the two circles are equal. The field need not be defined inside the inner circle. We use this in the next section for the angle field, which is not defined at the origin.

::: pitfall pit:green-hole-orientation (The inner boundary runs clockwise)
For a region with a hole it is a common error to run all the boundary curves counterclockwise. Then the formula for the annulus would read $\int_{C_2} + \int_{C_1}$, and it fails already for $\mathbf{F} = (-y, x)$: the double integral is $2 \operatorname{area}(A) = 6\pi$, while $\int_{C_2} + \int_{C_1} = 8\pi + 2\pi = 10\pi$. With the inner circle clockwise we get $8\pi - 2\pi = 6\pi$.
:::

::: check chk:green-pieces
1. Cut the square $[-2, 2]^2$ without the open square $(-1, 1)^2$ into four rectangles, and give the direction of its two boundary squares.
2. Let $\mathbf{F}$ be of class $C^1$ on $\mathbb{R}^2$ without the origin, with $\operatorname{curl} \mathbf{F} = 0$. Why is $\int_{C_1} \mathbf{F} \cdot d\mathbf{r} = \int_{C_5} \mathbf{F} \cdot d\mathbf{r}$?
:::
