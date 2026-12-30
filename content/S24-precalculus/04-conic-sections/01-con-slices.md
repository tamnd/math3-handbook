---
title: "Slicing a cone"
---

Take two lines that cross at a point $V$, and spin one of them about the other. The spinning line sweeps out a surface with two halves that meet at $V$, like two ice-cream cones joined at their tips. This surface is the double cone. The fixed line is its axis, $V$ is its vertex, and each position of the spinning line is a side, or generator, of the cone. The angle $\alpha$ between a generator and the axis is the half-angle of the cone. In this section the axis is upright, and $0^\circ < \alpha < 90^\circ$.

::: definition def:con-conic (Conic section)
A **conic section**, or conic, is a curve in which a plane cuts a double cone, for a plane that does not pass through the vertex.
:::

The cut through the vertex gives a few poor curves, which we meet at the end of the section. All the others are conics, and the question of the opening is which conics there are.

## The tilt of the plane

Turn the picture so that we look at the cone from the side, along a line at right angles to the axis. The cone becomes an X, two generators crossing at $V$, and a plane seen edge-on becomes a line. @fig:con-opening was drawn in this way. Measure the tilt $\theta$ of the plane from the horizontal, with $0^\circ \le \theta \le 90^\circ$. The generators in the picture make the angle $90^\circ - \alpha$ with the horizontal.

Three cases stand out at once. If $\theta < 90^\circ - \alpha$, the plane is flatter than the generators, and it crosses each of them in the upper half of the cone: the cut is a closed curve. If $\theta = 90^\circ - \alpha$, the plane is parallel to one generator and never meets it, so the cut runs off to infinity in one direction. If $\theta > 90^\circ - \alpha$, the plane is steeper than the generators and meets both halves of the cone, so the cut has two pieces. To see what these curves are, we need their equations.

## The equation of a cut

Let the plane pass through the point $D$ of the axis at the height $d > 0$ above $V$, with the tilt $\theta < 90^\circ$. An upright plane through $D$ contains the whole axis, so it passes through $V$, and @prop:con-degenerate below describes its cut. In the plane, take $D$ as the origin. Let the $u$-axis run up the slope of the plane, and let the $v$-axis run across it, level and at right angles to the $u$-axis. A point $P$ of the plane with the coordinates $(u, v)$ then lies at the height
$$ z = d + u \sin\theta $$
above $V$. Its distance from the axis of the cone is the length of a right triangle's hypotenuse, with the legs $u \cos\theta$ along the side view and $v$ across it. So the square of this distance is $u^2 \cos^2\theta + v^2$.

A point at the height $z$ lies on the cone exactly when its distance from the axis is $k|z|$, where $k = \tan\alpha$. This is the definition of the half-angle: a generator moves $\tan\alpha$ away from the axis for every unit it climbs. Squaring removes the absolute value, and the point $P$ lies on the cone exactly when
$$ u^2 \cos^2\theta + v^2 = k^2 (d + u \sin\theta)^2. $$

::: proposition prop:con-cut (The equation of a cut)
In the coordinates $(u, v)$ of the cutting plane, the conic has the equation
$$ v^2 = A u^2 + B u + C, \qquad A = k^2 \sin^2\theta - \cos^2\theta, \quad B = 2k^2 d \sin\theta, \quad C = k^2 d^2. $$
The number $A$ is negative when $\theta < 90^\circ - \alpha$, zero when $\theta = 90^\circ - \alpha$, and positive when $\theta > 90^\circ - \alpha$.
:::

::: proof
Expand $(d + u \sin\theta)^2 = d^2 + 2du\sin\theta + u^2 \sin^2\theta$, and move the term $u^2\cos^2\theta$ to the right: this gives the equation. For the sign of $A$, note that $\theta$ and $90^\circ - \alpha$ both lie between $0^\circ$ and $90^\circ$, where the tangent increases. If $\theta < 90^\circ$, then $\cos\theta > 0$ and
$$ A = \cos^2\theta \left(k^2 \tan^2\theta - 1\right). $$
Since $k \tan\theta > 0$, $A$ has the sign of $k\tan\theta - 1$, that is, of $\tan\theta - \tan(90^\circ - \alpha)$, because $\tan(90^\circ - \alpha) = \frac{1}{\tan\alpha} = \frac{1}{k}$. If $\theta = 90^\circ$, then $A = k^2 > 0$, and $90^\circ > 90^\circ - \alpha$.
:::

For $\theta = 0$ the plane is horizontal, $A = -1$, $B = 0$, and the equation is $u^2 + v^2 = k^2 d^2$. This is a circle of radius $kd$ about $D$, as it should be. For the other tilts we complete the square in $u$. @fig:con-curves shows the four cuts of @fig:con-opening, drawn in their own planes.

::: figure fig:con-curves {fig=s24-con-curves width=0.95}
The four cuts of @fig:con-opening in the coordinates of the cutting plane, for the half-angle $30^\circ$ and $d = 1$. (a) $\theta = 0^\circ$: the circle $u^2 + v^2 = \frac{1}{3}$. (b) $\theta = 40^\circ$: a closed curve, longer along the slope. (c) $\theta = 60^\circ$: the coefficient $A$ is 0, and the curve is a parabola. (d) $\theta = 80^\circ$: two branches, one from each half of the cone.
:::

::: example ex:con-three-cuts (Three cuts of one cone)
Let $\alpha = 30^\circ$, so $k^2 = \frac{1}{3}$, and let $d = 1$.

For $\theta = 60^\circ$ we get $A = \frac{1}{3}\cdot\frac{3}{4} - \frac{1}{4} = 0$ and $B = \frac{2}{3}\cdot\frac{\sqrt{3}}{2} = \frac{1}{\sqrt{3}}$. The equation is $v^2 = \frac{u}{\sqrt{3}} + \frac{1}{3}$, or $u = \sqrt{3}\,v^2 - \frac{1}{\sqrt{3}}$. This is a parabola that opens toward positive $u$, with the vertex at $u = -\frac{1}{\sqrt{3}} \approx -0.58$. It is $y = ax^2$ of S15 with the axes swapped and shifted.

For $\theta = 40^\circ$ we get $A \approx -0.449$, a negative number. Completing the square, $v^2 + 0.449\,(u - 0.477)^2 \approx 0.436$. Each of the two squares is at most 0.436, so the curve is closed and bounded: $u$ runs from about $-0.51$ to $1.46$, and $v$ from about $-0.66$ to $0.66$.

For $\theta = 80^\circ$ we get $A \approx 0.293$, and completing the square gives $0.293\,(u + 1.120)^2 - v^2 \approx 0.034$. Now $(u + 1.120)^2$ must be at least about $0.117$, so $u$ is at least $-0.78$ or at most $-1.46$: two branches, with a gap between them.
:::

The three equations of @ex:con-three-cuts are the patterns of the whole chapter. A sum of two squares equal to a positive number, $p(u - u_0)^2 + v^2 = r$, gives a closed curve. A difference of two squares, $p(u - u_0)^2 - v^2 = r$, gives two branches. One square equal to a linear expression gives a parabola. The next three sections name the first two curves, the ellipse and the hyperbola, and give them definitions that do not mention the cone.

::: pitfall pit:con-circle-only (Not every closed cut is a circle)
The cut of a cone by a tilted plane is not a circle, even though every horizontal cut is. In @ex:con-three-cuts the cut for $\theta = 40^\circ$ is about $1.97$ long and $1.32$ wide. Its centre, halfway along it at $u_0 \approx 0.477$, is not the point $D$ where the plane meets the axis of the cone.
:::

## Cuts through the vertex

If the plane passes through $V$, then $d = 0$, and the equation becomes $v^2 = A u^2$.

::: proposition prop:con-degenerate (Cuts through the vertex)
A plane through the vertex cuts the double cone in a single point if $\theta < 90^\circ - \alpha$, in one line if $\theta = 90^\circ - \alpha$, and in two lines that cross at $V$ if $\theta > 90^\circ - \alpha$.
:::

::: proof
If $A < 0$, then $v^2 = Au^2$ forces $v^2 \le 0$ and $Au^2 \ge 0$, so $u = v = 0$. If $A = 0$, then $v = 0$, the $u$-axis. If $A > 0$, then $v = \pm\sqrt{A}\,u$, two lines through the origin of the plane, which is $V$.
:::

@fig:con-degenerate shows the three cases. They are the limits of the four conics as the plane slides down to the vertex. The circle and the ellipse shrink to a point, the parabola closes up to a line, and the hyperbola flattens to a pair of lines. We call these limits degenerate conics. They return in @sec:con-general, where an equation that looks like a conic turns out to be one of them.

::: figure fig:con-degenerate {fig=s24-con-degenerate width=0.85}
Planes through the vertex. (a) A flat plane meets the cone only at $V$. (b) A plane along a generator touches the cone along that line. (c) A steeper plane cuts both halves in two lines through $V$.
:::

::: check chk:con-slices
1. A double cone has the half-angle $45^\circ$. For which tilts $\theta$ is the cut an ellipse, a parabola, a hyperbola?
2. Let $\alpha = 45^\circ$, $d = 2$ and $\theta = 30^\circ$. Find the equation of the cut, and decide what kind of curve it is.
3. Why is a horizontal cut of a cone a circle? Answer from the equation and from the picture.
4. A plane through the vertex has $\theta = 70^\circ$, and $\alpha = 30^\circ$. What is the cut?
:::
