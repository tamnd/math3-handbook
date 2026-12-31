---
title: "The rules of order"
---

All the rules for inequalities follow from one idea. The number $a$ is less than $b$ exactly when the difference $b - a$ is positive. We use two facts about positive numbers: the sum of two positive numbers is positive, and the product of two positive numbers is positive. Everything else in this section is a proof from these facts.

## Moves that keep or reverse the order

::: proposition prop:ieq-rules (The rules of order)
Let $a$, $b$, $c$ and $d$ be real numbers.

1. If $a < b$ and $b < c$, then $a < c$.
2. If $a < b$, then $a + c < b + c$.
3. If $a < b$ and $c < d$, then $a + c < b + d$.
4. If $a < b$ and $c > 0$, then $ac < bc$.
5. If $a < b$ and $c < 0$, then $ac > bc$.
6. If $0 < a < b$, then $\frac{1}{a} > \frac{1}{b} > 0$.
:::

::: proof
1. The differences $b - a$ and $c - b$ are positive, so their sum $c - a$ is positive.
2. $(b + c) - (a + c) = b - a > 0$.
3. $(b + d) - (a + c) = (b - a) + (d - c)$ is a sum of two positive numbers.
4. $bc - ac = (b - a)c$ is a product of two positive numbers.
5. $ac - bc = (b - a)(-c)$ is a product of two positive numbers, since $-c > 0$.
6. $\frac{1}{a} - \frac{1}{b} = \frac{b - a}{ab}$. The top is positive, and the bottom $ab$ is positive by the fourth rule. A positive number divided by a positive number is positive, so $\frac{1}{a} > \frac{1}{b}$. And $\frac{1}{b} > 0$ because $b \cdot \frac{1}{b} = 1 > 0$ and $b > 0$.
:::

The same rules hold with $\le$ in place of $<$, with the same proofs. Only in the sixth rule $a$ must still be positive: if $0 < a \le b$, then $\frac{1}{a} \ge \frac{1}{b} > 0$. S11 used the second, fourth and fifth rules to solve linear inequalities. The third rule says that inequalities that point the same way may be added. There is no rule for subtracting them, and @pit:ieq-subtract shows why.

The fourth rule has a consequence for squares and roots. For numbers that are not negative, squaring and taking the square root keep the order.

::: proposition prop:ieq-squares (Squares and roots keep the order)
Let $a \ge 0$ and $b \ge 0$. Then $a < b$ exactly when $a^2 < b^2$, and exactly when $\sqrt{a} < \sqrt{b}$.
:::

::: proof
We have $b^2 - a^2 = (b - a)(b + a)$. If $a < b$, then $b + a > 0$, and the product is positive. If $a \ge b$, then $b - a \le 0$ and $b + a \ge 0$, so the product is not positive. This proves the first part. For the second, apply the first part to the numbers $\sqrt{a}$ and $\sqrt{b}$, whose squares are $a$ and $b$.
:::

The condition $a, b \ge 0$ matters. From $-3 < 2$ we cannot conclude $9 < 4$.

::: example ex:ieq-compare (Which is larger?)
Which is larger, $\sqrt{2} + \sqrt{3}$ or $\sqrt{10}$? A calculator says $3.146$ and $3.162$. To prove it, note that both numbers are positive, so by @prop:ieq-squares we may compare their squares instead:
$$ \left(\sqrt{2} + \sqrt{3}\right)^2 = 5 + 2\sqrt{6}, \qquad \left(\sqrt{10}\right)^2 = 10. $$
Now compare $2\sqrt{6}$ with 5. Both are positive, and their squares are 24 and 25. So $2\sqrt{6} < 5$, then $5 + 2\sqrt{6} < 10$, and $\sqrt{2} + \sqrt{3} < \sqrt{10}$. Each step is an equivalence, so the proof runs in both directions.
:::

## Estimates

Often we do not know a number exactly, but we know an interval that holds it. A length measured as 2.5 cm to the nearest millimetre lies between 2.45 and 2.55. The rules of order tell us what we then know about sums, differences, products and quotients.

::: example ex:ieq-chain (Estimating from two intervals)
Let $2 < x < 3$ and $1 < y < 2$.

1. The sum: adding the two inequalities gives $3 < x + y < 5$.
2. The difference: first multiply $1 < y < 2$ by $-1$. The order reverses, so $-2 < -y < -1$. Now add: $0 < x - y < 2$.
3. The product: all numbers are positive, so by the fourth rule twice, $x y < 3y < 3 \cdot 2 = 6$, and $xy > 2y > 2 \cdot 1 = 2$. So $2 < xy < 6$.
4. The quotient: by the sixth rule, $\frac{1}{2} < \frac{1}{y} < 1$. Multiplying as in step 3 gives $1 < \frac{x}{y} < 3$.
:::

@fig:ieq-estimate shows the second step. The pairs $(x, y)$ fill a box in the plane, and the difference $x - y$ is constant along each line of slope 1. The box lies between the lines $x - y = 0$ and $x - y = 2$, and touches them only at two corners.

::: figure fig:ieq-estimate {fig=s24-ieq-estimate width=0.6}
The box $2 < x < 3$, $1 < y < 2$, and the lines $x - y = 0$, 1 and 2. The box lies between the outer lines, so $0 < x - y < 2$. The bound 0 comes from the corner $(2, 2)$, and the bound 2 from the corner $(3, 1)$.
:::

::: pitfall pit:ieq-subtract (Do not subtract inequalities)
From $2 < x < 3$ and $1 < y < 2$, subtracting the left ends and the right ends gives $1 < x - y < 1$, which is impossible. The correct bounds, $0 < x - y < 2$, come from the smallest $x$ with the largest $y$, and the largest $x$ with the smallest $y$. Always turn a difference into a sum, $x + (-y)$, and reverse the inequality for $-y$ first. The same holds for quotients: turn $\frac{x}{y}$ into $x \cdot \frac{1}{y}$, and reverse the inequality for $\frac{1}{y}$.
:::

## Multiplying by an expression

To solve $\frac{1}{x} < 2$, it is tempting to multiply both sides by $x$ and get $1 < 2x$, so $x > \frac{1}{2}$. But the fourth rule needs a positive factor, and $x$ may be negative. For $x = -1$ the inequality holds, since $-1 < 2$, and yet $-1$ is not in the answer $x > \frac{1}{2}$.

::: example ex:ieq-reciprocal (An inequality with a fraction)
Solve $\frac{1}{x} < 2$. Bring everything to one side and use one fraction:
$$ \frac{1}{x} - 2 = \frac{1 - 2x}{x} < 0. $$
The top is 0 at $x = \frac{1}{2}$, and the bottom is 0 at $x = 0$. A [[sign-chart|sign chart]] with these two numbers gives the signs. For $x < 0$ the top is positive and the bottom negative, so the fraction is negative. For $0 < x < \frac{1}{2}$ both are positive. For $x > \frac{1}{2}$ the top is negative and the bottom positive. The answer is $x < 0$ or $x > \frac{1}{2}$.
:::

@fig:ieq-reciprocal shows the answer on the graph: the hyperbola $y = \frac{1}{x}$ is below the line $y = 2$ on the whole left branch, and on the right branch after the point $\left(\frac{1}{2}, 2\right)$.

::: figure fig:ieq-reciprocal {fig=s24-ieq-reciprocal width=0.85}
The graph of $y = \frac{1}{x}$ and the line $y = 2$. The graph is below the line for $x < 0$ and for $x > \frac{1}{2}$, the thick parts of the $x$-axis. Multiplying $\frac{1}{x} < 2$ by $x$ loses the left part.
:::

::: pitfall pit:ieq-unknown-sign (Multiplying by an unknown sign)
Never multiply an inequality by an expression whose sign you do not know. Either split into cases, one for each sign, or move everything to one side and use a sign chart, as in @ex:ieq-reciprocal. Squaring both sides has the same danger: it is safe only when both sides are not negative, by @prop:ieq-squares.
:::

::: check chk:ieq-rules
1. Let $-1 < x < 2$ and $3 < y < 4$. Find the best bounds for $x + y$, $y - x$ and $2x - y$.
2. Which is larger, $\sqrt{5} + \sqrt{7}$ or $\sqrt{3} + 3$? Prove it without a calculator.
3. Solve $\frac{3}{x - 1} > 1$.
4. True or false: if $a < b$, then $a^2 < b^2$. Give a proof or a counterexample.
:::
