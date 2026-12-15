---
title: The greatest and the least value
---

A function can have a largest value, a smallest value, both, or neither. For a quadratic function the vertex of its parabola decides. In this section we make the words precise and prove the answer for every quadratic function.

## Greatest and least

::: definition def:mm-values (Greatest and least value)
Let $f$ be a function, and let $S$ be a set of numbers where $f$ is defined.

1. A number $M$ is the **maximum value** (or the greatest value) of $f$ on $S$ if $f(x) \le M$ for every $x$ in $S$, and $f(x_0) = M$ for at least one $x_0$ in $S$.
2. A number $m$ is the **minimum value** (or the least value) of $f$ on $S$ if $f(x) \ge m$ for every $x$ in $S$, and $f(x_0) = m$ for at least one $x_0$ in $S$.

When $S$ is not given, $S$ is the set of all real numbers.
:::

The definition has two parts, and both are necessary. For $f(x) = x^2$, every value is at least $-1$, but $-1$ is not the least value: no $x$ gives $x^2 = -1$. The least value is $0$, at $x = 0$.

The answer to a problem of maximum or minimum has two parts: the value and the place. In the pen of the chapter opening, the greatest area is $200\ \text{m}^2$, and it occurs at the width $x = 10$ m.

::: pitfall pit:mm-value-place
Do not mix the value and the place. For $f(x) = (x - 3)^2 + 2$, the least value is $2$, and it occurs at $x = 3$. The answer "the least value is 3" is wrong.
:::

## Quadratic functions

Chapter 7 found the least value of $a(x - h)^2 + k$ for $a > 0$ (@prop:cs-least). Now we add the general form and the question of the other end.

::: theorem thm:mm-quadratic-extreme (Extreme values of a quadratic function)
Let $f(x) = ax^2 + bx + c$ with $a \ne 0$, let $D = b^2 - 4ac$, and let $h = -\frac{b}{2a}$.

1. If $a > 0$, then the minimum value of $f$ is $f(h) = -\frac{D}{4a}$, and it occurs only at $x = h$. The function $f$ has no maximum value.
2. If $a < 0$, then the maximum value of $f$ is $f(h) = -\frac{D}{4a}$, and it occurs only at $x = h$. The function $f$ has no minimum value.
:::

::: proof
By @prop:cs-general-form, $f(x) = a(x - h)^2 + k$ with $k = -\frac{D}{4a}$, and $f(h) = k$.

1. Let $a > 0$. By @prop:cs-least, $f(x) \ge k$ for every $x$, with equality only at $x = h$. So $k$ is the minimum value. Suppose that $f$ had a maximum value $M$. Then $M \ge f(h) = k$. Let $t = \sqrt{\frac{M - k}{a}} + 1$. Then $t > \sqrt{\frac{M - k}{a}} \ge 0$, so $t^2 > \frac{M - k}{a}$, and
$$ f(h + t) = at^2 + k > (M - k) + k = M. $$
This is not possible, because $M$ is the greatest value. So $f$ has no maximum value.

2. Let $a < 0$. Then $-f(x) = (-a)x^2 - bx - c$ has the leading coefficient $-a > 0$ and the same $h$. By part 1, $-f$ has the minimum value $-k$, only at $h$, and no maximum value. So $f$ has the maximum value $k$, only at $h$, and no minimum value.
:::

The theorem says what @fig:mm-values shows. An upward parabola has a lowest point, its vertex, and it rises with no end on both sides. A downward parabola has a highest point and falls with no end.

::: figure fig:mm-values {fig=s15-mm-values width=1}
(a) For $a > 0$, the vertex is the lowest point, and the dashed line $y = k$ is below the whole graph except the vertex. The graph rises with no upper limit. (b) For $a < 0$, the vertex is the highest point.
:::

To find the extreme value in practice, compute $h = -\frac{b}{2a}$, and then compute $f(h)$ directly. The formula $-\frac{D}{4a}$ gives the same number, but direct computation has fewer chances of a sign error.

::: example ex:mm-find
(a) $f(x) = x^2 - 6x + 11$. Here $a = 1 > 0$ and $h = 3$. The minimum value is $f(3) = 9 - 18 + 11 = 2$, at $x = 3$. There is no maximum value.

(b) $g(x) = -3x^2 + 12x - 5$. Here $a = -3 < 0$ and $h = \frac{-12}{-6} = 2$. The maximum value is $g(2) = -12 + 24 - 5 = 7$, at $x = 2$. There is no minimum value.

(c) $p(x) = (x - 1)(x - 5)$. The roots are $1$ and $5$, so by @prop:par-factored-axis the vertex is at $x = 3$. The minimum value is $p(3) = 2 \cdot (-2) = -4$.
:::

## A substitution

The same theorem helps with some functions that are not quadratic.

::: example ex:mm-quartic
Find the least value of $q(x) = x^4 - 4x^2 + 1$.

Put $t = x^2$. Then $q(x) = t^2 - 4t + 1 = (t - 2)^2 - 3$. So $q(x) \ge -3$ for every $x$, with equality when $t = x^2 = 2$, that is, when $x = \sqrt2$ or $x = -\sqrt2$. The least value is $-3$, and it occurs at two places.
:::

::: example ex:mm-quartic-edge
Find the least value of $r(x) = x^4 + 2x^2 + 3$.

With $t = x^2$: $r = t^2 + 2t + 3 = (t + 1)^2 + 2$. The vertex of this parabola in $t$ is at $t = -1$. But $t = x^2$ is never negative, so $t = -1$ is not allowed. For $t \ge 0$ we have $(t + 1)^2 \ge 1$, so $r \ge 3$, with equality at $t = 0$, that is, at $x = 0$. The least value is $3$, not $2$.
:::

::: pitfall pit:mm-forbidden-vertex
After a substitution, check that the vertex is an allowed value of the new variable. In @ex:mm-quartic-edge the vertex $t = -1$ is not a value of $x^2$, and the answer $2$ would be wrong. Section 5 treats such restrictions in general.
:::

::: check chk:mm-values
1. Find the greatest or the least value, and where it occurs: (a) $x^2 + 10x$ (b) $-x^2 + 4x + 5$ (c) $2x^2 - 2x + 1$.
2. Does $f(x) = 7 - 2x^2$ have a minimum value? A maximum value?
3. The number $-1$ is less than every value of $x^2 + 1$. Why is it not the least value of $x^2 + 1$?
4. Find the least value of $(x^2 - 3)^2 + 1$ and of $(x^2 + 3)^2 + 1$.
:::
