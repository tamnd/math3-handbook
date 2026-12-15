---
title: "The signs of the roots and quick checks"
---

Does the equation $3x^2 + 100x - 1 = 0$ have a positive root? The quadratic formula answers this, with some work. Vieta's formulas answer it at once: the product of the roots is $-\frac13 < 0$, so one root is positive and the other is negative. In this section we read the signs of the roots from the coefficients, and we check solutions quickly.

## Signs from the sum and the product

::: proposition prop:vieta-signs (The signs of the roots)
Let $a \ne 0$, and consider $ax^2 + bx + c = 0$ with $D = b^2 - 4ac$, $S = -\frac{b}{a}$ and $P = \frac{c}{a}$.

1. If $P < 0$, then $D > 0$, and the equation has two roots of opposite signs.
2. The equation has two positive roots (possibly equal) exactly when $D \ge 0$, $S > 0$ and $P > 0$.
3. The equation has two negative roots (possibly equal) exactly when $D \ge 0$, $S < 0$ and $P > 0$.
4. If $P = 0$, then one root is 0, and the other is $S$.
:::

::: proof
1. $P = \frac{c}{a} < 0$ means that $a$ and $c$ have opposite signs, so $ac < 0$. Then $D = b^2 - 4ac > b^2 \ge 0$, and there are two roots $r$ and $s$. Their product $rs = P$ is negative, so one is positive and the other is negative.

2. Suppose that both roots are positive. Then the roots exist, so $D \ge 0$, and $S = r + s > 0$ and $P = rs > 0$. Conversely, suppose that $D \ge 0$, $S > 0$ and $P > 0$. Then the roots $r$ and $s$ exist. Since $rs > 0$, neither root is 0, and they have the same sign. If both were negative, then $r + s < 0$, but $S > 0$. So both are positive.

3. The proof is the same as for part 2, with the signs of the sum exchanged.

4. If $P = 0$, then $c = 0$, and $ax^2 + bx = x(ax + b)$. The roots are $0$ and $-\frac{b}{a} = S$.
:::

Part 1 needs no discriminant: when $a$ and $c$ have opposite signs, the roots always exist. Parts 2 and 3 need it. The equation $x^2 + x + 1 = 0$ has $S = -1 < 0$ and $P = 1 > 0$, but it has no roots at all.

::: example ex:vieta-signs
(a) $2x^2 - 9x + 4 = 0$. Here $D = 81 - 32 = 49 > 0$, $S = \frac92 > 0$ and $P = 2 > 0$. Both roots are positive. (They are 4 and $\frac12$.)

(b) $x^2 + 7x + 11 = 0$. Here $D = 49 - 44 = 5 > 0$, $S = -7 < 0$ and $P = 11 > 0$. Both roots are negative.

(c) $3x^2 + 100x - 1 = 0$. Here $P = -\frac13 < 0$. The roots have opposite signs. The sum $S = -\frac{100}{3}$ is negative, so the negative root is farther from 0 than the positive root.
:::

When $a > 0$, the parabola $y = ax^2 + bx + c$ opens upward and meets the $y$-axis at the height $c$. @fig:vieta-signs-graphs shows the three cases. If $c < 0$, the graph is below the $x$-axis at $x = 0$ and above it far to the left and far to the right. So it crosses the $x$-axis once on each side of 0. This is part 1 of the proposition in a picture.

::: figure fig:vieta-signs-graphs {fig=s15-vieta-signs-graphs width=1}
Three upward parabolas and their roots. (a) $y = x^2 - 5x + 4$: $S = 5$, $P = 4$, two positive roots. (b) $y = x^2 + 5x + 4$: $S = -5$, $P = 4$, two negative roots. (c) $y = x^2 - 2x - 3$: $P = -3$, roots of opposite signs, and the graph meets the $y$-axis below 0.
:::

@fig:vieta-sign-regions puts all cases into the plane of $S$ and $P$ of Section 2. Below the $S$-axis the roots have opposite signs. Between the $S$-axis and the parabola the roots have the sign of $S$. Above the parabola there are no roots.

::: figure fig:vieta-sign-regions {fig=s15-vieta-sign-regions width=0.8}
The signs of the roots for each point $(S, P)$. Above the parabola $P = \frac{S^2}{4}$: no roots. Between the parabola and the $S$-axis: two positive roots on the right, two negative roots on the left. Below the $S$-axis: roots of opposite signs.
:::

## The roots 1 and $-1$

Two quick tests find a root without any formula.

::: proposition prop:vieta-one-root (When 1 or $-1$ is a root)
Let $a \ne 0$.

1. If $a + b + c = 0$, then the roots of $ax^2 + bx + c = 0$ are $1$ and $\frac{c}{a}$.
2. If $a - b + c = 0$, then the roots of $ax^2 + bx + c = 0$ are $-1$ and $-\frac{c}{a}$.
:::

::: proof
1. At $x = 1$ the polynomial has the value $a + b + c = 0$, so $1$ is a root. Then $D \ge 0$, and by @thm:vieta-formulas the product of the roots is $\frac{c}{a}$. So the other root is $\frac{c}{a} \div 1 = \frac{c}{a}$.

2. At $x = -1$ the value is $a - b + c = 0$, so $-1$ is a root, and the other root is $\frac{c}{a} \div (-1) = -\frac{c}{a}$.
:::

::: example ex:vieta-one-root
(a) $5x^2 - 3x - 2 = 0$. Here $5 - 3 - 2 = 0$, so the roots are $1$ and $-\frac25$.

(b) $2023x^2 + 2024x + 1 = 0$. Here $2023 - 2024 + 1 = 0$, so the roots are $-1$ and $-\frac{1}{2023}$. The quadratic formula would need large numbers.
:::

## Checking a solution

After you solve an equation, Vieta's formulas give a fast check. Add the roots and multiply them, and compare with $-\frac{b}{a}$ and $\frac{c}{a}$.

::: example ex:vieta-check-solution
A student solved $2x^2 + 3x - 5 = 0$ and wrote the roots $1$ and $\frac52$. Check: the sum should be $-\frac32$, but $1 + \frac52 = \frac72$. The answer is wrong. The product $\frac52$ also has the wrong sign: it should be $-\frac52$. Since $2 + 3 - 5 = 0$, the root 1 is correct, and the other root is $\frac{c}{a} = -\frac52$. Now the sum is $1 - \frac52 = -\frac32$, and the answer passes the check.
:::

::: pitfall pit:vieta-check-not-proof (A check is not a solution)
Two numbers that pass the check of the sum and the product are the roots, by @prop:vieta-converse. But a check of only the sum, or of only the product, proves nothing. The numbers $2$ and $3$ have the product 6, like the roots of $x^2 - 7x + 6 = 0$, but the roots are 1 and 6. Check both.
:::

::: check chk:vieta-signs
1. Without solving, find the signs of the roots: (a) $x^2 - 8x + 5 = 0$ (b) $4x^2 + 9x + 2 = 0$ (c) $2x^2 - x - 7 = 0$ (d) $x^2 - 3x + 4 = 0$.
2. Solve with @prop:vieta-one-root: (a) $3x^2 - 7x + 4 = 0$ (b) $4x^2 + 3x - 1 = 0$.
3. A student says that the roots of $x^2 - 2x - 15 = 0$ are $-5$ and $3$. Check the answer and correct it.
:::
