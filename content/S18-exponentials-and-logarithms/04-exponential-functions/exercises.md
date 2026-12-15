---
title: Exercises
---

::: exercise exr:expf-which {level=1}
Which of these functions are exponential functions? Give the base of each one.

(a) $y = 7^x$ (b) $y = x^7$ (c) $y = \left(\frac{1}{3}\right)^x$ (d) $y = 2^{-x}$ (e) $y = \pi^x$ (f) $y = (-3)^x$ (g) $y = 1^x$
:::

::: exercise exr:expf-values {level=1}
Let $f(x) = 4^x$. Compute $f(-2)$, $f\left(-\frac{1}{2}\right)$, $f(0)$, $f\left(\frac{1}{2}\right)$ and $f\left(\frac{3}{2}\right)$. Then give the same values for $g(x) = \left(\frac{1}{4}\right)^x$ with no new work.
:::

::: exercise exr:expf-moves {level=1}
Give the asymptote, the range and the $y$-intercept of each graph.

(a) $y = 2^x + 3$ (b) $y = 5 - 3^x$ (c) $y = -2^{x + 1}$ (d) $y = \left(\frac{1}{2}\right)^x - 4$
:::

::: exercise exr:expf-through {level=1}
Find the curve $y = a \cdot b^x$ through the two points.

(a) $(0, 3)$ and $(2, 12)$ (b) $(1, 10)$ and $(3, 2.5)$ (c) $(-1, \frac{1}{2})$ and $(2, 32)$
:::

::: exercise exr:expf-percent {level=1}
Write an exponential model, and give its value after 5 years.

(a) A price of 400 rises by 4 % a year. (b) A lake with an area of 50 $\text{km}^2$ shrinks by 6 % a year.
:::

::: exercise exr:expf-tables {level=1}
Decide whether each table fits a linear or an exponential model, and give the model.

| $t$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $P$ | 80 | 60 | 45 | 33.75 | 25.3125 |
| $R$ | 80 | 65 | 50 | 35 | 20 |
:::

::: exercise exr:expf-shift {level=2}
(a) Write $8 \cdot 2^x$ in the form $2^{x + h}$. (b) Write $3^{x - 2}$ in the form $a \cdot 3^x$. (c) Show that the graph of $y = 4 \cdot 2^x$ is the graph of $y = 2^x$ moved 2 units to the left.
:::

::: exercise exr:expf-stretch {level=2}
(a) Show that the graph of $y = 9^x$ is the graph of $y = 3^x$ squeezed sideways by the factor 2. (b) Which horizontal stretch turns the graph of $y = 2^x$ into the graph of $y = 8^x$? (c) Which turns it into the graph of $y = \sqrt{2}^{\,x}$?
:::

::: exercise exr:expf-gap {level=2}
(a) Use @prop:expf-left to find a whole number $n$ with $2^x < 0.001$ for every $x \le -n$. Then find the smallest whole number $n$ that works. (b) Use @prop:expf-left with the base $\frac{10}{9}$ to find a whole number $n$ with $0.9^x < 0.01$ for every $x \ge n$. A calculator gives the smallest such $n$; find it.
:::

::: exercise exr:expf-halving {level=2}
Use the halving of @thm:expf-range to catch the solution of $2^x = 10$ in an interval of width $\frac{1}{8}$. Start with $[3, 4]$, and use a calculator for the powers.
:::

::: exercise exr:expf-colony {level=2}
A colony has 1200 cells after 3 hours and 4800 cells after 5 hours. Find an exponential model, the initial count, and the time when the colony has 19 200 cells.
:::

::: exercise exr:expf-cube {level=2}
Prove with a ladder that $2^n > n^3$ for every whole number $n \ge 10$.
:::

::: exercise exr:expf-paper {level=2}
A sheet of paper is 0.1 mm thick. After $x$ folds it is $0.1 \cdot 2^x$ mm thick. After how many folds is it thicker than 1 m? Thicker than 100 km? Real paper cannot be folded more than about 7 or 8 times. Which part of the model fails?
:::

::: exercise exr:expf-world {level=2}
The world had about 2.5 billion people in 1950 and about 5 billion in 1987. Find the exponential model through these two data, with $t$ in years after 1950. What does it predict for 2022? The true number in 2022 was about 8 billion. What does this say about the model?
:::

::: exercise exr:expf-three {level=3}
Let $x_1$, $x_2 = x_1 + d$ and $x_3 = x_1 + 2d$ be equally spaced, with $d \ne 0$, and let $y_1$, $y_2$, $y_3$ be positive. Prove that a curve $y = a \cdot b^x$ passes through the three points $(x_i, y_i)$ exactly when $y_2^2 = y_1 y_3$.
:::

::: exercise exr:expf-near-four {level=3}
Prove that $2^x > x^2$ for every $x$ with $4.75 \le x \le 5$, with no calculator. Use $2^{4.75} = 16 \cdot 2^{3/4}$.
:::

::: exercise exr:expf-slow {level=3}
Find a whole number $N$ such that $1.5^n > n^2$ for every whole number $n \ge N$, and prove it with a ladder.
:::

## Talk about it

1. Ben says: "The graph of $2^x$ must touch the $x$-axis somewhere far to the left, because it gets so close." How would you convince him that it does not?
2. A newspaper writes that the prices of houses "grow exponentially". What data would you need to check this claim? What would a linear growth look like in the same data?
3. Project. Pour hot water into a cup, and measure its temperature every 2 minutes for 30 minutes. Subtract the temperature of the room from each value. Do the differences fit an exponential model? Find its decay factor for 2 minutes.
