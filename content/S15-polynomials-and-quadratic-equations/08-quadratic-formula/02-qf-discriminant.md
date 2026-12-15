---
title: The discriminant
---

The number $b^2 - 4ac$ sits under the square root in the formula. If it is negative, the root does not exist, and the formula gives nothing. If it is 0, the sign $\pm$ adds and subtracts 0. So this one number decides how many roots there are.

::: definition def:qf-discriminant (Discriminant)
The **discriminant** of the quadratic polynomial $ax^2 + bx + c$, and of the equation $ax^2 + bx + c = 0$, is the number
$$ D = b^2 - 4ac. $$
:::

The word comes from the Latin for "to tell apart": the discriminant tells the three cases apart. Some books write $\Delta$ (the Greek capital delta) in the place of $D$.

## Two roots, one root or none

::: theorem thm:qf-discriminant (The number of roots)
Let $a \ne 0$, and let $D = b^2 - 4ac$ be the discriminant of $ax^2 + bx + c = 0$.

1. If $D > 0$, the equation has exactly two different roots, $\frac{-b + \sqrt{D}}{2a}$ and $\frac{-b - \sqrt{D}}{2a}$.
2. If $D = 0$, the equation has exactly one root, $-\frac{b}{2a}$.
3. If $D < 0$, the equation has no root.
:::

::: proof
By @prop:cs-equivalent the equation has the same solutions as $\left(x + \frac{b}{2a}\right)^2 = \frac{D}{4a^2}$. The denominator $4a^2$ is positive, because $a \ne 0$. So $\frac{D}{4a^2}$ has the same sign as $D$. Now @prop:cs-shifted-square with $h = \frac{b}{2a}$ and $k = \frac{D}{4a^2}$ gives three cases.

If $D > 0$, then $k > 0$, and there are exactly two solutions. @thm:qf-formula gives them. They are different, because they differ by $\frac{2\sqrt{D}}{2a} = \frac{\sqrt{D}}{a} \ne 0$.

If $D = 0$, then $k = 0$, and the only solution is $x = -h = -\frac{b}{2a}$.

If $D < 0$, then $k < 0$, and there is no solution.
:::

::: example ex:qf-count
How many roots has each equation? Do not solve.

(a) $2x^2 - 7x + 3 = 0$: $D = 49 - 24 = 25 > 0$. Two roots.

(b) $x^2 - 6x + 9 = 0$: $D = 36 - 36 = 0$. One root, $x = 3$.

(c) $x^2 + x + 1 = 0$: $D = 1 - 4 = -3 < 0$. No root.

(d) $3x^2 + 5x - 7 = 0$: $D = 25 + 84 = 109 > 0$. Two roots.
:::

In (d) we did not compute $\sqrt{109}$. A glance at the signs is enough: when $a$ and $c$ have opposite signs, $-4ac$ is positive, so $D = b^2 - 4ac > 0$. Every equation in which $a$ and $c$ have opposite signs has two roots. @fig:qf-three-cases shows the three cases with graphs.

::: figure fig:qf-three-cases {fig=s15-qf-three-cases width=1}
Three graphs with $a = 1$ and $b = -4$. (a) $y = x^2 - 4x + 3$, with $D = 4 > 0$, crosses the $x$-axis twice, at 1 and 3. (b) $y = x^2 - 4x + 4$, with $D = 0$, touches it once, at 2. (c) $y = x^2 - 4x + 5$, with $D = -4 < 0$, stays above it.
:::

The roots of $ax^2 + bx + c = 0$ are the numbers where the graph of $y = ax^2 + bx + c$ meets the $x$-axis. Chapter 9 explains why the graph has this shape. Here it is enough that a cup can cross a line twice, touch it once, or miss it.

::: pitfall pit:qf-minus-square
The discriminant has $b^2$, and $b^2$ is never negative. For $b = -4$, $b^2 = (-4)^2 = 16$, not $-16$. On a calculator, $-4^2$ often means $-(4^2) = -16$, so type $(-4)^2$ with brackets.
:::

::: pitfall pit:qf-negative-c
When $c$ is negative, $-4ac$ changes sign. For $x^2 + 2x - 3 = 0$: $D = 4 - 4 \cdot 1 \cdot (-3) = 4 + 12 = 16$. The wrong value $4 - 12 = -8$ would say that there is no root, but $x = 1$ is a root.
:::

## The double root

When $D = 0$, the completed square form of Chapter 7 has $k = -\frac{D}{4a} = 0$. So
$$ ax^2 + bx + c = a\left(x + \frac{b}{2a}\right)^2 = a(x - r)^2, \quad\text{with}\quad r = -\frac{b}{2a}. $$
The polynomial is $a$ times a square. The factor $x - r$ appears twice.

::: definition def:qf-double-root (Double root)
If $ax^2 + bx + c = a(x - r)^2$ with $a \ne 0$, then $r$ is a **double root** of the polynomial and of the equation $ax^2 + bx + c = 0$.
:::

So a quadratic equation has a double root exactly when its discriminant is 0. For example, $4x^2 - 12x + 9 = (2x - 3)^2 = 4\left(x - \frac{3}{2}\right)^2$ has the double root $\frac{3}{2}$, and $D = 144 - 144 = 0$.

Why "double"? Change the constant term a little. The equation $x^2 - 6x + 9 = 0$ has the double root 3. The equation $x^2 - 6x + 8.99 = 0$ has the two roots $3 \pm 0.1$, that is, 2.9 and 3.1. As the constant term grows to 9, the two roots move together and meet at 3. In a sense the double root is two roots in one place. Chapter 11 counts a double root twice, and Chapter 12 uses double roots to find tangent lines (@def:sys-tangent).

## Symmetry of the two roots

The formula writes the two roots as
$$ x = -\frac{b}{2a} \pm \frac{\sqrt{D}}{2a}. $$
So the roots lie on the two sides of the number $-\frac{b}{2a}$, at the same distance $\frac{\sqrt{D}}{2|a|}$ from it (@fig:qf-symmetric). The number $-\frac{b}{2a}$ is the mean of the two roots. When $D$ shrinks to 0, the distance shrinks to 0, and the two roots meet in the double root.

::: figure fig:qf-symmetric {fig=s15-qf-symmetric width=0.85}
The two roots on the number line. Both lie at the distance $\frac{\sqrt{D}}{2|a|}$ from the centre $-\frac{b}{2a}$, one on each side. Their mean is $-\frac{b}{2a}$.
:::

For $2x^2 + 3x - 1 = 0$ the centre is $-\frac{3}{4}$, and the distance is $\frac{\sqrt{17}}{4} \approx 1.03$. The roots are $-0.75 + 1.03 = 0.28$ and $-0.75 - 1.03 = -1.78$.

## Equations with a parameter

Often a coefficient is a letter, a *parameter*, and we ask for which values the equation has a given number of roots. The discriminant answers without solving.

::: example ex:qf-parameter
For which numbers $k$ has $x^2 + kx + 9 = 0$ a double root?

$D = k^2 - 36$. A double root needs $D = 0$, so $k^2 = 36$ and $k = 6$ or $k = -6$. For $k = 6$ the equation is $(x + 3)^2 = 0$, with the double root $-3$. For $k = -6$ it is $(x - 3)^2 = 0$, with the double root 3.

The equation has two roots when $k^2 > 36$, that is, when $k > 6$ or $k < -6$. It has no root when $-6 < k < 6$. @fig:qf-family shows three members of the family.
:::

::: figure fig:qf-family {fig=s15-qf-family width=0.8}
The graphs of $y = x^2 + kx + 9$ for $k = -8$, $k = -6$ and $k = -4$. For $k = -8$ ($D = 28$) the graph crosses the $x$-axis twice. For $k = -6$ ($D = 0$) it touches it at 3. For $k = -4$ ($D = -20$) it misses it.
:::

::: example ex:qf-parameter-a
For which numbers $m$ has $mx^2 - 4x + 1 = 0$ two roots?

If $m = 0$, the equation is $-4x + 1 = 0$. It is linear, with the one root $\frac{1}{4}$. If $m \ne 0$, it is quadratic with $D = 16 - 4m$. Two roots need $D > 0$, so $m < 4$. The answer is: $m < 4$ and $m \ne 0$.
:::

The case $m = 0$ needs its own line, because the theorem is only for $a \ne 0$.

## Real roots in the (b, c) plane

Take the equations $x^2 + bx + c = 0$ with $a = 1$. Each pair $(b, c)$ is a point of a plane. The discriminant $b^2 - 4c$ is at least 0 exactly when $c \le \frac{b^2}{4}$. So the equations with roots are the points on or below the curve $c = \frac{b^2}{4}$ (@fig:qf-bc-plane). On the curve the root is double. Above the curve there is no root.

::: figure fig:qf-bc-plane {fig=s15-qf-bc-plane width=0.75}
Each equation $x^2 + bx + c = 0$ is a point $(b, c)$. On or below the curve $c = \frac{b^2}{4}$ the equation has roots; on the curve the root is double. Above the curve it has no root. The point $(-4, 3)$ lies below the curve, and $x^2 - 4x + 3 = 0$ has the roots 1 and 3.
:::

::: check chk:qf-discriminant
1. Compute the discriminant, and give the number of roots: (a) $x^2 - 3x - 10 = 0$ (b) $4x^2 + 4x + 1 = 0$ (c) $2x^2 - x + 3 = 0$.
2. For which $c$ has $x^2 - 8x + c = 0$ a double root? What is the root?
3. Explain without computing why $5x^2 + 17x - 2 = 0$ has two roots.
4. For which $k$ has $kx^2 + 2x + 1 = 0$ exactly one root? (Do not forget $k = 0$.)
:::
