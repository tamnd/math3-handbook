---
title: "Restricting the domain"
---

The square $x \mapsto x^2$ is not one-to-one, so it has no inverse. But the right half of its graph passes the horizontal line test. If we keep only the inputs $x \ge 0$, the new function has an inverse, and this inverse is the square root. In this section we cut domains in this way.

## Restrictions

::: definition def:finv-restriction (Restriction)
Let $f$ be a function, and let $D$ be a set of numbers in its domain. The restriction of $f$ to $D$ is the function with the domain $D$ and the same rule as $f$.
:::

**Restrictions** keep the rule and make the domain smaller. The graph of a restriction is the part of the graph of $f$ above $D$. A restriction of a one-to-one function is one-to-one. A function that is not one-to-one can have restrictions that are one-to-one, and these restrictions have inverses.

::: example ex:finv-square-root (The square root as an inverse)
Let $s$ be the restriction of $x \mapsto x^2$ to $[0, \infty)$. By @prop:finv-square-increasing, $s$ is increasing, so it is one-to-one by @prop:finv-monotone. Its range is $[0, \infty)$, since each $y \ge 0$ equals $s(\sqrt y)$. For $y \ge 0$, the number $s^{-1}(y)$ is the $x \ge 0$ with $x^2 = y$. This is the definition of $\sqrt y$. So $s^{-1}(x) = \sqrt x$ with the domain $[0, \infty)$.

The restriction of $x \mapsto x^2$ to $(-\infty, 0]$ is also one-to-one. Its inverse takes $y \ge 0$ to the $x \le 0$ with $x^2 = y$, that is, to $-\sqrt y$. @fig:finv-restrict shows both restrictions and both inverses.
:::

::: figure fig:finv-restrict {fig=s17-finv-restrict width=1}
(a) The right half of the parabola $y = x^2$ (solid) and its mirror image $y = \sqrt x$ (dashed). (b) The left half of the parabola (solid) and its mirror image $y = -\sqrt x$ (dashed). The mirror line $y = x$ is dotted.
:::

The two cancel rules of @prop:finv-cancel for the restriction $s$ read $\sqrt{x^2} = x$ for $x \ge 0$, and $(\sqrt x)^2 = x$ for $x \ge 0$. The first rule needs the restriction. For $x < 0$, @prop:surd-sqrt-square gives $\sqrt{x^2} = |x| = -x$. This is the pitfall of Chapter 5 again: the square root undoes the square only on $[0, \infty)$.

## Quadratic functions

The graph of a quadratic function is a parabola, and its mirror line through the vertex splits it into two halves. Each half passes the horizontal line test. In vertex form the inverse of each half is easy to find.

::: proposition prop:finv-quadratic (The inverse of half a parabola)
Let $a > 0$, and let $f(x) = a(x - p)^2 + q$ on the domain $[p, \infty)$. Then $f$ is increasing, its range is $[q, \infty)$, and
$$ f^{-1}(x) = p + \sqrt{\frac{x - q}{a}}, \qquad x \ge q. $$
:::

::: proof
Let $p \le x_1 < x_2$. Then $0 \le x_1 - p < x_2 - p$. By @prop:finv-square-increasing, $(x_1 - p)^2 < (x_2 - p)^2$. Multiply by $a > 0$ and add $q$: $f(x_1) < f(x_2)$. So $f$ is increasing.

Let $y \ge q$. We solve $y = a(x - p)^2 + q$ with $x \ge p$. The equation gives $(x - p)^2 = \frac{y - q}{a}$, and the right side is at least 0. Since $x - p \ge 0$, we get $x - p = \sqrt{\frac{y - q}{a}}$, the only solution with $x \ge p$. So each $y \ge q$ is a value of $f$, exactly once. For $y < q$ there is no solution, since $a(x - p)^2 \ge 0$. So the range is $[q, \infty)$, and $f^{-1}(y) = p + \sqrt{\frac{y - q}{a}}$.
:::

::: example ex:finv-quadratic (Two halves of one parabola)
Let $f(x) = x^2 - 4x + 1$. Find the inverses of its restrictions to $[2, \infty)$ and to $(-\infty, 2]$.

Complete the square: $f(x) = (x - 2)^2 - 3$, with the vertex $(2, -3)$. By @prop:finv-quadratic with $a = 1$, $p = 2$ and $q = -3$, the restriction to $[2, \infty)$ has the inverse $2 + \sqrt{x + 3}$ for $x \ge -3$.

On $(-\infty, 2]$ we solve $(x - 2)^2 = y + 3$ with $x - 2 \le 0$. This gives $x - 2 = -\sqrt{y + 3}$. So the restriction to $(-\infty, 2]$ has the inverse $2 - \sqrt{x + 3}$ for $x \ge -3$. @fig:finv-quad shows both halves with their inverses. Check: $f(5) = 6$, and $2 + \sqrt{6 + 3} = 5$; $f(-1) = 6$, and $2 - \sqrt{9} = -1$.
:::

::: figure fig:finv-quad {fig=s17-finv-quad width=1}
(a) The right half of $y = (x - 2)^2 - 3$ (solid) and its inverse $y = 2 + \sqrt{x + 3}$ (dashed). (b) The left half (solid) and its inverse $y = 2 - \sqrt{x + 3}$ (dashed). The vertex $(2, -3)$ goes to the point $(-3, 2)$.
:::

The choice of the restriction is ours, but some choices are natural. For the square we keep $x \ge 0$, so that the inverse is the usual square root. For a quadratic we keep one side of the vertex. Any smaller interval on one side of the vertex also works, but it gives a smaller domain for no gain.

## Restrictions in daily life

Models often restrict the domain for a reason of meaning. A ball falls from a height of 45 m. After $t$ seconds its height is about $h(t) = 45 - 5t^2$ metres. The formula makes sense for every real $t$, but the model holds only while the ball falls, for $0 \le t \le 3$. On $[0, 3]$ the function $h$ is decreasing, so it is one-to-one. Its inverse gives the time when the ball has the height $h$: from $5t^2 = 45 - h$ and $t \ge 0$ we get $t = \sqrt{\frac{45 - h}{5}}$, for $0 \le h \le 45$. For example, the ball passes the height 25 m after $\sqrt 4 = 2$ seconds.

::: pitfall pit:finv-forget-restriction (Keep the restriction)
The formula $2 + \sqrt{x + 3}$ belongs to the right half of the parabola of @ex:finv-quadratic. It is wrong to say that it is the inverse of $x^2 - 4x + 1$ on all of $\mathbb{R}$: that function has no inverse. Always state the domain of the restriction, and check the answer on it. For example, $2 + \sqrt{f(0) + 3} = 2 + 2 = 4$, not 0, since 0 is not in $[2, \infty)$.
:::

::: check chk:finv-restrict
1. Find the inverse of the restriction of $f(x) = (x + 1)^2$ to $[-1, \infty)$, with its domain.
2. Find the inverse of the restriction of $f(x) = x^2 + 6x + 5$ to $(-\infty, -3]$.
3. The restriction of $|x|$ to which interval has the inverse $x \mapsto -x$ on $[0, \infty)$?
:::
