---
title: Solutions
---

## Check yourself

::: answer chk:rn-points
1. The vector is $(3 - 1, 1 - 0, 0 - 2, 1 + 1) = (2, 1, -2, 2)$, and the midpoint is $\tfrac12\big((1, 0, 2, -1) + (3, 1, 0, 1)\big) = (2, \tfrac12, 1, 0)$.
2. $(4, -1, 2) = 4\mathbf{e}_1 - \mathbf{e}_2 + 2\mathbf{e}_3$.
3. The components are $f_1(x, y) = x^2 - y^2$ and $f_2(x, y) = 2xy$, and $\mathbf{f}(1, 2) = (1 - 4, 4) = (-3, 4)$.
:::

::: answer chk:rn-norm
1. $\lVert (1, -2, 2, 4) \rVert = \sqrt{1 + 4 + 4 + 16} = 5$. The difference of the two points is $(-2, 2, 1)$, so their distance is $\sqrt{4 + 4 + 1} = 3$.
2. $\mathbf{x} \cdot \mathbf{y} = 4 + 10 + 18 = 32$, while $\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert = \sqrt{14} \sqrt{77} = \sqrt{1078} \approx 32.83$. Equality holds exactly for the multiples $\mathbf{y} = c\mathbf{x}$.
3. The condition $x^2 + y^2 = (x - 2)^2 + y^2$ becomes $0 = -4x + 4$, so the points form the line $x = 1$.
:::

::: answer chk:rn-other-norms
1. $\lVert \mathbf{x} \rVert_\infty = 2$, $\lVert \mathbf{x} \rVert = \sqrt{4 + 1 + 0 + 4} = 3$ and $\lVert \mathbf{x} \rVert_1 = 5$. With $n = 4$ the chain reads $2 \le 3 \le 5 \le 2 \cdot 3 \le 4 \cdot 2$.
2. No. $\nu(0, 1) = 0$ although $(0, 1) \ne \mathbf{0}$, so rule 1 fails. Rules 2 and 3 hold.
3. $|x| + |y| = \max(|x|, |y|)$ holds exactly when the smaller of $|x|$ and $|y|$ is 0, that is, on the two axes.
:::

::: answer chk:rn-linear-maps
1. $\lVert A\mathbf{x} \rVert^2 = 9x^2 + 25y^2 \le 25(x^2 + y^2)$, with equality at $\mathbf{e}_2$, so $\lVert A \rVert = 5$. A rotation keeps each length, so its norm is 1.
2. The largest entry is 2 and the Frobenius norm is $\sqrt{1 + 4 + 4 + 1} = \sqrt{10} \approx 3.16$, so $2 \le \lVert A \rVert \le 3.16$. The true value 3 lies between them.
3. By @prop:linear-maps-continuous, $\lVert T\mathbf{x} - T\mathbf{y} \rVert \le 2 \cdot 0.01 = 0.02$.
:::

::: answer chk:rn-hyperplanes
1. A normal vector is $(2, 0, -1, 1)$, and $(2, 0, 0, 0)$ is a point of it, since $2 \cdot 2 = 4$.
2. The normal equation is $x + y + z = 1$, with the normal vector $(1, 1, 1)$. With two directions, the plane is the set of the points $(1, 0, 0) + s(-1, 1, 0) + t(-1, 0, 1)$.
3. Here $\mathbf{a} = (1, 2, 2)$ with $\lVert \mathbf{a} \rVert = 3$, and $\mathbf{a} \cdot \mathbf{q} - 6 = -1$. The distance is $\tfrac13$, and the foot is $(1, 1, 1) + \tfrac19(1, 2, 2) = (\tfrac{10}{9}, \tfrac{11}{9}, \tfrac{11}{9})$.
:::

## Exercises

::: solution exr:rn-norms-practice
1. $\lVert \mathbf{x} \rVert = \sqrt{1 + 4 + 0 + 4} = 3$, $\lVert \mathbf{x} \rVert_1 = 5$ and $\lVert \mathbf{x} \rVert_\infty = 2$. $\lVert \mathbf{y} \rVert = \sqrt{9 + 0 + 1 + 1} = \sqrt{11}$, $\lVert \mathbf{y} \rVert_1 = 5$ and $\lVert \mathbf{y} \rVert_\infty = 3$.
2. $\mathbf{x} - \mathbf{y} = (-2, -2, 1, 1)$, so $d(\mathbf{x}, \mathbf{y}) = \sqrt{10}$. The distance in the 1-norm is 6, and in the max norm it is 2.
3. $\mathbf{x} \cdot \mathbf{y} = 3 + 0 + 0 + 2 = 5$. The angle $\theta$ has $\cos\theta = 5/(3\sqrt{11}) \approx 0.5025$, so $\theta \approx 1.044$, about $59.8$ degrees.
:::

::: solution exr:rn-cauchy-schwarz-practice
1. $\mathbf{x} \cdot \mathbf{y} = 2 + 3 - 2 = 3$, and $\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert = 3\sqrt{11} \approx 9.95$, so $|3| \le 9.95$.
2. With $\mathbf{a} = (1, 2, 2)$ the function is $\mathbf{a} \cdot \mathbf{x}$, and the Cauchy-Schwarz inequality gives $\mathbf{a} \cdot \mathbf{x} \le \lVert \mathbf{a} \rVert \, \lVert \mathbf{x} \rVert = 3$ on the sphere. Equality holds for $\mathbf{x} = \mathbf{a}/3 = (\tfrac13, \tfrac23, \tfrac23)$, where the value is $\tfrac13 + \tfrac43 + \tfrac43 = 3$. So the largest value is 3.
3. Apply @eq:rn-cauchy-schwarz to $(a, b, c)$ and $(1, 1, 1)$: $|a + b + c| \le \sqrt{a^2 + b^2 + c^2} \, \sqrt 3$. Square both sides.
:::

::: solution exr:rn-lines-planes
1. The direction is $(2, 0, 4) - (1, 2, 3) = (1, -2, 1)$, so the line is the set of the points $(1 + t, 2 - 2t, 3 + t)$. On the plane, $(1 + t) + (2 - 2t) + (3 + t) = 6$ for each $t$, which is never 3. So the line does not meet the plane: its direction is orthogonal to the normal vector $(1, 1, 1)$, and the line lies in the parallel plane $x + y + z = 6$. On the second plane, $2(1 + t) + (2 - 2t) + (3 + t) = 7 + t$, which is 3 for $t = -4$. So the line meets it at $(-3, 10, -1)$.
2. Two directions in the plane are $(0, 1, 1) - (1, 1, 0) = (-1, 0, 1)$ and $(1, 0, 1) - (1, 1, 0) = (0, -1, 1)$. Their cross product is $(1, 1, 1)$, and $(1, 1, 0)$ gives $1 + 1 + 0 = 2$. So the plane is $x + y + z = 2$, which the three points satisfy.
3. Here $\mathbf{a} = (1, -1, 2, -3, 1)$ with $\lVert \mathbf{a} \rVert^2 = 16$. The distance is $|0 - 8|/4 = 2$, and the foot is $\mathbf{0} + \tfrac{8}{16}\mathbf{a} = (\tfrac12, -\tfrac12, 1, -\tfrac32, \tfrac12)$.
:::

::: solution exr:rn-unit-spheres
1. The first set is the square with the corners $(\pm 2, 0)$ and $(0, \pm 2)$, the second is the circle of radius 2 about the origin, and the third is the square with the corners $(\pm 2, \pm 2)$. Each lies inside the next one, and all three pass through the four points $(\pm 2, 0)$ and $(0, \pm 2)$.
2. The condition is $|x - 1| \le \tfrac12$ and $|y - 1| \le \tfrac12$: the square $[\tfrac12, \tfrac32] \times [\tfrac12, \tfrac32]$.
3. $\max(|x|, |y|)^2 = x^2 + y^2$ holds exactly when the smaller of $|x|$ and $|y|$ is 0: the points of the two axes.
:::

::: solution exr:rn-operator-practice
1. The map sends $\mathbf{e}_1$ to $(0, -3)$ and $\mathbf{e}_2$ to $(2, 0)$. The bounds are $3 \le \lVert A \rVert \le \sqrt{13}$. Since $\lVert A\mathbf{x} \rVert^2 = 4y^2 + 9x^2 \le 9(x^2 + y^2)$, with equality at $\mathbf{e}_1$, the norm is 3.
2. The bounds are $1 \le \lVert A \rVert \le 2$. Here $A\mathbf{x} = (x + y, x + y)$, so $\lVert A\mathbf{x} \rVert = \sqrt 2 \, |x + y| \le \sqrt 2 \cdot \sqrt 2 \, \lVert \mathbf{x} \rVert$ by the Cauchy-Schwarz inequality. Equality holds at $(1, 1)/\sqrt 2$, so $\lVert A \rVert = 2$, the upper bound.
3. The map is $\mathbf{x} \mapsto (1, 2, 2) \cdot \mathbf{x}$, and the bounds are $2 \le \lVert A \rVert \le 3$. By the Cauchy-Schwarz inequality $|(1, 2, 2) \cdot \mathbf{x}| \le 3 \lVert \mathbf{x} \rVert$, with equality at $\mathbf{x} = (1, 2, 2)/3$. So $\lVert A \rVert = 3$.
:::

::: solution exr:rn-reverse-triangle
1. By rule 3, $\nu(\mathbf{x}) = \nu\big((\mathbf{x} - \mathbf{y}) + \mathbf{y}\big) \le \nu(\mathbf{x} - \mathbf{y}) + \nu(\mathbf{y})$, so $\nu(\mathbf{x}) - \nu(\mathbf{y}) \le \nu(\mathbf{x} - \mathbf{y})$. Exchanging $\mathbf{x}$ and $\mathbf{y}$ gives $\nu(\mathbf{y}) - \nu(\mathbf{x}) \le \nu(\mathbf{y} - \mathbf{x})$, and $\nu(\mathbf{y} - \mathbf{x}) = \nu(\mathbf{x} - \mathbf{y})$ by rule 2 with $c = -1$. The two inequalities together are the claim.
2. By part 1, $0 \le |\nu(\mathbf{x}_k) - \nu(\mathbf{a})| \le \nu(\mathbf{x}_k - \mathbf{a})$, and the squeeze theorem gives $\nu(\mathbf{x}_k) \to \nu(\mathbf{a})$.
3. Let $\lVert \mathbf{x} \rVert \ge \lVert \mathbf{y} \rVert$. Equality says $\lVert \mathbf{x} \rVert = \lVert \mathbf{x} - \mathbf{y} \rVert + \lVert \mathbf{y} \rVert$, which is equality in the triangle inequality for $\mathbf{u} = \mathbf{x} - \mathbf{y}$ and $\mathbf{v} = \mathbf{y}$. Squaring, as in the proof of the triangle inequality, this means $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$. By the case of equality in the Cauchy-Schwarz inequality, one of $\mathbf{u}$ and $\mathbf{v}$ is a multiple of the other, with a factor $\ge 0$ because the dot product is not negative. In terms of $\mathbf{x}$ and $\mathbf{y}$: equality holds exactly when one of the two vectors is a nonnegative multiple of the other, so that both lie on one ray from the origin.
:::

::: solution exr:rn-diagonal-norm
1. Let $|d_j|$ be the largest of the $|d_i|$. Then $\lVert D\mathbf{x} \rVert^2 = \sum_i d_i^2 x_i^2 \le d_j^2 \sum_i x_i^2$, so $\lVert D \rVert \le |d_j|$. And $\lVert D\mathbf{e}_j \rVert = |d_j|$ with $\lVert \mathbf{e}_j \rVert = 1$, so $\lVert D \rVert = |d_j|$.
2. For an orthogonal $Q$, $\lVert Q\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T} Q^{\mathsf T} Q \mathbf{x} = \mathbf{x}^{\mathsf T}\mathbf{x} = \lVert \mathbf{x} \rVert^2$. So $\lVert Q\mathbf{x} \rVert = 1$ for each unit vector, and $\lVert Q \rVert = 1$. In the same way $\lVert QA\mathbf{x} \rVert = \lVert A\mathbf{x} \rVert$ for each $\mathbf{x}$, so the two sets in the definition of the norm are equal, and $\lVert QA \rVert = \lVert A \rVert$.
3. By parts 1 and 2, $\lVert QD \rVert = \lVert D \rVert = \max_i |d_i|$.
:::

::: solution exr:rn-is-it-a-norm
1. A norm. It is 0 only when $x = y = 0$, it satisfies rule 2, and rule 3 follows from $|x + x'| \le |x| + |x'|$ and $|y + y'| \le |y| + |y'|$.
2. A norm. $\nu(x, y) = \lVert (x, 2y) \rVert = \lVert B\mathbf{v} \rVert$ with $\mathbf{v} = (x, y)$ and $B = \operatorname{diag}(1, 2)$. Since $B$ is invertible, $B\mathbf{v} = \mathbf{0}$ only for $\mathbf{v} = \mathbf{0}$. Rule 2 is clear, and $\lVert B(\mathbf{v} + \mathbf{w}) \rVert \le \lVert B\mathbf{v} \rVert + \lVert B\mathbf{w} \rVert$ gives rule 3.
3. Not a norm: $\nu(1, 1) = 0$, so rule 1 fails.
4. Not a norm: $\nu(1, 0) = \nu(0, 1) = 1$, but $\nu(1, 1) = 4 > 1 + 1$, so rule 3 fails.
5. A norm. If $\nu(x, y) = 0$, then $x = 0$ and $x + y = 0$, so $y = 0$. Rule 2 is clear. For rule 3, $|x + x'| \le |x| + |x'| \le \nu(\mathbf{v}) + \nu(\mathbf{v}')$, and $|(x + x') + (y + y')| \le |x + y| + |x' + y'| \le \nu(\mathbf{v}) + \nu(\mathbf{v}')$. So the larger of the two is at most $\nu(\mathbf{v}) + \nu(\mathbf{v}')$.
:::

::: solution exr:rn-norm-constants
1. From $x^2 + y^2 \le x^2 + 4y^2 \le 4(x^2 + y^2)$ we get $\lVert \mathbf{x} \rVert \le \nu(\mathbf{x}) \le 2 \lVert \mathbf{x} \rVert$. The constants $c = 1$ and $C = 2$ are best, since $\mathbf{e}_1$ gives equality on the left and $\mathbf{e}_2$ on the right. The unit ball of $\nu$ is the ellipse $x^2 + 4y^2 \le 1$ with the half axes 1 and $\tfrac12$. It lies inside the unit disc and touches it at $(\pm 1, 0)$.
2. Each $|x_i| \le \lVert \mathbf{x} \rVert_\infty$, and adding $n$ such inequalities gives the claim. For $\mathbf{x} = (1, \dots, 1)$ both sides are $n$, so no smaller constant works.
3. The inequality is @eq:rn-cauchy-schwarz for $(|x_1|, \dots, |x_n|)$ and $(1, \dots, 1)$. It is an equality exactly when $(|x_1|, \dots, |x_n|)$ is a multiple of $(1, \dots, 1)$, that is, when $|x_1| = |x_2| = \dots = |x_n|$.
:::

::: solution exr:rn-distance-sets
1. Square the condition: $\lVert \mathbf{x} - \mathbf{p} \rVert^2 = \lVert \mathbf{x} - \mathbf{q} \rVert^2$ becomes $-2\mathbf{p} \cdot \mathbf{x} + \lVert \mathbf{p} \rVert^2 = -2\mathbf{q} \cdot \mathbf{x} + \lVert \mathbf{q} \rVert^2$, that is
$$ 2(\mathbf{q} - \mathbf{p}) \cdot \mathbf{x} = \lVert \mathbf{q} \rVert^2 - \lVert \mathbf{p} \rVert^2 . $$
Since $\mathbf{q} - \mathbf{p} \ne \mathbf{0}$, this is a hyperplane with the normal vector $\mathbf{q} - \mathbf{p}$. The midpoint $\tfrac12(\mathbf{p} + \mathbf{q})$ lies on it, because $(\mathbf{q} - \mathbf{p}) \cdot (\mathbf{p} + \mathbf{q}) = \lVert \mathbf{q} \rVert^2 - \lVert \mathbf{p} \rVert^2$.
2. Let $\mathbf{x}$ lie on the first hyperplane. By @prop:rn-distance-hyperplane its distance to the second is $|\mathbf{a} \cdot \mathbf{x} - b_2| / \lVert \mathbf{a} \rVert = |b_1 - b_2| / \lVert \mathbf{a} \rVert$, the same number for each $\mathbf{x}$. So the smallest distance between the two hyperplanes is $|b_1 - b_2| / \lVert \mathbf{a} \rVert$.
:::

::: solution exr:rn-operator-compute
1. The eigenvalues of the symmetric matrix $A$ are $(5 \pm \sqrt 5)/2$, so $\lVert A \rVert = (5 + \sqrt 5)/2 \approx 3.6180339887$. A program in `float64` prints:

| $m$ | estimate | error |
| --- | --- | --- |
| 4 | 3.5355339059 | $8.3 \cdot 10^{-2}$ |
| 16 | 3.6160899109 | $1.9 \cdot 10^{-3}$ |
| 64 | 3.6177476645 | $2.9 \cdot 10^{-4}$ |
| 256 | 3.6180312091 | $2.8 \cdot 10^{-6}$ |

2. $A(-\mathbf{u}) = -A\mathbf{u}$ has the same norm as $A\mathbf{u}$, and the angles from $\pi$ to $2\pi$ give the vectors $-\mathbf{u}$ for the angles from 0 to $\pi$.
3. The function $g(t) = \lVert A\mathbf{u}(t) \rVert^2$ is a combination of $\cos^2 t$, $\sin^2 t$ and $\sin t \cos t$, so it is smooth, and its derivative is 0 at the best angle $t^*$, here $\arctan\big((1 + \sqrt 5)/2\big) \approx 58.3$ degrees. Near $t^*$, $g(t) = g(t^*) - c(t - t^*)^2$ up to smaller terms, as for the top of a parabola. The nearest grid angle is at most $\pi/(2m)$ from $t^*$, so the error is at most about $c\pi^2/(4m^2)$. The table falls at least this fast; its exact steps depend on how close a grid angle lies to $t^*$.
:::

::: solution exr:rn-triangle-lean
Mathlib proves both inequalities for each normed group, so they hold in `EuclideanSpace ℝ (Fin 3)`:

```lean
example (x y : EuclideanSpace ℝ (Fin 3)) : ‖x + y‖ ≤ ‖x‖ + ‖y‖ :=
  norm_add_le x y

example (x y : EuclideanSpace ℝ (Fin 3)) : |‖x‖ - ‖y‖| ≤ ‖x - y‖ :=
  abs_norm_sub_norm_le x y
```

The proofs in Mathlib follow the text. The norm of `EuclideanSpace` comes from its inner product, the triangle inequality follows from the Cauchy-Schwarz inequality `real_inner_le_norm`, and the reverse inequality follows from the triangle inequality as in @exr:rn-reverse-triangle. The formula $\lVert \mathbf{x} \rVert = \sqrt{x_1^2 + x_2^2 + x_3^2}$ is the theorem `EuclideanSpace.norm_eq`.
:::

::: hint exr:rn-max-row-sum
1. For $\lVert \mathbf{x} \rVert_\infty \le 1$, $|(A\mathbf{x})_i| \le \sum_j |a_{ij}| \, |x_j| \le \sum_j |a_{ij}|$. For equality, take the row $i$ with the largest sum and put $x_j = 1$ where $a_{ij} \ge 0$ and $x_j = -1$ where $a_{ij} < 0$.
2. $\lVert A\mathbf{x} \rVert_1 \le \sum_i \sum_j |a_{ij}| \, |x_j| = \sum_j |x_j| \sum_i |a_{ij}|$, which is at most the largest column sum times $\lVert \mathbf{x} \rVert_1$. For equality take $\mathbf{x} = \mathbf{e}_j$ for the best column.
3. For $S$ both are 2, larger than $\lVert S \rVert \approx 1.618$.
:::

::: hint exr:rn-two-by-two
The trace of $A^{\mathsf T} A$ is the sum of the squares of the entries of $A$, which is $s$, and its determinant is $\Delta^2$. So its eigenvalues are the roots of $\lambda^2 - s\lambda + \Delta^2 = 0$, and $\lVert A \rVert^2$ is the larger root by @thm:norm-sigma. For $S$, $s = 3$ and $\Delta = 1$ give $(3 + \sqrt 5)/2$. For part 3, equality means $s = 2|\Delta|$, and $s - 2\Delta = (a - d)^2 + (b + c)^2$, $s + 2\Delta = (a + d)^2 + (b - c)^2$.
:::

::: hint exr:rn-norms-compact
By @exr:rn-reverse-triangle and the upper bound of the proof, $|\nu(\mathbf{x}) - \nu(\mathbf{y})| \le \nu(\mathbf{x} - \mathbf{y}) \le C \lVert \mathbf{x} - \mathbf{y} \rVert$, so $\nu$ is continuous. The unit sphere is closed and bounded, so $\nu$ has a minimum $c = \nu(\mathbf{a})$ on it, and $c > 0$ because $\mathbf{a} \ne \mathbf{0}$. For $\mathbf{x} \ne \mathbf{0}$, $\nu(\mathbf{x}) = \lVert \mathbf{x} \rVert \, \nu(\mathbf{x} / \lVert \mathbf{x} \rVert) \ge c \lVert \mathbf{x} \rVert$.
:::

::: hint exr:rn-equality-triangle
1. Squaring as in the proof of the triangle inequality, equality means $\mathbf{x} \cdot \mathbf{y} = \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$. Use the case of equality of the Cauchy-Schwarz inequality and look at the sign of the factor.
2. For the max norm take $(1, 0)$ and $(1, 1)$; for the 1-norm take $(1, 0)$ and $(0, 1)$.
3. If such a $B$ exists, apply part 1 to $B\mathbf{x}$ and $B\mathbf{y}$ with the vectors of part 2 for the max norm. Since $B$ is invertible, $B\mathbf{x}$ and $B\mathbf{y}$ are not multiples of each other.
:::

::: hint exr:rn-minkowski
For a norm, the unit ball is bounded and contains a ball by @thm:norms-equivalent, it is symmetric by rule 2, convex by rules 2 and 3, and $\nu(t\mathbf{x}) = t\nu(\mathbf{x}) \le 1$ for all $t < 1$ gives $\nu(\mathbf{x}) \le 1$. For the converse, the gauge is finite because $K$ contains a ball, and it is 0 only at $\mathbf{0}$ because $K$ is bounded. Symmetry gives rule 2. For rule 3, if $\mathbf{x}/s$ and $\mathbf{y}/t$ lie in $K$, then $(\mathbf{x} + \mathbf{y})/(s + t)$ is a point of the segment between them. The last property gives $\{\nu \le 1\} = K$. Minkowski used this correspondence between norms and convex bodies in his geometry of numbers [@minkowski1896].
:::
