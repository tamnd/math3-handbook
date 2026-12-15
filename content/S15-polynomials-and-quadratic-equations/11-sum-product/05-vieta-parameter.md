---
title: "Equations with a parameter"
---

Many problems give an equation with a letter $m$ in its coefficients, such as $x^2 - 2(m + 1)x + m^2 + 3 = 0$. The letter $m$ is a parameter, as in S11: for each value of $m$ we get one equation. The problem asks for the values of $m$ for which the roots have some property. In this section we solve such problems with Vieta's formulas, and we watch the discriminant.

## A method

A problem with a parameter has three steps.

1. Find the values of $m$ for which the equation is quadratic and has roots: $a \ne 0$ and $D \ge 0$ (or $D > 0$ when the problem asks for two different roots).
2. Write the condition on the roots with $S$ and $P$, and so with $m$. Solve for $m$.
3. Keep only the values of $m$ from step 2 that satisfy step 1.

@fig:vieta-family shows why step 1 matters. For some values of the parameter the parabola does not meet the $x$-axis, and the equation has no roots.

::: figure fig:vieta-family {fig=s15-vieta-family width=0.8}
The parabolas $y = x^2 - 2(m + 1)x + m^2 + 3$ for $m = 0, 1, 2, 3$. For $m = 0$ the graph does not meet the $x$-axis. For $m = 1$ it touches the axis at the double root 2. For $m = 2$ and $m = 3$ there are two roots.
:::

::: example ex:vieta-parameter
For which $m$ does $x^2 - 2(m + 1)x + m^2 + 3 = 0$ have roots $r$ and $s$ with $r^2 + s^2 = 22$?

Step 1. Here $a = 1 \ne 0$, and $b = -2(m + 1)$ is even, so we use the reduced discriminant (@def:qf-reduced):
$$ D' = (m + 1)^2 - (m^2 + 3) = 2m - 2. $$
The roots exist exactly when $2m - 2 \ge 0$, that is, when $m \ge 1$.

Step 2. By @thm:vieta-formulas, $S = 2(m + 1)$ and $P = m^2 + 3$. So
$$ r^2 + s^2 = S^2 - 2P = 4(m + 1)^2 - 2(m^2 + 3) = 2m^2 + 8m - 2. $$
The condition $2m^2 + 8m - 2 = 22$ becomes $m^2 + 4m - 12 = 0$, that is, $(m + 6)(m - 2) = 0$. So $m = 2$ or $m = -6$.

Step 3. Only $m = 2$ satisfies $m \ge 1$. Check: for $m = 2$ the equation is $x^2 - 6x + 7 = 0$, with the roots $3 \pm \sqrt2$, and $(3 + \sqrt2)^2 + (3 - \sqrt2)^2 = 2(9 + 2) = 22$. The answer is $m = 2$.
:::

::: pitfall pit:vieta-forget-discriminant (The lost condition)
In @ex:vieta-parameter, the value $m = -6$ satisfies the equation of step 2. But for $m = -6$ the equation $x^2 + 10x + 39 = 0$ has $D' = 25 - 39 < 0$ and no roots. The formulas of step 2 then describe roots that do not exist. Always do step 3.
:::

## One root is given

::: example ex:vieta-given-root
The number 3 is a root of $x^2 + mx - 12 = 0$. Find $m$ and the other root.

The product of the roots is $-12$, so the other root is $-12 \div 3 = -4$. The sum of the roots is $3 + (-4) = -1 = -m$, so $m = 1$. Check: $x^2 + x - 12 = (x - 3)(x + 4)$.
:::

## A relation between the roots

::: example ex:vieta-twice
Find $k$ such that one root of $x^2 - 6x + k = 0$ is twice the other.

Let the roots be $s$ and $2s$. Their sum is $3s = 6$, so $s = 2$ and the roots are 2 and 4. Their product is $k = 8$. Check: $x^2 - 6x + 8 = (x - 2)(x - 4)$.
:::

::: example ex:vieta-opposite
For which $m$ does $(m - 1)x^2 + 2x + m + 3 = 0$ have two roots of opposite signs?

Step 1. The equation is quadratic when $m \ne 1$. By @prop:vieta-signs, part 1, we do not need the discriminant: if $P < 0$, the two roots exist.

Step 2. The roots have opposite signs exactly when $P = \frac{m + 3}{m - 1} < 0$. A quotient is negative when the numerator and the denominator have opposite signs. Here $m + 3 > m - 1$, so we need $m + 3 > 0$ and $m - 1 < 0$, that is, $-3 < m < 1$.

Step 3. All these values satisfy $m \ne 1$. The answer is $-3 < m < 1$.
:::

## The difference of the roots

::: example ex:vieta-gap
For which $k$ are the roots of $x^2 + kx + 6 = 0$ exactly 1 apart?

By @prop:vieta-distance, $(r - s)^2 = D = k^2 - 24$. The condition $|r - s| = 1$ means $(r - s)^2 = 1$, so $k^2 = 25$, and $k = 5$ or $k = -5$. For both values $D = 1 > 0$. Check: $x^2 + 5x + 6 = (x + 2)(x + 3)$ and $x^2 - 5x + 6 = (x - 2)(x - 3)$.
:::

::: check chk:vieta-parameter
1. The number $-2$ is a root of $x^2 - 5x + q = 0$. Find $q$ and the other root.
2. Find $k$ such that one root of $x^2 - 12x + k = 0$ is three times the other.
3. For which $m$ does $x^2 - 2x + m = 0$ have two roots of opposite signs? For which $m$ does it have two different positive roots?
4. For which $m$ does $x^2 - 2mx + m^2 - 4 = 0$ have roots $r$ and $s$ with $r^2 + s^2 = 26$?
:::
