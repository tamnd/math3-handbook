---
title: Two facts in a story
---

Thu hangs a bag of 2 kg on a spring, and the spring is 14 cm long. With a bag of 5 kg it is 20 cm long. For loads that are not too large, the length of a spring is a linear function of the load. So these two facts give the whole rule. How long is the spring with no load at all? How long is it with 3 kg? In this section we turn two facts of a story into a linear rule, and we read the meaning of its numbers.

## Two values fix a linear function

A linear function $f(x) = mx + b$ has two numbers, $m$ and $b$. So we expect that two facts are enough to find them. The next proposition says this in the words of functions. It follows from @thm:tpt-two-points.

::: proposition prop:tpt-two-values (Two values fix a linear function)
Let $x_1 \neq x_2$, and let $y_1$ and $y_2$ be any two numbers. There is exactly one linear function $f(x) = mx + b$ with $f(x_1) = y_1$ and $f(x_2) = y_2$. In particular, two linear functions that have the same values at two different inputs are the same function.
:::

::: proof
The condition $f(x_1) = y_1$ says that the point $(x_1, y_1)$ is on the graph of $y = mx + b$. The condition $f(x_2) = y_2$ says the same for $(x_2, y_2)$. By @thm:tpt-two-points, there is exactly one equation $y = mx + b$ with both points on its graph. So there is exactly one such function.

Now let $f$ and $g$ be two linear functions with $f(x_1) = g(x_1)$ and $f(x_2) = g(x_2)$. Call these values $y_1$ and $y_2$. Then $f$ and $g$ both have the values $y_1$ and $y_2$ at $x_1$ and $x_2$. There is only one such linear function, so $f = g$.
:::

The second part is useful as a check. If two people find two formulas for the same story, and the formulas agree at two inputs, then the formulas are the same. One value is not enough: the lines $y = x + 1$ and $y = 2x$ agree at $x = 1$, but they are different.

## The spring

::: example ex:tpt-spring (The length of a spring)
The spring is 14 cm long with a load of 2 kg and 20 cm long with a load of 5 kg. Find the rule of its length $L$ in cm for a load of $w$ kg. @fig:tpt-spring shows the two facts and the line.

Step 1. Write the facts as points $(w, L)$: $(2, 14)$ and $(5, 20)$.

Step 2. The slope is $\frac{20 - 14}{5 - 2} = \frac{6}{3} = 2$.

Step 3. Find $b$ from one point: $14 = 2 \times 2 + b$, so $b = 10$.

Step 4. The rule is $L = 2w + 10$.

Step 5. Check with the other fact: $2 \times 5 + 10 = 20$.
:::

::: figure fig:tpt-spring {fig=s14-tpt-spring width=0.55}
The length of the spring: 14 cm with 2 kg and 20 cm with 5 kg. The line through the two points crosses the vertical axis at 10, the length with no load. Its slope 2 says that each kilogram stretches the spring by 2 cm.
:::

Now we read the numbers of the rule. The slope 2 has the unit "cm for each kg": each extra kilogram makes the spring 2 cm longer. The $L$-intercept 10 is the length when $w = 0$: the spring with no load is 10 cm long. With 3 kg the spring is $2 \times 3 + 10 = 16$ cm long.

The rule makes sense only for $w \geq 0$, and a real spring bends out of shape under a large load. Section 4 comes back to such limits.

## Celsius and Fahrenheit

Two scales measure temperature. Water freezes at 0 degrees Celsius, which is 32 degrees Fahrenheit. Water boils at 100 degrees Celsius, which is 212 degrees Fahrenheit. The change from one scale to the other is a linear function, so these two facts give the rule.

::: example ex:tpt-temperature (From Celsius to Fahrenheit)
Find the rule $F = mC + b$ for a temperature of $C$ degrees Celsius.

Step 1. The facts are the points $(C, F) = (0, 32)$ and $(100, 212)$.

Step 2. The slope is $\frac{212 - 32}{100 - 0} = \frac{180}{100} = \tfrac{9}{5}$.

Step 3. The first point is on the vertical axis, so $b = 32$.

Step 4. The rule is $F = \tfrac{9}{5}C + 32$.

Step 5. Check: $\tfrac{9}{5} \times 100 + 32 = 180 + 32 = 212$.
:::

The slope $\tfrac{9}{5}$ says that a rise of 5 degrees on the Celsius scale is a rise of 9 degrees on the Fahrenheit scale.

## Facts in a table

Sometimes a story gives more than two facts, in a table. Then we must first ask whether the facts fit one line at all. The test of Chapter 2 answers this: the points are on one line exactly when the slope from the first point to each other point is the same. Here is a bike rental, with the hours of use and the price.

| Hours $x$ | 1 | 3 | 4 | 6 |
|---|---|---|---|---|
| Price $y$ | 9 | 17 | 21 | 29 |

From $(1, 9)$, the slopes to the other three points are $\frac{17 - 9}{3 - 1} = 4$, $\frac{21 - 9}{4 - 1} = 4$ and $\frac{29 - 9}{6 - 1} = 4$. They are all equal, so the four points are on one line. The slope is 4, and $9 = 4 \times 1 + b$ gives $b = 5$. The rule is $y = 4x + 5$: a fixed charge of 5 and 4 for each hour.

::: example ex:tpt-not-line (A non-example)
A tree is 3 m tall after 1 year, 5 m after 2 years and 11 m after 4 years. The slope from $(1, 3)$ to $(2, 5)$ is 2, but the slope from $(1, 3)$ to $(4, 11)$ is $\frac{8}{3}$. The slopes differ, so the three points are not on one line, and no linear rule fits all three facts. If we used only the first two facts, we would get the rule $y = 2x + 1$, and it would give $2 \times 4 + 1 = 9$ m after 4 years, not 11 m. Two facts fix a linear rule, but they cannot tell us whether the story is linear.
:::

::: pitfall pit:tpt-first-value (The first value is not the start value)
Lan reads the bike table and says: "The fixed charge is 9, because the first price is 9." But 9 is the price for 1 hour, not for 0 hours. The fixed charge is the $y$-intercept, the value at $x = 0$, and here it is 5. The first column of a table is often not the column for 0. Find $b$ from the equation, or go back one step of the table: one hour less is 4 less.
:::

::: check chk:tpt-stories
1. A plumber charges 70 for a job of 2 hours and 130 for a job of 5 hours. Find the rule of the charge, and say what the slope and the intercept mean.
2. A candle is 16 cm tall after 2 hours and 10 cm tall after 5 hours. Find the rule of its height, and find its height when it was lit.
3. Are the points of this table on one line? $x$: 2, 4, 7; $y$: 1, 6, 13.
4. The formulas $y = 3(x - 2) + 5$ and $y = 3x - 1$ agree at $x = 0$ and at $x = 1$. What can you say without expanding the first one?
:::
