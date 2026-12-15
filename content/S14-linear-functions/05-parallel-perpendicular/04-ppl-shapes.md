---
title: Shapes on a grid
---

Bao draws a shape with four corners on squared paper. It looks like a rectangle, but its sides do not follow the lines of the grid, so he cannot count squares to check the angles. A protractor gives angles that are only about right. Is the shape a rectangle or not? With slopes we can decide with exact numbers. In this section we test parallelograms, rectangles and right triangles on a grid.

## Right angles in a triangle

Each corner of a triangle on a grid is the meeting point of two sides. By @thm:ppl-perp, we can test whether the angle there is a right angle with the slopes of the two sides.

::: proposition prop:ppl-right-angle (A right angle at a corner)
Let $A$, $B$ and $C$ be three points that are not on one line. Suppose that the lines $BA$ and $BC$ are not vertical, with the slopes $m_1$ and $m_2$. Then the angle $ABC$ is a right angle exactly when $m_1 \times m_2 = -1$. If one of the two lines is vertical, the angle is a right angle exactly when the other one is horizontal.
:::

::: proof
The angle $ABC$ is a right angle exactly when the lines $BA$ and $BC$ are perpendicular. When both lines have slopes, this happens exactly when $m_1 \times m_2 = -1$, by @thm:ppl-perp. When $BA$ is vertical, the only line through $B$ perpendicular to it is the horizontal line through $B$, by S12. So the angle is a right angle exactly when $BC$ is horizontal. The same holds with the names $A$ and $C$ swapped.
:::

::: example ex:ppl-right-triangle (A right triangle)
Show that the triangle with the corners $P = (0, 0)$, $Q = (4, 1)$ and $R = (-1, 4)$ has a right angle.

Step 1. The slope of $PQ$ is $\tfrac{1}{4}$, and the slope of $PR$ is $\frac{4}{-1} = -4$.

Step 2. The product is $\tfrac{1}{4} \times (-4) = -1$.

Step 3. By @prop:ppl-right-angle, the angle at $P$ is a right angle.
:::

::: example ex:ppl-almost (A non-example)
Change one corner a little: $P = (0, 0)$, $Q = (5, 1)$ and $R = (-1, 4)$. The slopes of $PQ$ and $PR$ are $\tfrac{1}{5}$ and $-4$, with the product $-\tfrac{4}{5}$. So the angle at $P$ is not a right angle. The slope of $QR$ is $\frac{4 - 1}{-1 - 5} = -\tfrac{1}{2}$. Its products with $\tfrac{1}{5}$ and $-4$ are $-\tfrac{1}{10}$ and 2, so the angles at $Q$ and $R$ are not right angles either. In a drawing, the angle at $P$ looks like a right angle: it is about 93 degrees. Only the numbers show the truth.
:::

## Parallelograms and rectangles

Recall from S12 that a parallelogram is a shape with four corners whose opposite sides are parallel, and that a rectangle is a parallelogram with a right angle. Then all four of its angles are right angles. A square is a rectangle with four equal sides.

::: example ex:ppl-rectangle (Bao's shape)
Bao's shape has the corners $A = (0, 0)$, $B = (4, 2)$, $C = (3, 4)$ and $D = (-1, 2)$, in this order. Is it a rectangle? @fig:ppl-shapes shows it.

Step 1. Find the slopes of the four sides. $AB$: $\frac{2}{4} = \tfrac{1}{2}$. $BC$: $\frac{4 - 2}{3 - 4} = -2$. $CD$: $\frac{2 - 4}{-1 - 3} = \tfrac{1}{2}$. $DA$: $\frac{0 - 2}{0 - (-1)} = -2$.

Step 2. Compare opposite sides. $AB$ and $CD$ both have the slope $\tfrac{1}{2}$. They are different lines, since $D$ is not on the line $AB$: $\tfrac{1}{2} \times (-1) = -\tfrac{1}{2} \neq 2$. So they are parallel. In the same way $BC$ and $DA$ are parallel. So $ABCD$ is a parallelogram.

Step 3. Check one angle. At $A$ the sides have the slopes $\tfrac{1}{2}$ and $-2$, with the product $-1$. So the angle at $A$ is a right angle.

Step 4. So $ABCD$ is a rectangle. It is not a square: $AB^{2} = 4^{2} + 2^{2} = 20$, but $AD^{2} = 1^{2} + 2^{2} = 5$.
:::

::: figure fig:ppl-shapes {fig=s14-ppl-shapes width=0.55}
Bao's shape with the corners $A = (0, 0)$, $B = (4, 2)$, $C = (3, 4)$ and $D = (-1, 2)$. The long sides have the slope $\tfrac{1}{2}$, and the short sides have the slope $-2$. The product is $-1$, so each corner is a right angle.
:::

The test of Step 2 needs care with the order of the corners. The sides of $ABCD$ are $AB$, $BC$, $CD$ and $DA$. The segments $AC$ and $BD$ are the diagonals, not sides.

## A test for parallelograms with one walk

There is a shorter test for a parallelogram. In Bao's shape, the walk from $A$ to $B$ is 4 across and 2 up, and the walk from $D$ to $C$ is also 4 across and 2 up.

::: proposition prop:ppl-same-walk (Equal walks make a parallelogram)
Let $A$, $B$, $C$ and $D$ be four points, with $D$ not on the line $AB$. Suppose that the walk from $A$ to $B$ is the same as the walk from $D$ to $C$: the same number across and the same number up. Then $ABCD$ is a parallelogram.
:::

::: proof
Let the walk from $A$ to $B$ and from $D$ to $C$ be $u$ across and $v$ up. Then the walk from $A$ to $D$ and the walk from $B$ to $C$ are also equal. Indeed, if $A = (a_1, a_2)$ and $D = (d_1, d_2)$, then $B = (a_1 + u, a_2 + v)$ and $C = (d_1 + u, d_2 + v)$. So the walk from $B$ to $C$ is $d_1 - a_1$ across and $d_2 - a_2$ up, which is the walk from $A$ to $D$.

Two equal walks give lines with the same direction. If $u \neq 0$, the lines $AB$ and $DC$ both have the slope $\frac{v}{u}$. If $u = 0$, both lines are vertical. The lines are different, because $D$ is not on the line $AB$. So $AB$ and $DC$ are parallel, by Section 1.

The lines $AD$ and $BC$ are different too. Since $D$ is not on the line $AB$, the points $A$, $B$ and $D$ are not on one line, so $B$ is not on the line $AD$. The walks from $A$ to $D$ and from $B$ to $C$ are equal, so $AD$ and $BC$ are parallel in the same way. So $ABCD$ is a parallelogram.
:::

This test gives the fourth corner of a parallelogram at once. If $A = (1, 1)$, $B = (5, 2)$ and $D = (2, 4)$, then $C$ is $D$ moved by the walk from $A$ to $B$, 4 across and 1 up: $C = (6, 5)$.

::: pitfall pit:ppl-wrong-pairs (Sides in the wrong pairs)
Nam tests whether $ABCD$ is a parallelogram by comparing the slopes of $AB$ and $BC$. These sides meet at $B$, so they are never parallel. For a parallelogram, compare the opposite sides, $AB$ with $CD$ and $BC$ with $DA$. For a right angle, compare two sides that meet at a corner. Write the four sides in order before you start.
:::

::: check chk:ppl-shapes
1. Does the triangle with the corners $(1, 1)$, $(3, 5)$ and $(7, 3)$ have a right angle? At which corner?
2. Is the shape with the corners $(0, 0)$, $(3, 1)$, $(4, 4)$ and $(1, 3)$, in this order, a parallelogram? Is it a rectangle?
3. Three corners of a parallelogram $ABCD$ are $A = (-2, 1)$, $B = (3, 2)$ and $D = (0, 5)$. Find $C$.
4. The diagonals of the square with the corners $(0, 0)$, $(2, 0)$, $(2, 2)$ and $(0, 2)$ have which slopes? Are they perpendicular?
:::
