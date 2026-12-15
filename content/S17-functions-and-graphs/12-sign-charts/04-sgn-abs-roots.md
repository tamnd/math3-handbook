---
title: Absolute values and square roots
---

Solve $\lvert 2x - 3 \rvert < x$ and $\sqrt{x + 2} > x$. Neither inequality is a polynomial or a rational inequality. We have two tools for them. The first tool is a split into cases, by the sign of the expression in the absolute value. The second tool is squaring both sides, which removes the bars and the root. Squaring is safe only when both sides are not negative. In this section we prove when it is safe.

## Equivalent inequalities

::: definition def:sgn-equivalent (Equivalent inequalities)
Let $D$ be a set of real numbers. Two inequalities in $x$ are **equivalent inequalities** on $D$ when they have the same solutions in $D$: each number of $D$ that makes one of them true also makes the other true.
:::

For example, $x + 3 > 5$ and $x > 2$ are equivalent on the whole number line, by @prop:ine-moves. In Section 3, $\frac{x}{x^2 + 1} \le \frac{1}{2}$ and $2x \le x^2 + 1$ were equivalent, since we multiplied by the positive number $2(x^2 + 1)$. But $\frac{6}{x} > x - 1$ and $6 > x^2 - x$ are not equivalent on the set of all $x \ne 0$: the number $-1$ is a solution of the second, but not of the first (@pit:sgn-multiply).

## Squaring both sides

::: proposition prop:sgn-square (Squaring both sides)
Let $u \ge 0$ and $v \ge 0$. Then $u < v$ exactly when $u^2 < v^2$, and $u \le v$ exactly when $u^2 \le v^2$.
:::

::: proof
We have $v^2 - u^2 = (v - u)(v + u)$. First let $u + v > 0$. Then by @prop:sgn-product, $v^2 - u^2$ has the sign of $v - u$. So $v - u > 0$ exactly when $v^2 - u^2 > 0$, and $v - u \ge 0$ exactly when $v^2 - u^2 \ge 0$. Now let $u + v = 0$. Since $u \ge 0$ and $v \ge 0$, this gives $u = v = 0$. Then $u < v$ and $u^2 < v^2$ are both false, and $u \le v$ and $u^2 \le v^2$ are both true.
:::

So on a set $D$ where both sides are not negative, squaring both sides gives an equivalent inequality. Since $\lvert a \rvert^2 = a^2$, this applies to every inequality between two absolute values: $\lvert a \rvert < \lvert b \rvert$ exactly when $a^2 < b^2$.

::: example ex:sgn-abs-square (Two absolute values)
Solve $\lvert x - 1 \rvert < \lvert x + 3 \rvert$.

Both sides are not negative, so by @prop:sgn-square the inequality is equivalent to $(x - 1)^2 < (x + 3)^2$ on the whole line. This is $x^2 - 2x + 1 < x^2 + 6x + 9$, that is, $-8 < 8x$, so $x > -1$. By @prop:abs-distance the inequality says that $x$ is nearer to 1 than to $-3$. The midpoint of 1 and $-3$ is $-1$, and the points nearer to 1 are to the right of it.
:::

::: example ex:sgn-square-non (Non-example: a negative side)
We have $-3 < 2$, but $(-3)^2 = 9$ and $2^2 = 4$, so $9 > 4$. Squaring turned the order, since one side was negative. So $u < v$ and $u^2 < v^2$ are not equivalent on all of the number line. The condition $u \ge 0$ and $v \ge 0$ in @prop:sgn-square is necessary.
:::

## Absolute values by cases

When only one side has an absolute value, we can split into cases. By @prop:abs-cases, $\lvert A \rvert = A$ where $A \ge 0$, and $\lvert A \rvert = -A$ where $A < 0$. In each case the bars go away. The solution set is the union of the solutions of the two cases.

::: example ex:sgn-abs-cases (An absolute value and a line)
Solve $\lvert 2x - 3 \rvert < x$.

Case $x \ge \frac{3}{2}$. Then $2x - 3 \ge 0$, and the inequality is $2x - 3 < x$, that is, $x < 3$. This case gives $\frac{3}{2} \le x < 3$.

Case $x < \frac{3}{2}$. Then $2x - 3 < 0$, and the inequality is $-(2x - 3) < x$, that is, $3 < 3x$, so $x > 1$. This case gives $1 < x < \frac{3}{2}$.

The solution set is the union of the two cases, $(1, 3)$. @fig:sgn-abs shows that the graph of $y = \lvert 2x - 3 \rvert$ is below the line $y = x$ exactly on this interval.
:::

::: figure fig:sgn-abs {fig=s17-sgn-abs width=0.75}
The graph of $y = \lvert 2x - 3 \rvert$ and the line $y = x$. They meet at $x = 1$ and $x = 3$. Between these points the graph of the absolute value is below the line.
:::

We can also solve @ex:sgn-abs-cases with @prop:abs-basic. For $x > 0$, the inequality $\lvert 2x - 3 \rvert < x$ says $-x < 2x - 3 < x$. For $x \le 0$ there is no solution, since $\lvert 2x - 3 \rvert$ is never less than a number $x \le 0$.

## Square roots

A square root $\sqrt{A}$ has a value only where $A \ge 0$, and then $\sqrt{A} \ge 0$. So the natural domain of an inequality with $\sqrt{A}$ is part of the set where $A \ge 0$ (@def:dom-natural).

::: proposition prop:sgn-sqrt (Inequalities with a square root)
Let $A$ and $B$ be numbers.

1. $\sqrt{A} < B$ exactly when $A \ge 0$, $B > 0$ and $A < B^2$.
2. $\sqrt{A} > B$ exactly when $B < 0$ and $A \ge 0$, or when $B \ge 0$ and $A > B^2$.
:::

::: proof
Part 1. Let $\sqrt{A} < B$. Then $\sqrt{A}$ has a value, so $A \ge 0$, and $B > \sqrt{A} \ge 0$. Both $\sqrt{A}$ and $B$ are not negative, so by @prop:sgn-square, $A = (\sqrt{A})^2 < B^2$. Now let $A \ge 0$, $B > 0$ and $A < B^2$. Then $(\sqrt{A})^2 < B^2$ with both numbers not negative, and @prop:sgn-square gives $\sqrt{A} < B$.

Part 2. Let $\sqrt{A} > B$. Then $A \ge 0$. If $B < 0$, we are in the first case. If $B \ge 0$, then both sides are not negative, and @prop:sgn-square gives $A > B^2$. Now the converse. If $B < 0$ and $A \ge 0$, then $\sqrt{A} \ge 0 > B$. If $B \ge 0$ and $A > B^2$, then $A > 0$, and $B^2 < (\sqrt{A})^2$ with $B \ge 0$ and $\sqrt{A} \ge 0$. By @prop:sgn-square, $B < \sqrt{A}$.
:::

::: example ex:sgn-sqrt-greater (A root above a line)
Solve $\sqrt{x + 2} > x$.

We use part 2 of @prop:sgn-sqrt with $A = x + 2$ and $B = x$.

Case $x < 0$. We need $x + 2 \ge 0$, so this case gives $-2 \le x < 0$.

Case $x \ge 0$. We need $x + 2 > x^2$, that is, $x^2 - x - 2 < 0$, or $(x - 2)(x + 1) < 0$. By @prop:dom-two-factors this means $-1 < x < 2$. With $x \ge 0$, the case gives $0 \le x < 2$.

The solution set is the union, $[-2, 2)$. @fig:sgn-sqrt shows the two graphs.
:::

::: figure fig:sgn-sqrt {fig=s17-sgn-sqrt width=0.75}
The graph of $y = \sqrt{x + 2}$ starts at $(-2, 0)$ and is above the line $y = x$ on $[-2, 2)$. They meet at $(2, 2)$. On $[-2, -1]$ the line is below the $x$-axis, and this part of the solution is lost if we square both sides at once.
:::

::: example ex:sgn-sqrt-less (A root below a line)
Solve $\sqrt{6 - x} < x$.

We use part 1 of @prop:sgn-sqrt with $A = 6 - x$ and $B = x$. We need $6 - x \ge 0$, so $x \le 6$, and $x > 0$. We also need $6 - x < x^2$, that is, $x^2 + x - 6 > 0$, or $(x + 3)(x - 2) > 0$. This means $x < -3$ or $x > 2$. All three conditions together give $2 < x \le 6$. As a test, at $x = 6$ we get $\sqrt{0} = 0 < 6$, which is true.
:::

::: pitfall pit:sgn-squaring (Squaring a side that can be negative)
If we square both sides of $\sqrt{x + 2} > x$ at once, we get $x + 2 > x^2$, with the solution set $(-1, 2)$. This loses the solutions in $[-2, -1]$, such as $x = -2$, where $\sqrt{0} = 0 > -2$. The squaring was not allowed there, since the right side $x$ was negative (@ex:sgn-square-non). The same error goes the other way from $x^2 > 4$ to $x > 2$, which loses $x = -3$. The correct step is $\lvert x \rvert > 2$, so $x < -2$ or $x > 2$.
:::

::: check chk:sgn-abs-roots
1. Solve $\lvert x - 2 \rvert \le \lvert x + 4 \rvert$.
2. Solve $\lvert x + 1 \rvert > 2x$.
3. Solve $\sqrt{2x + 3} < x$.
:::
