---
title: Equations that become quadratic
---

Some equations are not quadratic, but a new letter makes them quadratic. We solve the quadratic equation in the new letter, and then go back to $x$. Each step back can give two roots, one root or none, so we must take care at the end.

## Biquadratic equations

The equation $x^4 - 5x^2 + 4 = 0$ has degree 4. But it has only even powers of $x$, and $x^4 = \left(x^2\right)^2$. So it is a quadratic equation in $x^2$.

::: definition def:qf-biquadratic (Biquadratic equation)
A **biquadratic equation** is an equation $ax^4 + bx^2 + c = 0$ with numbers $a$, $b$, $c$ and $a \ne 0$.
:::

To solve it, put $t = x^2$. Then $ax^4 + bx^2 + c = at^2 + bt + c$. Solve $at^2 + bt + c = 0$ for $t$. Then, for each root $t$, solve $x^2 = t$: it gives two values of $x$ if $t > 0$, one if $t = 0$, and none if $t < 0$.

::: example ex:qf-biquadratic
Solve $x^4 - 5x^2 + 4 = 0$.

Put $t = x^2$: $t^2 - 5t + 4 = 0$, that is, $(t - 1)(t - 4) = 0$. So $t = 1$ or $t = 4$.

From $x^2 = 1$: $x = 1$ or $x = -1$. From $x^2 = 4$: $x = 2$ or $x = -2$. The equation has four roots: $-2$, $-1$, $1$, $2$.
:::

::: figure fig:qf-biquadratic {fig=s15-qf-biquadratic width=0.8}
The graph of $y = x^4 - 5x^2 + 4$. It crosses the $x$-axis at $-2$, $-1$, $1$ and $2$. The graph is symmetric about the $y$-axis, because $x$ and $-x$ give the same $x^2$.
:::

@fig:qf-biquadratic shows the graph with its four crossings. The roots come in pairs $\pm x$, because only $x^2$ appears in the equation.

::: example ex:qf-biquadratic-reject
Solve $x^4 + 3x^2 - 4 = 0$.

Put $t = x^2$: $t^2 + 3t - 4 = 0$, that is, $(t - 1)(t + 4) = 0$. So $t = 1$ or $t = -4$.

From $x^2 = 1$: $x = \pm 1$. The equation $x^2 = -4$ has no solution, because a square is never negative. So the equation has the two roots $1$ and $-1$.
:::

::: example ex:qf-biquadratic-none
Solve $x^4 + 5x^2 + 6 = 0$.

Put $t = x^2$: $t^2 + 5t + 6 = 0$, so $t = -2$ or $t = -3$. Both are negative, so there is no $x$. The equation has no root.

We could see this at once: $x^4 \ge 0$ and $5x^2 \ge 0$, so the left side is at least 6.
:::

::: pitfall pit:qf-stop-at-t
The roots of the equation in $t$ are not the answer. The question asks for $x$. In @ex:qf-biquadratic, the answer "$t = 1$ or $t = 4$" is only half the work.
:::

A biquadratic equation can have 0, 1, 2, 3 or 4 roots. For example, $x^4 - x^2 = 0$ gives $t = 0$ or $t = 1$, and so the three roots $0$, $1$, $-1$. And $x^4 + x^2 = 0$ gives $t = 0$ or $t = -1$, and so the one root $0$.

## Other substitutions

The same idea works whenever one expression appears in an equation as itself and as its square.

::: example ex:qf-substitution
Solve $\left(x^2 + x\right)^2 - 8\left(x^2 + x\right) + 12 = 0$.

Put $t = x^2 + x$: $t^2 - 8t + 12 = 0$, that is, $(t - 2)(t - 6) = 0$.

From $x^2 + x = 2$: $x^2 + x - 2 = 0$, so $(x - 1)(x + 2) = 0$, and $x = 1$ or $x = -2$.

From $x^2 + x = 6$: $x^2 + x - 6 = 0$, so $(x - 2)(x + 3) = 0$, and $x = 2$ or $x = -3$.

The roots are $-3$, $-2$, $1$, $2$.
:::

To expand the brackets would give an equation of degree 4 with all powers of $x$. The substitution avoids it.

::: example ex:qf-root-substitution
Solve $x - 5\sqrt{x} + 6 = 0$.

The root $\sqrt{x}$ needs $x \ge 0$. Put $t = \sqrt{x} \ge 0$, so $x = t^2$: $t^2 - 5t + 6 = 0$, and $t = 2$ or $t = 3$. Both are at least 0. From $\sqrt{x} = 2$: $x = 4$. From $\sqrt{x} = 3$: $x = 9$.

Check: $4 - 5 \cdot 2 + 6 = 0$ and $9 - 5 \cdot 3 + 6 = 0$.
:::

## Equations with fractions

::: example ex:qf-fraction
Solve $x + \dfrac{6}{x} = 5$.

The fraction needs $x \ne 0$. Multiply both sides by $x$: $x^2 + 6 = 5x$, that is, $x^2 - 5x + 6 = 0$. So $x = 2$ or $x = 3$. Neither is 0, so both are roots. Check: $2 + 3 = 5$ and $3 + 2 = 5$.
:::

::: figure fig:qf-fraction {fig=s15-qf-fraction width=0.75}
The graph of $y = x + \frac{6}{x}$ for $x > 0$, and the line $y = 5$. They meet at $x = 2$ and $x = 3$, the roots of $x + \frac{6}{x} = 5$. The lowest point of the curve is at $x = \sqrt{6}$, with $y = 2\sqrt{6} \approx 4.9$.
:::

@fig:qf-fraction shows the two meeting points. To multiply by $x$ is a safe step only for $x \ne 0$. When the denominator contains $x$, a root of the new equation can make the old denominator 0. Such a number is not a root of the old equation.

::: example ex:qf-fraction-false
Solve $\dfrac{x^2}{x - 1} = \dfrac{1}{x - 1}$.

The fractions need $x \ne 1$. Multiply by $x - 1$: $x^2 = 1$, so $x = 1$ or $x = -1$. But $x = 1$ makes the denominator 0, so it is not a root. The only root is $x = -1$.

Check: $\frac{1}{-2} = \frac{1}{-2}$.
:::

::: pitfall pit:qf-domain-first
Write down the forbidden values before you multiply. At the end, remove every candidate that is forbidden. A forgotten check gives a "root" that makes a denominator 0.
:::

## Equations with a square root

::: example ex:qf-root-equation
Solve $x = \sqrt{x + 6}$.

Square both sides: $x^2 = x + 6$, so $x^2 - x - 6 = 0$, and $(x - 3)(x + 2) = 0$. The candidates are $3$ and $-2$.

Check $x = 3$: $\sqrt{9} = 3$. It is a root. Check $x = -2$: $\sqrt{4} = 2$, not $-2$. It is not a root. The only root is $x = 3$.
:::

Where did $-2$ come from? By @prop:zp-squaring, $x^2 = \left(\sqrt{x + 6}\right)^2$ holds exactly when $x = \sqrt{x + 6}$ or $x = -\sqrt{x + 6}$. The number $-2$ solves the second equation: $-\sqrt{4} = -2$. @fig:qf-root-curve shows the line $y = x$ and the two curves $y = \sqrt{x + 6}$ and $y = -\sqrt{x + 6}$.

::: figure fig:qf-root-curve {fig=s15-qf-root-curve width=0.75}
The line $y = x$ meets the upper curve $y = \sqrt{x + 6}$ at $(3, 3)$ and the lower curve $y = -\sqrt{x + 6}$ at $(-2, -2)$. After squaring, the equation cannot tell the two curves apart, so it gives both points. Only the first is a root of $x = \sqrt{x + 6}$.
:::

::: pitfall pit:qf-no-check
After squaring, the check is not a choice: it is part of the solution. A square root is never negative, so a candidate that makes the other side negative is never a root.
:::

::: check chk:qf-reducible
1. Solve: (a) $x^4 - 13x^2 + 36 = 0$ (b) $x^4 - 2x^2 - 8 = 0$ (c) $2x^4 + 7x^2 + 3 = 0$.
2. Solve $x - \dfrac{12}{x} = 1$.
3. Solve $x + 2 = \sqrt{4x + 13}$, and check both candidates.
4. Give a biquadratic equation with exactly the roots $-3$ and $3$.
:::
