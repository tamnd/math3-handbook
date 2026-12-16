---
title: "Average rates and secant lines"
---

A stone falls from a high bridge. After $t$ seconds it has fallen about $d(t) = 5t^2$ metres, as long as it has not hit the water. The table gives the distance at a few times.

| $t$ (s) | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $d(t)$ (m) | 0 | 5 | 20 | 45 | 80 |

From $t = 1$ to $t = 3$ the stone falls $45 - 5 = 40$ metres in 2 seconds, so its average speed is $\frac{40}{2} = 20$ metres per second. From $t = 1$ to $t = 2$ it falls 15 metres in 1 second, and from $t = 2$ to $t = 3$ it falls 25 metres. The stone speeds up, and each average speed belongs to an interval of time, not to a moment.

## The average rate of change

The average speed is a change of distance divided by a change of time. The same quotient makes sense for every function.

::: definition def:sec-average (Average rate of change)
Let $f$ be a function defined on an interval that contains $a$ and $a + h$, with $h \ne 0$. The **average rate of change** of $f$ between $a$ and $a + h$ is
$$ \frac{f(a + h) - f(a)}{h}. $$
:::

The number $h$ is the step. It can be negative: then $a + h$ lies to the left of $a$, and the interval is $[a + h, a]$. If we write $b = a + h$, the quotient is $\frac{f(b) - f(a)}{b - a}$. Swapping $a$ and $b$ changes the sign of the top and of the bottom, so the quotient stays the same. The average rate of change belongs to the interval and not to the order of its ends.

The units of an average rate are the units of $f$ divided by the units of $x$. For the falling stone they are metres per second. For the volume of water in a bath against time they are litres per minute. For the cost of a taxi ride against distance they are euros per kilometre.

## The secant line

Draw the graph of $f$, and mark the points $P = (a, f(a))$ and $Q = (a + h, f(a + h))$. In S16 a secant of a circle was a line that meets the circle at two points. In the same way, we call the line $PQ$ a secant line of the graph.

::: proposition prop:sec-secant (The secant line)
The secant line through $P = (a, f(a))$ and $Q = (a + h, f(a + h))$ has the slope
$$ m = \frac{f(a + h) - f(a)}{h}, $$
the average rate of change of $f$ between $a$ and $a + h$. Its equation is $y = f(a) + m(x - a)$.
:::

::: proof
The points $P$ and $Q$ have different $x$-coordinates, since $h \ne 0$. By S14 the slope of the line through them is the rise divided by the run, $\frac{f(a + h) - f(a)}{(a + h) - a}$, and the denominator is $h$. The line through $P$ with the slope $m$ has the [[point-slope-form|point-slope form]] $y - f(a) = m(x - a)$.
:::

So the average rate of change and the **slope of a secant line** are one number, read in two ways: as a rate in the table, and as a steepness in the picture (@fig:sec-secant).

::: figure fig:sec-secant {fig=s24-sec-secant width=0.7}
The graph of $y = x^2$ and the secant line through $P = (1, 1)$ and $Q = (2, 4)$. The run is $h = 1$ and the rise is $f(2) - f(1) = 3$, so the secant has the slope 3.
:::

::: example ex:sec-square (Secant slopes of the square)
Let $f(x) = x^2$ and $a = 1$. For $h \ne 0$,
$$ \frac{(1 + h)^2 - 1}{h} = \frac{2h + h^2}{h} = 2 + h. $$
The secant from $(1, 1)$ to $(2, 4)$ has $h = 1$ and the slope 3. The secant to $(1.5, 2.25)$ has the slope $2.5$, and the secant to $(0, 0)$ has $h = -1$ and the slope 1. The formula $2 + h$ gives all of them at once.
:::

The division by $h$ is allowed because $h \ne 0$. After the division, the formula $2 + h$ makes sense for $h = 0$ too. We use this in @sec:sec-shrinking.

For a line, all the secants are the line itself, so all average rates of change are equal. The converse holds too.

::: proposition prop:sec-linear (Constant average rate means a line)
A function $f$ defined on all real numbers has the same average rate of change $m$ over every interval exactly when $f(x) = mx + c$ for a number $c$.
:::

::: proof
If $f(x) = mx + c$, then $\frac{f(a + h) - f(a)}{h} = \frac{m(a + h) + c - ma - c}{h} = \frac{mh}{h} = m$. Conversely, suppose that every average rate is $m$. Take $a = 0$ and any $x \ne 0$ as the step. Then $\frac{f(x) - f(0)}{x} = m$, so $f(x) = mx + f(0)$. This holds for $x = 0$ too, so $f(x) = mx + c$ with $c = f(0)$.
:::

## Rates in context

For the falling stone, the average speed between $1$ and $1 + h$ seconds is
$$ \frac{5(1 + h)^2 - 5}{h} = 5(2 + h) = 10 + 5h $$
metres per second, by @ex:sec-square. For $h = 2$ it is 20, for $h = 1$ it is 15, and for $h = 0.5$ it is $12.5$. @fig:sec-speed shows two of these secants on the graph of distance against time. The steeper the secant, the faster the stone falls on that interval.

::: figure fig:sec-speed {fig=s24-sec-speed width=0.75}
The distance $d = 5t^2$ fallen by a stone, against the time $t$. The secant from $t = 1$ to $t = 3$ has the slope 20, and the secant from $t = 1$ to $t = 2$ has the slope 15: the average speeds in metres per second.
:::

::: example ex:sec-population (A growing population)
A culture of bacteria has 1000 cells at the start and doubles every hour, so after $t$ hours it has $P(t) = 1000 \cdot 2^t$ cells. Over the first hour, the average rate of change is $\frac{2000 - 1000}{1} = 1000$ cells per hour. Over the second hour it is 2000 cells per hour, and over the third 4000. Over the first three hours together it is $\frac{8000 - 1000}{3} \approx 2333$ cells per hour. The rate itself doubles every hour, like the population. @sec:sec-slope-function explains this.
:::

::: pitfall pit:sec-average-of-rates (The average rate is not the average of the rates)
A cyclist rides 30 km to a town at 15 km/h and back at 10 km/h. The average speed is not $\frac{15 + 10}{2} = 12.5$ km/h. The ride out takes 2 hours and the ride back 3, so the average speed is $\frac{60}{5} = 12$ km/h. Divide the total change by the total time. The rule "average the rates" works only when the intervals of time have equal lengths.
:::

::: check chk:sec-average-rate
1. Find the average rate of change of $f(x) = x^3$ between 1 and 3, and between $-1$ and 1.
2. Find the equation of the secant line of $y = \frac{1}{x}$ through the points with $x = 1$ and $x = 4$.
3. A town had 24 000 people in 2005 and 30 000 in 2020. Find the average rate of change of its population, with units.
4. Show that the average rate of change of $f(x) = x^2$ between $a$ and $a + h$ is $2a + h$.
:::
