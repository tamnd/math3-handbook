---
title: Any linear inequality, and the test point
---

The club of the opening needs $2x + 5y \leq 20$. This inequality is not in the form $y \leq mx + b$, but we can bring it to that form, as we solved linear inequalities in S11. Take away $2x$ from both sides: $5y \leq 20 - 2x$. Divide both sides by the positive number 5: $y \leq -\frac{2}{5}x + 4$. So by @thm:hpl-above, the solutions are the points on or below the line $y = -\frac{2}{5}x + 4$, which is the line $2x + 5y = 20$.

## Every linear inequality gives a half-plane

The same steps work for every [[linear-inequality]] in two unknowns. Only the sign of the coefficient of $y$ needs care.

::: proposition prop:hpl-general (The solutions of px + qy < r)
Let $p$, $q$ and $r$ be numbers, with $p$ and $q$ not both 0.

1. If $q > 0$, the solutions of $px + qy < r$ are the points below the line $px + qy = r$.
2. If $q < 0$, they are the points above this line.
3. If $q = 0$, the line is the vertical line $x = \frac{r}{p}$. The solutions are the points to its left when $p > 0$, and to its right when $p < 0$.

So the solutions always form an open half-plane with the boundary line $px + qy = r$. For $\leq$ the half-plane is closed, and for $>$ and $\geq$ it is the other half-plane.
:::

::: proof
Take away $px$ from both sides: $qy < r - px$. If $q > 0$, divide by $q$ and keep the sign: $y < -\frac{p}{q}x + \frac{r}{q}$. By @thm:hpl-above, the solutions are below the line $y = -\frac{p}{q}x + \frac{r}{q}$, and this is the line $px + qy = r$. If $q < 0$, dividing by $q$ reverses the inequality, as in S11: $y > -\frac{p}{q}x + \frac{r}{q}$. So the solutions are above the line. If $q = 0$, then $p \neq 0$, and the inequality is $px < r$. For $p > 0$ it says $x < \frac{r}{p}$, the points to the left of the vertical line. For $p < 0$ it says $x > \frac{r}{p}$, the points to the right. For $\leq$ the points of the line are added, and $>$ and $\geq$ give the other side.
:::

For example, $x \geq 3$ is a closed half-plane: the points on or to the right of the vertical line $x = 3$.

## The test point

By @prop:hpl-general, the solutions are all the points on one side of the boundary line, and no point on the other side. So one point decides the side.

::: proposition prop:hpl-test (One test point decides)
Let $T$ be a point that is not on the line $px + qy = r$. If $T$ is a solution of $px + qy < r$, then the solutions are the points on the side of $T$. If $T$ is not a solution, then the solutions are the points on the other side.
:::

::: proof
By @prop:hpl-general, the solutions form one of the two open half-planes of the line. $T$ lies in one of them. If $T$ is a solution, the solutions form the half-plane of $T$. If not, they form the other half-plane.
:::

The point $(0, 0)$ is the easiest test point, because $p \times 0 + q \times 0 = 0$. We may use it whenever the boundary line does not pass through it. @fig:hpl-test shows a test.

::: figure fig:hpl-test {fig=s14-hpl-test width=0.6}
The solutions of $3x - 2y > 6$. The boundary line $3x - 2y = 6$ is dashed, through $(2, 0)$ and $(0, -3)$. The test point $(0, 0)$ is not a solution, so the solutions are the shaded half-plane on the other side, below the line.
:::

::: example ex:hpl-origin (The test for 3x − 2y > 6)
The boundary line $3x - 2y = 6$ goes through $(2, 0)$ and $(0, -3)$, not through $(0, 0)$. Test $(0, 0)$: $3 \times 0 - 2 \times 0 = 0$, and $0 > 6$ is false. So the solutions are on the side of the line without $(0, 0)$, below the line. This agrees with @prop:hpl-general: the inequality is $>$ and $q = -2 < 0$, so the solutions are the half-plane below the line.
:::

::: example ex:hpl-on-line (A non-example: a test point on the line)
Lan tests $x + y \leq 0$ with $(0, 0)$, and gets $0 \leq 0$, which is true. She shades the side of $(0, 0)$. But $(0, 0)$ is on the boundary line $x + y = 0$, so it lies on neither side, and the test says nothing about the sides. A point off the line decides: $(1, 0)$ gives $1 \leq 0$, which is false. So the solutions are on the side without $(1, 0)$, below and to the left of the line.
:::

::: example ex:hpl-budget (The club's budget)
Draw the solutions of $2x + 5y \leq 20$.

Step 1. The boundary line $2x + 5y = 20$ meets the axes at $(10, 0)$ and $(0, 4)$. Draw it through these points.

Step 2. The inequality has $\leq$, so the line is solid.

Step 3. Test $(0, 0)$: $0 \leq 20$ is true. So shade the side of $(0, 0)$, below the line.

Step 4. In the story, $x$ and $y$ count pens and notebooks, so they are whole numbers with $x \geq 0$ and $y \geq 0$. The club can buy the whole-number points of the triangle with the corners $(0, 0)$, $(10, 0)$ and $(0, 4)$. For $y = 0, 1, 2, 3, 4$ there are $11 + 8 + 6 + 3 + 1 = 29$ such points.
:::

::: pitfall pit:hpl-flip (A sign that is not reversed)
Bao writes $3x - 2y > 6$ as $-2y > 6 - 3x$, and then as $y > \frac{3}{2}x - 3$. He shades above the line. But dividing by $-2$ reverses the inequality: $y < \frac{3}{2}x - 3$. A test point catches the error: $(0, 0)$ is above the line, and it is not a solution.
:::

::: check chk:hpl-test
1. Use the test point $(0, 0)$ to choose the side of the solutions of $x + 2y \geq 4$.
2. Write $4x + 2y < 8$ in the form $y < mx + b$. Are the solutions above or below the boundary line?
3. Describe the solutions of $x < -1$, and say how you draw the boundary line.
4. Are the solutions of $-x + 3y \geq 6$ above or below the boundary line? Use @prop:hpl-general.
:::
