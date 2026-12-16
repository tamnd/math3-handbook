---
title: "The triangle inequality"
---

Walk 3 steps to the right on the number line, and then 2 more steps. You end 5 steps from where you started. Now walk 3 steps to the right and then 5 steps to the left. You walked 8 steps, but you end only 2 steps from the start. The distance from the start is at most the number of steps you walked, and it is less when the steps go in opposite directions.

## The inequality

@fig:ieq-triangle-steps draws the two walks. A step $a$ followed by a step $b$ ends at $a + b$, so the distance from the start is $|a + b|$, while the walk has the length $|a| + |b|$.

::: figure fig:ieq-triangle-steps {fig=s24-ieq-triangle-steps width=0.9}
Two walks of a step $a$ followed by a step $b$. Top: $a = 3$ and $b = 2$ go the same way, and the walk ends at $|a + b| = 5 = |a| + |b|$. Bottom: $a = 3$ and $b = -5$ go opposite ways, the second step walks back, and the walk ends at $-2$, so $|a + b| = 2 < |a| + |b| = 8$.
:::

::: theorem thm:ieq-triangle (The triangle inequality for absolute values)
For all real numbers $a$ and $b$,
$$ |a + b| \le |a| + |b|. $$
Equality holds exactly when $ab \ge 0$, that is, when $a$ and $b$ do not have opposite signs.
:::

::: proof
For every number $u$ we have $-|u| \le u \le |u|$, since $|u|$ is $u$ or $-u$ and is not negative. So
$$ -|a| \le a \le |a|, \qquad -|b| \le b \le |b|. $$
Adding the two chains (the third rule of @prop:ieq-rules) gives
$$ -\left(|a| + |b|\right) \le a + b \le |a| + |b|. $$
By @prop:ieq-abs-interval with $\le$ and $r = |a| + |b|$, this says $|a + b| \le |a| + |b|$. (If $|a| + |b| = 0$, then $a = b = 0$, and both sides are 0.)

For the equality, both sides are not negative, so by @prop:ieq-squares we may compare their squares:
$$ |a + b|^2 = a^2 + 2ab + b^2, \qquad \left(|a| + |b|\right)^2 = a^2 + 2|ab| + b^2. $$
These are equal exactly when $ab = |ab|$, that is, when $ab \ge 0$.
:::

This is the **triangle inequality for absolute values**. The name comes from the plane. S12 showed that each side of a triangle is shorter than the sum of the other two, the [[triangle-inequality|triangle inequality]] for sides, and @sec:modulus of S23 showed the same for complex numbers, $|z + w| \le |z| + |w|$. On the number line the triangle is flat: its three corners are 0, $a$ and $a + b$.

The inequality extends to more terms. For three numbers, $|a + b + c| \le |a + b| + |c| \le |a| + |b| + |c|$, by the theorem used twice, and in the same way for any number of terms.

## Two forms that follow

::: corollary cor:ieq-distances (Distances through a third point)
For all real numbers $x$, $y$ and $z$,
$$ |x - z| \le |x - y| + |y - z|. $$
:::

::: proof
Apply @thm:ieq-triangle to $a = x - y$ and $b = y - z$, whose sum is $x - z$.
:::

In words: the distance from $x$ to $z$ is at most the distance from $x$ to $y$ plus the distance from $y$ to $z$. A detour through $y$ is never shorter.

::: corollary cor:ieq-reverse (The reverse triangle inequality)
For all real numbers $a$ and $b$,
$$ \big| |a| - |b| \big| \le |a - b|. $$
:::

::: proof
Write $a = (a - b) + b$. By @thm:ieq-triangle, $|a| \le |a - b| + |b|$, so $|a| - |b| \le |a - b|$. Swapping $a$ and $b$ gives $|b| - |a| \le |b - a| = |a - b|$. So the number $|a| - |b|$ and its negative are both at most $|a - b|$, and that is the claim.
:::

The reverse form gives a lower bound. If $|x| \le 1$, then $|x^2 - 4| \ge 4 - |x|^2 \ge 4 - 1 = 3$. A lower bound for the bottom of a fraction is an upper bound for the fraction: for $|x| \le 1$,
$$ \left|\frac{1}{x^2 - 4}\right| \le \frac{1}{3}. $$

::: pitfall pit:ieq-minus (The wrong sign)
It is tempting to write $|a - b| \le |a| - |b|$. This is false: for $a = 1$ and $b = -1$ the left side is 2 and the right side is 0. The correct upper bound is $|a - b| \le |a| + |b|$, from @thm:ieq-triangle with $-b$ in place of $b$. A minus sign inside the bars becomes a plus sign outside.
:::

## How close is close enough?

Suppose that $x$ is close to 2. How close is $x^2$ to 4? This question is the first step toward the limits of Chapter 8 and N1.

::: example ex:ieq-bound-square (A bound near a point)
Let $|x - 2| < 0.1$. Factor the difference: $|x^2 - 4| = |x - 2|\,|x + 2|$. The first factor is less than 0.1. For the second, write $x + 2 = (x - 2) + 4$ and use the triangle inequality:
$$ |x + 2| \le |x - 2| + 4 < 0.1 + 4 = 4.1. $$
So $|x^2 - 4| < 0.1 \cdot 4.1 = 0.41$. When $x$ is within 0.1 of 2, the square $x^2$ is within 0.41 of 4.
:::

@fig:ieq-window shows this as a window on the graph. The bound is close to the truth: at $x = 2.1$ the square is $4.41$. The same steps work for every distance. If $|x - 2| < d$ with $d \le 1$, then $|x + 2| < 5$, and $|x^2 - 4| < 5d$. To get $x^2$ within 0.001 of 4, it is enough that $x$ is within 0.0002 of 2.

::: figure fig:ieq-window {fig=s24-ieq-window width=0.9}
Left: the graph of $y = x^2$, with a small box around the point $(2, 4)$. Right: the box enlarged. For $1.9 < x < 2.1$, the values of $x^2$ lie between 3.61 and 4.41, inside the band from 3.59 to 4.41 that the estimate $|x^2 - 4| < 0.41$ gives.
:::

::: example ex:ieq-bound-poly (A bound on an interval)
How large can $|x^3 - 2x + 1|$ be for $-2 \le x \le 2$? By the triangle inequality with three terms,
$$ |x^3 - 2x + 1| \le |x|^3 + 2|x| + 1 \le 8 + 4 + 1 = 13. $$
The bound is quick, but it may be larger than the true largest value. Here the value at $x = 2$ is 5 and the value at $x = -2$ is $-3$. A bound need not be the best one to be useful.
:::

::: check chk:ieq-triangle
1. Find numbers $a$ and $b$ with $|a + b| < |a| + |b|$, and numbers with $|a + b| = |a| + |b|$.
2. Let $|x - 3| < 0.01$. Prove that $|x^2 - 9| < 0.0601$.
3. Prove that $|x| \le 2$ implies $|x^2 + x - 1| \le 7$.
4. Use @cor:ieq-reverse to show that $|x - 5| < 1$ implies $|x| > 4$.
:::
