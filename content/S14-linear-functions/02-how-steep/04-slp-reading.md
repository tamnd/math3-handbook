---
title: Reading and using slopes
---

A cyclist rides on a straight road through hills. On the road map, a sign at each part of the road shows its slope: $\tfrac{1}{10}$ on the first climb, 0 on a flat part, $-\tfrac{1}{20}$ on a gentle descent. The cyclist does not need a picture. From the numbers she knows which parts go up, which go down, and which are the hardest. In this section we learn to read a slope in the same way, and to use it to draw lines and to describe rates.

## Four kinds of lines

@fig:slp-four-kinds shows the four kinds of lines. A line can go up to the right, go down to the right, be horizontal, or be vertical.

::: figure fig:slp-four-kinds {fig=s14-slp-four-kinds width=0.95}
Four lines. From left to right: the slope 2 goes up to the right; the slope $-\tfrac{1}{2}$ goes down to the right; the slope 0 is horizontal; a vertical line has no slope.
:::

::: proposition prop:slp-sign (The sign of the slope)
Let $L$ be a line with the slope $m$. If $m > 0$, then $L$ goes up from left to right. If $m < 0$, then $L$ goes down from left to right. If $m = 0$, then $L$ is horizontal.
:::

::: proof
Take two points $P$ and $Q$ of $L$ with $Q$ to the right of $P$. Then the run from $P$ to $Q$ is positive. The rise is the slope times the run, by the definition of the slope. A positive number times a positive run is positive, so for $m > 0$ the rise is positive, and $Q$ is higher than $P$. For $m < 0$ the rise is negative, and $Q$ is lower than $P$. For $m = 0$ the rise is 0, and $Q$ is at the height of $P$. By @thm:slp-same this holds for every pair of points of $L$.
:::

This proves the rule of Chapter 1, where we only saw it in pictures: the graph of $y = mx + b$ goes up when $m > 0$ and down when $m < 0$.

The vertical line is the special case. Its points all have the same first coordinate, such as $x = 3$. It is not the graph of a linear function, because the one input 3 has many outputs. Each run on it is 0, so it has no slope. The horizontal line $y = 3$ is the graph of the linear function with $m = 0$ and $b = 3$, and its slope is 0.

## Steeper and less steep

@fig:slp-steeper shows lines through the origin with different slopes.

::: figure fig:slp-steeper {fig=s14-slp-steeper width=0.6}
The lines $y = \tfrac{1}{3}x$, $y = x$ and $y = 3x$, solid, and the line $y = -x$, dashed. The larger the slope, the steeper the climb. The lines $y = x$ and $y = -x$ are equally steep, in opposite directions.
:::

::: proposition prop:slp-steeper (A larger slope climbs faster)
Let $0 < m_1 < m_2$. To the right of the origin, the line $y = m_2 x$ is above the line $y = m_1 x$.
:::

::: proof
Take any input $x > 0$. The outputs are $m_1 x$ and $m_2 x$. Their difference is $m_2 x - m_1 x = (m_2 - m_1) \times x$. Both factors are positive, so the difference is positive, and $m_2 x > m_1 x$. So at every point to the right of the origin, the second line is higher.
:::

For negative slopes we compare the sizes without the signs. The line with the slope $-3$ falls 3 units for each unit across, and the line with the slope $-1$ falls 1 unit. So the slope $-3$ is steeper, although $-3$ is the smaller number. The [[absolute-value-as-distance|absolute value]] from S10 measures the steepness: $|-3| = 3$ is larger than $|-1| = 1$. The sign tells the direction, and the absolute value tells the steepness.

A slope of 1 means a climb of 1 for each unit across. On a grid with equal units, such a line makes equal angles with the two axes. Slopes between 0 and 1 are less steep than this line, and slopes larger than 1 are steeper. When the units on the two axes differ, the picture changes, but the numbers do not. That is one more reason to trust the slope and not the picture.

## Drawing a line from a point and a slope

When we know one point of a line and its slope, we can draw the line without a formula. The slope tells us how to walk from the point to a second point.

::: example ex:slp-draw (Drawing a line from a point and a slope)
Draw the line through $(-3, 4)$ with the slope $-\tfrac{2}{3}$, as in @fig:slp-draw.

Step 1. Write the slope as a rise over a run with whole numbers: $-\tfrac{2}{3} = \tfrac{-2}{3}$. So a run of 3 goes with a rise of $-2$.

Step 2. Start at $(-3, 4)$. Go 3 to the right and 2 down. You reach $(0, 2)$.

Step 3. Repeat the walk from $(0, 2)$: you reach $(3, 0)$, and then $(6, -2)$.

Step 4. Draw the line through the points. To check, find the slope from $(-3, 4)$ to $(6, -2)$: $\frac{(-2) - 4}{6 - (-3)} = \frac{-6}{9} = -\tfrac{2}{3}$.
:::

::: figure fig:slp-draw {fig=s14-slp-draw width=0.6}
The line through $(-3, 4)$ with the slope $-\tfrac{2}{3}$. Each walk goes 3 to the right and 2 down, and reaches the next point of the line.
:::

We could also write $-\tfrac{2}{3} = \tfrac{2}{-3}$ and walk 3 to the left and 2 up. From $(-3, 4)$ this walk reaches $(-6, 6)$, another point of the same line.

## The slope as a rate

When the axes carry quantities, the slope is a [[rate]] with units. The rise has the unit of the output, and the run has the unit of the input. So the slope has the unit "output unit for each input unit".

::: example ex:slp-rates (Slopes with units)
1. A cyclist rides at a steady speed. After 2 hours she has covered 30 km, and after 5 hours 75 km. On the graph of the distance against the time, the slope is $\frac{75 - 30}{5 - 2} = \frac{45}{3} = 15$. The unit is km for each hour. The slope is her speed, 15 km/h.
2. The candle of Chapter 1 has the height $y = 20 - 2t$ in cm after $t$ hours. The slope is $-2$ cm for each hour. The negative sign says that the height falls.
3. The bike rental of Chapter 1 costs $c = 4h + 6$. The slope is 4 for each hour, the price of one more hour.
:::

So the steeper the graph of a distance against a time, the faster the motion. A horizontal part of such a graph means that the body does not move. A distance graph cannot be vertical, because a body cannot be at two distances at the same moment.

::: pitfall pit:slp-zero-none (Zero slope and no slope)
Leo says that the vertical line $x = 2$ has the slope 0, because "it does not go across". He mixed up the two special cases. On a horizontal line the rise is 0, and the slope is $\tfrac{0}{\text{run}} = 0$. On a vertical line the run is 0, and $\tfrac{\text{rise}}{0}$ is not a number. A horizontal road is easy to walk, with the slope 0. A vertical wall cannot be walked, and it has no slope.
:::

::: check chk:slp-reading
1. Without a drawing, say if each line goes up, goes down, is horizontal or is vertical: $y = 7 - 3x$, $y = \tfrac{1}{4}x - 2$, $y = -5$, $x = -5$.
2. Order the lines $y = 2x$, $y = -4x$, $y = \tfrac{1}{2}x$ and $y = -x$ from the least steep to the steepest.
3. Draw the line through $(1, -2)$ with the slope $\tfrac{3}{2}$. Give two more points of it.
4. A tank holds 500 litres. After 10 minutes it holds 380 litres, and the water flows out at a steady rate. Find the slope of the graph of the water against the time, with its unit.
:::
