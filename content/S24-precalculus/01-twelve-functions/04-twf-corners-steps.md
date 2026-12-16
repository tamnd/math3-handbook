---
title: "Corners and steps"
---

Two of the twelve functions are given by different rules on different parts of the number line: the absolute value and the floor. Their graphs have a corner and jumps, and both are useful in models.

## The absolute value

The absolute value of S17 is given in two pieces:
$$ |x| = \begin{cases} x & \text{if } x \ge 0, \\ -x & \text{if } x < 0. \end{cases} $$
It is the distance from $x$ to 0 on the number line. Its graph, on the left of @fig:twf-abs-floor, is made of two half-lines: the line $y = -x$ on the left of the $y$-axis and the line $y = x$ on the right. They meet at the origin in a corner. The function is defined for every real number, its range is the set of $y \ge 0$, and its only zero is $x = 0$. It decreases for $x \le 0$ and increases for $x \ge 0$.

::: figure fig:twf-abs-floor {fig=s24-twf-abs-floor width=0.95}
On the left, the graph of $y = |x|$, with its corner at the origin. On the right, the graph of $y = \lfloor x \rfloor$. Each step contains its left end (filled dot) and not its right end (open dot).
:::

::: proposition prop:twf-abs-root (The absolute value as a root)
For every real number $x$, $|x| = \sqrt{x^2}$, and $|-x| = |x|$. So the absolute value is even.
:::

::: proof
The number $\sqrt{x^2}$ is the number $y \ge 0$ with $y^2 = x^2$. The number $|x|$ is $\ge 0$, and $|x|^2 = x^2$, since $|x|$ is $x$ or $-x$. So $|x| = \sqrt{x^2}$. Then $|-x| = \sqrt{(-x)^2} = \sqrt{x^2} = |x|$.
:::

The parabola $y = x^2$ is round at its vertex, but the graph of $|x|$ has a sharp corner. Chapter 9 measures the steepness of a graph with slopes. At the corner of $|x|$ the slope jumps from $-1$ to 1, and the graph has no slope at the corner point.

## The floor function

The floor of a real number $x$ is the largest whole number that is less than or equal to $x$. It is written $\lfloor x \rfloor$. For example, $\lfloor 2.7 \rfloor = 2$, $\lfloor 2 \rfloor = 2$ and $\lfloor -2.3 \rfloor = -3$. On the number line, $\lfloor x \rfloor$ is the nearest whole number on the left of $x$, or $x$ itself when $x$ is whole.

The graph of $\lfloor x \rfloor$, on the right of @fig:twf-abs-floor, is a staircase. On the interval $n \le x < n + 1$ the function has the constant value $n$. At each whole number the value jumps up by 1. The filled dot at the left end of each step shows that $\lfloor n \rfloor = n$, and the open dot at the right end shows that the step does not contain the point $(n + 1, n)$.

::: proposition prop:twf-floor (Between $x - 1$ and $x$)
For every real number $x$,
$$ x - 1 < \lfloor x \rfloor \le x. $$
:::

::: proof
Let $n = \lfloor x \rfloor$. By the definition, $n \le x$. The number $n + 1$ is a whole number larger than $n$, so it is not $\le x$, since $n$ is the largest such number. So $n + 1 > x$, that is, $n > x - 1$.
:::

So the staircase lies between the lines $y = x - 1$ and $y = x$. The floor function is defined for every real number. Its range is the set of all whole numbers. Its zeros are the numbers $x$ with $0 \le x < 1$: a whole interval of zeros. It never decreases: if $a < b$, then $\lfloor a \rfloor \le \lfloor b \rfloor$. But it does not increase in the strict sense, since it is constant on each step.

::: pitfall pit:twf-floor-negative (The floor of a negative number)
The floor is not "the number with the decimals cut off". For $2.7$ the two agree: both give 2. For $-2.3$, cutting off the decimals gives $-2$, but $-2 > -2.3$, so $-2$ is not on the left of $-2.3$. The floor is $\lfloor -2.3 \rfloor = -3$. In the same way, $\lfloor -0.5 \rfloor = -1$ while $\lfloor 0.5 \rfloor = 0$. So the floor function is neither even nor odd.
:::

## Rounding

To round a number to the nearest whole number, we take the whole number closest to it, and we round up when the number lies halfway. With the floor function this is one formula:
$$ r(x) = \left\lfloor x + \tfrac{1}{2} \right\rfloor. $$

::: example ex:twf-round (Rounding with the floor)
$r(1.3) = \lfloor 1.8 \rfloor = 1$, $r(1.7) = \lfloor 2.2 \rfloor = 2$, and $r(2.5) = \lfloor 3 \rfloor = 3$. By @prop:twf-floor, $x + \frac{1}{2} - 1 < r(x) \le x + \frac{1}{2}$, so $|r(x) - x| \le \frac{1}{2}$: rounding moves a number by at most one half. @fig:twf-round shows the graph of $r$. It is the floor staircase moved to the left by $\frac{1}{2}$.
:::

::: figure fig:twf-round {fig=s24-twf-round width=0.55}
The graph of $r(x) = \lfloor x + \frac{1}{2} \rfloor$, rounding to the nearest whole number. Each step runs from $n - \frac{1}{2}$ to $n + \frac{1}{2}$, and stays within $\frac{1}{2}$ of the dashed line $y = x$.
:::

## Prices by weight

Many prices go up in steps. A postal service may charge by each 20 g that a letter weighs, where each started block of 20 g counts in full. A parking garage may charge for each started hour.

::: example ex:twf-postage (A letter by weight)
A letter costs 1.20 euros for each started block of 20 g. A letter of 45 g starts three blocks: 0 to 20, 20 to 40 and 40 to 60. So it costs $3 \times 1.20 = 3.60$ euros. For a weight $w$ in grams that is not a multiple of 20, the number of started blocks is $\left\lfloor \frac{w}{20} \right\rfloor + 1$, and the price is
$$ P(w) = 1.20 \left( \left\lfloor \tfrac{w}{20} \right\rfloor + 1 \right). $$
For $w = 45$ this gives $1.20 \times (2 + 1) = 3.60$. A letter of exactly 40 g starts two blocks, but the formula gives three: a multiple of 20 needs its own rule. @exr:twf-ceiling gives a single formula for all weights.
:::

::: check chk:twf-corners-steps
1. Compute $\lfloor 3.99 \rfloor$, $\lfloor -3.99 \rfloor$, $\lfloor \pi \rfloor$ and $\lfloor -\pi \rfloor$.
2. Solve $\lfloor x \rfloor = -2$, and draw the solution on a number line.
3. Solve $|x - 1| = 3$.
4. In @ex:twf-postage, what does a letter of 59 g cost, and what does a letter of 61 g cost?
:::
