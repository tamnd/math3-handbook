---
title: Reading a graph
---

A graph answers questions without a calculation. On the graph of the bike rental in @fig:fn-read, start at 5 on the hours axis, go up to the line, and then go across to the cost axis. You read the cost 26. Mai's question from the start of the chapter, the cost of 7 hours, has the same kind of answer. Leo's question goes the other way. Start at 30 on the cost axis, go across to the line, and then go down to the hours axis. You read 6 hours.

::: figure fig:fn-read {fig=s14-fn-read width=0.7}
Reading the graph of $c = 4h + 6$ both ways. In colour: from the input 5 up to the line and across to the output 26. In black: from the output 30 across to the line and down to the input 6.
:::

## Two directions of reading

The first reading goes from an input to its output. It is the same as the calculation $4 \times 5 + 6 = 26$. The second reading goes from an output back to an input. It is the same as the solution of the [[equation]] $4h + 6 = 30$. In S11 you solved it as $4h = 24$ and $h = 6$. A graph solves the equation by eye.

A reading from a graph is often not exact. On squared paper you can read to about half a square. So we use the graph for a quick answer or an estimate, and the formula for the exact answer. If the two do not agree, there is an error in the graph or in the calculation.

::: example ex:fn-read (Readings from the water tank)
The tank of @fig:fn-dots-or-line holds $y = 4t + 10$ litres after $t$ minutes, and it is full at 34 litres.

1. After 3 minutes: the graph gives about 22 litres, and the formula gives $4 \times 3 + 10 = 22$ litres.
2. When does the tank hold 30 litres? The graph gives 5 minutes. The equation $4t + 10 = 30$ gives $4t = 20$, so $t = 5$.
3. When is the tank full? The equation $4t + 10 = 34$ gives $t = 6$ minutes. After that the rule stops, because the water runs over.
:::

## Up or down

@fig:fn-up-down shows two lines. As we move from left to right, the line of $y = 2x - 1$ goes up, and the line of $y = -x + 3$ goes down. The sign of $m$ decides the direction.

::: figure fig:fn-up-down {fig=s14-fn-up-down width=0.6}
The graph of $y = 2x - 1$ (solid) goes up from left to right, because $m = 2$ is positive. The graph of $y = -x + 3$ (dashed) goes down, because $m = -1$ is negative. The dots are the points for the inputs 1 and 2.
:::

::: proposition prop:fn-up-down (The sign of m)
Let $y = mx + b$ be a linear function, and let $x_1 < x_2$ be two inputs with the outputs $y_1$ and $y_2$.

1. If $m > 0$, then $y_1 < y_2$: a larger input gives a larger output.
2. If $m < 0$, then $y_1 > y_2$: a larger input gives a smaller output.
3. If $m = 0$, then $y_1 = y_2$: all the outputs are equal.
:::

::: proof
Let $h = x_2 - x_1$. Since $x_1 < x_2$, the number $h$ is positive. By @prop:fn-equal-steps, $y_2 - y_1 = m \times h$. If $m > 0$, then $m \times h$ is a product of two positive numbers, so it is positive, and $y_2 > y_1$. If $m < 0$, then $m \times h$ is a negative number times a positive number, so it is negative, and $y_2 < y_1$. If $m = 0$, then $m \times h = 0$, and $y_2 = y_1$.
:::

The graph of $y = b$, with $m = 0$, is a horizontal line at the height $b$. Every input has the same output. The cinema ticket at 9 for every age is an example.

::: example ex:fn-up-down (Up, down or flat)
1. $y = 7x - 100$ goes up, because $m = 7 > 0$. Its outputs are negative for small inputs, but they still grow.
2. $y = 50 - 3x$ goes down, because $m = -3 < 0$.
3. $y = -4$ is flat, because $m = 0$. Its graph is the horizontal line 4 units below the $x$-axis.
4. The candle $y = 20 - 2t$ goes down. A candle that burns gets shorter.
:::

::: example ex:fn-up-then-down (A non-example)
Leo records the temperature every 3 hours on a spring day: 8, 6, 9, 15, 17, 14, 10 and 8 °C at 0, 3, 6, 9, 12, 15, 18 and 21 hours. The points go down, then up, then down again. By @prop:fn-up-down, a linear function goes up everywhere, down everywhere, or neither. So the temperature on this day is not a linear function of the time. It is a rule, but its graph is not a straight line.
:::

## From a graph to a formula

When the graph of a linear function passes through grid points, we can read its formula from the graph. We need $b$, the output for the input 0, and $m$, the change of the output for each step of 1 in the input.

::: example ex:fn-method-read-formula (Reading the formula of a line)
A line passes through the points $(0, -2)$ and $(1, 1)$, and through $(2, 4)$. Find its formula.

Step 1. Read the output for the input 0. The line crosses the $y$-axis at $(0, -2)$, so $b = -2$.

Step 2. Read the change for one step across. From $(0, -2)$ to $(1, 1)$ the line goes 1 across and 3 up, so $m = 3$.

Step 3. Write the formula: $y = 3x - 2$.

Step 4. Check with a third point. For $x = 2$, $3 \times 2 - 2 = 4$, and the line passes through $(2, 4)$.
:::

Chapter 2 gives a way to find $m$ from any two points of the line, not only from two points one step apart. Chapter 3 studies the two numbers $m$ and $b$ of the graph in detail.

::: pitfall pit:fn-wrong-axis (Starting on the wrong axis)
Mai wants the cost of 4 hours on @fig:fn-read. She finds 4 on the cost axis and goes across. Her path misses the line, because the line starts at the cost 6, and she is confused. She started on the wrong axis. The input always goes on the horizontal axis. To find an output, start on the horizontal axis and go up. To find an input, start on the vertical axis and go across. Say the name of each axis before you start: "hours across, cost up".
:::

::: check chk:fn-reading
1. On @fig:fn-read, read the cost of 2 hours. Check with the formula $c = 4h + 6$.
2. Use the formula to find the number of hours for the cost 38.
3. Does the graph of $y = -\tfrac{1}{2}x + 4$ go up or down from left to right? Say why.
4. A line passes through $(0, 5)$ and $(1, 3)$. Find its formula.
:::
