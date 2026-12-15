---
title: Above and below a line
---

Take the line $y = x + 1$, and the three points $(2, 5)$, $(2, 3)$ and $(2, 1)$, one above the other. At $x = 2$ the line has $y = 3$, so the middle point is on the line. The point $(2, 5)$ is above the line, and $5 > 2 + 1$. The point $(2, 1)$ is below the line, and $1 < 2 + 1$. So the inequality $y > x + 1$ seems to pick out the points above the line. In this section we prove this.

## Half-planes

A line cuts the plane into two parts, one on each side of the line.

::: definition def:hpl-half-plane (Half-plane and boundary line) {lean="none: the school names for the set of points on one side of a line in the plane, with or without the line, and for that line"}
The points of the plane on one side of a line form a **half-plane**. The line is the **boundary line** of the half-plane. A half-plane is closed when it contains its boundary line, and open when it does not.
:::

For a line $y = mx + b$ that is not vertical, a point $(x_0, y_0)$ is above the line when it is above the point of the line with the same first coordinate, that is, the point $(x_0, mx_0 + b)$. It is below the line when it is below that point. The two half-planes of the line are the points above it and the points below it.

::: theorem thm:hpl-above (The solutions of y > mx + b)
The solutions of $y > mx + b$ are the points above the line $y = mx + b$. The solutions of $y < mx + b$ are the points below it. The solutions of $y \geq mx + b$ and of $y \leq mx + b$ are the same half-planes together with the line.
:::

::: proof
Take a point $(x_0, y_0)$. The point $(x_0, mx_0 + b)$ is on the line, and it is on the same vertical line as $(x_0, y_0)$. So $(x_0, y_0)$ is above the line exactly when $y_0 > mx_0 + b$, that is, exactly when $(x_0, y_0)$ is a solution of $y > mx + b$. In the same way, it is below the line exactly when $y_0 < mx_0 + b$, and it is on the line exactly when $y_0 = mx_0 + b$. The inequality $y \geq mx + b$ means $y > mx + b$ or $y = mx + b$, so its solutions are the points above the line and the points on it. The same holds for $\leq$.
:::

So the [[solution-set]] of a strict inequality, with $<$ or $>$, is an open half-plane. We draw its boundary line dashed, to show that the points of the line are not solutions. The solution set of an inequality with $\leq$ or $\geq$ is a closed half-plane, and we draw its boundary line solid. @fig:hpl-two shows both kinds.

::: figure fig:hpl-two {fig=s14-hpl-two width=0.95}
Left: the solutions of $y > x + 1$, the open half-plane above the dashed line $y = x + 1$. Right: the solutions of $y \leq -\frac{1}{2}x + 2$, the closed half-plane below the solid line $y = -\frac{1}{2}x + 2$.
:::

::: example ex:hpl-points (Three points and y ≥ 2x − 1)
Which of the points $(1, 1)$, $(3, 4)$ and $(0, 0)$ are solutions of $y \geq 2x - 1$?

For $(1, 1)$: $2 \times 1 - 1 = 1$, and $1 \geq 1$ is true. The point is on the boundary line, and it is a solution. For $(3, 4)$: $2 \times 3 - 1 = 5$, and $4 \geq 5$ is false. The point is below the line. For $(0, 0)$: $2 \times 0 - 1 = -1$, and $0 \geq -1$ is true. The point is above the line.
:::

::: example ex:hpl-quarters (A non-example: two quarters)
The solutions of $x \times y > 0$ are the points whose coordinates have the same sign. They fill the first and the third [[quadrant]] of S10, without the axes. This set is not a half-plane. The points $(1, 1)$ and $(-1, -1)$ are solutions, but $(0, 0)$, which lies halfway between them, is not. In @sec:hpl-systems we prove that a half-plane always contains the point halfway between two of its points. The inequality $x \times y > 0$ is not linear, since it multiplies the two unknowns.
:::

## Drawing a half-plane

::: example ex:hpl-draw (The solutions of y < −2x + 4)
Draw the solutions of $y < -2x + 4$.

Step 1. Draw the boundary line $y = -2x + 4$. It goes through $(0, 4)$ and $(2, 0)$.

Step 2. The inequality is strict, so draw the line dashed.

Step 3. By @thm:hpl-above, the solutions of $y < -2x + 4$ are below the line. Shade that side.

Step 4. Check with one point: $(0, 0)$ gives $0 < 4$, which is true, and $(0, 0)$ is below the line, in the shaded part.
:::

::: pitfall pit:hpl-dashed (A solid line for a strict inequality)
Minh draws $y > x + 1$ with a solid line. Then his drawing says that $(0, 1)$ is a solution. But $1 > 0 + 1$ is false. For $<$ and $>$, the boundary line does not belong to the solutions, so draw it dashed. For $\leq$ and $\geq$, draw it solid.
:::

::: check chk:hpl-above
1. Which of the points $(0, 0)$, $(1, 5)$ and $(2, 3)$ are solutions of $y > 2x - 1$?
2. Describe the solutions of $y \leq 3$.
3. Write an inequality for the points strictly above the line through $(0, 1)$ with the slope 2.
4. Is the boundary line solid or dashed for $y \geq x - 4$, and for $y < 5x$?
:::
