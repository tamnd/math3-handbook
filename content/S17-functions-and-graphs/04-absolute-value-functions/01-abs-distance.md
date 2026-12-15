---
title: "Absolute value as a distance"
---

In S10 the absolute value $|a|$ is the distance of the number $a$ from 0 on the number line (@def:opp-absolute-value). So $|-5| = 5$ and $|5| = 5$. In this section we turn this picture into a formula, and we prove the rules that the rest of the chapter uses.

## The formula in two cases

The rules of S10 (@prop:opp-abs-rules) already contain the formula. A number that is positive or 0 is its own distance from 0. A negative number $a$ lies $-a$ units to the left of 0.

::: proposition prop:abs-cases (The absolute value in two cases)
For every real number $a$,
$$|a| = \begin{cases} a & \text{if } a \ge 0, \\ -a & \text{if } a < 0. \end{cases}$$
:::

The second line often surprises: $|a| = -a$ for negative $a$. The sign "minus" in $-a$ does not make the result negative. For $a = -7$ the formula gives $-a = -(-7) = 7$.

::: example ex:abs-cases-use (Remove the bars)
Write $|x - 4|$ without bars.

The number inside is $x - 4$. It is positive or 0 when $x \ge 4$, and negative when $x < 4$. So
$$|x - 4| = \begin{cases} x - 4 & \text{if } x \ge 4, \\ 4 - x & \text{if } x < 4. \end{cases}$$
For $x = 1$ the second line gives $4 - 1 = 3$, and indeed $|1 - 4| = |-3| = 3$.
:::

## The distance between two numbers

The distance from $a$ to $b$ on the number line is the length of the segment between them. It is the larger number minus the smaller number.

::: proposition prop:abs-distance (Distance on the number line)
For all real numbers $a$ and $b$, the distance between $a$ and $b$ on the number line is $|a - b|$. Also $|a - b| = |b - a|$.
:::

::: proof
If $a \ge b$, the distance is $a - b$. This number is positive or 0, so it equals $|a - b|$ by @prop:abs-cases. If $a < b$, the distance is $b - a$. Now $a - b$ is negative, so $|a - b| = -(a - b) = b - a$ by @prop:abs-cases. In both cases the distance is $|a - b|$. The distance from $a$ to $b$ is the distance from $b$ to $a$, so $|a - b| = |b - a|$.
:::

@fig:abs-distance shows two examples. The distance between $-2$ and 3 is $|-2 - 3| = |-5| = 5$. The distance between $-4$ and $-1$ is $|-4 - (-1)| = |-3| = 3$.

::: figure fig:abs-distance {fig=s17-abs-distance width=0.8}
(a) The distance between $-2$ and 3 is $|-2 - 3| = 5$. (b) The distance between $-4$ and $-1$ is $|-4 - (-1)| = 3$.
:::

This reading turns many sentences into formulas. "The number $x$ is less than 2 units from 5" becomes $|x - 5| < 2$. "The number $x$ is 3 units from $-1$" becomes $|x - (-1)| = 3$, that is, $|x + 1| = 3$. The sign inside the bars is the opposite of the sign of the point: $|x + 1|$ is the distance from $x$ to $-1$.

::: example ex:abs-distance-read (Read the bars as a distance)
Find all $x$ with $|x + 1| = 3$.

The equation says that $x$ is 3 units from $-1$. On the number line we go 3 units to the right of $-1$ and 3 units to the left. So $x = 2$ or $x = -4$. Check: $|2 + 1| = 3$ and $|-4 + 1| = |-3| = 3$.
:::

## Products and quotients

The absolute value of a product is the product of the absolute values. The proof uses the root of a square from S15: $\sqrt{a^2} = |a|$ for every $a$ (@prop:surd-sqrt-square).

::: proposition prop:abs-product (Products and quotients)
For all real numbers $a$ and $b$, $|ab| = |a| \cdot |b|$. If $b \ne 0$, then $\left|\frac ab\right| = \frac{|a|}{|b|}$.
:::

::: proof
By @prop:surd-sqrt-square, $|ab| = \sqrt{(ab)^2} = \sqrt{a^2 b^2}$. The root of a product of two numbers that are positive or 0 is the product of the roots, so $\sqrt{a^2 b^2} = \sqrt{a^2} \cdot \sqrt{b^2} = |a| \cdot |b|$.

For the quotient, let $q = \frac ab$. Then $a = qb$, so $|a| = |q| \cdot |b|$ by the first part. Since $b \ne 0$, also $|b| \ne 0$, and $|q| = \frac{|a|}{|b|}$.
:::

Two special cases are frequent. With $b = -1$ we get $|-a| = |a|$, the rule of S10. With $a = b$ we get $|a^2| = |a|^2$, and since $a^2 \ge 0$, this is $a^2 = |a|^2$.

::: example ex:abs-factor-out (Take a factor out of the bars)
By @prop:abs-product, $|2x - 6| = |2(x - 3)| = 2|x - 3|$ and $|-3x| = 3|x|$. Also $|5 - x| = |-(x - 5)| = |x - 5|$. The distance from $x$ to 5 is the distance from 5 to $x$.
:::

## The triangle inequality

For sums there is no equal sign. Take $a = 3$ and $b = -5$. Then $|a + b| = |-2| = 2$, but $|a| + |b| = 8$. The sum of the absolute values is too large here. It is never too small.

::: theorem thm:abs-triangle (Triangle inequality)
For all real numbers $a$ and $b$, $|a + b| \le |a| + |b|$. Equality holds exactly when $ab \ge 0$, that is, when $a$ and $b$ do not have opposite signs.
:::

::: proof
Both sides are positive or 0, so we compare their squares. By @prop:abs-product, $|a|^2 = a^2$, $|b|^2 = b^2$ and $|a| \cdot |b| = |ab|$. So
$$(|a| + |b|)^2 - |a + b|^2 = a^2 + 2|ab| + b^2 - (a^2 + 2ab + b^2) = 2(|ab| - ab).$$
By @prop:abs-cases, $|ab| - ab = 0$ when $ab \ge 0$, and $|ab| - ab = -2ab > 0$ when $ab < 0$. So the difference of the squares is positive or 0, and it is 0 exactly when $ab \ge 0$.

It remains to go from squares to the numbers. Let $u = |a + b|$ and $v = |a| + |b|$, both positive or 0. If $u > v$, then $u^2 > v^2$, because $u^2 - v^2 = (u - v)(u + v)$ and both factors are positive. We have shown $u^2 \le v^2$, so $u \le v$. In the same way, $u^2 = v^2$ gives $u = v$, and $u = v$ gives $u^2 = v^2$. So equality holds exactly when $ab \ge 0$.
:::

The name comes from geometry. In a triangle, one side is never longer than the sum of the two other sides. On the number line, the path from 0 to $a$ and then on by $b$ has the length $|a| + |b|$. It ends at $a + b$, which is $|a + b|$ from 0. The path is longer when it turns back, and this happens when $a$ and $b$ have opposite signs.

::: example ex:abs-triangle-use (A bound with the triangle inequality)
Let $|x| \le 2$. Find an upper bound for $|x^2 - 3x + 1|$.

By @thm:abs-triangle used twice and @prop:abs-product,
$$|x^2 - 3x + 1| \le |x^2| + |3x| + 1 = |x|^2 + 3|x| + 1 \le 4 + 6 + 1 = 11.$$
The bound 11 is reached at $x = -2$: $4 + 6 + 1 = 11$. There all three terms are positive.
:::

::: pitfall pit:abs-minus-x (The bars do not remove minus signs)
A common error is "$|-x| = x$" or "$|a - b| = a + b$". The bars do not turn every minus sign into a plus sign. The rule is $|-x| = |x|$, and $|-x| = x$ holds only for $x \ge 0$. For $x = -3$, $|-x| = 3$, not $-3$. In the same way, $|a - b|$ is a distance, and $|a + b| = |a| + |b|$ holds only when $a$ and $b$ do not have opposite signs.
:::

::: check chk:abs-distance
1. Write $|2x + 5|$ without bars, in two cases.
2. Find the distance between $-3.5$ and 2, and between $-7$ and $-12$.
3. Write the sentence "the number $t$ is at most 4 units from $-2$" with absolute values.
4. Find $a$ and $b$ with $|a + b| < |a| + |b|$, and find $a$ and $b$ with $|a + b| = |a| + |b|$ and $a \ne b$.
:::
