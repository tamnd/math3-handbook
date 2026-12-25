---
title: Area by a line integral
---

If the scalar curl of a field is 1, Green's theorem turns the double integral into the area of the region. Three fields with this property give three formulas for the area.

::: proposition prop:area-line-integral (Area as a line integral) {lean="none: this library has only the case of a rectangle, not of a general region"}
Let $D$ be a region for which Green's theorem holds, as in @thm:green-general. Then
$$ \operatorname{area}(D) = \int_{\partial D} x \, dy = -\int_{\partial D} y \, dx = \frac{1}{2} \int_{\partial D} x \, dy - y \, dx . $$ {#eq:green-area}
:::

::: proof
The fields $(0, x)$, $(-y, 0)$ and $\tfrac{1}{2}(-y, x)$ are of class $C^1$ on $\mathbb{R}^2$, and each has the scalar curl 1. By Green's theorem each line integral is $\iint_D 1 \, dA = \operatorname{area}(D)$.
:::

::: example ex:green-ellipse-area (The area of an ellipse)
The ellipse $x^2/a^2 + y^2/b^2 = 1$ is the curve $(a\cos t, b\sin t)$ for $0 \le t \le 2\pi$, run counterclockwise. With the third formula,
$$ \operatorname{area} = \frac{1}{2} \int_0^{2\pi} \big( a\cos t \cdot b\cos t - b\sin t \cdot (-a\sin t) \big) \, dt = \frac{1}{2} \int_0^{2\pi} ab \, dt = \pi ab . $$
For $a = b = r$ this is the area $\pi r^2$ of a disc.
:::

## The shoelace formula

For a polygon the line integral becomes a finite sum. Let the corners of a polygon be $\mathbf{p}_1 = (x_1, y_1), \dots, \mathbf{p}_n = (x_n, y_n)$, in counterclockwise order, and put $\mathbf{p}_{n+1} = \mathbf{p}_1$.

::: proposition prop:shoelace (Shoelace formula) {lean="none: the proof needs Green's theorem in general for a polygon, which this library has not stated yet"}
If the boundary of the polygon is a simple closed curve, then
$$ \operatorname{area} = \frac{1}{2} \sum_{i=1}^{n} \big( x_i \, y_{i+1} - x_{i+1} \, y_i \big) . $$ {#eq:green-shoelace}
:::

::: proof
The polygon can be cut into triangles, which are elementary regions, so @prop:area-line-integral applies. We compute $\tfrac{1}{2} \int x \, dy - y \, dx$ side by side. The side from $\mathbf{p}_i$ to $\mathbf{p}_{i+1}$ is $\mathbf{p}_i + t(\mathbf{p}_{i+1} - \mathbf{p}_i)$ for $0 \le t \le 1$. Put $\Delta x = x_{i+1} - x_i$ and $\Delta y = y_{i+1} - y_i$. Then $dx = \Delta x \, dt$ and $dy = \Delta y \, dt$, and
$$ x \, dy - y \, dx = \big( (x_i + t \Delta x) \Delta y - (y_i + t \Delta y) \Delta x \big) \, dt = (x_i \Delta y - y_i \Delta x) \, dt . $$
The terms with $t$ cancel. So the side gives $\tfrac{1}{2}(x_i \Delta y - y_i \Delta x) = \tfrac{1}{2}(x_i y_{i+1} - x_{i+1} y_i)$, and the sum over the sides is @eq:green-shoelace.
:::

The term $\tfrac{1}{2}(x_i y_{i+1} - x_{i+1} y_i)$ is the signed area of the triangle with the corners $\mathbf{0}$, $\mathbf{p}_i$ and $\mathbf{p}_{i+1}$. It is half the determinant of the matrix with the columns $\mathbf{p}_i$ and $\mathbf{p}_{i+1}$, and by @thm:det-volume its absolute value is half the area of the parallelogram on these two vectors. The sign is positive when $\mathbf{p}_{i+1}$ lies counterclockwise from $\mathbf{p}_i$. So the formula adds the triangles seen from the origin, with a sign. A translation of the polygon does not change its area, so we can take the triangles from any point in place of the origin. @fig:green-shoelace shows how the negative triangles remove the parts outside the polygon. The name comes from the pattern of the products when we write the coordinates in two columns: the products $x_i y_{i+1}$ and $x_{i+1} y_i$ cross like the laces of a shoe. This rule is the **shoelace formula**.

::: figure fig:green-shoelace {fig=n2-shoelace width=0.95}
The shoelace formula for the pentagon with the corners $(0, 0)$, $(4, 0)$, $(5, 3)$, $(2, 5)$ and $(-1, 2)$, computed from the point $\mathbf{o} = (8, 2)$ outside the pentagon in place of the origin. On the left are the triangles from $\mathbf{o}$ to the three far sides, which have positive signed area. On the right are the triangles to the two near sides, which have negative signed area. The positive triangles cover the pentagon and some more, and the negative triangles remove exactly the extra part. The sum is the area 20.
:::

::: example ex:green-pentagon (A pentagon)
For the pentagon of @fig:green-shoelace the five terms $x_i y_{i+1} - x_{i+1} y_i$ are
$$ 0 \cdot 0 - 4 \cdot 0 = 0, \quad 4 \cdot 3 - 5 \cdot 0 = 12, \quad 5 \cdot 5 - 2 \cdot 3 = 19, \quad 2 \cdot 2 - (-1) \cdot 5 = 9, \quad (-1) \cdot 0 - 0 \cdot 2 = 0 . $$
Their sum is 40, so the area is 20.
:::

::: algorithm alg:shoelace (Shoelace formula)
1. given the corners $(x_1, y_1), \ldots, (x_n, y_n)$ of a polygon
2. set $s = 0$
3. for $i = 1, \ldots, n$
4. | let $j = i + 1$, or $j = 1$ when $i = n$
5. | add $x_i y_j - x_j y_i$ to $s$
6. return $s/2$
:::

The result is the signed area: it is positive when the corners run counterclockwise and negative when they run clockwise. The function `Area` of the examples follows the algorithm.

```go file=examples/N2/shoelace/shoelace.go region=shoelace
n := len(x)
s := 0.0
for i := 0; i < n; i++ {
    j := (i + 1) % n // the next corner; the last corner is followed by the first
    s += x[i]*y[j] - x[j]*y[i]
}
return s / 2
```

Its test checks the pentagon, an L-shaped hexagon of area 3 and a clockwise square of signed area $-1$. It also checks the regular $n$-gons inscribed in the unit circle, whose area is $\tfrac{n}{2}\sin(2\pi/n)$:

```text
    n           area  pi - area
    6   2.5980762114   5.44e-01
   12   3.0000000000   1.42e-01
   96   3.1393502030   2.24e-03
 1000   3.1415719828   2.07e-05
```

The error falls like $1/n^2$, since $\tfrac{n}{2}\sin(2\pi/n) = \pi - \tfrac{2\pi^3}{3n^2} + \dots$ by the Taylor series of the sine.

::: pitfall pit:green-shoelace-simple (A polygon that crosses itself)
The formula @eq:green-shoelace needs a simple closed boundary. For a figure eight it gives the area of the loop that runs counterclockwise minus the area of the loop that runs clockwise. In general each point counts with the winding number of the polygon around it, so the result can be 0 for a polygon that encloses a large area.
:::

## The planimeter

A [planimeter]{.idx} is a mechanical instrument that measures the area of a region on a map or a drawing. You move a pointer, the tracer, once around the boundary of the region, and a small wheel records a number. Green's theorem explains why this number is proportional to the area.

@fig:green-planimeter shows the simplest kind, a linear planimeter. An arm of length $L$ joins the tracer $T = (x, y)$ to an elbow $E = (e, 0)$, which slides along the $x$-axis. Let $\theta$ be the angle of the arm, so that $x = e + L\cos\theta$ and $y = L\sin\theta$. The wheel sits on the arm, with its axis along the arm. It rolls when the arm moves across its own direction, and it slides without rolling when the arm moves along its own direction. So when the tracer moves by $d\mathbf{r} = (dx, dy)$, a wheel at the tracer rolls by the component of $d\mathbf{r}$ along the unit normal $\mathbf{n} = (-\sin\theta, \cos\theta)$ of the arm.

As long as the tracer stays in the strip $|y| < L$, the angle $\theta$ lies in $(-\pi/2, \pi/2)$, with $\sin\theta = y/L$ and $\cos\theta = \sqrt{L^2 - y^2}/L$. The total roll of the wheel is the line integral
$$ \int_{\partial D} \mathbf{n} \cdot d\mathbf{r} = \int_{\partial D} -\frac{y}{L} \, dx + \frac{\sqrt{L^2 - y^2}}{L} \, dy . $$
The second coefficient depends only on $y$, so its partial derivative in $x$ is 0. The scalar curl of the field is $0 - (-1/L) = 1/L$. By Green's theorem the roll is $\operatorname{area}(D)/L$. The instrument multiplies the roll by $L$ and shows the area.

::: figure fig:green-planimeter {fig=n2-planimeter width=0.8}
A linear planimeter. The elbow $E$ slides on the horizontal rail, and the arm of length $L$ joins it to the tracer $T$ on the boundary of an ellipse. The wheel at $T$ rolls by the motion of $T$ along the normal $\mathbf{n}$ of the arm. After one turn around the ellipse the total roll is the area divided by $L$.
:::

A wheel at another point of the arm, at the distance $\ell$ from the elbow, rolls by $\mathbf{n} \cdot d\mathbf{r} - (L - \ell) \, d\theta$. The angle $\theta$ returns to its first value after one turn, so the extra term integrates to 0, and the position of the wheel does not matter. The function `Planimeter` of the examples simulates the instrument on a polygon with many short sides. Its test uses the ellipse with the semi-axes 2 and 1 and an arm of length $L = 4$. It prints the number of sides $m$, the product of $L$ and the roll, and the error against the area $2\pi$:

```text
     m       L * roll      error
    16   6.1229349178   1.60e-01
    64   6.2730969811   1.01e-02
   256   6.2825545019   6.31e-04
  1024   6.2831458807   3.94e-05
```

::: check chk:green-area
1. Compute the area of the triangle with the corners $(1, 1)$, $(4, 2)$ and $(2, 5)$ by the shoelace formula.
2. Use @eq:green-area to compute the area inside the curve $(\cos t, \sin 2t)$ for $-\pi/2 \le t \le \pi/2$, the right loop of a figure eight curve.
:::
