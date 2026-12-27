---
title: Convex functions
---

The graph of $x^2$ bends upwards: each chord lies above the graph. This property is called convexity. It has a definition with no derivatives, and for a twice differentiable function it means $f'' \ge 0$.

::: definition def:convex-function (Convex function)
Let $I$ be an interval. A function $f : I \to \mathbb{R}$ is **convex** when
$$ f\big(tx + (1 - t)y\big) \le t f(x) + (1 - t) f(y) $$ {#eq:mvt-convex}
for all $x, y \in I$ and all $t \in [0, 1]$. It is **concave** when $-f$ is convex. It is strictly convex when the inequality is strict for $x \ne y$ and $0 < t < 1$.
:::

::: lean def:convex-function
:::

As $t$ runs from 0 to 1, the point $tx + (1 - t)y$ runs over the segment between $y$ and $x$. The right side of @eq:mvt-convex is the height of the chord from $(x, f(x))$ to $(y, f(y))$ above that point. So $f$ is convex when the graph lies below each of its chords, as in @fig:mvt-convex-chord. A line $mx + c$ is convex and concave, with equality in @eq:mvt-convex.

::: figure fig:mvt-convex-chord {fig=n1-convex-chord width=0.8}
A convex function $f(x) = \tfrac14 x^2 - \tfrac12 x + 1$ and its chord from $x = 0$ to $y = 3$. For $t = \tfrac13$ the point $z = tx + (1 - t)y = 2$ has the value $f(z) = 1$ on the graph, below the value $t f(x) + (1 - t) f(y) = \tfrac32$ on the chord.
:::

The definition compares slopes of chords. For $x < y$ in $I$, write $s(x, y) = \big(f(y) - f(x)\big)/(y - x)$ for the slope of the chord.

::: lemma lem:mvt-three-chords (Slopes of chords)
Let $f$ be convex on $I$, and let $x < z < y$ be points of $I$. Then
$$ s(x, z) \le s(x, y) \le s(z, y) . $$
Conversely, if $s(x, z) \le s(z, y)$ for all such points, then $f$ is convex.
:::

::: proof
Write $z = tx + (1 - t)y$ with $t = (y - z)/(y - x) \in (0, 1)$. Then $z - x = (1 - t)(y - x)$ and $y - z = t(y - x)$. Convexity says $f(z) \le t f(x) + (1 - t) f(y)$. Subtract $f(x)$ from both sides: $f(z) - f(x) \le (1 - t)\big(f(y) - f(x)\big)$. Divide by $z - x = (1 - t)(y - x)$ to get $s(x, z) \le s(x, y)$. Subtract the inequality from $f(y)$ instead: $f(y) - f(z) \ge t\big(f(y) - f(x)\big)$. Divide by $y - z = t(y - x)$ to get $s(x, y) \le s(z, y)$. For the converse, the inequality $s(x, z) \le s(z, y)$ reads $t\big(f(z) - f(x)\big) \le (1 - t)\big(f(y) - f(z)\big)$ after multiplication by $t(1 - t)(y - x)$, and this is $f(z) \le t f(x) + (1 - t) f(y)$.
:::

::: lean lem:mvt-three-chords
:::

::: proposition prop:convex-second-derivative (Convexity and derivatives)
Let $f$ be differentiable on an open interval $I$.

1. $f$ is convex on $I$ if and only if $f'$ is increasing on $I$.
2. If $f$ is twice differentiable on $I$, then $f$ is convex on $I$ if and only if $f''(x) \ge 0$ for all $x \in I$.
3. If $f$ is convex on $I$, then $f(x) \ge f(c) + f'(c)(x - c)$ for all $x, c \in I$: the graph lies above each tangent line.
:::

::: proof
1. Let $f$ be convex and $x < y$ in $I$. By @lem:mvt-three-chords, $s(x, z) \le s(x, y)$ for $x < z < y$. As $z \to x^+$ the left side tends to $f'(x)$, so $f'(x) \le s(x, y)$, since limits keep weak inequalities. In the same way, $s(x, y) \le s(z, y)$ and $z \to y^-$ give $s(x, y) \le f'(y)$. So $f'(x) \le f'(y)$. Conversely, let $f'$ be increasing and $x < z < y$. By @thm:mean-value, $s(x, z) = f'(\xi_1)$ and $s(z, y) = f'(\xi_2)$ with $\xi_1 < z < \xi_2$. So $s(x, z) \le s(z, y)$, and $f$ is convex by @lem:mvt-three-chords.
2. By @prop:derivative-sign-monotone applied to $f'$, the derivative $f'$ is increasing on $I$ if and only if $f'' \ge 0$ on $I$. Then use part 1.
3. For $x > c$, the proof of part 1 gives $f'(c) \le s(c, x)$; multiply by $x - c > 0$. For $x < c$, it gives $s(x, c) \le f'(c)$; multiply by $x - c < 0$, which turns the inequality. In both cases $f(x) - f(c) \ge f'(c)(x - c)$.
:::

::: lean prop:convex-second-derivative
:::

Part 3 says that a convex graph lies above its tangent lines, as in @fig:mvt-convex-tangent.

::: figure fig:mvt-convex-tangent {fig=n1-convex-tangent width=0.8}
The convex function of @fig:mvt-convex-chord with its tangent lines at $-1$, $1$ and $3$, drawn in colour. Each tangent line lies below the graph and touches it at one point.
:::

Part 2 decides convexity for many functions. The functions $x^2$ and $x^4$ are convex on $\mathbb{R}$, since $2 \ge 0$ and $12x^2 \ge 0$. The function $1/x$ is convex on $(0, \infty)$, with $(1/x)'' = 2/x^3 > 0$, and concave on $(-\infty, 0)$. The function $\sqrt x$ is concave on $(0, \infty)$, with $(\sqrt x)'' = -\tfrac14 x^{-3/2} < 0$. The function $|x|$ is convex, from the triangle inequality, but it has no derivative at 0. So @def:convex-function is more general than the test.

Convexity extends from two points to many. A sum $t_1 x_1 + \dots + t_n x_n$ with $t_i \ge 0$ and $t_1 + \dots + t_n = 1$ is a weighted mean of the numbers $x_i$. It lies between the smallest and the largest $x_i$, so it lies in each interval that contains all the $x_i$.

::: proposition prop:jensen-finite (Jensen's inequality)
Let $f$ be convex on an interval $I$. Let $x_1, \dots, x_n \in I$, and let $t_1, \dots, t_n \ge 0$ with $t_1 + \dots + t_n = 1$. Then
$$ f\Big(\sum_{i=1}^{n} t_i x_i\Big) \le \sum_{i=1}^{n} t_i f(x_i) . $$
:::

::: proof
By induction on $n$. For $n = 1$ both sides are $f(x_1)$. Let $n \ge 2$, and suppose the claim for $n - 1$ points. If $t_n = 1$, the other weights are 0 and both sides are $f(x_n)$. Otherwise $s = 1 - t_n > 0$. Let $y = \sum_{i < n} (t_i/s) x_i$, a weighted mean of $x_1, \dots, x_{n-1}$, so $y \in I$. Then $\sum_i t_i x_i = s y + t_n x_n$ with $s + t_n = 1$. By @def:convex-function and then by the claim for $n - 1$ points,
$$ f(s y + t_n x_n) \le s f(y) + t_n f(x_n) \le s \sum_{i < n} \frac{t_i}{s} f(x_i) + t_n f(x_n) = \sum_{i=1}^{n} t_i f(x_i) . $$
:::

::: lean prop:jensen-finite
:::

::: example ex:mvt-jensen (Means from Jensen's inequality)
Take all weights $t_i = 1/n$.

1. For $f(x) = x^2$, Jensen's inequality gives $\big(\tfrac1n \sum x_i\big)^2 \le \tfrac1n \sum x_i^2$: the square of the mean is at most the mean of the squares.
2. For $f(x) = 1/x$ on $(0, \infty)$ and positive numbers $x_i$, it gives $n / \sum x_i \le \tfrac1n \sum 1/x_i$. Turned around, this is $n / \sum (1/x_i) \le \tfrac1n \sum x_i$. The left side is the harmonic mean, so the harmonic mean is at most the arithmetic mean.
:::

With the concave function $\ln$ of Chapter 16, the same idea gives the inequality of the arithmetic and the geometric means; @exr:mvt-jensen-amgm carries it out.

::: check chk:mvt-convex
1. Is $x^4 - x$ convex on $\mathbb{R}$?
2. On which intervals is $x^3 - 3x$ convex, and on which is it concave?
3. Prove that $(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$ for all real $a, b, c$.
:::
