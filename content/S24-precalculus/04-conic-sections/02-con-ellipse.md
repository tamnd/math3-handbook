---
title: "The ellipse"
---

A gardener who wants an oval flower bed pushes two pegs into the ground and ties the ends of a rope to them. The rope is longer than the gap between the pegs. With a stick held against the rope and the rope kept tight, the gardener walks once around the pegs, and the stick draws an oval in the soil. Every point of the oval has the same property: its distances to the two pegs add up to the length of the rope.

## The definition

::: definition def:con-ellipse (Ellipse)
Let $F_1$ and $F_2$ be two points of the plane at the distance $2c$ apart, and let $a > c$. The **ellipse** with the foci $F_1$ and $F_2$ and the constant $2a$ is the set of points $P$ with
$$ PF_1 + PF_2 = 2a. $$
The points $F_1$ and $F_2$ are the foci of the ellipse. Each one is a **focus**.
:::

The condition $a > c$ is needed. If $2a = 2c$, the points with $PF_1 + PF_2 = 2c$ form the segment $F_1F_2$, by the triangle inequality of S12. If $2a < 2c$, there are no such points at all. If $c = 0$, the two foci are one point $F$, and the ellipse is the circle with the centre $F$ and the radius $a$.

@fig:con-string shows the method on paper. To find an equation, put the foci on the $x$-axis, at $F_1 = (-c, 0)$ and $F_2 = (c, 0)$, so that the midpoint of $F_1F_2$ is the origin.

::: figure fig:con-string {fig=s24-con-string width=0.75}
The gardener's method with the pins $F_1$ and $F_2$ and a string of length 6 tied to them. A pencil at $P$ keeps the string tight, so $PF_1 + PF_2 = 6$ at every point that it draws.
:::

::: theorem thm:con-ellipse-equation (The equation of an ellipse)
Let $0 \le c < a$ and $b = \sqrt{a^2 - c^2}$. The ellipse with the foci $(\pm c, 0)$ and the constant $2a$ is the curve
$$ \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1. $$
For a point $(x, y)$ of it, the distances to the foci are $PF_1 = a + \frac{c}{a}x$ and $PF_2 = a - \frac{c}{a}x$.
:::

::: proof
Let $P = (x, y)$, and write $r_1 = PF_1$ and $r_2 = PF_2$. By the distance formula, $r_1^2 = (x + c)^2 + y^2$ and $r_2^2 = (x - c)^2 + y^2$. Subtracting, most terms cancel:
$$ r_1^2 - r_2^2 = 4cx. $$

First let $P$ be on the ellipse, so $r_1 + r_2 = 2a$. Since $r_1^2 - r_2^2 = (r_1 + r_2)(r_1 - r_2)$, we get $r_1 - r_2 = \frac{4cx}{2a} = \frac{2c}{a}x$. Adding and subtracting this and $r_1 + r_2 = 2a$ gives $r_1 = a + \frac{c}{a}x$ and $r_2 = a - \frac{c}{a}x$. Now square the first:
$$ (x + c)^2 + y^2 = a^2 + 2cx + \frac{c^2}{a^2}x^2. $$
The terms $2cx$ cancel, and what is left is $x^2\left(1 - \frac{c^2}{a^2}\right) + y^2 = a^2 - c^2$, that is, $\frac{b^2}{a^2}x^2 + y^2 = b^2$. Divide by $b^2$.

Conversely, let $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. Then $x^2 \le a^2$, so $|x| \le a$, and $y^2 = b^2 - \frac{b^2}{a^2}x^2$. Substitute, using $b^2 = a^2 - c^2$:
$$ r_1^2 = x^2 + 2cx + c^2 + a^2 - c^2 - \frac{a^2 - c^2}{a^2}x^2 = \frac{c^2}{a^2}x^2 + 2cx + a^2 = \left(a + \frac{c}{a}x\right)^2. $$
Since $|x| \le a$ and $c < a$, we have $\frac{c}{a}|x| < a$, so $a + \frac{c}{a}x > 0$ and $r_1 = a + \frac{c}{a}x$. In the same way $r_2 = a - \frac{c}{a}x$, and $r_1 + r_2 = 2a$.
:::

The proof has two halves, and both are needed. The first shows that every point of the ellipse satisfies the equation. The second shows that every solution of the equation is a point of the ellipse, so that the equation has no extra points. Squaring can add solutions, as in S17, and the converse is the check that it did not.

## The parts of an ellipse

The equation $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ is unchanged when $x$ is replaced by $-x$, or $y$ by $-y$. So the ellipse is symmetric in both axes and in the origin, which is its centre. It meets the $x$-axis at the vertices $(\pm a, 0)$ and the $y$-axis at $(0, \pm b)$. The segment from $(-a, 0)$ to $(a, 0)$ is the **major axis**, of length $2a$, and the segment from $(0, -b)$ to $(0, b)$ is the minor axis, of length $2b$. The numbers $a$ and $b$ are the semi-axes. The foci lie on the major axis.

The three numbers $a$, $b$ and $c$ are tied by $a^2 = b^2 + c^2$, and @fig:con-ellipse-parts shows why. The end $(0, b)$ of the minor axis is equally far from the two foci, so each distance is $a$. The right triangle with the corners $(0, 0)$, $(c, 0)$ and $(0, b)$ then has the hypotenuse $a$, and Pythagoras gives $b^2 + c^2 = a^2$. In words: the distance from the end of the minor axis to a focus is the semi-major axis.

::: figure fig:con-ellipse-parts {fig=s24-con-ellipse-parts width=0.8}
The ellipse $\frac{x^2}{25} + \frac{y^2}{9} = 1$, with the major axis (thick) from $(-5, 0)$ to $(5, 0)$, the minor axis from $(0, -3)$ to $(0, 3)$, and the foci $(\pm 4, 0)$. The shaded right triangle has the legs $b$ and $c$ and the hypotenuse $a$.
:::

::: example ex:con-ellipse-read (Reading an ellipse)
Sketch $9x^2 + 25y^2 = 225$ and find its foci. Divide by 225: $\frac{x^2}{25} + \frac{y^2}{9} = 1$. So $a = 5$ and $b = 3$, the vertices are $(\pm 5, 0)$ and the ends of the minor axis are $(0, \pm 3)$. Then $c^2 = 25 - 9 = 16$, so the foci are $(\pm 4, 0)$. This is the ellipse of @fig:con-ellipse-parts. A check: the point $(4, \frac{9}{5})$ lies on the curve, since $\frac{16}{25} + \frac{81}{25 \cdot 9} = \frac{16}{25} + \frac{9}{25} = 1$. Its distances to the foci are $\frac{9}{5}$ and $\sqrt{64 + \frac{81}{25}} = \frac{41}{5}$, with the sum $10 = 2a$.
:::

::: example ex:con-ellipse-upright (An upright ellipse)
The equation $\frac{x^2}{4} + \frac{y^2}{13} = 1$ has the larger denominator under $y^2$. So the major axis lies on the $y$-axis, from $(0, -\sqrt{13})$ to $(0, \sqrt{13})$, and the semi-axes are $a = \sqrt{13}$ and $b = 2$. Then $c^2 = 13 - 4 = 9$, and the foci are $(0, \pm 3)$. The roles of $x$ and $y$ are swapped, and the foci always lie on the longer axis.
:::

::: example ex:con-ellipse-find (Finding the equation)
Find the ellipse with the foci $(\pm 3, 0)$ that passes through $(0, 4)$. The point $(0, 4)$ is the end of the minor axis, so $b = 4$, and $a^2 = b^2 + c^2 = 16 + 9 = 25$. The ellipse is $\frac{x^2}{25} + \frac{y^2}{16} = 1$, with the constant $2a = 10$: the gardener needs a rope of 10 metres and two pegs 6 metres apart.
:::

::: pitfall pit:con-ellipse-sign (The sign in $c^2 = a^2 - b^2$)
For an ellipse, the focus is inside the curve, so $c < a$, and $c^2 = a^2 - b^2$. Writing $c^2 = a^2 + b^2$ puts the foci outside the ellipse. In @ex:con-ellipse-read it would give $c = \sqrt{34} \approx 5.8$, beyond the vertex $(5, 0)$. A quick test is the triangle of @fig:con-ellipse-parts: $a$ is its hypotenuse, so $a$ is the largest of the three numbers.
:::

An ellipse is a circle stretched in one direction. The stretch $(x, y) \mapsto \left(x, \frac{b}{a}y\right)$ of @sec:nfo-transformations takes the circle $x^2 + y^2 = a^2$ to $x^2 + \left(\frac{a}{b}y\right)^2 = a^2$, which is $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. The ellipse is a circle when $b = a$, that is, when $c = 0$ and the two foci meet.

## Dandelin's spheres

We now have two ellipses: the closed cuts of a cone in @sec:con-slices, and the curves of the gardener. In 1822 Germinal Dandelin, a mathematician who worked in Belgium, found a proof that they are the same, with no equations at all. It needs one fact about a sphere: the tangent segments from a point $P$ outside a sphere all have the same length. Indeed, if $PT$ touches the sphere at $T$, the radius $OT$ is at right angles to $PT$, and Pythagoras gives $PT^2 = PO^2 - r^2$. This is the same for every tangent from $P$, as in @thm:cir-equal-tangents for a circle. @fig:con-dandelin shows the two spheres of the proof.

::: figure fig:con-dandelin {fig=s24-con-dandelin width=0.6}
Dandelin's spheres for a cut with the tilt $20^\circ$ of a cone with the half-angle $30^\circ$, seen from the side. The small sphere touches the plane at $F_1$ and the large one at $F_2$. Each touches the cone along a circle, here seen edge-on as a dashed level chord.
:::

::: proposition prop:con-dandelin (Dandelin's spheres)
A closed cut of a cone by a plane is an ellipse. Its foci are the points where two spheres inside the cone, each touching the cone and the plane, touch the plane.
:::

::: proof
Let the plane cut the cone in a closed curve. A sphere with its centre on the axis touches the cone along a level circle. Grow such a sphere below the plane until it also touches the plane, at a point $F_1$, and grow a second one above the plane until it touches the plane at $F_2$, as in @fig:con-dandelin. Let the two spheres touch the cone along the circles $K_1$ and $K_2$.

Take any point $P$ of the cut, and draw the generator of the cone through $P$. It meets $K_1$ at a point $Q_1$ and $K_2$ at $Q_2$, and $P$ lies between them. The segments $PF_1$ and $PQ_1$ both touch the lower sphere, $PF_1$ because it lies in the tangent plane and $PQ_1$ because it lies along the cone. So $PF_1 = PQ_1$, and in the same way $PF_2 = PQ_2$. Then
$$ PF_1 + PF_2 = PQ_1 + PQ_2 = Q_1Q_2. $$
The length $Q_1Q_2$ is the distance along a generator between two level circles, and it is the same for every generator. So $PF_1 + PF_2$ is the same for every point $P$ of the cut.
:::

The proof explains the strange point $D$ of @pit:con-circle-only. The foci of the cut are where the spheres touch the plane, and they have nothing to do with the axis of the cone.

::: check chk:con-ellipse
1. Find the vertices, the ends of the minor axis and the foci of $4x^2 + y^2 = 16$.
2. Find the equation of the ellipse with the foci $(\pm 5, 0)$ and the vertices $(\pm 13, 0)$.
3. A point $P$ of the ellipse $\frac{x^2}{25} + \frac{y^2}{9} = 1$ has $x = 2.5$. How far is it from each focus?
4. Two pegs are 8 metres apart, and the rope is 10 metres long. How wide is the flower bed?
:::
