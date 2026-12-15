---
title: "Up, down, or neither"
---

The terms of a sequence can go up at each step, go down at each step, or do both. They can also come closer and closer to one number. In this section we give names to these kinds of behaviour, and we learn to prove them.

## Increasing and decreasing sequences

::: definition def:npt-monotone (Increasing and decreasing)
A sequence $(a_n)$ is an **increasing sequence** when $a_{n+1} > a_n$ for every $n$. It is a **decreasing sequence** when $a_{n+1} < a_n$ for every $n$.
:::

@fig:npt-kinds shows four sequences. The squares divided by 8 increase, and $\frac8n$ decreases. The sequence $2(-1)^n$ jumps between $-2$ and 2, so it is neither. The last sequence goes up and down, so it is neither increasing nor decreasing, but its terms come closer and closer to 2.

::: figure fig:npt-kinds {fig=s20-npt-kinds width=1}
Four sequences for $n = 1, \dots, 8$. (a) $\frac{n^2}{8}$ increases. (b) $\frac8n$ decreases. (c) $2(-1)^n$ jumps between $-2$ and 2. (d) $2 + \frac{2(-1)^n}{n}$ goes up and down, closer and closer to the dashed line at height 2.
:::

A constant sequence, such as $3, 3, 3, \dots$, is neither increasing nor decreasing in our sense.

In S17 an [[increasing-function]] compares any two inputs: $x_1 < x_2$ gives $f(x_1) < f(x_2)$. Our definition compares only each term with the next one. For sequences this is enough.

::: proposition prop:npt-chain (Neighbours are enough)
Let $(a_n)$ be an increasing sequence. Then $a_m < a_n$ for all positions $m < n$. In the same way, a decreasing sequence has $a_m > a_n$ for all $m < n$.
:::

::: proof
Let $m < n$. The terms from $a_m$ to $a_n$ make a chain of $n - m$ steps:
$$ a_m < a_{m+1} < a_{m+2} < \dots < a_n. $$
Each step goes up, by the definition. So the last term is larger than the first, $a_m < a_n$. For a decreasing sequence each step goes down, and $a_m > a_n$.
:::

So an increasing sequence, seen as a function on $1, 2, 3, \dots$, is an increasing function, and the same holds for a decreasing sequence and a [[decreasing-function]].

## Two tests

To prove that a sequence increases, we show that each difference $a_{n+1} - a_n$ is positive. To prove that it decreases, we show that each difference is negative. This is the difference test.

::: example ex:npt-fraction-down
Prove that $a_n = \frac{n + 1}{n}$ is a decreasing sequence.

Write $a_n = 1 + \frac1n$. Then
$$ a_n - a_{n+1} = \frac1n - \frac{1}{n + 1} = \frac{(n + 1) - n}{n(n + 1)} = \frac{1}{n(n + 1)} > 0. $$
So $a_{n+1} < a_n$ for every $n$, and the sequence decreases.
:::

When all the terms are positive, we can compare by division. If $\frac{a_{n+1}}{a_n} > 1$, then $a_{n+1} > a_n$, and if $\frac{a_{n+1}}{a_n} < 1$, then $a_{n+1} < a_n$. This is the ratio test. It is useful for formulas with powers, because the powers cancel.

::: example ex:npt-ratio
Is $a_n = \frac{n}{2^n}$ a decreasing sequence?

All the terms are positive, and
$$ \frac{a_{n+1}}{a_n} = \frac{n + 1}{2^{n+1}} \cdot \frac{2^n}{n} = \frac{n + 1}{2n}. $$
For $n = 1$ the ratio is 1, so $a_2 = a_1 = \frac12$. For $n \ge 2$ we have $n + 1 < 2n$, so the ratio is less than 1. The sequence is not decreasing, because its first two terms are equal. It decreases from the second term on: $\frac12 > \frac38 > \frac14 > \frac{5}{32} > \dots$
:::

A sequence can also turn. The dots of $a_n = n^2 - 6n + 10$ in @fig:npt-dots go down and then up. By @prop:npt-quadratic its differences are $2n - 5$, which is negative for $n = 1, 2$ and positive for $n \ge 3$. So the terms go down to $a_3 = 1$, and from $a_3$ on they increase.

::: pitfall pit:npt-first-steps (The first steps are not all steps)
Minh computes $a_n = 30n - n^3$ for $n = 1, 2, 3$ and gets $29, 52, 63$. He writes "the sequence increases". But $a_4 = 56$ and $a_5 = 25$. The difference test asks for every $n$, so it needs a formula for $a_{n+1} - a_n$ and a reason for its sign. A few terms only suggest the answer.
:::

## Terms that settle

The terms of $a_n = \frac{n + 1}{n} = 1 + \frac1n$ decrease towards 1, and they never reach it. How close do they come? The gap between $a_n$ and 1 is $\frac1n$. It is less than $0.1$ when $n > 10$, and less than $0.001$ when $n > 1000$. @fig:npt-settle shows the band of heights from 0.9 to 1.1. From $n = 11$ on, every dot lies inside the band.

::: figure fig:npt-settle {fig=s20-npt-settle width=0.85}
The dots of $\frac{n + 1}{n}$ for $n = 1, \dots, 20$. The vertical axis starts at 0.8. The shaded band holds the heights from 0.9 to 1.1, and the dots from $n = 11$ on lie inside it.
:::

For every band around 1, however narrow, the dots enter it at some position and stay inside after that. We say that the terms settle near 1. The sequence $2 + \frac{2(-1)^n}{n}$ of @fig:npt-kinds settles near 2 in the same way, from both sides. The sequence $2(-1)^n$ does not settle, and the squares grow beyond every number. Chapter 10 uses this idea for sums with infinitely many terms, and N1 Calculus gives the exact definition of a limit.

::: check chk:npt-behaviour
1. Is $a_n = 7 - 3n$ increasing, decreasing or neither? Prove your answer with the difference test.
2. Use the ratio test to show that $a_n = \frac{3^n}{n + 1}$ is increasing.
3. Is $a_n = (-1)^n n$ increasing, decreasing or neither?
4. From which position on are the terms of $1 + \frac1n$ less than 1.01?
:::
