---
title: Exercises
---

::: exercise exr:fit-which-table {level=1}
Each table has $x = 0, 1, 2, 3, 4$. Decide whether it is linear, quadratic or exponential, and find its formula: (a) $7, 10, 13, 16, 19$; (b) $2, 6, 18, 54, 162$; (c) $5, 4, 7, 14, 25$; (d) $64, 48, 36, 27, 20.25$.
:::

::: exercise exr:fit-quadratic-table {level=1}
Find a model for the table with $x = 10, 20, 30, 40, 50$ and $y = 26, 84, 182, 320, 498$.
:::

::: exercise exr:fit-ball {level=1}
A ball is thrown upwards. Its height in metres every half second, from $t = 0$ to $t = 2$, is $1.5$, $6.275$, $8.6$, $8.475$ and $5.9$. Find a quadratic model for the height, and use it to find the highest point of the ball.
:::

::: exercise exr:fit-iodine {level=1}
A sample of iodine-131 gives 1000, 841, 707, 595 and 500 counts a minute, measured every 2 days. Show that the counts fall by a constant factor. Find the factor per day and the half-life.
:::

::: exercise exr:fit-semilog-read {level=1}
On a semi-log plot, the points of a data set lie on the line through $(0, 1.2)$ and $(10, 2.0)$. Find the exponential model $y = a\,b^x$, the growth in per cent for each step of 1 in $x$, and the doubling time.
:::

::: exercise exr:fit-power-table {level=2}
A table has $x = 1, 2, 4, 8$ and $y = 5, 14.1, 40, 113$. Show that each doubling of $x$ multiplies $y$ by about the same factor. Find a power model, using @prop:fit-scaling.
:::

::: exercise exr:fit-moons {level=2}
The four large moons of Jupiter have these distances $a$ from Jupiter, in thousands of km, and periods $T$, in days.

| Moon | Io | Europa | Ganymede | Callisto |
|---|---|---|---|---|
| $a$ | 421.7 | 671.0 | 1070.4 | 1882.7 |
| $T$ | 1.769 | 3.551 | 7.155 | 16.689 |

Find the slope of the log-log line through Io and Callisto. Compute $\frac{T^2}{a^3}$ for each moon, and say what Kepler's law predicts.
:::

::: exercise exr:fit-soup {level=2}
A bowl of soup cools from 85 to 60 degrees in 10 minutes, in a room at 20 degrees. Use @prop:fit-newton to find when it reaches 40 degrees.
:::

::: exercise exr:fit-tide {level=2}
In a harbour the water stands $5.2$ m high at high tide, at 3:00, and $1.0$ m high at low tide. The tide has a period of $12.4$ hours. Find a model $h = D + A\cos\left(\frac{2\pi}{P}(t - t_0)\right)$, with $t$ in hours after midnight. Find the height at noon and the time of the next high tide.
:::

::: exercise exr:fit-six-points {level=2}
Fit a line to the points with $x = 1, 2, 3, 4, 5, 6$ and $y = 3.1, 4.8, 7.2, 8.9, 11.1, 12.9$ by the method of two groups. Find the residuals, draw the residual plot, and decide whether a line is a good model.
:::

::: exercise exr:fit-salary {level=2}
Two jobs both start at 30 000 euros a year. In job A the pay rises by 1500 euros each year, and in job B by 4 per cent each year. Write a model for each. In which year does job B first pay more? Explain why it must overtake job A at some point.
:::

::: exercise exr:fit-room {level=3}
A cooling body has the temperatures 80, 50 and 35 degrees at three times with equal steps. Assume @prop:fit-newton, and find the temperature $R$ of the room. Then show that in general three temperatures $T_0$, $T_1$, $T_2$ at equal steps give
$$ R = \frac{T_0 T_2 - T_1^2}{T_0 + T_2 - 2T_1}. $$
:::

::: exercise exr:fit-wrong-plot {level=3}
Plot the points of $y = 2^x$ at $x = 1, 2, 4, 8$ on a log-log plot. Find the slopes of the three pieces between neighbouring points, and show that the points do not lie on a line. Then show that on a semi-log plot the points of $y = x^2$ at $x = 1, 2, 3, 4$ do not lie on a line either.
:::

::: exercise exr:fit-hooke {level=3}
A spring stretches by $y = 2.0$, $4.1$, $5.9$ and $8.1$ cm under the loads $x = 1$, 2, 3 and 4 newtons. Hooke's law says $y = mx$. Show that the sum of the squares of the residuals is
$$ S(m) = \sum y_i^2 - 2m\sum x_iy_i + m^2\sum x_i^2, $$
and that it is smallest at $m = \frac{\sum x_iy_i}{\sum x_i^2}$. Find this $m$ for the spring.
:::

::: exercise exr:fit-converse {level=4}
Let a table have equal steps $h$, and let all its $k$-th differences be the same number $s \ne 0$. Prove that its points lie on a polynomial of degree $k$. This is the converse of @prop:fit-degree.
:::

## Talk about it

1. A newspaper fits an exponential model to six months of sales of a new phone and predicts the sales in five years. What would you ask first?
2. Kepler found his law from six planets, and it still holds for planets found later. The census model fitted eight censuses and failed within 40 years. What makes the difference?
3. Why does the method of least squares add the squares of the residuals, and not the residuals themselves? What would go wrong with the plain sum?

Project: Measure the cooling of a cup of hot water. Record its temperature every two minutes for half an hour, and the temperature of the room. Plot the temperature, then the logarithm of the excess over the room. Fit a line to the second plot, write the model of @prop:fit-newton, and draw its residual plot.
