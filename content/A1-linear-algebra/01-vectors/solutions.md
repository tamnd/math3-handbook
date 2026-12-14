---
title: Solutions
---

## Check yourself

::: answer chk:arrows-and-lists
1. $(5 - 2, 3 - (-1)) = (3, 4)$.
2. At $(1 + 4, 1 - 2) = (5, -1)$.
3. No. The first is in $\mathbb{R}^2$ and the second in $\mathbb{R}^3$, and vectors with different numbers of entries are never equal.
:::

::: answer chk:sums-and-multiples
1. $(3, -3, 6) - (0, 2, 2) = (3, -5, 4)$.
2. $2\mathbf{x} = (5, 0) - (1, 4) = (4, -4)$, so $\mathbf{x} = (2, -2)$.
3. $(-3, -\tfrac32) = -\tfrac32 (2, 1)$, the multiple with $c = -\tfrac32$.
:::

::: answer chk:linear-combinations
1. $a(2, 1) + b(1, 3) = (5, 5)$ gives $2a + b = 5$ and $a + 3b = 5$, so $a = 2$ and $b = 1$: $(5, 5) = 2(2, 1) + (1, 3)$.
2. No. $a(1, 0, 1) + b(0, 1, 1) = (a, b, a + b)$, and $a = 1$, $b = 1$ give $(1, 1, 2) \neq (1, 1, 1)$.
3. $(-3, 3) = -3(1, -1)$, so the span is the span of $(1, -1)$: the line $y = -x$.
:::

::: answer chk:dot-product
1. $3 + 0 + 8 = 11$. The lengths are $\sqrt{1 + 4 + 4} = 3$ and $\sqrt{9 + 0 + 16} = 5$.
2. $\tfrac13 (1, -2, 2) = (\tfrac13, -\tfrac23, \tfrac23)$.
3. $\cos\theta = -1 / (1 \cdot \sqrt2)$, so $\theta = 135^\circ$, or $3\pi/4$.
4. $3h - 12 = 0$, so $h = 4$.
:::

::: answer chk:lines-and-planes
1. The direction is $(3, 1, 0) - (1, 0, 2) = (2, 1, -2)$, so $\mathbf{x} = (1, 0, 2) + t(2, 1, -2)$.
2. Yes, $1 - 2 + 1 = 0$. A normal vector is $(1, -2, 1)$.
3. $|0 - 9| / \lVert (1, 2, 2) \rVert = 9 / 3 = 3$.
:::

::: answer chk:cross-product
1. $(0 \cdot 1 - 0 \cdot 0,\; 0 \cdot 0 - 1 \cdot 1,\; 1 \cdot 0 - 0 \cdot 0) = (0, -1, 0)$. Fingers along the $x$ axis, bent towards the $z$ axis: the thumb points along the negative $y$ axis.
2. $(1, 2, 0) \times (3, 1, 0) = (0, 0, -5)$. The parallelogram has area 5, so the triangle has area $\tfrac52$.
3. Yes. $(0, 1, 1) \times (1, 0, -1) = (-1, 1, -1)$ and $(1, 1, 0) \cdot (-1, 1, -1) = 0$. In fact $(1, 1, 0) = (0, 1, 1) + (1, 0, -1)$.
:::

::: answer chk:r-n
1. $\sqrt{1 + 1 + 1 + 1 + 4} = \sqrt8 = 2\sqrt2$.
2. Yes: $2 + 0 - 2 + 0 = 0$.
3. 18 apples or 2 cheeses give 9.00; bread and milk cannot, since $9 / 2.00$ and $9 / 1.25$ are not whole numbers. The fewest items: $(0, 0, 2, 0)$.
:::

## Exercises

::: solution exr:vector-arithmetic
$\mathbf{u} + \mathbf{v} = (4, 2, 1)$ and $2\mathbf{u} - 3\mathbf{v} = (2, 4, -2) - (9, 0, 6) = (-7, 4, -8)$. Next, $\mathbf{u} \cdot \mathbf{v} = 3 + 0 - 2 = 1$, $\lVert \mathbf{u} \rVert = \sqrt{1 + 4 + 1} = \sqrt6$ and $\lVert \mathbf{v} \rVert = \sqrt{9 + 0 + 4} = \sqrt{13}$.
:::

::: solution exr:angles-given
1. The dot product is 1 and both lengths are $\sqrt2$, so $\cos\theta = \tfrac12$ and $\theta = 60^\circ$.
2. The dot product is $-2 + 2 = 0$, so $\theta = 90^\circ$.
3. $(-4, 2) = -2(2, -1)$. The dot product is $-10$ and the lengths are $\sqrt5$ and $2\sqrt5$, so $\cos\theta = -1$ and $\theta = 180^\circ$: the arrows point in opposite directions.
:::

::: solution exr:unit-vectors
1. $\lVert (3, 4, 12) \rVert = \sqrt{9 + 16 + 144} = 13$, so the unit vector is $(\tfrac{3}{13}, \tfrac{4}{13}, \tfrac{12}{13})$.
2. $\lVert (1, -2, 2) \rVert = 3$. The unit vector in the opposite direction is $-\tfrac13 (1, -2, 2)$, and twice it is $(-\tfrac23, \tfrac43, -\tfrac43)$.
:::

::: solution exr:combination-2d
$a(1, 2) + b(3, -1) = (5, 3)$ gives $a + 3b = 5$ and $2a - b = 3$. From the first, $a = 5 - 3b$; then $10 - 7b = 3$, so $b = 1$ and $a = 2$: $(5, 3) = 2(1, 2) + (3, -1)$. In the same way $a + 3b = 0$ and $2a - b = 7$ give $b = -1$ and $a = 3$: $(0, 7) = 3(1, 2) - (3, -1)$. The second route goes backwards along $(3, -1)$.
:::

::: solution exr:line-plane-equations
1. The direction is $(4, 0, 1) - (2, -1, 3) = (2, 1, -2)$, so $\mathbf{x} = (2, -1, 3) + t(2, 1, -2)$.
2. $c = (3, -1, 4) \cdot (1, 0, 2) = 11$, so the plane is $3x - y + 4z = 11$.
:::

::: solution exr:cross-compute
$(1, 2, 3) \times (4, 5, 6) = (12 - 15,\; 12 - 6,\; 5 - 8) = (-3, 6, -3)$. Then $(-3, 6, -3) \cdot (1, 2, 3) = -3 + 12 - 9 = 0$ and $(-3, 6, -3) \cdot (4, 5, 6) = -12 + 30 - 18 = 0$. The area is $\lVert (-3, 6, -3) \rVert = \sqrt{54} = 3\sqrt6$.
:::

::: solution exr:plane-through-points
With $P = (1, 0, 0)$, the arrows to the other points are $(-1, 1, 0)$ and $(0, 1, 1)$. A normal vector is $(-1, 1, 0) \times (0, 1, 1) = (1, 1, -1)$, and $c = (1, 1, -1) \cdot P = 1$. The plane is $x + y - z = 1$. Check: $(0, 1, 0)$ gives 1 and $(1, 1, 1)$ gives 1. The point $(2, 3, 4)$ gives $2 + 3 - 4 = 1$, so it lies on the plane.
:::

::: solution exr:distances
1. By @prop:point-plane-distance with $\mathbf{n} = (1, 1, -1)$, $c = 1$ and $\mathbf{q} = (2, 1, 3)$: $\mathbf{n} \cdot \mathbf{q} - c = 2 + 1 - 3 - 1 = -1$, so the distance is $1 / \sqrt3$.
2. The point $(3, 0, 0)$ lies on the first plane. Its distance to the second plane is $|3 - 12| / \lVert (1, 2, 2) \rVert = 9 / 3 = 3$. Each point of the first plane has this distance, because the arrow between the two planes along $\mathbf{n}$ is the same for each point.
:::

::: solution exr:span-a-plane
$(0, 1, 1) \times (2, h, 1) = (1 - h, 2, -2)$, and the triple product is $(1, 2, 0) \cdot (1 - h, 2, -2) = 5 - h$. It is 0 exactly when $h = 5$. Then $a(1, 2, 0) + b(0, 1, 1) = (2, 5, 1)$ gives $a = 2$ from the first entry and $b = 1$ from the third, and the second entry checks: $4 + 1 = 5$. So $(2, 5, 1) = 2(1, 2, 0) + (0, 1, 1)$. For $h \neq 5$ the triple product is not 0, and the three vectors are the edges of a box with volume $|5 - h|$.
:::

::: solution exr:point-line-distance
The nearest point is the shadow of $\mathbf{q} = (4, 1)$ on $\mathbf{d} = (1, 2)$, as in @sec:dot-length-angle: $t = (\mathbf{q} \cdot \mathbf{d}) / (\mathbf{d} \cdot \mathbf{d}) = 6 / 5$, so the point is $(\tfrac65, \tfrac{12}{5})$. The difference $\mathbf{q} - t\mathbf{d} = (\tfrac{14}{5}, -\tfrac75)$ is orthogonal to $\mathbf{d}$, and its length is $\tfrac75 \sqrt{4 + 1} = 7 / \sqrt5$. This is the distance. Any other point $s\mathbf{d}$ of the line is farther away by @prop:pythagoras, as in the proof of @prop:point-plane-distance.
:::

::: solution exr:triangle-equality-case
By @eq:expand-square, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2$, and $(\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2 = \lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2$. Both lengths are $\geq 0$, so they are equal exactly when their squares are equal, that is, when $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$.

Let $\mathbf{v} = c\mathbf{u}$ with $c \geq 0$. Then $\mathbf{u} \cdot \mathbf{v} = c\lVert \mathbf{u} \rVert^2$ and $\lVert \mathbf{v} \rVert = c\lVert \mathbf{u} \rVert$ by @prop:length-rules, so the two sides agree. The case $\mathbf{u} = c\mathbf{v}$ is the same with the names swapped.

Conversely, let $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$. If $\mathbf{u} = \mathbf{0}$, then $\mathbf{u} = 0\mathbf{v}$. Let $\mathbf{u} \neq \mathbf{0}$. Equality holds in @thm:cauchy-schwarz, so one vector is a multiple of the other, and since $\mathbf{u} \neq \mathbf{0}$ we can write $\mathbf{v} = t\mathbf{u}$. Then $t\lVert \mathbf{u} \rVert^2 = \mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert = |t| \, \lVert \mathbf{u} \rVert^2$, so $t = |t| \geq 0$.

A checker looks for both directions, for the case $\mathbf{u} = \mathbf{0}$, and for the step from the equality of squares to the equality of lengths, which needs both sides $\geq 0$.
:::

::: solution exr:rhombus-diagonals
By @prop:dot-product-rules, $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = \mathbf{u} \cdot \mathbf{u} - \mathbf{u} \cdot \mathbf{v} + \mathbf{v} \cdot \mathbf{u} - \mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert^2 - \lVert \mathbf{v} \rVert^2$. So the diagonals are orthogonal exactly when $\lVert \mathbf{u} \rVert^2 = \lVert \mathbf{v} \rVert^2$. Lengths are $\geq 0$, so this holds exactly when $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$.
:::

::: hint exr:cs-discriminant
$f(t) = \lVert \mathbf{v} \rVert^2 t^2 + 2(\mathbf{u} \cdot \mathbf{v}) t + \lVert \mathbf{u} \rVert^2$. A quadratic $at^2 + bt + c$ with $a > 0$ that is never negative has $b^2 - 4ac \leq 0$: its value at $t = -b / (2a)$ is $c - b^2 / (4a)$. For the case of equality, $b^2 = 4ac$ means that $f$ has a root $t_0$, and $f(t_0) = 0$ means $\mathbf{u} + t_0 \mathbf{v} = \mathbf{0}$. Do not forget the case $\mathbf{v} = \mathbf{0}$. The Lean statement is in the library `Exercises` of math3-lean.
:::

::: hint exr:parallelogram-norms
1. Expand both squares with @eq:expand-square and subtract.
2. Try $\mathbf{u} = (1, 0)$ and $\mathbf{v} = (0, 1)$. For $N_1$ the left side of the law is $4 + 4 = 8$ and the right side is $2 + 2 = 4$. Do the same for $N_\infty$.
3. Put $\mathbf{u} = \mathbf{v} = \mathbf{0}$ to get $N(\mathbf{0}) = 0$. Put $\mathbf{u} = \mathbf{0}$ to get $N(-\mathbf{v}) = N(\mathbf{v})$, and $\mathbf{u} = \mathbf{v}$ to get $N(2\mathbf{u}) = 2N(\mathbf{u})$. For the last rule, write the law for the pair $\mathbf{u} + \mathbf{v}$, $\mathbf{w}$ and for the pair $\mathbf{u} - \mathbf{v}$, $\mathbf{w}$, and subtract. With more steps, and with the condition that $N$ is continuous, one can show that $\langle \cdot, \cdot \rangle$ has all the rules of @prop:dot-product-rules. Chapter 10 comes back to this.
:::

::: hint exr:lagrange-cs
Lagrange's identity gives $\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 - (\mathbf{u} \cdot \mathbf{v})^2 = \lVert \mathbf{u} \times \mathbf{v} \rVert^2 \geq 0$. Equality holds exactly when $\mathbf{u} \times \mathbf{v} = \mathbf{0}$. To finish, show that $\mathbf{u} \times \mathbf{v} = \mathbf{0}$ with $\mathbf{u} \neq \mathbf{0}$ makes $\mathbf{v}$ a multiple of $\mathbf{u}$. If $u_1 \neq 0$, entries 3 and 2 of $\mathbf{u} \times \mathbf{v}$ give $v_2 = (v_1 / u_1) u_2$ and $v_3 = (v_1 / u_1) u_3$.
:::

::: hint exr:double-cross
1. Compare entry 1 of both sides. On the left it is $u_2 (v_1 w_2 - v_2 w_1) - u_3 (v_3 w_1 - v_1 w_3)$. Add and subtract $u_1 v_1 w_1$ to see the right side. Entries 2 and 3 follow in the same way, or by the cyclic renaming of the places.
2. Write each of the three terms with part 1. The six terms cancel in pairs.
3. $\mathbf{e}_1 \times (\mathbf{e}_1 \times \mathbf{e}_2) = (\mathbf{e}_1 \cdot \mathbf{e}_2)\mathbf{e}_1 - (\mathbf{e}_1 \cdot \mathbf{e}_1)\mathbf{e}_2 = -\mathbf{e}_2$.
:::

::: hint exr:cube-diagonals
Two main diagonals have directions $\mathbf{c}$ and $\mathbf{c}'$ with entries $\pm 1$. If they differ in $k$ places, then $\mathbf{c} \cdot \mathbf{c}' = n - 2k$ and $\cos\theta = 1 - 2k/n$, with $1 \leq k \leq n - 1$. A right angle needs $n = 2k$. The smallest nonzero angle has $k = 1$, and $\arccos(1 - 2/n)$ goes to 0. The angle with an edge is $\arccos(1/\sqrt{n})$ from @sec:r-n, and it goes to $90^\circ$. [@hefferon2020, One.II] asks for the angle between a diagonal and an axis.
:::

::: hint exr:heron
The area of the triangle is half the area of the parallelogram, so $4A^2 = \lVert \mathbf{u} \times \mathbf{v} \rVert^2 = a^2 b^2 - (\mathbf{u} \cdot \mathbf{v})^2$. Expand $c^2 = \lVert \mathbf{u} - \mathbf{v} \rVert^2$ to get $2\mathbf{u} \cdot \mathbf{v} = a^2 + b^2 - c^2$. Then $16A^2 = (2ab)^2 - (a^2 + b^2 - c^2)^2$, and two uses of $x^2 - y^2 = (x - y)(x + y)$ give the formula. Heron's own proof is in [@heath1921].
:::
