---
title: The best choice in a region
---

A workshop makes tables and chairs. A table needs 4 units of wood and a chair needs 2. The workshop has 40 units of wood in a week. A table takes 2 hours of work and a chair also takes 2 hours, and the workshop has 24 hours. It earns 30 on a table and 20 on a chair. How many of each should it make to earn the most?

## The region of a story

Let $x$ be the number of tables and $y$ the number of chairs. The wood gives $4x + 2y \leq 40$, that is, $2x + y \leq 20$. The hours give $2x + 2y \leq 24$, that is, $x + y \leq 12$. The numbers cannot be negative, so $x \geq 0$ and $y \geq 0$. The region of these four inequalities is a shape with four corners. The workshop earns $30x + 20y$, and we want the point of the region where this is largest.

## Values along a segment

The earnings $30x + 20y$ are an expression $px + qy$. The next proposition shows how such an expression changes along a segment.

::: proposition prop:hpl-segment (Values along a segment)
Let $v = px + qy$, and let $A$ and $B$ be two points, with the values $v_A$ and $v_B$. For $0 \leq t \leq 1$, the point that lies the share $t$ of the way from $A$ to $B$ has the value $v_A + t \times (v_B - v_A)$. So every value on the segment $AB$ lies between $v_A$ and $v_B$, and the largest value on the segment is at $A$ or at $B$.
:::

::: proof
Let $A = (a_1, a_2)$ and $B = (b_1, b_2)$. The point the share $t$ of the way from $A$ to $B$ is $(a_1 + t(b_1 - a_1), a_2 + t(b_2 - a_2))$, as in Chapter 4. Its value is
$$p a_1 + pt(b_1 - a_1) + q a_2 + qt(b_2 - a_2) = v_A + t \times (v_B - v_A).$$
For $t$ from 0 to 1 this goes from $v_A$ to $v_B$ and stays between them.
:::

The edges of the region are segments between corners. By @prop:hpl-segment, the largest value on each edge is at a corner. A point inside the region lies on a horizontal segment between two points of the edges, so its value is at most the value at one of these edge points. So the largest value of the region is at a corner.

::: example ex:hpl-workshop (Tables and chairs)
Find the plan with the largest earnings.

Step 1. Find the corners. Three are easy: $(0, 0)$; $(10, 0)$, where $2x + y = 20$ meets $y = 0$; and $(0, 12)$, where $x + y = 12$ meets $x = 0$. The fourth corner solves $2x + y = 20$ and $x + y = 12$. Subtracting the equations, as in Chapter 8, gives $x = 8$, and then $y = 4$.

Step 2. Check the corners in all four inequalities. For example, $(10, 0)$ gives $10 + 0 \leq 12$, and $(0, 12)$ gives $0 + 12 \leq 20$.

Step 3. Compute the earnings at the corners: $(0, 0)$ gives 0, $(10, 0)$ gives 300, $(0, 12)$ gives 240, and $(8, 4)$ gives $240 + 80 = 320$.

Step 4. The best plan is 8 tables and 4 chairs, with the earnings 320. It uses $32 + 8 = 40$ units of wood and $16 + 8 = 24$ hours, all of both.
:::

@fig:hpl-workshop shows the region and the values at its corners.

::: figure fig:hpl-workshop {fig=s14-hpl-workshop width=0.65}
The plans of the workshop: the region of $2x + y \leq 20$, $x + y \leq 12$, $x \geq 0$ and $y \geq 0$. Its corners $(0, 0)$, $(10, 0)$, $(8, 4)$ and $(0, 12)$ carry the earnings 0, 300, 320 and 240. The best plan is the corner $(8, 4)$.
:::

::: example ex:hpl-not-whole (A non-example: a corner that is not whole)
A second workshop has the region $3x + y \leq 20$, $x + 2y \leq 16$, $x \geq 0$, $y \geq 0$, and it also earns $30x + 20y$. The two slanted boundary lines meet at $\left(\frac{24}{5}, \frac{28}{5}\right)$, where the earnings are 256. But the workshop cannot make $\frac{24}{5}$ tables. Among the whole-number points, the best is $(5, 5)$, with the earnings 250, and it is not a corner. When the corner is not a whole-number point, test the whole-number points near it.
:::

::: pitfall pit:hpl-words (At most and less than)
"At most 40 units" means $\leq 40$: using exactly 40 is allowed, and the boundary line is solid. "Less than 40 units" means $< 40$, and the line is dashed. "At least" means $\geq$. Read each condition of the story with care, and test one point that you can check by hand.
:::

::: check chk:hpl-stories
1. A class buys pens for 3 each and notebooks for 5 each, and it has at most 60. Write the inequalities for $x$ pens and $y$ notebooks.
2. Find the earnings $30x + 20y$ of the workshop at the midpoint of the corners $(0, 12)$ and $(8, 4)$, and compare with @prop:hpl-segment.
3. The workshop earns 10 on a table and 30 on a chair. Which corner is best now?
4. A region has the corners $(0, 0)$, $(6, 0)$, $(4, 3)$ and $(0, 5)$. Find the largest value of $x + 2y$ on the region.
:::
