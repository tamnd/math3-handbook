---
title: The angle between two vectors
---

Let $\mathbf{u}$ and $\mathbf{v}$ be vectors that are not $\mathbf{0}$. Draw their arrows from one point $O$, to the points $A$ and $B$. The [[angle>|angle]] $\theta$ between $\mathbf{u}$ and $\mathbf{v}$ is the angle $AOB$, with $0^\circ \le \theta \le 180^\circ$. It does not depend on the point $O$, because the arrows from another point are a translation of these. The next theorem connects this angle with the dot product.

::: theorem thm:dot-cosine (The dot product and the angle)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors that are not $\mathbf{0}$, and let $\theta$ be the angle between them. Then
$$ \mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta. $$ {#eq:dot-cosine}
:::

The plan of the proof: compute the third side of the triangle $OAB$ twice, once with the cosine rule and once with the rules of the dot product, and compare.

::: proof
First let $\mathbf{u}$ and $\mathbf{v}$ be not parallel. Then $O$, $A$ and $B$ form a triangle with $\overrightarrow{OA} = \mathbf{u}$, $\overrightarrow{OB} = \mathbf{v}$ and $\overrightarrow{AB} = \mathbf{v} - \mathbf{u}$ (@fig:dot-cosine-rule). The cosine rule for the angle $\theta$ at $O$ gives
$$ \lVert \mathbf{v} - \mathbf{u} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 - 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta. $$
By @eq:dot-square-difference, the left side is also $\lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v}$. Compare the two expressions: $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$.

Now let $\mathbf{v} = t\mathbf{u}$ with $t \ne 0$. If $t > 0$, then $\theta = 0^\circ$, and both sides of @eq:dot-cosine are $t\lVert \mathbf{u} \rVert^2$. If $t < 0$, then $\theta = 180^\circ$, and both sides are $t\lVert \mathbf{u} \rVert^2$ again, since $\lVert \mathbf{v} \rVert = -t\lVert \mathbf{u} \rVert$ and $\cos 180^\circ = -1$.
:::

::: figure fig:dot-cosine-rule {fig=s23-dot-cosine-rule width=0.5}
The triangle $OAB$ with sides $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{v} - \mathbf{u}$, and the angle $\theta$ at $O$. The cosine rule for this triangle gives @thm:dot-cosine.
:::

::: lean thm:dot-cosine
:::

So the dot product has a meaning that does not depend on the axes: it is the product of the two lengths and the cosine of the angle. In particular the work of a force is $\lVert \mathbf{F} \rVert \, \lVert \mathbf{d} \rVert \cos\theta$ for a move in any direction, as we promised in @sec:work.

## Computing angles

Solve @eq:dot-cosine for the cosine:
$$ \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert}. $$ {#eq:dot-angle}
Since $\theta$ lies between $0^\circ$ and $180^\circ$, the cosine fixes the angle.

::: example ex:dot-angle
Find the angle between $\mathbf{u} = (3, 1)$ and $\mathbf{v} = (1, 2)$.

We have $\mathbf{u} \cdot \mathbf{v} = 3 + 2 = 5$, $\lVert \mathbf{u} \rVert = \sqrt{10}$ and $\lVert \mathbf{v} \rVert = \sqrt{5}$. So $\cos\theta = 5 / \sqrt{50} = 1/\sqrt{2}$, and $\theta = 45^\circ$.

For $\mathbf{u} = (2, 1)$ and $\mathbf{w} = (-3, 1)$ we get $\mathbf{u} \cdot \mathbf{w} = -5$ and $\cos\theta = -5/\sqrt{50} = -1/\sqrt{2}$, so $\theta = 135^\circ$.
:::

The lengths in @eq:dot-angle are positive, so the sign of the cosine is the sign of the dot product. That gives a quick test (@fig:dot-sign): the angle is acute when $\mathbf{u} \cdot \mathbf{v} > 0$, a right angle when $\mathbf{u} \cdot \mathbf{v} = 0$, and obtuse when $\mathbf{u} \cdot \mathbf{v} < 0$.

::: figure fig:dot-sign {fig=s23-dot-sign width=0.95}
The sign of the dot product with $\mathbf{u} = (3, 0)$. (a) $\mathbf{v} = (2, 2)$, an acute angle, $\mathbf{u} \cdot \mathbf{v} = 6$. (b) $\mathbf{v} = (0, 2.5)$, a right angle, $\mathbf{u} \cdot \mathbf{v} = 0$. (c) $\mathbf{v} = (-2, 2)$, an obtuse angle, $\mathbf{u} \cdot \mathbf{v} = -6$.
:::

## Right angles

The case of a right angle is the most useful one.

::: corollary cor:dot-perpendicular (A test for right angles)
Two vectors $\mathbf{u}$ and $\mathbf{v}$ that are not $\mathbf{0}$ are perpendicular exactly when $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: proof
By @eq:dot-cosine, $\mathbf{u} \cdot \mathbf{v} = 0$ exactly when $\cos\theta = 0$, since both lengths are positive. For $0^\circ \le \theta \le 180^\circ$ this happens only at $\theta = 90^\circ$.
:::

::: lean cor:dot-perpendicular
:::

Perpendicular vectors are also called [[orthogonal>|orthogonal]]. We also call the zero vector orthogonal to every vector, because $\mathbf{0} \cdot \mathbf{v} = 0$. This keeps the test "dot product 0" free of exceptions.

::: example ex:dot-right-angle
In @ex:coord-triangle-sides of Chapter 2 we found a right angle at $A$ in the triangle $A = (1, 1)$, $B = (5, 3)$, $C = (0, 3)$ by computing three lengths. With the dot product one line is enough: $\overrightarrow{AB} \cdot \overrightarrow{AC} = (4, 2) \cdot (-1, 2) = -4 + 4 = 0$.
:::

To turn a vector by a right angle, exchange its components and change one sign. The vector $(-b, a)$ has the same length as $(a, b)$, and $(a, b) \cdot (-b, a) = -ab + ba = 0$. It is the turn of $(a, b)$ by $90^\circ$ counterclockwise (@fig:dot-turn), and $(b, -a)$ is the turn clockwise.

::: figure fig:dot-turn {fig=s23-dot-turn width=0.5}
The vector $(4, 1)$ and its turns by $90^\circ$: $(-1, 4)$ counterclockwise and $(1, -4)$ clockwise. All three have length $\sqrt{17}$.
:::

Greek tradition credits the next theorem to Thales of Miletus. Here it has a proof by the dot product.

::: theorem thm:dot-thales (Angle in a semicircle)
Let $AB$ be a diameter of a circle, and let $P$ be a point of the circle other than $A$ and $B$. Then the angle $APB$ is a right angle.
:::

::: proof
Put the origin at the centre of the circle, and let $r$ be its radius (@fig:dot-thales). Then $\mathbf{b} = -\mathbf{a}$, and $\lVert \mathbf{a} \rVert = \lVert \mathbf{p} \rVert = r$. By @eq:dot-square-difference,
$$ \overrightarrow{PA} \cdot \overrightarrow{PB} = (\mathbf{a} - \mathbf{p}) \cdot (-\mathbf{a} - \mathbf{p}) = -(\mathbf{a} - \mathbf{p}) \cdot (\mathbf{a} + \mathbf{p}) = -(\lVert \mathbf{a} \rVert^2 - \lVert \mathbf{p} \rVert^2) = 0. $$
The two vectors are not $\mathbf{0}$, since $P \ne A$ and $P \ne B$. By @cor:dot-perpendicular they are perpendicular.
:::

::: lean thm:dot-thales
:::

::: figure fig:dot-thales {fig=s23-dot-thales width=0.55}
Thales' theorem. With the origin at the centre, $\mathbf{b} = -\mathbf{a}$ and $\lVert \mathbf{p} \rVert = \lVert \mathbf{a} \rVert$, so $\overrightarrow{PA} \cdot \overrightarrow{PB} = 0$ for each point $P$ of the circle.
:::

## The angle of a triangle

To find the angle of a triangle at a vertex, both arrows must start at that vertex (@fig:dot-tails).

::: pitfall pit:dot-tails (Both arrows start at the vertex)
The angle of the triangle $ABC$ at $B$ is the angle between $\overrightarrow{BA}$ and $\overrightarrow{BC}$. If you use $\overrightarrow{AB}$ and $\overrightarrow{BC}$, the arrows go head to tail, and @eq:dot-angle gives $180^\circ$ minus the angle at $B$. The sign of the cosine changes, so an acute angle looks obtuse.
:::

::: figure fig:dot-tails {fig=s23-dot-tails width=0.85}
The angle at $B$. (a) Right: $\overrightarrow{BA}$ and $\overrightarrow{BC}$ both start at $B$, and the angle between them is the angle of the triangle. (b) Wrong: $\overrightarrow{AB}$ and $\overrightarrow{BC}$ go head to tail, and the angle between them is the outer angle at $B$.
:::

::: remark rem:dot-bound
Since $|\cos\theta| \le 1$, @eq:dot-cosine gives $|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$ for all vectors $\mathbf{u}$ and $\mathbf{v}$. This is the Cauchy-Schwarz inequality. In A1 Linear Algebra it is proved without angles, and then it is used to define the angle in spaces of any dimension. @exr:dot-sum-of-squares and @exr:dot-triangle-inequality use it.
:::

::: check chk:dot-angle
1. Find the angle between $(1, 0)$ and $(-1, 1)$.
2. For which $k$ are $(k, 2)$ and $(3, -6)$ perpendicular?
3. Is the angle between $(5, -2)$ and $(1, 3)$ acute, right or obtuse?
4. Turn $(2, -5)$ by $90^\circ$ counterclockwise.
:::
