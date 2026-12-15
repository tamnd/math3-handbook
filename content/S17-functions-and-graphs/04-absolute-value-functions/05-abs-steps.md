---
title: "Step functions and the floor function"
---

The taxi of @ex:dom-fare charges 10 at the start and 2 for each started kilometre. A ride of 3.2 km counts as 4 kilometres. The rule "round up to the next whole number" is a function in pieces with infinitely many pieces. In this section we give it a name and a formula, together with its partner, the rule "round down".

## The floor of a number

::: definition def:abs-floor (Floor)
The floor of a real number $x$ is the greatest integer that is less than or equal to $x$. We write it $\lfloor x \rfloor$.
:::

The function $x \mapsto \lfloor x \rfloor$ with the domain $\mathbb{R}$ is the **floor function**. For example, $\lfloor 3.7 \rfloor = 3$, $\lfloor 5 \rfloor = 5$, $\lfloor \pi \rfloor = 3$ and $\lfloor -3.7 \rfloor = -4$. The last value needs care. The integers at most $-3.7$ are $-4$, $-5$, $-6$ and so on, and the greatest of them is $-4$. The floor rounds down, toward the left on the number line, and not toward 0.

Every real number has a floor: there are integers at most $x$, and among them there is a greatest one. We use this fact without proof here. N1, Chapter 1 proves it from the axioms of the real numbers.

::: proposition prop:abs-floor-char (The floor by inequalities)
Let $x$ be a real number and $n$ an integer.

1. $\lfloor x \rfloor = n$ exactly when $n \le x < n + 1$.
2. $x - 1 < \lfloor x \rfloor \le x$.
3. For each integer $k$, $k \le x$ exactly when $k \le \lfloor x \rfloor$.
:::

::: proof
1. Let $\lfloor x \rfloor = n$. Then $n \le x$ by the definition. The integer $n + 1$ is greater than $n$, so it is not at most $x$, and $x < n + 1$. Conversely, let $n \le x < n + 1$. Then $n$ is an integer at most $x$. Every integer $m$ with $m \le x$ has $m < n + 1$, so $m \le n$, since there is no integer strictly between $n$ and $n + 1$. So $n$ is the greatest, and $\lfloor x \rfloor = n$.
2. Part 1 with $n = \lfloor x \rfloor$ gives $\lfloor x \rfloor \le x < \lfloor x \rfloor + 1$. The right inequality gives $x - 1 < \lfloor x \rfloor$.
3. If $k \le x$, then $k$ is one of the integers at most $x$, so $k \le \lfloor x \rfloor$. If $k \le \lfloor x \rfloor$, then $k \le x$ by part 2.
:::

Part 1 turns equations with the floor into inequalities without it, and part 3 counts integers.

::: example ex:abs-floor-solve (An equation with the floor)
Solve $\lfloor 2x - 1 \rfloor = 3$.

By @prop:abs-floor-char, the equation holds exactly when $3 \le 2x - 1 < 4$, that is, $4 \le 2x < 5$, or $2 \le x < 2.5$. So the solution set is the interval $[2, 2.5)$. Check: $x = 2.4$ gives $\lfloor 3.8 \rfloor = 3$, and $x = 2.5$ gives $\lfloor 4 \rfloor = 4$.
:::

::: example ex:abs-floor-count (Count multiples)
How many of the numbers $1, 2, \dots, 100$ are multiples of 7?

The multiples are $7k$ with an integer $k \ge 1$ and $7k \le 100$, that is, $k \le \frac{100}{7}$. By part 3 of @prop:abs-floor-char, this means $k \le \left\lfloor \frac{100}{7} \right\rfloor = 14$, since $\frac{100}{7} = 14.28\dots$ So $k = 1, 2, \dots, 14$, and there are 14 multiples. In general, $1, 2, \dots, N$ contain exactly $\left\lfloor \frac Nd \right\rfloor$ multiples of $d$.
:::

## Integers move out of the floor

::: proposition prop:abs-floor-shift (Adding an integer)
For every real number $x$ and every integer $m$, $\lfloor x + m \rfloor = \lfloor x \rfloor + m$.
:::

::: proof
Let $n = \lfloor x \rfloor$. By @prop:abs-floor-char, $n \le x < n + 1$. Adding $m$ gives $n + m \le x + m < (n + m) + 1$. The number $n + m$ is an integer, so @prop:abs-floor-char gives $\lfloor x + m \rfloor = n + m$.
:::

::: pitfall pit:abs-floor-sum (The floor of a sum)
Only integers move out of the floor. In general $\lfloor x + y \rfloor \ne \lfloor x \rfloor + \lfloor y \rfloor$: for $x = y = 0.5$, the left side is $\lfloor 1 \rfloor = 1$ and the right side is $0 + 0 = 0$. In the same way, $\lfloor -x \rfloor \ne -\lfloor x \rfloor$ in general: $\lfloor -3.7 \rfloor = -4$, but $-\lfloor 3.7 \rfloor = -3$.
:::

## Step functions

The graph of the floor function is a staircase, as in @fig:abs-floor. On each interval $[n, n + 1)$ the value is the constant $n$. At each integer the graph jumps up by 1. The filled dot is at the left end of each step, and the open dot at the right end.

::: figure fig:abs-floor {fig=s17-abs-floor width=0.7}
The graph of $y = \lfloor x \rfloor$ for $-3 \le x < 3$. Each step contains its left end (filled dot) and not its right end (open dot).
:::

::: definition def:abs-step (Step function)
A function is a step function when its domain is split into intervals that do not overlap, and the function is constant on each interval.
:::

Graphs of **step functions** are made of horizontal pieces. The floor function is one of them, and so is the phone plan of the last section on $0 \le m \le 100$. The taxi fare needs "round up". The ceiling $\lceil x \rceil$ of $x$ is the least integer that is greater than or equal to $x$. So $\lceil 3.2 \rceil = 4$, $\lceil 3 \rceil = 3$ and $\lceil -3.2 \rceil = -3$. In @exr:abs-ceiling you prove $\lceil x \rceil = -\lfloor -x \rfloor$.

::: example ex:abs-fare-formula (The taxi fare in one formula)
The fare for a ride of $d$ km, with $d > 0$, is $F(d) = 10 + 2\lceil d \rceil$. For $d = 3$ this gives $10 + 6 = 16$, and for $d = 3.2$ it gives $10 + 8 = 18$, as in @ex:dom-fare. On each interval such as $3 < d \le 4$ the fare is constant, so $F$ is a step function. Its graph is panel (b) of @fig:abs-opening. Here the filled dots sit at the right ends of the steps.
:::

## The fractional part

The difference $x - \lfloor x \rfloor$ is the fractional part of $x$. By part 2 of @prop:abs-floor-char it lies in $[0, 1)$. For $x = 3.7$ it is 0.7, and for $x = -3.7$ it is $-3.7 - (-4) = 0.3$. By @prop:abs-floor-shift, $(x + 1) - \lfloor x + 1 \rfloor = x - \lfloor x \rfloor$. So the fractional part repeats after each step of 1, and its graph is a row of equal teeth, as in @fig:abs-frac.

::: figure fig:abs-frac {fig=s17-abs-frac width=0.7}
The graph of the fractional part $y = x - \lfloor x \rfloor$ for $-2 \le x < 3$. Each tooth rises from a filled dot at height 0 to an open dot at height 1.
:::

The floor also rounds to the nearest integer. The number $\left\lfloor x + \frac12 \right\rfloor$ is the integer nearest to $x$, where halves round up. For $x = 2.3$ it is $\lfloor 2.8 \rfloor = 2$, and for $x = 2.6$ it is $\lfloor 3.1 \rfloor = 3$.

::: check chk:abs-steps
1. Find $\lfloor 7.99 \rfloor$, $\lfloor -0.2 \rfloor$, $\lfloor -6 \rfloor$, $\lceil 7.01 \rceil$ and $\lceil -0.2 \rceil$.
2. Solve $\lfloor x \rfloor = -2$ and $\lfloor 3x \rfloor = 4$.
3. How many multiples of 6 lie among $1, 2, \dots, 250$?
4. Find the fractional parts of 5.25, $-5.25$ and $\frac{17}{3}$.
:::
