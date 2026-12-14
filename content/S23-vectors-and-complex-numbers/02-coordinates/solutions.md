---
title: Solutions
---

## Check yourself

::: answer chk:coord-components
1. $(4 - 1, 2 - 5) = (3, -3)$: 3 steps right and 3 steps down.
2. $\mathbf{u} + 2\mathbf{v} = (3 - 2, -2 + 10) = (1, 8)$ and $3\mathbf{u} - \mathbf{v} = (9 + 1, -6 - 5) = (10, -11)$.
3. $x + 1 = 3$ and $4 = 2y$, so $x = 2$ and $y = 2$.
:::

::: answer chk:coord-position
1. $\overrightarrow{PQ} = (-3 - 2, 4 - (-1)) = (-5, 5)$.
2. At $(1 + 2, -1 + 5) = (3, 4)$.
3. Yes: $4 \cdot 9 - (-6)(-6) = 36 - 36 = 0$. In fact $(-6, 9) = -\tfrac{3}{2}(4, -6)$.
:::

::: answer chk:coord-length
1. $\sqrt{25 + 144} = 13$, and $\sqrt{3^2 + 4^2} = 5$.
2. $\left(\tfrac{1}{\sqrt{2}}, -\tfrac{1}{\sqrt{2}}\right)$.
3. $6(\cos 60^\circ, \sin 60^\circ) = (3, 3\sqrt{3})$.
:::

::: answer chk:coord-dividing
1. $(1, 2)$.
2. $\mathbf{p} = \tfrac{1}{4}\mathbf{a} + \tfrac{3}{4}\mathbf{b} = (6, 0)$.
3. $\left(1, 3\right)$, since $\tfrac{1 + 5 - 3}{3} = 1$ and $\tfrac{2 - 1 + 8}{3} = 3$.
4. $t = \tfrac{1}{2}$.
:::

## Exercises

::: solution exr:coord-triangle-arrows
(a) $\overrightarrow{AB} = (3, 4)$, $\overrightarrow{BC} = (-6, -2)$ and $\overrightarrow{CA} = (3, -2)$.

(b) The sum is $(3 - 6 + 3, 4 - 2 - 2) = (0, 0)$. The triangle rule predicts it: $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$, and $\overrightarrow{AC} + \overrightarrow{CA} = \overrightarrow{AA} = \mathbf{0}$.
:::

::: solution exr:coord-compute
(a) $(1 + 3 + 2, -2 + 0 - 5) = (6, -7)$.

(b) $(3 - 6, -6 - 0) = (-3, -6)$.

(c) $\tfrac{1}{2}(1, 5) = (0.5, 2.5)$.

(d) $2\mathbf{u} - 2\mathbf{w} + 2\mathbf{w} = 2\mathbf{u} = (2, -4)$. The rules of Chapter 1 save the work.
:::

::: solution exr:coord-point-or-vector
(a) The end point has position vector $(4, 1) + (2, -3) = (6, -2)$.

(b) Sam used the arrow of $\mathbf{v}$ that starts at $O$, but the arrow in the question starts at $P$.

(c) The point $(2, -3)$. Its arrow from $O$ and the arrow from $P$ to $(6, -2)$ are parallel, equally long and point the same way.
:::

::: solution exr:coord-lengths
(a) $\sqrt{36 + 64} = 10$, $\sqrt{4 + 4} = 2\sqrt{2}$, $\sqrt{25 + 144} = 13$ and $7$.

(b) The vector between the points is $(4, -3)$, so the distance is 5. The second vector is $(0, 8)$, and the distance is 8.
:::

::: solution exr:coord-unit-vectors
(a) $\lVert (-8, 6) \rVert = 10$, so the unit vector is $(-0.8, 0.6)$. $\lVert (2, 2) \rVert = 2\sqrt{2}$, so the unit vector is $\left(\tfrac{1}{\sqrt{2}}, \tfrac{1}{\sqrt{2}}\right)$.

(b) $\lVert (3, -4) \rVert = 5$, so the vector is $\tfrac{15}{5}(3, -4) = (9, -12)$.
:::

::: solution exr:coord-solve-combination
We need $2a - b = 4$ and $a + 3b = 9$. The first equation gives $b = 2a - 4$. Then $a + 6a - 12 = 9$, so $a = 3$ and $b = 2$. Check: $3(2, 1) + 2(-1, 3) = (6 - 2, 3 + 6) = (4, 9)$.
:::

::: solution exr:coord-no-combination
(a) $\mathbf{v} = -2\mathbf{u}$.

(b) The equations are $a - 2b = 1$ and $2a - 4b = 0$. The left side of the second equation is twice the left side of the first, so it would be 2, not 0. No numbers solve both.

(c) Each combination is $a\mathbf{u} + b\mathbf{v} = (a - 2b)\mathbf{u}$, a multiple of $\mathbf{u}$. These are the vectors whose arrows from $O$ end on the line through $O$ and $(1, 2)$.
:::

::: solution exr:coord-three-parallelograms
The fourth vertex $D$ is opposite one of the three given points. Opposite $B$: $\mathbf{d} = \mathbf{a} + \mathbf{c} - \mathbf{b} = (-1, 2)$. Opposite $C$: $\mathbf{d} = \mathbf{a} + \mathbf{b} - \mathbf{c} = (3, -2)$. Opposite $A$: $\mathbf{d} = \mathbf{b} + \mathbf{c} - \mathbf{a} = (5, 4)$. The three points form a triangle, and its sides are the midlines of the triangle of the three answers.
:::

::: solution exr:coord-collinear-k
With $A = (1, 2)$, we have $\overrightarrow{AB} = (2, k - 2)$ and $\overrightarrow{AC} = (6, 9)$. By @eq:coord-parallel, $2 \cdot 9 - (k - 2) \cdot 6 = 0$, so $k - 2 = 3$ and $k = 5$.
:::

::: solution exr:coord-ratio
(a) $\mathbf{p} = \tfrac{3\mathbf{a} + 2\mathbf{b}}{5} = \left(\tfrac{-3 + 18}{5}, \tfrac{12 - 2}{5}\right) = (3, 2)$.

(b) $\mathbf{q} = \tfrac{2\mathbf{a} + 3\mathbf{b}}{5} = \left(\tfrac{-2 + 27}{5}, \tfrac{8 - 3}{5}\right) = (5, 1)$.

(c) Both midpoints are $(4, 1.5)$. In general $\mathbf{p} + \mathbf{q} = \tfrac{5\mathbf{a} + 5\mathbf{b}}{5} = \mathbf{a} + \mathbf{b}$, so the midpoints $\tfrac{1}{2}(\mathbf{p} + \mathbf{q})$ and $\tfrac{1}{2}(\mathbf{a} + \mathbf{b})$ are equal.
:::

::: solution exr:coord-isosceles
$\overrightarrow{AB} = (4, 2)$, $\overrightarrow{AC} = (1, 3)$ and $\overrightarrow{CB} = (3, -1)$. So $AB = \sqrt{20}$, $AC = \sqrt{10}$ and $CB = \sqrt{10}$. The triangle is isosceles with $AC = CB$. Also $AC^2 + CB^2 = 20 = AB^2$, so by the converse of Pythagoras' theorem the right angle is at $C$.
:::

::: solution exr:coord-balance
$\mathbf{F}_3 = -(\mathbf{F}_1 + \mathbf{F}_2) = -(-2, 6) = (2, -6)$. Its size is $\sqrt{4 + 36} = 2\sqrt{10} \approx 6.3$ N.
:::

::: hint exr:coord-midpoint-triangle
Write $\mathbf{d}$, $\mathbf{e}$ and $\mathbf{f}$ with the midpoint formula, and add them.
:::

::: solution exr:coord-midpoint-triangle
We have $\mathbf{d} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c})$, $\mathbf{e} = \tfrac{1}{2}(\mathbf{c} + \mathbf{a})$ and $\mathbf{f} = \tfrac{1}{2}(\mathbf{a} + \mathbf{b})$. So $\mathbf{d} + \mathbf{e} + \mathbf{f} = \mathbf{a} + \mathbf{b} + \mathbf{c}$. Divide by 3: the centroids $\tfrac{1}{3}(\mathbf{d} + \mathbf{e} + \mathbf{f})$ and $\tfrac{1}{3}(\mathbf{a} + \mathbf{b} + \mathbf{c})$ are equal.
:::

::: hint exr:coord-equidistant
Write $PA^2 = PB^2$ with @eq:coord-distance. The squares $x^2$ and $y^2$ cancel.
:::

::: solution exr:coord-equidistant
(a) For $P = (0, y)$: $4 + (y - 1)^2 = 36 + (y - 5)^2$. Expand: $y^2 - 2y + 5 = y^2 - 10y + 61$, so $8y = 56$ and $y = 7$. The point is $(0, 7)$.

(b) $PA = PB$ is the same as $PA^2 = PB^2$, that is $(x - 2)^2 + (y - 1)^2 = (x - 6)^2 + (y - 5)^2$. Expand and cancel $x^2$ and $y^2$: $-4x + 4 - 2y + 1 = -12x + 36 - 10y + 25$. So $8x + 8y = 56$, that is $x + y = 7$. Each step can be read backward, so the two conditions are equivalent.

(c) The midpoint is $(4, 3)$, and $4 + 3 = 7$. It must satisfy the equation because it is at the same distance from $A$ and from $B$.
:::

::: hint exr:coord-area
The rectangle has area $a_1 b_2$. Subtract the three right triangles of @fig:coord-area.
:::

::: solution exr:coord-area
The three right triangles have legs $a_1$ and $a_2$, legs $b_1$ and $b_2$, and legs $a_1 - b_1$ and $b_2 - a_2$. So the area of $OAB$ is
$$ a_1 b_2 - \tfrac{1}{2}a_1 a_2 - \tfrac{1}{2}b_1 b_2 - \tfrac{1}{2}(a_1 - b_1)(b_2 - a_2). $$
The last product is $a_1 b_2 - a_1 a_2 - b_1 b_2 + a_2 b_1$. After this is put in, the terms $a_1 a_2$ and $b_1 b_2$ cancel, and the area is $\tfrac{1}{2}a_1 b_2 - \tfrac{1}{2}a_2 b_1$.
:::

::: hint exr:coord-parallelogram-cut
Put $A$ at the origin and write $\mathbf{b}$ and $\mathbf{d}$ for the position vectors of $B$ and $D$. Then $\mathbf{c} = \mathbf{b} + \mathbf{d}$. Write the points of $AM$ as $s\mathbf{m}$ and the points of $BD$ as $(1 - u)\mathbf{b} + u\mathbf{d}$, and use @thm:two-directions.
:::

::: solution exr:coord-parallelogram-cut
With $A$ at the origin, $\mathbf{m} = \tfrac{1}{2}(\mathbf{c} + \mathbf{d}) = \tfrac{1}{2}\mathbf{b} + \mathbf{d}$. The point $P$ is on both segments, so $s(\tfrac{1}{2}\mathbf{b} + \mathbf{d}) = (1 - u)\mathbf{b} + u\mathbf{d}$ for some numbers $s$ and $u$. The vectors $\mathbf{b}$ and $\mathbf{d}$ are not parallel, so by @thm:two-directions we may compare the numbers: $\tfrac{s}{2} = 1 - u$ and $s = u$. So $\tfrac{u}{2} = 1 - u$ and $u = \tfrac{2}{3}$. By @prop:coord-segment, $BP = \tfrac{2}{3} BD$, so $BP : PD = 2 : 1$.
:::

::: hint exr:coord-plane-wind
A bearing of $060^\circ$ is $30^\circ$ above the east direction, so use @eq:coord-polar with $\theta = 30^\circ$. At the end, turn the angle above east back into a bearing.
:::

::: solution exr:coord-plane-wind
(a) In the air: $500(\cos 30^\circ, \sin 30^\circ) \approx (433.0, 250)$. The wind: $(80, 0)$.

(b) Over the ground the velocity is about $(513.0, 250)$. The speed is $\sqrt{513.0^2 + 250^2} \approx 571$ km/h. The angle above east has $\tan\theta = 250 / 513.0$, so $\theta \approx 26^\circ$, and the bearing is $90^\circ - 26^\circ = 064^\circ$.
:::

::: hint exr:coord-stewart
Take $A$ as the origin, and let $\mathbf{p} = (p_1, p_2)$ and $\mathbf{q} = (q_1, q_2)$ be the position vectors of $B$ and $C$, so $\lVert \mathbf{p} \rVert = c$ and $\lVert \mathbf{q} \rVert = b$. By @eq:coord-section, $D$ has the position vector $\frac{n\mathbf{p} + m\mathbf{q}}{a}$. Compute $d^2$ in coordinates. The mixed term $p_1 q_1 + p_2 q_2$ also appears in $a^2 = (q_1 - p_1)^2 + (q_2 - p_2)^2$, so you can replace it. For the median, $m = n = 3$, and the answer is $2\sqrt{7}$.
:::
