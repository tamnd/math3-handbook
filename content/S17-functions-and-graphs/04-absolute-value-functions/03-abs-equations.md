---
title: "Equations and inequalities with absolute values"
---

An equation with absolute values hides several equations without bars. In this section we find them in two ways: with the picture of a distance, and with cases. Each way has its use, and the cases need a check at the end.

## One absolute value and a number

The simplest equations and inequalities compare $|u|$ with a number $c$. Here $u$ stands for any expression, such as $2x - 5$.

::: proposition prop:abs-basic (One absolute value)
Let $u$ be a real number and let $c > 0$.

1. $|u| = c$ exactly when $u = c$ or $u = -c$.
2. $|u| < c$ exactly when $-c < u < c$.
3. $|u| > c$ exactly when $u < -c$ or $u > c$.

Also $|u| = 0$ exactly when $u = 0$, and $|u| = c$ has no solution when $c < 0$.
:::

::: proof
We use @prop:abs-cases. If $u \ge 0$, then $|u| = u$. The statements become $u = c$, $u < c$ and $u > c$, and these agree with the right sides for $u \ge 0$, since $-c < 0 \le u$. If $u < 0$, then $|u| = -u$. The statements become $-u = c$, $-u < c$ and $-u > c$, that is, $u = -c$, $u > -c$ and $u < -c$ by @prop:ine-moves. These agree with the right sides for $u < 0$, since $u < 0 < c$. The last two claims follow from $|u| \ge 0$ and from @prop:opp-abs-rules.
:::

The picture is a distance from 0. The numbers with $|u| < 2$ are the numbers less than 2 units from 0, the interval $(-2, 2)$. The numbers with $|u| > 2$ lie outside the closed interval $[-2, 2]$. With $\le$ and $\ge$ in place of $<$ and $>$, the end points join the sets.

::: example ex:abs-solve-eq (An equation)
Solve $|2x - 5| = 3$.

By @prop:abs-basic, $2x - 5 = 3$ or $2x - 5 = -3$. So $x = 4$ or $x = 1$. Check: $|8 - 5| = 3$ and $|2 - 5| = 3$.

With a distance: $|2x - 5| = 2\left|x - \frac52\right|$ by @prop:abs-product. The equation says that $x$ is $\frac32$ units from $\frac52$. This gives the same two numbers.
:::

::: example ex:abs-solve-ineq (Two inequalities)
(a) Solve $|x - 1| < 2$. The numbers $x$ less than 2 units from 1 form the open interval $(-1, 3)$. With @prop:abs-basic: $-2 < x - 1 < 2$, so $-1 < x < 3$.

(b) Solve $|3 - 2x| \ge 5$. By @prop:abs-basic with $\ge$, $3 - 2x \le -5$ or $3 - 2x \ge 5$. The first gives $-2x \le -8$, so $x \ge 4$. The second gives $-2x \ge 2$, so $x \le -1$. The solution set is all $x$ with $x \le -1$ or $x \ge 4$. Test: $x = 0$ gives $|3| = 3 < 5$, so 0 is not a solution, as the answer says.
:::

## Two absolute values

::: proposition prop:abs-equal (Two equal absolute values)
For all real numbers $u$ and $v$, $|u| = |v|$ exactly when $u = v$ or $u = -v$.
:::

::: proof
Both sides are positive or 0. As in the last step of the proof of @thm:abs-triangle, $|u| = |v|$ holds exactly when $|u|^2 = |v|^2$, that is, when $u^2 = v^2$. This means $(u - v)(u + v) = 0$, so $u = v$ or $u = -v$.
:::

::: example ex:abs-midpoint (The point halfway)
Solve $|x - 1| = |x + 3|$.

By @prop:abs-equal, $x - 1 = x + 3$ or $x - 1 = -(x + 3)$. The first gives $-1 = 3$, which is false for every $x$. The second gives $2x = -2$, so $x = -1$. With distances: $x$ is as far from 1 as from $-3$, so $x$ is the midpoint $\frac{1 + (-3)}{2} = -1$.
:::

## Cases and the check

When the other side is not a number, we split the line into cases. In each case we remove the bars with @prop:abs-cases. A solution of a case counts only when it lies in the range of that case.

::: example ex:abs-cases-eq (A V and a line)
Solve $|x - 2| = 2x - 1$.

Case $x \ge 2$: the equation is $x - 2 = 2x - 1$, so $x = -1$. But $-1$ is not in the range $x \ge 2$ of this case. We reject it.

Case $x < 2$: the equation is $2 - x = 2x - 1$, so $x = 1$. This lies in the range $x < 2$.

So the only solution is $x = 1$. Check: $|1 - 2| = 1$ and $2 \cdot 1 - 1 = 1$. @fig:abs-meet shows why there is one solution: the line $y = 2x - 1$ meets the V of $y = |x - 2|$ once. The rejected number $-1$ is where the line meets the dotted extension of the right half of the V.
:::

::: figure fig:abs-meet {fig=s17-abs-meet width=0.65}
The V of $y = |x - 2|$ (solid), the line $y = 2x - 1$ (dashed) and their common point $(1, 1)$. The dotted line $y = x - 2$ meets the dashed line at $(-1, -3)$, a point that is not on the V.
:::

## Sums of absolute values

With two absolute values the line splits into three parts at the two roots inside the bars. We call these roots the break points.

::: example ex:abs-sum-eq (A sum of two distances)
Solve $|x - 1| + |x + 2| = 5$.

The break points are 1 and $-2$. We remove the bars on each part with @prop:abs-cases.

For $x \ge 1$: $(x - 1) + (x + 2) = 2x + 1$. The equation $2x + 1 = 5$ gives $x = 2$, which is in the range.

For $-2 \le x < 1$: $(1 - x) + (x + 2) = 3$. The equation $3 = 5$ has no solution.

For $x < -2$: $(1 - x) + (-x - 2) = -2x - 1$. The equation $-2x - 1 = 5$ gives $x = -3$, which is in the range.

So $x = 2$ or $x = -3$. The distance picture agrees. The left side is the sum of the distances from $x$ to 1 and to $-2$. For $x$ between $-2$ and 1 this sum is the length 3 of the segment. Outside, it grows by 2 for each step of 1 away from the segment. @fig:abs-sum shows the graph with its flat bottom.
:::

::: figure fig:abs-sum {fig=s17-abs-sum width=0.65}
The graph of $y = |x - 1| + |x + 2|$: the slope is $-2$ for $x < -2$, 0 on $[-2, 1]$ and 2 for $x > 1$. The line $y = 5$ meets it at $x = -3$ and $x = 2$.
:::

::: pitfall pit:abs-forget-check (Keep the solution of the wrong case)
In @ex:abs-cases-eq the case $x \ge 2$ gives $x = -1$. The algebra of the case is correct, but $-1$ does not satisfy the condition of the case, and $|-1 - 2| = 3 \ne -3$. Each case is a pair: an equation and a range. Keep a solution only when it satisfies both.
:::

::: check chk:abs-equations
1. Solve $|3x + 1| = 8$ and $|3x + 1| = -8$.
2. Solve $|2x - 3| \le 7$ and $|x + 4| > 1$. Write the answers as intervals.
3. Solve $|2x - 1| = |x + 5|$.
4. Solve $|x + 1| = 3x - 5$ by cases, and check your answer.
:::
