---
title: Exercises
---

::: exercise exr:abs-evaluate {level=1}
Compute.

(a) $|-7|$ (b) $|3 - 8|$ (c) $|-2| \cdot |5|$ (d) $|2 - \pi|$ (e) $|-3| - |-5|$ (f) $|(-3) - (-5)|$
:::

::: exercise exr:abs-without-bars {level=1}
Write each expression without bars, in two cases: $|x + 3|$ and $|5 - 2x|$.
:::

::: exercise exr:abs-sentences {level=1}
Write each sentence with an absolute value.

(a) The number $x$ is 4 units from 7. (b) The number $x$ is less than 1 unit from $-3$. (c) The number $x$ is at least 2 units from 0.5.
:::

::: exercise exr:abs-corners {level=1}
For each graph give the corner, the direction of opening and the range.

(a) $y = |x + 4|$ (b) $y = -|x - 1| + 3$ (c) $y = 2|x| - 5$ (d) $y = |3x - 6|$
:::

::: exercise exr:abs-basic-solve {level=1}
Solve.

(a) $|x - 5| = 2$ (b) $|x + 2| \le 3$ (c) $|2x| > 6$ (d) $|x - 1| = 0$ (e) $|x| = -1$
:::

::: exercise exr:abs-floor-values {level=1}
Compute $\lfloor 2.5 \rfloor$, $\lfloor -2.5 \rfloor$, $\lfloor -0.01 \rfloor$, $\lfloor \sqrt{10} \rfloor$, $\lceil -1.5 \rceil$ and $\lceil 4 \rceil$.
:::

::: exercise exr:abs-solve-cases {level=2}
Solve by cases, and check each answer.

(a) $|x - 3| = 2x$ (b) $|2x + 1| = x + 5$
:::

::: exercise exr:abs-closer {level=2}
Solve $|x - 2| < |x + 4|$ in two ways: with distances, and by squaring both sides.
:::

::: exercise exr:abs-sum-graph {level=2}
Let $f(x) = |x| + |x - 4|$.

(a) Write $f$ in pieces and draw its graph.

(b) Solve $f(x) = 6$, $f(x) = 4$ and $f(x) = 3$.
:::

::: exercise exr:abs-three-pieces {level=2}
Let
$$f(x) = \begin{cases} x + 3 & \text{if } x < -1, \\ x^2 + 1 & \text{if } -1 \le x \le 1, \\ 4 - 2x & \text{if } x > 1. \end{cases}$$
(a) Find $f(-3)$, $f(-1)$, $f(0)$, $f(1)$ and $f(3)$.

(b) Draw the graph. Do the pieces join?

(c) Find the range of $f$.
:::

::: exercise exr:abs-find-v {level=2}
A graph of the form $y = a|x - h| + k$ has its corner at $(-1, 3)$ and passes through $(1, -1)$. Find $a$, $h$ and $k$, and find the roots.
:::

::: exercise exr:abs-fold-ex {level=2}
Draw the graphs of $y = |x^2 - 2x - 3|$ and $y = x^2 - 2|x| - 3$. Give the roots, and the lowest or highest points that are not on the $x$-axis.
:::

::: exercise exr:abs-floor-eq {level=2}
Solve.

(a) $\left\lfloor \frac x2 \right\rfloor = 3$ (b) $\left\lfloor x + \frac12 \right\rfloor = 4$ (c) $\lfloor x \rfloor^2 = 4$
:::

::: exercise exr:abs-parking {level=2}
A car park charges 3 for each started hour, but never more than 15 for one day. Let $P(t)$ be the charge for $t$ hours, with $0 < t \le 24$.

(a) Find $P(0.5)$, $P(2)$, $P(2.1)$, $P(4.5)$ and $P(10)$.

(b) Write $P(t)$ with the ceiling and $\min$. From which time on does the charge stay at 15?

(c) Draw the graph of $P$ for $0 < t \le 6$.
:::

::: exercise exr:abs-reverse {level=3}
Prove that $\big||a| - |b|\big| \le |a - b|$ for all real numbers $a$ and $b$. Use it to show that the range of $|x| - |x - 2|$ lies in $[-2, 2]$.
:::

::: exercise exr:abs-ceiling {level=3}
The ceiling $\lceil x \rceil$ is the least integer that is greater than or equal to $x$.

(a) Prove that $\lceil x \rceil = -\lfloor -x \rfloor$ for every real $x$.

(b) Prove that $\lceil x \rceil = \lfloor x \rfloor + 1$ when $x$ is not an integer.
:::

::: exercise exr:abs-min-sum {level=3}
Find the smallest value of $S(x) = |x - 1| + |x - 2| + |x - 6|$, and the $x$ where it is reached. Prove your answer in two ways: with pieces, and with the triangle inequality.
:::

::: exercise exr:abs-hermite {level=3}
Prove that $\lfloor x \rfloor + \left\lfloor x + \frac12 \right\rfloor = \lfloor 2x \rfloor$ for every real number $x$.
:::

::: exercise exr:abs-write-abs {level=3}
(a) Let $c(x) = 0$ for $x < 0$, $c(x) = x$ for $0 \le x \le 2$ and $c(x) = 2$ for $x > 2$. Show that $c(x) = \frac{|x| - |x - 2| + 2}{2}$.

(b) The tent function is $T(x) = 1 - |x|$ for $|x| \le 1$ and $T(x) = 0$ for $|x| > 1$. Show that $T(x) = \frac{|x + 1| - 2|x| + |x - 1|}{2}$.
:::

::: exercise exr:abs-gauss {level=4 source=miller2026fn}
The floor function has a long history in number theory. Gauss used the bracket $[x]$ for it in 1808, and Iverson introduced the sign $\lfloor x \rfloor$ and the name floor in 1962. This exercise counts the factors 2 and 5 in $100! = 1 \cdot 2 \cdot 3 \cdots 100$.

(a) Explain why the number of factors 2 in $100!$ is $\left\lfloor \frac{100}{2} \right\rfloor + \left\lfloor \frac{100}{4} \right\rfloor + \left\lfloor \frac{100}{8} \right\rfloor + \dots$, and compute it.

(b) How many zeros does $100!$ have at its end?

(c) Prove that $\left\lfloor \frac{\lfloor x \rfloor}{n} \right\rfloor = \left\lfloor \frac xn \right\rfloor$ for every real $x$ and every positive integer $n$. Use it to explain why $\left\lfloor \frac{\lfloor 100/2 \rfloor}{2} \right\rfloor = \left\lfloor \frac{100}{4} \right\rfloor$.
:::

## Talk about it

1. The absolute value is a distance from 0, and $|a - b|$ is a distance between two numbers. Which other rules of this chapter can you explain with distances on the number line?
2. Why does the graph of $|x|$ have a corner, while the graph of $x^2$ has a round bottom? Compare the values of both functions near $x = 0$.
3. In a solution by cases, a case can give a number that is not a solution. Why does this happen, and how can a graph warn you?
4. Find rules from daily life that are functions in pieces or step functions: prices, taxes, marks or postage. Which of them have jumps, and where?
