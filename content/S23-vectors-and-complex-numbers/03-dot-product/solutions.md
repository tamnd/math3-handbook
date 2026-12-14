---
title: Solutions
---

## Check yourself

::: answer chk:dot-work
1. $8 - 18 = -10$ and $2 - 15 = -13$.
2. The first is a number: a product of two numbers. The second is meaningless: $\mathbf{v} \cdot \mathbf{w}$ is a number, and a number cannot be added to the vector $\mathbf{u}$.
3. $(6, 8) \cdot (3, 0) = 18$ J.
:::

::: answer chk:dot-rules
1. $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = 4 + 6 + 25 = 35$ and $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = 4 - 25 = -21$.
2. $2\,\mathbf{u} \cdot \mathbf{w} - \mathbf{v} \cdot \mathbf{w}$.
3. We need $w_1 + w_2 = 5$, for example $\mathbf{w} = (5, 0)$ or $(2, 3)$.
:::

::: answer chk:dot-angle
1. $\cos\theta = -1/\sqrt{2}$, so $\theta = 135^\circ$.
2. $3k - 12 = 0$, so $k = 4$.
3. $5 - 6 = -1 < 0$, so the angle is obtuse.
4. $(5, 2)$.
:::

::: answer chk:dot-projection
1. $\mathbf{u} \cdot \mathbf{v} = 6$ and $\mathbf{v} \cdot \mathbf{v} = 2$, so the projection is $3(1, 1) = (3, 3)$.
2. $(5, 0)$ and $(0, -3)$.
3. Against $\mathbf{v}$: the number in front of $\mathbf{v}$ in @eq:dot-projection is negative.
:::

## Exercises

::: solution exr:dot-compute
(a) $8 - 3 = 5$. (b) $-5 + 5 = 0$. (c) $0 - 14 = -14$. (d) $9 + 16 = 25 = \lVert (3, 4) \rVert^2$.
:::

::: solution exr:dot-number-or-vector
(a) A number: $3 - 2 = 1$.

(b) A vector: $1 \cdot (2, 2) = (2, 2)$.

(c) Meaningless: $\mathbf{v} \cdot \mathbf{w}$ is a number, and $\mathbf{u}$ cannot be dotted with a number.

(d) Meaningless: the number $\mathbf{u} \cdot \mathbf{v}$ cannot be added to the vector $\mathbf{w}$.

(e) A number: $(4, 1) \cdot (2, 2) = 10$.

(f) A vector: $\sqrt{5}\,(3, -1)$.

(g) The dot product adds the two products $3$ and $-2$ to the single number $1$; it is not a list of the products.
:::

::: solution exr:dot-angles
(a) $\cos\theta = 1/\sqrt{2}$, so $\theta = 45^\circ$.

(b) The dot product is $-1 + 3 = 2$ and both lengths are 2, so $\cos\theta = \tfrac{1}{2}$ and $\theta = 60^\circ$.

(c) $(-4, 2) = -2(2, -1)$, so the vectors point in opposite directions and $\theta = 180^\circ$. Check: $\cos\theta = -10/(\sqrt{5}\sqrt{20}) = -1$.
:::

::: solution exr:dot-perpendicular-k
(a) $2k - 12 = 0$, so $k = 6$.

(b) $k^2 - 16 = 0$, so $k = 4$ or $k = -4$.
:::

::: solution exr:dot-projection-basic
Onto $(1, 0)$: $(5, 0)$. Onto $(0, 1)$: $(0, 1)$. Onto $(1, 1)$: $\tfrac{6}{2}(1, 1) = (3, 3)$.
:::

::: solution exr:dot-expand-rules
(a) $9 - 4 = 5$.

(b) $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = 9 - 2 + 4 = 11$, so $\lVert \mathbf{u} + \mathbf{v} \rVert = \sqrt{11}$.

(c) Rule (b), with rule (a) for the left factor, opens both brackets: $2\mathbf{u} \cdot \mathbf{u} + 2\mathbf{u} \cdot 3\mathbf{v} - \mathbf{v} \cdot \mathbf{u} - \mathbf{v} \cdot 3\mathbf{v}$. Rule (c) moves the numbers out, and rule (a) gives $\mathbf{v} \cdot \mathbf{u} = \mathbf{u} \cdot \mathbf{v}$. So the value is $18 - 6 + 1 - 12 = 1$.
:::

::: solution exr:dot-triangle-angles
At $A$: $(4, 0) \cdot (1, 3) = 4$, so $\cos A = 4/(4\sqrt{10})$ and $A \approx 71.6^\circ$. At $B$: $(-4, 0) \cdot (-3, 3) = 12$, so $\cos B = 12/(4 \cdot 3\sqrt{2}) = 1/\sqrt{2}$ and $B = 45^\circ$. At $C$: $(-1, -3) \cdot (3, -3) = 6$, so $\cos C = 6/(\sqrt{10} \cdot 3\sqrt{2}) = 1/\sqrt{5}$ and $C \approx 63.4^\circ$. The sum is $71.6^\circ + 45^\circ + 63.4^\circ = 180^\circ$.
:::

::: solution exr:dot-rhombus
The diagonals are $\mathbf{u} + \mathbf{v}$ and $\mathbf{u} - \mathbf{v}$. By @eq:dot-square-difference, $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = \lVert \mathbf{u} \rVert^2 - \lVert \mathbf{v} \rVert^2 = 0$. Both diagonals are not $\mathbf{0}$, since $\mathbf{u}$ and $\mathbf{v}$ are not parallel. So they are perpendicular by @cor:dot-perpendicular.
:::

::: solution exr:dot-sled-work
$60 \cdot 40 \cos 25^\circ \approx 2175$ J. In components, $\mathbf{F} \approx (54.38, 25.36)$ and $\mathbf{d} = (40, 0)$, so $\mathbf{F} \cdot \mathbf{d} \approx 54.38 \cdot 40 \approx 2175$ J.
:::

::: solution exr:dot-unit-perpendicular
The turns of $(3, 4)$ by $90^\circ$ are $(-4, 3)$ and $(4, -3)$, both of length 5. The unit vectors are $(-0.8, 0.6)$ and $(0.8, -0.6)$. Each vector $(x, y)$ perpendicular to $(3, 4)$ has $3x + 4y = 0$, so it is a multiple of $(-4, 3)$, and these two are the only unit vectors.
:::

::: solution exr:dot-split
$\mathbf{u} \cdot \mathbf{v} = 1 + 14 = 15$ and $\mathbf{v} \cdot \mathbf{v} = 5$, so $\mathbf{p} = 3(1, 2) = (3, 6)$ and $\mathbf{q} = (1, 7) - (3, 6) = (-2, 1)$. Check: $\mathbf{p} = 3\mathbf{v}$ is parallel to $\mathbf{v}$, and $\mathbf{q} \cdot \mathbf{v} = -2 + 2 = 0$.
:::

::: solution exr:dot-same-product
(a) For example $\mathbf{v} = (4, 0)$ and $\mathbf{w} = (1, 3)$.

(b) The condition is $x + y = 4$. The arrows from $O$ end on the line $x + y = 4$, which is at a right angle to $\mathbf{u}$ and passes through $(2, 2)$.
:::

::: hint exr:dot-median-length
Let $\mathbf{u} = \overrightarrow{AB}$ and $\mathbf{v} = \overrightarrow{AC}$. Then $\overrightarrow{AM} = \tfrac{1}{2}(\mathbf{u} + \mathbf{v})$ and $\overrightarrow{BC} = \mathbf{v} - \mathbf{u}$.
:::

::: solution exr:dot-median-length
With the hint, $4AM^2 = \lVert \mathbf{u} + \mathbf{v} \rVert^2$ and $a^2 = \lVert \mathbf{u} - \mathbf{v} \rVert^2$. By @ex:dot-diagonals, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2 - \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2c^2 + 2b^2 - a^2$. Divide by 4. For $a = 6$, $b = 5$, $c = 7$: $AM^2 = (50 + 98 - 36)/4 = 28$, so $AM = 2\sqrt{7} \approx 5.29$.
:::

::: hint exr:dot-sum-of-squares
$\mathbf{u} \cdot \mathbf{v} = a + b$, $\lVert \mathbf{u} \rVert = \sqrt{a^2 + b^2}$ and $\lVert \mathbf{v} \rVert = \sqrt{2}$. Square both sides of the inequality.
:::

::: solution exr:dot-sum-of-squares
By @rem:dot-bound, $|a + b| \le \sqrt{a^2 + b^2}\,\sqrt{2}$. Both sides are not negative, so we may square them: $(a + b)^2 \le 2(a^2 + b^2)$. Equality holds when $\cos\theta = \pm 1$ or $\mathbf{u} = \mathbf{0}$, that is when $(a, b)$ is a multiple of $(1, 1)$: exactly when $a = b$. Directly: $2(a^2 + b^2) - (a + b)^2 = (a - b)^2 \ge 0$.
:::

::: hint exr:dot-bisector
Compute $\mathbf{w} \cdot \mathbf{u}$ and $\mathbf{w} \cdot \mathbf{v}$, and then the two cosines with @eq:dot-angle. Both cosines have the same numerator after you divide by the lengths of $\mathbf{u}$ and $\mathbf{v}$.
:::

::: solution exr:dot-bisector
Write $a = \lVert \mathbf{u} \rVert$ and $b = \lVert \mathbf{v} \rVert$. Then $\mathbf{w} \cdot \mathbf{u} = b a^2 + a\,\mathbf{u} \cdot \mathbf{v} = a(ab + \mathbf{u} \cdot \mathbf{v})$, and in the same way $\mathbf{w} \cdot \mathbf{v} = b(ab + \mathbf{u} \cdot \mathbf{v})$. The vector $\mathbf{w}$ is not $\mathbf{0}$, because $\mathbf{u}$ and $\mathbf{v}$ are not parallel. So the cosine of the angle between $\mathbf{w}$ and $\mathbf{u}$ is $\frac{a(ab + \mathbf{u} \cdot \mathbf{v})}{\lVert \mathbf{w} \rVert\, a} = \frac{ab + \mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{w} \rVert}$. The cosine of the angle between $\mathbf{w}$ and $\mathbf{v}$ is the same number. Equal cosines give equal angles between $0^\circ$ and $180^\circ$.
:::

::: hint exr:dot-square-midpoints
Put $A = (0, 0)$, $B = (2, 0)$, $C = (2, 2)$ and $D = (0, 2)$. A square of any size is this square scaled, and scaling does not change angles.
:::

::: solution exr:dot-square-midpoints
With the hint, $M = (2, 1)$ and $N = (1, 2)$. Then $\overrightarrow{AM} = (2, 1)$ and $\overrightarrow{BN} = (-1, 2)$, and $\overrightarrow{AM} \cdot \overrightarrow{BN} = -2 + 2 = 0$. By @cor:dot-perpendicular, the segments are perpendicular. In a square of side $s$ the vectors are $\tfrac{s}{2}$ times these, and the dot product is still 0.
:::

::: hint exr:dot-triangle-inequality
Show that $\lVert \mathbf{u} + \mathbf{v} \rVert^2 \le (\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2$, and take square roots.
:::

::: solution exr:dot-triangle-inequality
By @eq:dot-square-sum and @rem:dot-bound,
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2 \le \lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2 = (\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2. $$
Both sides are lengths, so they are not negative, and we may take square roots. @pit:sum-of-lengths said that lengths do not add. This inequality says that the length of a sum is never more than the sum of the lengths.
:::

::: hint exr:dot-altitudes
Let $H$ be the point where the altitudes from $A$ and $B$ meet, so $(\mathbf{h} - \mathbf{a}) \cdot (\mathbf{b} - \mathbf{c}) = 0$ and $(\mathbf{h} - \mathbf{b}) \cdot (\mathbf{c} - \mathbf{a}) = 0$. Expand and check that the sum $(\mathbf{h} - \mathbf{a}) \cdot (\mathbf{b} - \mathbf{c}) + (\mathbf{h} - \mathbf{b}) \cdot (\mathbf{c} - \mathbf{a}) + (\mathbf{h} - \mathbf{c}) \cdot (\mathbf{a} - \mathbf{b})$ is 0 for all vectors. Explain why the two altitudes meet at all.
:::
