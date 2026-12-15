---
title: Rise and run
---

An ant walks on a grid from the point $P = (1, 2)$ to the point $Q = (5, 4)$. We can describe its trip in two parts. First it goes 4 units to the right, from the first coordinate 1 to the first coordinate 5. Then it goes 2 units up, from the second coordinate 2 to the second coordinate 4. @fig:slp-rise-run shows the two parts as the legs of a right triangle under the segment $PQ$.

::: figure fig:slp-rise-run {fig=s14-slp-rise-run width=0.6}
From $P = (1, 2)$ to $Q = (5, 4)$. The horizontal leg of the tinted triangle is the run, 4. The vertical leg is the rise, 2. The slope from $P$ to $Q$ is $2 \div 4 = \tfrac{1}{2}$.
:::

The ant climbs 2 units for 4 units across, so it climbs $\tfrac{1}{2}$ unit for each unit across. As for the ramps at the start of the chapter, this [[unit-rate|unit rate]] measures how steep the path is. In this section we give names to the three numbers.

## The rise, the run and the slope

The change across and the change up are differences of coordinates. We let them be negative, so that they also tell the direction.

::: definition def:slp-rise-run (Rise and run) {lean="none: the school names for the differences of the coordinates of two points; Mathlib writes them as q.1 - p.1 and q.2 - p.2"}
Let $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ be two points of the coordinate plane. The **run** from $P$ to $Q$ is the change of the first coordinate, $x_2 - x_1$. The **rise** from $P$ to $Q$ is the change of the second coordinate, $y_2 - y_1$.
:::

The small numbers under the letters are labels. The point $P$ has the coordinates $x_1$ and $y_1$, and the point $Q$ has the coordinates $x_2$ and $y_2$. We read $x_1$ as "x one" and $x_2$ as "x two".

A positive run means that we go to the right, and a negative run means that we go to the left. A positive rise means that we go up, and a negative rise means that we go down. A rise of 0 means that the two points are at the same height.

::: definition def:slp-slope (Slope between two points) {lean="none: the quotient of the rise by the run; Mathlib has slope f a b for a function f, and the school form for two points is the same quotient"}
Let $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ be two points with $x_1 \neq x_2$. The **slope** from $P$ to $Q$ is the rise divided by the run:
$$\text{slope} = \frac{\text{rise}}{\text{run}} = \frac{y_2 - y_1}{x_2 - x_1}.$$
:::

The slope is the rise for each unit of run. When the slope is $\tfrac{1}{2}$, the path climbs $\tfrac{1}{2}$ unit for each unit across. When the slope is $-3$, it falls 3 units for each unit across.

We need $x_1 \neq x_2$, because we cannot divide by 0. When the two points have the same first coordinate, one is straight above the other. The run is 0, and there is no slope from one to the other.

::: example ex:slp-first (Slopes from coordinates)
1. From $(1, 2)$ to $(5, 4)$: the run is $5 - 1 = 4$ and the rise is $4 - 2 = 2$. The slope is $\tfrac{2}{4} = \tfrac{1}{2}$.
2. From $(0, 3)$ to $(2, -1)$: the run is $2 - 0 = 2$ and the rise is $(-1) - 3 = -4$. The slope is $\tfrac{-4}{2} = -2$. The path goes down to the right.
3. From $(-2, 5)$ to $(4, 5)$: the run is $4 - (-2) = 6$ and the rise is $5 - 5 = 0$. The slope is $\tfrac{0}{6} = 0$. The path is flat.
4. From $(3, -1)$ to $(3, 6)$: the run is $3 - 3 = 0$. There is no slope, because the path goes straight up.
:::

The last case is the non-example of the definition. A path straight up is as steep as a path can be, but the quotient by 0 gives no number. So we say that it has no slope. It is wrong to say that its slope is 0. The slope 0 belongs to the flat path in case 3.

## The order of the two points

We can walk from $P$ to $Q$ or from $Q$ to $P$. The run and the rise change their signs. Does the slope change?

::: proposition prop:slp-order (The order does not matter)
Let $P$ and $Q$ be two points with different first coordinates. The slope from $P$ to $Q$ is equal to the slope from $Q$ to $P$.
:::

::: proof
Let $P = (x_1, y_1)$ and $Q = (x_2, y_2)$. From $Q$ to $P$, the run is $x_1 - x_2 = -(x_2 - x_1)$, and the rise is $y_1 - y_2 = -(y_2 - y_1)$. So both the run and the rise are the opposites of the run and the rise from $P$ to $Q$. When we divide a number by a number, and we change the signs of both, the quotient does not change: $\frac{-a}{-c} = \frac{a}{c}$. So the two slopes are equal.
:::

So we can speak of the slope between $P$ and $Q$, in either order. In @fig:slp-rise-run the ant walks back from $Q$ to $P$: the run is $-4$, the rise is $-2$, and the slope is again $\frac{-2}{-4} = \tfrac{1}{2}$. The two signs tell us that the ant goes left and down. The slope tells us how steep the path is, and that does not depend on the direction of the walk.

What we must not do is to take the points in one order on top and in the other order at the bottom. The quotient $\frac{y_2 - y_1}{x_1 - x_2}$ has the wrong sign. Take both differences from the same start point.

::: example ex:slp-method (Finding a slope step by step)
Find the slope between $A = (-3, 4)$ and $B = (5, -2)$.

Step 1. Choose the start point. We start at $A$, so $x_1 = -3$, $y_1 = 4$, $x_2 = 5$ and $y_2 = -2$.

Step 2. Find the run: $x_2 - x_1 = 5 - (-3) = 8$.

Step 3. Find the rise: $y_2 - y_1 = (-2) - 4 = -6$.

Step 4. Divide and simplify: $\frac{-6}{8} = -\tfrac{3}{4}$.

Step 5. Check with the other order. From $B$ to $A$ the run is $(-3) - 5 = -8$ and the rise is $4 - (-2) = 6$. The slope is $\frac{6}{-8} = -\tfrac{3}{4}$. The two answers agree. The path from $A$ to $B$ falls $\tfrac{3}{4}$ unit for each unit across.
:::

## Back to the ramps

Now we can compare the two ramps of the opening with the new words. Put the foot of each ramp at the origin. Ramp A goes from $(0, 0)$ to $(5, 2)$, so its run is 5, its rise is 2, and its slope is $\tfrac{2}{5}$. Ramp B goes from $(0, 0)$ to $(8, 3)$, so its slope is $\tfrac{3}{8}$.

To compare the two fractions, write them with the common denominator 40: $\tfrac{2}{5} = \tfrac{16}{40}$ and $\tfrac{3}{8} = \tfrac{15}{40}$. So ramp A has the larger slope. It is steeper, by a small amount. In many countries, a ramp for wheelchairs must have a slope of at most $\tfrac{1}{12}$. Both ramps are far too steep for that rule. A ramp with the slope $\tfrac{1}{12}$ that climbs 2 m needs a run of 24 m.

In daily life the slope of a road is often given as a percent. A sign that shows 8 % means that the road climbs 8 m for each 100 m across, a slope of $\tfrac{8}{100} = 0.08$. A ramp with the slope $\tfrac{1}{12}$ has a grade of about 8 %.

::: pitfall pit:slp-swap (Run over rise)
Mai finds the slope from $(1, 2)$ to $(5, 4)$ as $\frac{5 - 1}{4 - 2} = 2$. She divided the run by the rise. Her number says that the path goes 2 across for each unit up, which is a different fact. The slope is always the change of the second coordinate on top: up and down on top, across at the bottom. A quick test is to compare with the slope 1. The path in @fig:slp-rise-run is less steep than a path at the slope 1, so its slope must be less than 1.
:::

::: check chk:slp-rise-run
1. Find the run, the rise and the slope from $(2, 1)$ to $(6, 9)$.
2. Find the slope between $(-1, 3)$ and $(3, -5)$. Then find it again with the points in the other order.
3. Between which two of these points is there no slope: $(4, 2)$, $(4, -7)$, $(0, 2)$? Between which two is the slope 0?
4. A road climbs 30 m over 400 m across. Find its slope as a fraction and as a percent.
:::
