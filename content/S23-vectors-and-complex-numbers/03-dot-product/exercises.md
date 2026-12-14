---
title: Exercises
---

::: exercise exr:dot-compute {level=1}
Compute the dot products.

(a) $(2, 3) \cdot (4, -1)$ (b) $(-1, 5) \cdot (5, 1)$ (c) $(0, 7) \cdot (3, -2)$ (d) $(3, 4) \cdot (3, 4)$
:::

::: exercise exr:dot-number-or-vector {level=1}
Let $\mathbf{u} = (1, 2)$, $\mathbf{v} = (3, -1)$ and $\mathbf{w} = (2, 2)$. For each expression, say whether it is a number, a vector, or meaningless. Compute the ones that have a meaning.

(a) $\mathbf{u} \cdot \mathbf{v}$ (b) $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ (c) $\mathbf{u} \cdot (\mathbf{v} \cdot \mathbf{w})$ (d) $\mathbf{u} \cdot \mathbf{v} + \mathbf{w}$ (e) $(\mathbf{u} + \mathbf{v}) \cdot \mathbf{w}$ (f) $\lVert \mathbf{u} \rVert\,\mathbf{v}$

(g) Ali writes $\mathbf{u} \cdot \mathbf{v} = (3, -2)$. Explain the error to Ali in one sentence.
:::

::: exercise exr:dot-angles {level=1}
Find the angle between the vectors.

(a) $(1, 0)$ and $(1, 1)$ (b) $(1, \sqrt{3})$ and $(-1, \sqrt{3})$ (c) $(2, -1)$ and $(-4, 2)$
:::

::: exercise exr:dot-perpendicular-k {level=1}
(a) Find $k$ such that $(k, 3)$ and $(2, -4)$ are perpendicular.

(b) Find all $k$ such that $(k, 2)$ and $(k, -8)$ are perpendicular.
:::

::: exercise exr:dot-projection-basic {level=1}
Let $\mathbf{u} = (5, 1)$. Find $\operatorname{proj}_{\mathbf{v}} \mathbf{u}$ for $\mathbf{v} = (1, 0)$, for $\mathbf{v} = (0, 1)$ and for $\mathbf{v} = (1, 1)$. Draw the three projections.
:::

::: exercise exr:dot-expand-rules {level=2}
Let $\lVert \mathbf{u} \rVert = 3$, $\lVert \mathbf{v} \rVert = 2$ and $\mathbf{u} \cdot \mathbf{v} = -1$. Compute

(a) $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v})$; (b) $\lVert \mathbf{u} + \mathbf{v} \rVert$; (c) $(2\mathbf{u} - \mathbf{v}) \cdot (\mathbf{u} + 3\mathbf{v})$.

Give the rule of @prop:dot-rules for each step of (c).
:::

::: exercise exr:dot-triangle-angles {level=2}
Find the three angles of the triangle with vertices $A = (0, 0)$, $B = (4, 0)$ and $C = (1, 3)$, to the nearest tenth of a degree. Check that they add up to $180^\circ$.
:::

::: exercise exr:dot-rhombus {level=2}
A rhombus has four sides of equal length. Let its sides from one vertex be $\mathbf{u}$ and $\mathbf{v}$, with $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$. Prove that its diagonals are perpendicular.
:::

::: exercise exr:dot-sled-work {level=2}
A sled is pulled 40 m across flat snow by a rope at $25^\circ$ to the ground, with a force of 60 N. Find the work, first with $\lVert \mathbf{F} \rVert \, \lVert \mathbf{d} \rVert \cos\theta$ and then in components. The two answers must agree.
:::

::: exercise exr:dot-unit-perpendicular {level=2}
Find the two unit vectors that are perpendicular to $(3, 4)$.
:::

::: exercise exr:dot-split {level=2}
Write $\mathbf{u} = (1, 7)$ as $\mathbf{p} + \mathbf{q}$, where $\mathbf{p}$ is parallel to $\mathbf{v} = (1, 2)$ and $\mathbf{q}$ is perpendicular to $\mathbf{v}$. Check both conditions.
:::

::: exercise exr:dot-same-product {level=2}
Let $\mathbf{u} = (1, 1)$.

(a) Find two different vectors $\mathbf{v}$ and $\mathbf{w}$ with $\mathbf{u} \cdot \mathbf{v} = \mathbf{u} \cdot \mathbf{w} = 4$.

(b) Describe all vectors $\mathbf{x} = (x, y)$ with $\mathbf{u} \cdot \mathbf{x} = 4$: where do their arrows from $O$ end?
:::

::: exercise exr:dot-median-length {level=3}
In the triangle $ABC$, let $M$ be the midpoint of $BC$, and let $a = BC$, $b = CA$ and $c = AB$. Use @ex:dot-diagonals to prove that
$$ AM^2 = \frac{2b^2 + 2c^2 - a^2}{4}. $$
Find the length of the median $AM$ when $a = 6$, $b = 5$ and $c = 7$.
:::

::: exercise exr:dot-sum-of-squares {level=3}
Apply @rem:dot-bound to $\mathbf{u} = (a, b)$ and $\mathbf{v} = (1, 1)$, and prove that $(a + b)^2 \le 2(a^2 + b^2)$ for all numbers $a$ and $b$. When does equality hold?
:::

::: exercise exr:dot-bisector {level=3}
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors that are not $\mathbf{0}$ and not parallel, and let $\mathbf{w} = \lVert \mathbf{v} \rVert\,\mathbf{u} + \lVert \mathbf{u} \rVert\,\mathbf{v}$. Prove that the angle between $\mathbf{w}$ and $\mathbf{u}$ is equal to the angle between $\mathbf{w}$ and $\mathbf{v}$. So $\mathbf{w}$ points along the bisector of the angle between $\mathbf{u}$ and $\mathbf{v}$.
:::

::: exercise exr:dot-square-midpoints {level=3}
Let $ABCD$ be a square, let $M$ be the midpoint of $BC$, and let $N$ be the midpoint of $CD$. Prove that the segments $AM$ and $BN$ are perpendicular.
:::

::: exercise exr:dot-triangle-inequality {level=3}
Use @eq:dot-square-sum and @rem:dot-bound to prove that $\lVert \mathbf{u} + \mathbf{v} \rVert \le \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$ for all vectors $\mathbf{u}$ and $\mathbf{v}$. Compare with @pit:sum-of-lengths of Chapter 1.
:::

::: exercise exr:dot-altitudes {level=4 source=coxeter1967}
The altitudes of a triangle are the three lines through a vertex at a right angle to the opposite side. Prove with the dot product that the three altitudes of each triangle pass through one point.
:::

## Talk about it

1. Some books define the dot product by $\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$ and then prove the formula with components. This chapter went the other way. Discuss what each way must prove, and which definition works for vectors with ten components.
2. Explain to a friend why the dot product of a vector with itself can never be negative, and why the product of two different vectors can.
3. A friend says: "If $\mathbf{u} \cdot \mathbf{v} = 0$, then $\mathbf{u} = \mathbf{0}$ or $\mathbf{v} = \mathbf{0}$, as with numbers." Find a counterexample, and agree on the right statement.
4. Project: tie a string to a toy car and pull it with a spring scale at different angles to the floor, over the same distance. Record the reading of the scale and the angle, and compare the products $\lVert \mathbf{F} \rVert \cos\theta$ for the different angles.
