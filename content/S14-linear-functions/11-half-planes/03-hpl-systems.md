---
title: Several inequalities at once
---

Which points satisfy $y \geq 1$, $y \leq x + 1$ and $x + y \leq 7$, all three at once? Each inequality gives a closed half-plane. A point satisfies all three when it lies in all three half-planes. So the solutions are the common part of the half-planes, a region of the plane.

## The region and its corners

Several inequalities that must hold together form a system of inequalities, as several equations did in Chapter 6. The common part of their half-planes is the region of the system. Where two boundary lines meet, the region can have a corner. A corner lies on two boundary lines, so it solves a [[system-of-equations]] of two equations, and we find it with the methods of Chapters 6 to 8.

::: example ex:hpl-triangle (A triangle)
Find the region of $y \geq 1$, $y \leq x + 1$ and $x + y \leq 7$, and its corners.

Step 1. Draw the three boundary lines, solid since all three inequalities have $\leq$ or $\geq$. The region is above $y = 1$, below $y = x + 1$, and below $x + y = 7$.

Step 2. Find the corners. The lines $y = 1$ and $y = x + 1$ meet where $1 = x + 1$, at $(0, 1)$. The lines $y = 1$ and $x + y = 7$ meet at $(6, 1)$. For $y = x + 1$ and $x + y = 7$, substitution gives $x + (x + 1) = 7$, so $x = 3$ and the corner is $(3, 4)$.

Step 3. Check each corner against the third inequality. $(0, 1)$: $0 + 1 \leq 7$. $(6, 1)$: $1 \leq 6 + 1$. $(3, 4)$: $4 \geq 1$. All are true, so all three points are corners of the region.

Step 4. Check a point inside, such as $(3, 2)$: $2 \geq 1$, $2 \leq 4$ and $5 \leq 7$. The region is the triangle with the corners $(0, 1)$, $(6, 1)$ and $(3, 4)$.
:::

@fig:hpl-triangle shows the three half-planes and their common part.

::: figure fig:hpl-triangle {fig=s14-hpl-triangle width=0.6}
The region of $y \geq 1$, $y \leq x + 1$ and $x + y \leq 7$: the shaded triangle with the corners $(0, 1)$, $(6, 1)$ and $(3, 4)$. Each side of the triangle lies on one boundary line.
:::

## No dents

The triangle has no dents: with any two of its points, it contains the point halfway between them. This holds for every half-plane, and so for every region of a system of linear inequalities.

::: proposition prop:hpl-midpoint (The midpoint stays in the region)
If the points $(x_1, y_1)$ and $(x_2, y_2)$ are solutions of $px + qy \leq r$, then so is their midpoint $\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$. The same holds for $<$, $\geq$ and $>$. So if two points lie in the region of a system of linear inequalities, their midpoint lies in it too.
:::

::: proof
At the midpoint, the left side is
$$p \times \frac{x_1 + x_2}{2} + q \times \frac{y_1 + y_2}{2} = \frac{(px_1 + qy_1) + (px_2 + qy_2)}{2}.$$
Both $px_1 + qy_1$ and $px_2 + qy_2$ are at most $r$, so their sum is at most $2r$, and half of it is at most $r$. The proofs for $<$, $\geq$ and $>$ are the same. If the two points satisfy every inequality of a system, then by this argument the midpoint satisfies every inequality too.
:::

The two quarters of the non-example in @sec:hpl-above contain $(1, 1)$ and $(-1, -1)$ but not their midpoint. So by @prop:hpl-midpoint, they are not the region of any system of linear inequalities.

::: example ex:hpl-empty (A non-example: no region at all)
The system $y > x + 2$ and $y < x - 1$ has no solution. The boundary lines are parallel. The first half-plane lies above the upper line, and the second lies below the lower line. A solution would need $x + 2 < y < x - 1$, so $x + 2 < x - 1$, that is, $2 < -1$, which is false. A system of inequalities, like a system of equations, can have no solution.
:::

::: pitfall pit:hpl-corner (A corner on a dashed line)
For the system $x \geq 0$, $y \geq 0$ and $x + y < 4$, Mai lists the corner $(4, 0)$ as a solution. But $4 + 0 < 4$ is false. The corner lies on the dashed line $x + y = 4$, so it does not belong to the region. A corner is a solution only when it lies on solid lines.
:::

::: check chk:hpl-systems
1. Is $(2, 2)$ a solution of the system $y \geq 1$, $y \leq x + 1$, $x + y \leq 7$? Is $(5, 3)$?
2. Find the corners of the region of $x \geq 0$, $y \geq 0$ and $x + 2y \leq 8$.
3. Does the system $y \geq 2x + 1$, $y \leq 2x - 3$ have a solution? Explain.
4. The points $(1, 4)$ and $(5, 0)$ are solutions of $x + y \leq 5$. Without a computation, is their midpoint a solution? Check it.
:::
