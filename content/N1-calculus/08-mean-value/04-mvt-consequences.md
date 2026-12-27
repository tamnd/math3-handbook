---
title: What the derivative says about the function
---

The mean value theorem turns facts about $f'$ into facts about $f$. If we know a bound or the sign of $f'$ on an interval, then @eq:mvt-mean-value gives the same bound or sign for each chord, and so for the differences $f(y) - f(x)$.

::: proposition prop:zero-derivative-constant (Zero derivative)
Let $f$ be continuous on an interval $I$ and differentiable with $f'(x) = 0$ at each inner point $x$ of $I$. Then $f$ is constant on $I$.
:::

::: proof
Let $x < y$ be points of $I$. All points between $x$ and $y$ are inner points of $I$. By @thm:mean-value there is a $c \in (x, y)$ with $f(y) - f(x) = f'(c)(y - x) = 0$. So $f(x) = f(y)$ for all $x, y \in I$.
:::

::: lean prop:zero-derivative-constant
:::

::: corollary cor:mvt-same-derivative (Equal derivatives)
If $f$ and $g$ are differentiable on an interval $I$ with $f' = g'$, then $f - g$ is constant on $I$.
:::

::: proof
Apply @prop:zero-derivative-constant to $f - g$, whose derivative is $f' - g' = 0$.
:::

::: lean cor:mvt-same-derivative
:::

So a function on an interval is fixed by its derivative and one value. If $f'(x) = 3x^2$ on $\mathbb{R}$ and $f(1) = 2$, then $f - x^3$ is constant, and the constant is $f(1) - 1 = 1$. So $f(x) = x^3 + 1$. Chapter 11 uses this to compute integrals.

::: pitfall pit:mvt-interval-needed
The interval in @prop:zero-derivative-constant cannot be replaced by any set. The function $f(x) = x/|x|$ on $\mathbb{R} \setminus \{0\}$ has the derivative 0 at each point, but $f(-1) = -1$ and $f(1) = 1$. Its domain consists of two intervals, and $f$ is constant on each of them.
:::

The sign of $f'$ gives the direction of $f$. We say that $f$ is increasing on $I$ when $x < y$ implies $f(x) \le f(y)$ for all $x, y \in I$, and decreasing when $x < y$ implies $f(x) \ge f(y)$. The strict forms are those of @def:strictly-monotone.

::: proposition prop:derivative-sign-monotone (The sign of the derivative)
Let $f$ be continuous on an interval $I$ and differentiable at each inner point of $I$.

1. If $f' \ge 0$ at the inner points, then $f$ is increasing on $I$; if $f' > 0$ there, then $f$ is strictly increasing on $I$.
2. If $f' \le 0$ at the inner points, then $f$ is decreasing on $I$; if $f' < 0$ there, then $f$ is strictly decreasing on $I$.
3. If $f$ is increasing on $I$, then $f'(x) \ge 0$ at each inner point $x$.
:::

::: proof
Let $x < y$ in $I$. By @thm:mean-value, $f(y) - f(x) = f'(c)(y - x)$ for some $c \in (x, y)$, an inner point. If $f'(c) \ge 0$ the difference is $\ge 0$, and if $f'(c) > 0$ it is $> 0$. This proves 1, and 2 is the same with the signs reversed. For 3, if $f$ is increasing, then the quotient $\big(f(x + h) - f(x)\big)/h$ is $\ge 0$ for $h > 0$ and for $h < 0$, since the numerator has the sign of $h$. Its limit $f'(x)$ is then $\ge 0$.
:::

::: lean prop:derivative-sign-monotone
:::

@fig:mvt-monotone-sign shows the proposition for a cubic polynomial.

::: figure fig:mvt-monotone-sign {fig=n1-monotone-sign width=0.8}
Above, the graph of $f(x) = \tfrac13 x^3 - x^2 - 3x$. Below, its derivative $f'(x) = x^2 - 2x - 3 = (x + 1)(x - 3)$, with its sign. Where $f' > 0$, on $(-\infty, -1)$ and on $(3, \infty)$, the function $f$ rises; there its graph is drawn in colour. Where $f' < 0$, on $(-1, 3)$, it falls.
:::

The converse of the strict form fails: $x^3$ is strictly increasing, but its derivative is 0 at 0. A strictly increasing function has $f' \ge 0$ by part 3, and no more. A positive derivative at a single point is not enough either: @exr:mvt-positive-at-point gives a function with $f'(0) > 0$ that is not increasing on any interval around 0.

The proposition finds the local extrema between critical points. In @fig:mvt-monotone-sign, $f$ rises on $(-\infty, -1]$ and falls on $[-1, 3]$, so it has a local maximum at $-1$. It falls on $[-1, 3]$ and rises on $[3, \infty)$, so it has a local minimum at 3. This is the first derivative test: a local maximum where $f'$ changes from $+$ to $-$, and a local minimum where it changes from $-$ to $+$.

::: example ex:mvt-bernoulli (Bernoulli's inequality)
For each integer $n \ge 1$ and each $x > -1$ we have $(1 + x)^n \ge 1 + nx$. Let $g(x) = (1 + x)^n - 1 - nx$ on $(-1, \infty)$. Then $g'(x) = n\big((1 + x)^{n - 1} - 1\big)$. This is $\le 0$ for $-1 < x \le 0$ and $\ge 0$ for $x \ge 0$. So $g$ decreases on $(-1, 0]$ and increases on $[0, \infty)$, and $g(x) \ge g(0) = 0$ for all $x > -1$.
:::

A bound on $|f'|$ gives a bound on how fast $f$ changes.

::: proposition prop:mvt-lipschitz (A bound on the derivative)
Let $f$ be continuous on an interval $I$ and differentiable at its inner points, with $|f'(x)| \le M$ there. Then $|f(x) - f(y)| \le M|x - y|$ for all $x, y \in I$.
:::

::: proof
For $x \ne y$, @thm:mean-value gives a $c$ between $x$ and $y$ with $|f(x) - f(y)| = |f'(c)|\,|x - y| \le M|x - y|$.
:::

::: lean prop:mvt-lipschitz
:::

For example, $|x^3 - y^3| \le 3|x - y|$ for $x, y \in [-1, 1]$, since $|3t^2| \le 3$ there. A function with this property for some $M$ is called Lipschitz. By @exr:cont-lipschitz it is uniformly continuous. Chapter 13 uses this bound to prove that Newton's method converges.

::: check chk:mvt-consequences
1. Prove that $x^3 + x$ is strictly increasing on $\mathbb{R}$.
2. Find the intervals on which $x^3 - 12x$ increases and those on which it decreases, and its local extrema.
3. Let $f'(x) = 2x + 1$ on $\mathbb{R}$ and $f(0) = 3$. Find $f$.
:::
