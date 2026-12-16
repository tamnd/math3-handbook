---
title: "Absolute value inequalities"
---

The absolute value $|u|$ is the distance from $u$ to 0 on the number line, and $|x - a|$ is the distance between $x$ and $a$. So an inequality such as $|x - 5| < 3$ is a statement about distances: $x$ is less than 3 away from 5. Reading it this way gives the answer at a glance, $2 < x < 8$.

## Inside and outside

::: definition def:ieq-abs-inequality (Absolute value inequality)
An **absolute value inequality** is an inequality in which the unknown appears inside an absolute value, such as $|2x - 3| \le 5$ or $|x - 1| < |x + 3|$.
:::

The simplest ones compare one absolute value with a number. Their solutions come from the cases of the absolute value.

::: proposition prop:ieq-abs-interval (One absolute value)
Let $r > 0$ and let $u$ be a real number. Then

1. $|u| < r$ exactly when $-r < u < r$;
2. $|u| > r$ exactly when $u < -r$ or $u > r$.

The same holds with $\le$ and $\ge$ in place of $<$ and $>$.
:::

::: proof
If $u \ge 0$, then $|u| = u$, and $|u| < r$ means $u < r$. Since $u \ge 0 > -r$, this is the same as $-r < u < r$ for such $u$. If $u < 0$, then $|u| = -u$, and $|u| < r$ means $-u < r$, that is, $u > -r$. Since $u < 0 < r$, this is again $-r < u < r$. So in both cases $|u| < r$ exactly when $-r < u < r$. The second statement is the negation of the first with $\le$: $|u| > r$ fails exactly when $|u| \le r$, that is, when $-r \le u \le r$.
:::

With $u = x - a$, the first part says that $|x - a| < r$ is the open interval from $a - r$ to $a + r$. The number $a$ is its centre and $r$ its radius. Every bounded interval can be written this way: the centre is the midpoint, and the radius is half the length.

::: example ex:ieq-milestone (A milestone question)
Solve $|2x - 3| \le 5$. By @prop:ieq-abs-interval with $u = 2x - 3$,
$$ -5 \le 2x - 3 \le 5. $$
Add 3 to all three parts, $-2 \le 2x \le 8$, and divide by 2: $-1 \le x \le 4$. To check the ends, $|2 \cdot (-1) - 3| = |-5| = 5$ and $|2 \cdot 4 - 3| = 5$.

The answer also follows from distances. Divide by 2: $|2x - 3| = 2 \left|x - \frac{3}{2}\right|$, so the inequality says $\left|x - \frac{3}{2}\right| \le \frac{5}{2}$. The numbers within $\frac{5}{2}$ of $\frac{3}{2}$ run from $-1$ to 4.
:::

@fig:ieq-abs-band shows the same solution on a graph. The graph of $y = |2x - 3|$ is a V with its tip at $\left(\frac{3}{2}, 0\right)$, and it stays in the band below the line $y = 5$ exactly between $x = -1$ and $x = 4$.

::: figure fig:ieq-abs-band {fig=s24-ieq-abs-band width=0.85}
The graph of $y = |2x - 3|$ and the line $y = 5$. The graph is at or below the line exactly for $-1 \le x \le 4$, the thick closed interval on the $x$-axis.
:::

::: example ex:ieq-tolerance (A tolerance)
A factory makes bolts that should be 20 mm long, and it accepts a bolt if its length $L$ is off by at most 0.05 mm. The rule is $|L - 20| \le 0.05$, that is, $19.95 \le L \le 20.05$. In the other direction, a thermostat that keeps the temperature $T$ between 19 and 23 degrees keeps it in the interval with centre 21 and radius 2, so $|T - 21| \le 2$.
:::

The second part of @prop:ieq-abs-interval is about the outside. The solution of $|x + 1| > 2$ is the set of numbers more than 2 away from $-1$: either $x + 1 < -2$, so $x < -3$, or $x + 1 > 2$, so $x > 1$. The answer has two pieces, and it cannot be written as one chain of inequalities.

::: pitfall pit:ieq-abs-or (Two pieces are not one chain)
The answer to $|x + 1| > 2$ is "$x < -3$ or $x > 1$". Writing it as $-3 > x > 1$ is wrong: this chain says that $x$ is less than $-3$ and at the same time greater than 1, which no number is. Likewise, $|x + 1| > 2$ does not become $-2 > x + 1 > 2$. Use the word "or", or write the union of two intervals.
:::

## Two absolute values

When both sides have absolute values, distances still help. The inequality $|x - 1| < |x + 3|$ says that $x$ is closer to 1 than to $-3$. The midpoint of 1 and $-3$ is $-1$, and the numbers closer to 1 are those to the right of it: $x > -1$.

::: example ex:ieq-two-abs (Squaring two absolute values)
To prove the answer to $|x - 1| < |x + 3|$ by algebra, note that both sides are not negative. By @prop:ieq-squares, the inequality holds exactly when
$$ (x - 1)^2 < (x + 3)^2, \qquad x^2 - 2x + 1 < x^2 + 6x + 9, \qquad -8 < 8x, $$
that is, when $x > -1$. This is the method of [[equivalent-inequalities|equivalent inequalities]] from S17: squaring is safe because both sides are absolute values.
:::

A sum of two distances needs cases. Consider
$$ |x - 1| + |x + 3| \le 6. $$
The left side is the distance from $x$ to 1 plus the distance from $x$ to $-3$. If $x$ lies between $-3$ and 1, the two distances add up to the distance from $-3$ to 1, which is 4. If $x$ lies outside, the sum is larger. @fig:ieq-sum-distances shows the graph of the left side: a flat bottom at height 4 between $-3$ and 1, and lines of slope $\pm 2$ on the two sides.

::: figure fig:ieq-sum-distances {fig=s24-ieq-sum-distances width=0.85}
The graph of $y = |x - 1| + |x + 3|$. Between $-3$ and 1 the value is 4. Outside it rises with slope 2 on each side, and it reaches 6 at $x = -4$ and $x = 2$. So $|x - 1| + |x + 3| \le 6$ exactly for $-4 \le x \le 2$.
:::

::: example ex:ieq-sum-cases (A sum of two distances)
Solve $|x - 1| + |x + 3| \le 6$. The numbers $-3$ and 1 split the line into three parts.

1. For $x < -3$, both $x - 1$ and $x + 3$ are negative. The left side is $-(x - 1) - (x + 3) = -2x - 2$, and $-2x - 2 \le 6$ gives $x \ge -4$. So $-4 \le x < -3$.
2. For $-3 \le x \le 1$, the left side is $-(x - 1) + (x + 3) = 4 \le 6$. All these $x$ are solutions.
3. For $x > 1$, the left side is $(x - 1) + (x + 3) = 2x + 2$, and $2x + 2 \le 6$ gives $x \le 2$. So $1 < x \le 2$.

Together the answer is $-4 \le x \le 2$, as @fig:ieq-sum-distances shows. In the plane, the points whose distances to two fixed points add up to a constant form an ellipse. Chapter 4 starts from that fact.
:::

::: check chk:ieq-absolute
1. Solve $|3x + 2| < 7$, and write the answer as an interval.
2. Write the interval $-4 \le x \le 10$ in the form $|x - c| \le r$.
3. Solve $|x - 2| \ge 5$.
4. Solve $|x - 4| \le |x|$.
:::
