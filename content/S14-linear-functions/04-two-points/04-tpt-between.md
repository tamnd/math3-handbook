---
title: Between and beyond two points
---

Mai measures a bean plant for a science project. On day 4 it is 12 cm tall, and on day 8 it is 20 cm tall. She was ill on day 5 and did not measure. What height should she write for day 5? She cannot know the true height. But she can make a good guess: she assumes that the plant grew at a constant rate between her two measures. Then the points of the days 4, 5 and 8 lie on one line, and the line through the two known points gives the missing value. In this section we study this kind of guess.

## Reading between two values

::: definition def:tpt-interpolation (Linear interpolation) {lean="none: the school name for the value at x of the line through two known points, used as an estimate; it is the affine combination of the two values with the weights of x between x1 and x2"}
Let $(x_1, y_1)$ and $(x_2, y_2)$ be two known points with $x_1 < x_2$, and let $x$ be a number between $x_1$ and $x_2$. **Linear interpolation** estimates the value at $x$ by the value at $x$ of the line through the two known points.
:::

The part "inter" of the word means "between", as in "international". Linear interpolation gives an estimate, not a fact. It is exact when the story is linear, and it is close when the story is almost linear between the two points.

::: example ex:tpt-plant (The missing day)
Estimate the height of Mai's plant on day 5. @fig:tpt-between shows the two measures and the line.

Step 1. The known points are $(4, 12)$ and $(8, 20)$.

Step 2. The slope is $\frac{20 - 12}{8 - 4} = \frac{8}{4} = 2$. The plant grew 2 cm each day.

Step 3. From day 4 to day 5 is 1 day, so the height grows by $2 \times 1 = 2$ cm.

Step 4. The estimate for day 5 is $12 + 2 = 14$ cm.
:::

::: figure fig:tpt-between {fig=s14-tpt-between width=0.6}
Mai's two measures, 12 cm on day 4 and 20 cm on day 8, and the line through them. The estimate for day 5 is the height of the line at day 5, that is, 14 cm. The part of the line between the two measures is solid, and the rest is dashed.
:::

In Step 3 we walked from the known point $(4, 12)$ with the slope. This is the point-slope form of Section 1 in words: $y - 12 = 2(x - 4)$, so at $x = 5$ we get $y = 12 + 2 \times 1 = 14$.

## The share of the way

There is a second way to see the estimate. Day 5 is 1 day of the 4 days from day 4 to day 8. So it is $\tfrac{1}{4}$ of the way. The height grew by 8 cm in all, and $\tfrac{1}{4}$ of it is 2 cm. So the estimate is $12 + 2 = 14$ cm again. The next proposition says that this always works.

::: proposition prop:tpt-share (The share of the way)
Let $(x_1, y_1)$ and $(x_2, y_2)$ be two points with $x_1 \neq x_2$, and let $x$ be any number. Put
$$t = \frac{x - x_1}{x_2 - x_1}.$$
Then the value at $x$ of the line through the two points is $y_1 + t \times (y_2 - y_1)$.
:::

::: proof
By @thm:tpt-two-points the line has the slope $m = \frac{y_2 - y_1}{x_2 - x_1}$, and it passes through $(x_1, y_1)$. By @thm:tpt-point-slope its value at $x$ is
$$y = y_1 + m(x - x_1) = y_1 + \frac{y_2 - y_1}{x_2 - x_1} \times (x - x_1) = y_1 + \frac{x - x_1}{x_2 - x_1} \times (y_2 - y_1) = y_1 + t \times (y_2 - y_1).$$
:::

The number $t$ tells how far $x$ is on the way from $x_1$ to $x_2$. It is 0 at $x_1$, it is 1 at $x_2$, and it is between 0 and 1 for $x$ between them. Two facts follow at once.

::: proposition prop:tpt-middle (The middle and the range)
Let $x_1 < x_2$, and let $y$ be the value at $x$ of the line through $(x_1, y_1)$ and $(x_2, y_2)$.

1. At the middle $x = \frac{x_1 + x_2}{2}$, the value is the mean $\frac{y_1 + y_2}{2}$.
2. For $x$ between $x_1$ and $x_2$, the value $y$ is between $y_1$ and $y_2$.
:::

::: proof
1. At the middle, $x - x_1 = \frac{x_2 - x_1}{2}$, so $t = \tfrac{1}{2}$. By @prop:tpt-share, $y = y_1 + \tfrac{1}{2}(y_2 - y_1) = \tfrac{1}{2}y_1 + \tfrac{1}{2}y_2 = \frac{y_1 + y_2}{2}$.

2. For $x_1 \leq x \leq x_2$ we have $0 \leq x - x_1 \leq x_2 - x_1$, and so $0 \leq t \leq 1$. So $y - y_1 = t \times (y_2 - y_1)$ is a part of the whole change $y_2 - y_1$, with the same sign. If $y_2 \geq y_1$, then $0 \leq y - y_1 \leq y_2 - y_1$, so $y_1 \leq y \leq y_2$. If $y_2 < y_1$, the same steps with the signs turned give $y_2 \leq y \leq y_1$.
:::

The second part says that an estimate by linear interpolation never leaves the range of the two known values. This is a good check. If your estimate for day 5 were 25 cm, more than the 20 cm of day 8, you would know that you made an error.

## When the story is not linear

Linear interpolation assumes a constant rate between the two points. When the rate changes, the estimate is only an estimate.

::: example ex:tpt-square (A non-example)
A square with the side 2 cm has the area 4 square cm, and a square with the side 4 cm has the area 16 square cm. Linear interpolation estimates the area for the side 3 cm as the mean $\frac{4 + 16}{2} = 10$ square cm, by @prop:tpt-middle. The true area is $3 \times 3 = 9$ square cm. The area is not a linear function of the side, so the estimate is off by 1. The estimate is still in the right range, between 4 and 16.
:::

## Beyond the two points

The line through two points goes on forever in both directions. So we can also use it outside the two known points. This is called extrapolation, from the Latin word "extra", outside. It is much more risky than interpolation.

::: example ex:tpt-child (A child who grows forever)
A child is 86 cm tall at the age of 2 years and 114 cm tall at the age of 6 years. The line through $(2, 86)$ and $(6, 114)$ has the slope $\frac{28}{4} = 7$ cm for each year. At the age of 8, it gives $114 + 7 \times 2 = 128$ cm, which is a fair guess. At the age of 30, it gives $86 + 7 \times 28 = 282$ cm. @fig:tpt-beyond shows this line. No person is 282 cm tall. Children grow fast, then slowly, and then they stop. The rate of 7 cm each year holds only for some years.
:::

::: figure fig:tpt-beyond {fig=s14-tpt-beyond width=0.7}
The line through the heights 86 cm at age 2 and 114 cm at age 6. Near the two measures it gives fair guesses. Far beyond them it gives 282 cm at age 30, which is impossible. The real growth of a person stops near the dotted level of about 170 cm.
:::

::: pitfall pit:tpt-far (Far outside the data)
Minh fits a line through two facts and uses it far outside them. The line itself is correct, but the story may change its rate outside the two facts. The spring of Section 3 breaks under a heavy load, and a child stops growing. Before you trust an estimate outside your data, ask whether the constant rate still makes sense there. Inside the data, linear interpolation is usually safe. Far outside, it can be absurd.
:::

::: check chk:tpt-between
1. A car has 40 litres of fuel at km 100 of a trip and 25 litres at km 250. Estimate the fuel at km 160.
2. Find the value at $x = 5$ of the line through $(2, 7)$ and $(8, 1)$ with the share of the way.
3. A town had 4,000 people in the year 2000 and 5,000 people in 2010. Estimate the number in 2005. Is your estimate a fact?
4. With the line of Question 3, estimate the number in the year 2200. Why is this estimate doubtful?
:::
