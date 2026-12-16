---
title: "Tables and their differences"
---

Data often come as a table: speeds and stopping distances, times and temperatures, years and populations. Before we choose a function, we look at how the values change from row to row. In S20 the differences of a sequence told us whether its formula was linear or quadratic. Here the same test reads a model from a table of data.

## Tables with equal steps

A table lists values $x_1, x_2, \dots, x_n$ of a variable and the measured values $y_1, y_2, \dots, y_n$. We say that the table has *equal steps* if $x_{i+1} - x_i = h$ for every $i$, with the same step $h > 0$. Then $x_i = x_1 + (i - 1)h$, and the values $y_1, y_2, \dots$ form a sequence.

::: definition def:fit-differences (Differences of a table)
Let a table have equal steps. Its *first differences* are the numbers $y_{i+1} - y_i$, and its *second differences* are the differences of the first differences. In the same way, the $k$-th differences are the differences of the $(k-1)$-th differences.
:::

These are the [[difference-sequence|differences]] and the [[second-differences|second differences]] of S20, applied to the column of $y$. A table with $n$ rows has $n - 1$ first differences and $n - 2$ second differences.

## Constant first differences

::: proposition prop:fit-linear (Lines from tables)
Let a table have equal steps $h$. Its points $(x_i, y_i)$ lie on a line $y = mx + c$ exactly when all its first differences are the same number $d$. Then the slope is $m = \frac{d}{h}$.
:::

::: proof
If $y_i = mx_i + c$ for every $i$, then $y_{i+1} - y_i = m(x_i + h) + c - (mx_i + c) = mh$ for every $i$. So all the first differences are $d = mh$.

Conversely, let all the first differences be $d$. By @prop:npt-linear of S20, $y_i = y_1 + (i - 1)d$. Since $i - 1 = \frac{x_i - x_1}{h}$, this says
$$ y_i = y_1 + \frac{d}{h}\,(x_i - x_1), $$
so every point lies on the line through $(x_1, y_1)$ with the slope $\frac{d}{h}$.
:::

## Constant second differences

::: theorem thm:fit-quadratic (Parabolas from tables)
Let a table have equal steps $h$. Its points lie on the graph of a quadratic function $y = ax^2 + bx + c$ with $a \ne 0$ exactly when all its second differences are the same number $s \ne 0$. Then $a = \frac{s}{2h^2}$.
:::

::: proof
Let $y_i = ax_i^2 + bx_i + c$. Then
$$ y_{i+1} - y_i = a(x_i + h)^2 + b(x_i + h) - ax_i^2 - bx_i = 2ah\,x_i + ah^2 + bh. $$
The first differences are the values of the linear function $2ah\,x + ah^2 + bh$ at the points $x_i$, which have equal steps $h$. By @prop:fit-linear they have constant differences $2ah \cdot h = 2ah^2$. So all the second differences are $s = 2ah^2$, and $s \ne 0$.

Conversely, let all the second differences be $s$. By @thm:npt-second of S20 there are numbers $q$ and $r$ with $y_i = \frac{s}{2}i^2 + qi + r$ for every $i$. Put $i = \frac{x_i - x_1}{h} + 1$. Then $y_i$ is a quadratic expression in $x_i$, and its coefficient of $x_i^2$ is $\frac{s}{2} \cdot \frac{1}{h^2} = \frac{s}{2h^2}$.
:::

The proof of S20 is also a method. Find $a = \frac{s}{2h^2}$, take $ax_i^2$ away from each $y_i$, and find the line through what is left.

::: example ex:fit-stopping (Stopping distances)
A driving school prints the stopping distance $d$, in metres, of a car at the speed $v$, in kilometres per hour.

| $v$ | 20 | 40 | 60 | 80 | 100 | 120 |
|---|---|---|---|---|---|---|
| $d$ | 8 | 20 | 36 | 56 | 80 | 108 |

The first differences are 12, 16, 20, 24 and 28, and the second differences are all 4. The step is $h = 20$, so $a = \frac{4}{2 \cdot 400} = 0.005$. Taking $0.005v^2$ away from the distances leaves $6, 12, 18, 24, 30, 36$. These are $0.3v$. So
$$ d = 0.3v + 0.005v^2. $$
The two terms have a meaning. In one second a car at $v$ km/h moves $\frac{v}{3.6}$ metres, so $0.3v$ metres is the distance covered in about 1.1 seconds, while the driver reacts. The term $0.005v^2$ is the braking distance. It grows four times when the speed doubles.
:::

@fig:fit-stopping shows the table both ways. The distances lie on a parabola, and their first differences, drawn at the middle of each step, lie on a line.

::: figure fig:fit-stopping {fig=s24-fit-stopping width=0.9}
(a) The stopping distances of @ex:fit-stopping on the parabola $d = 0.3v + 0.005v^2$. (b) The first differences, drawn at the middle of each step, lie on a line that rises by 4 in each step of 20.
:::

## Higher differences

The same idea works for every polynomial. The third differences of a cubic are constant, and in general the $k$-th differences of a polynomial of degree $k$ are constant.

::: proposition prop:fit-degree (Differences of a polynomial)
Let $p(x) = ax^k + \dots$ be a polynomial of degree $k \ge 1$ with the leading coefficient $a$, and let a table have equal steps $h$ and $y_i = p(x_i)$. Then all the $k$-th differences of the table are $k!\,a\,h^k$.
:::

::: proof
We use [[mathematical-induction|induction]] on $k$. For $k = 1$, @prop:fit-linear gives the differences $ah$. Let $k \ge 2$. By the [[binomial-theorem-school|binomial theorem]], $(x + h)^k = x^k + kh\,x^{k-1} + \dots$, where the dots stand for lower powers of $x$. So $q(x) = p(x + h) - p(x)$ is a polynomial of degree $k - 1$ with the leading coefficient $kah$. The first differences of the table are the values $q(x_i)$. By the assumption of the induction, the $(k-1)$-th differences of these are $(k - 1)!\,(kah)\,h^{k-1} = k!\,a\,h^k$. These are the $k$-th differences of the table.
:::

For $k = 2$ the proposition gives $2ah^2$, as in @thm:fit-quadratic.

## When the differences do not settle

Some tables never give constant differences. Savings of 1000 euros at 10 per cent a year give 1000, 1100, 1210, 1331, with the differences 100, 110, 121 and then 10, 11. Each row is a tenth of the row above, so no row is constant. @sec:fit-ratios shows what to do instead.

::: pitfall pit:fit-equal-steps (Differences need equal steps)
The table with $x = 0, 1, 2, 4, 8$ and $y = 1, 3, 5, 9, 17$ has the first differences $2, 2, 4, 8$. They are not constant, yet every point lies on the line $y = 2x + 1$. The steps of $x$ are $1, 1, 2, 4$. When the steps differ, compare the slopes $\frac{y_{i+1} - y_i}{x_{i+1} - x_i}$ instead. Here they are all 2.
:::

::: pitfall pit:fit-noise (Measured differences wobble)
Measured values carry small errors. If each value is off by at most $e$, a first difference is off by at most $2e$, and a second difference by at most $4e$. Look for differences that are nearly constant, within the size of the errors.
:::

::: check chk:fit-differences
1. The table has $x = 0, 1, 2, 3, 4$ and $y = 5, 8, 11, 14, 17$. Find a model.
2. The table has $x = 0, 2, 4, 6, 8$ and $y = 1, 9, 33, 73, 129$. Find a model.
3. What are the third differences of $y = x^3$ at $x = 0, 2, 4, 6, 8$?
4. Why do the differences of $1, 2, 4, 8, 16, \dots$ never become constant, however often we take them?
:::
