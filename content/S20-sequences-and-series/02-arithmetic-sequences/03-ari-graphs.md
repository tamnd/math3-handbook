---
title: "Arithmetic sequences and lines"
---

In Chapter 1 you drew a sequence as dots: the term $a_n$ is the point $(n, a_n)$. The sequence $8, 11, 14, 17, \dots$ with $a_n = 3n + 5$ gives the dots in @fig:ari-line. They lie on one line.

::: figure fig:ari-line {fig=s20-ari-line width=0.72}
The dots $(n, a_n)$ of the sequence $a_n = 3n + 5$. They lie on the line $y = 3x + 5$. Each step of 1 to the right goes 3 up, so the slope is the common difference 3. The line meets the vertical axis at $a_1 - d = 5$.
:::

## The dots lie on a line

The general rule $a_n = dn + (a_1 - d)$ of the last section is a linear expression in $n$. The next theorem says that the arithmetic sequences are exactly the sequences with a linear rule.

::: theorem thm:ari-linear (Arithmetic sequences are linear)
A sequence $a_1, a_2, \dots$ is arithmetic if and only if there are numbers $p$ and $q$ such that
$$ a_n = pn + q \quad \text{for every } n \ge 1. $$
In this case $p = d$, the common difference, and $q = a_1 - d$.
:::

::: proof
Suppose that the sequence is arithmetic with common difference $d$. By @prop:ari-nth, $a_n = a_1 + (n - 1)d = dn + (a_1 - d)$. So $p = d$ and $q = a_1 - d$ work.

Now suppose that $a_n = pn + q$ for every $n$. Then
$$ a_{n+1} - a_n = p(n + 1) + q - (pn + q) = p $$
for every $n$. So the sequence is arithmetic, with common difference $p$. Finally, $a_1 = p + q$, so $q = a_1 - p = a_1 - d$.
:::

So an arithmetic sequence is the [[linear-function|linear function]] $f(x) = dx + (a_1 - d)$ of S14, used only at the whole numbers $x = 1, 2, 3, \dots$. Its dots lie on the graph of $f$, a line with [[slope-of-line|slope]] $d$. A step of 1 to the right is a run of 1, and the rise is $a_{n+1} - a_n = d$.

::: pitfall pit:ari-dots (A sequence is dots, not a line)
The line through the dots helps us to see the sequence, but the sequence has no term between the dots. In @fig:ari-line the line passes through $(2.5, 12.5)$, but there is no term $a_{2.5}$. When we solve an equation such as $3n + 5 = 13$ and get $n = \frac83$, the answer is "no term", not "the term number $\frac83$".
:::

## Up, down or flat

The sign of $d$ tells how the dots move, as in @fig:ari-signs. If $d > 0$, then $a_{n+1} = a_n + d > a_n$, so each term is larger than the term before. If $d < 0$, each term is smaller than the term before. If $d = 0$, all the terms are equal.

::: figure fig:ari-signs {fig=s20-ari-signs width=1}
Three arithmetic sequences. (a) With $d = 2$ the dots go up. (b) With $d = 0$ they stay at the same height. (c) With $d = -1.5$ they go down.
:::

A sequence with $d > 0$ does more than go up. It passes every number, however large.

::: proposition prop:ari-unbounded (No ceiling)
Let $a_1, a_2, \dots$ be arithmetic with $d > 0$, and let $M$ be any number. Then $a_n > M$ for every whole number $n > 1 + \frac{M - a_1}{d}$.
:::

::: proof
If $n > 1 + \frac{M - a_1}{d}$, then $n - 1 > \frac{M - a_1}{d}$. We multiply by $d > 0$, and the inequality keeps its direction: $(n - 1)d > M - a_1$. So $a_n = a_1 + (n - 1)d > M$.
:::

For example, the terms of $3, 7, 11, \dots$ pass one million when $n > 1 + \frac{1\,000\,000 - 3}{4} = 250\,000.25$, so from $n = 250\,001$ on. In the same way, a sequence with $d < 0$ falls below every number. This fact returns in Chapter 10, where we add infinitely many terms.

## When do two sequences meet?

Two arithmetic sequences are two lines of dots. Their lines meet at one point, unless they have the same slope. The point gives a term number only when its first coordinate is a whole number.

::: example ex:ari-meet (Lan and Minh save)
Lan has 200 and saves 15 each week. Minh has 90 and saves 35 each week. After $n$ weeks Lan has $L_n = 200 + 15n$ and Minh has $M_n = 90 + 35n$. When does Minh first have more than Lan?

Minh has more when $90 + 35n > 200 + 15n$, so when $20n > 110$, that is $n > 5.5$. The first whole week is $n = 6$, as @fig:ari-meet shows. Then Minh has 300 and Lan has 290. After week 5, Lan still has more: 275 against 265.
:::

::: figure fig:ari-meet {fig=s20-ari-meet width=0.72}
The money of Lan (slow line) and Minh (fast line) after $n$ weeks. The dashed lines cross at $n = 5.5$, which is not a week. At week 5 Lan is ahead, and at week 6 Minh is ahead.
:::

::: check chk:ari-graphs
1. Write $a_n = 7 + 4(n - 1)$ in the form $pn + q$. What is the slope of the line through its dots?
2. A sequence has $a_n = 12 - 0.5n$. Is it arithmetic? Does it go up or down?
3. Which terms of $5, 9, 13, \dots$ are larger than 1000?
4. Is the sequence $a_n = n^2 + 1$ arithmetic? Use @thm:ari-linear or compute the differences.
:::
