---
title: "Quadratics in disguise"
---

The equation $4^x - 6 \cdot 2^x + 8 = 0$ has two powers with different bases, and a constant. We cannot write it as $b^s = b^t$, and taking logarithms does not help with a sum. But $4^x = \left(2^2\right)^x = \left(2^x\right)^2$. So the equation is a quadratic equation in the number $2^x$.

## The substitution $u = b^x$

::: example ex:xeq-four-two
Solve $4^x - 6 \cdot 2^x + 8 = 0$.

Put $u = 2^x$. Then $4^x = u^2$, and the equation becomes
$$ u^2 - 6u + 8 = 0, \qquad (u - 2)(u - 4) = 0. $$
By the zero product property, $u = 2$ or $u = 4$. Now go back to $x$. From $2^x = 2$ we get $x = 1$, and from $2^x = 4$ we get $x = 2$. Check: $4 - 12 + 8 = 0$ and $16 - 24 + 8 = 0$. @fig:xeq-two-steps shows the two steps.
:::

::: figure fig:xeq-two-steps {fig=s18-xeq-two-steps width=0.95}
The two steps of @ex:xeq-four-two. (a) The parabola $y = u^2 - 6u + 8$ meets the $u$-axis at $u = 2$ and $u = 4$. (b) The curve $u = 2^x$ meets the lines $u = 2$ and $u = 4$ at $x = 1$ and $x = 2$.
:::

The method has two steps, and the second step is easy to forget. The quadratic gives values of $u$, not of $x$. Each value of $u$ is a new exponential equation $b^x = u$.

::: proposition prop:xeq-substitution (Counting the solutions)
Let $b > 0$ with $b \ne 1$, and let $A \ne 0$, $B$ and $C$ be numbers. The solutions of
$$ A \cdot b^{2x} + B \cdot b^x + C = 0 $$
are the numbers $x$ with $b^x = u$, where $u$ is a positive root of $A u^2 + B u + C = 0$. Each positive root gives exactly one solution $x$, and a root $u \le 0$ gives none.
:::

::: proof
Since $b^{2x} = \left(b^x\right)^2$, a number $x$ solves the equation exactly when $u = b^x$ is a root of $A u^2 + B u + C = 0$. The values of $b^x$ are positive, so a root $u \le 0$ is never of the form $b^x$. For a root $u > 0$ there is exactly one $x$ with $b^x = u$, by @thm:expf-range. Two different roots give two different numbers $x$, because $x \mapsto b^x$ is a function.
:::

So the equation has at most two solutions, as many as the quadratic has positive roots. The same idea solved the biquadratic equations of S15 with $u = x^2$ (@def:qf-biquadratic). There we rejected the negative roots $u$ because a square is never negative. Here we reject them because a power $b^x$ is never negative or zero.

::: example ex:xeq-reject
Solve $9^x - 3^x - 6 = 0$.

With $u = 3^x$, the equation is $u^2 - u - 6 = (u - 3)(u + 2) = 0$, so $u = 3$ or $u = -2$. The root $u = -2$ gives $3^x = -2$, which has no solution. The root $u = 3$ gives $x = 1$. So the only solution is $x = 1$. @fig:xeq-reject shows why the second root is lost.
:::

::: figure fig:xeq-reject {fig=s18-xeq-reject width=0.6}
The curve $u = 3^x$ meets the line $u = 3$ once, at $x = 1$. It never meets the line $u = -2$, because every value of $3^x$ is positive.
:::

::: pitfall pit:xeq-stop-at-u (Stopping at $u$)
Ben solves $4^x - 6 \cdot 2^x + 8 = 0$ and writes "the solutions are 2 and 4". These are the values of $u = 2^x$, not of $x$. Put $x = 4$ into the equation: $256 - 96 + 8 = 168$, not 0. Always finish with the equations $2^x = 2$ and $2^x = 4$.
:::

## Hidden forms

The substitution works whenever the powers can be written with $b^x$ and its square. Look for $b^{2x}$, for $b^{x + k} = b^k \cdot b^x$, and for $b^{-x} = \frac{1}{b^x}$.

::: example ex:xeq-shifted
Solve $2^{2x + 1} - 5 \cdot 2^x + 2 = 0$.

Since $2^{2x + 1} = 2 \cdot \left(2^x\right)^2$, the substitution $u = 2^x$ gives $2u^2 - 5u + 2 = (2u - 1)(u - 2) = 0$. So $u = \frac{1}{2}$ or $u = 2$, and $x = -1$ or $x = 1$.
:::

::: example ex:xeq-reciprocal
Solve $e^x + e^{-x} = 4$.

With $u = e^x$ we have $e^{-x} = \frac{1}{u}$. Multiply the equation $u + \frac{1}{u} = 4$ by $u > 0$: $u^2 - 4u + 1 = 0$. The quadratic formula gives $u = 2 + \sqrt{3}$ or $u = 2 - \sqrt{3}$. Both are positive, since $\sqrt{3} < 2$. So there are two solutions, $x = \ln\left(2 + \sqrt{3}\right) \approx 1.317$ and $x = \ln\left(2 - \sqrt{3}\right) \approx -1.317$.

The two solutions are opposite numbers, because $\left(2 + \sqrt{3}\right)\left(2 - \sqrt{3}\right) = 1$. This is no accident: the left side does not change when $x$ is replaced by $-x$. @fig:xeq-symmetric shows the curve.
:::

::: figure fig:xeq-symmetric {fig=s18-xeq-symmetric width=0.65}
The curve $y = e^x + e^{-x}$ is symmetric about the $y$-axis, with its lowest point at $(0, 2)$. The line $y = 4$ meets it at $x \approx -1.317$ and $x \approx 1.317$.
:::

The discriminant of the quadratic tells us more. For $e^x + e^{-x} = k$ we get $u^2 - ku + 1 = 0$, with the discriminant $k^2 - 4$. For $-2 < k < 2$ it is negative, so there is no real root $u$. For $k \le -2$ there are real roots, but their product is $1$ and their sum is $k$, so both are negative, and $u = e^x$ is never negative. So there is no solution for $k < 2$. This proves that $e^x + e^{-x} \ge 2$ for every $x$, as @fig:xeq-symmetric shows.

::: check chk:xeq-quadratic
1. Solve $4^x - 3 \cdot 2^x + 2 = 0$.
2. Solve $25^x + 5^x - 2 = 0$.
3. Solve $3^x + 3^{2 - x} = 10$.
4. For which numbers $k$ does $4^x - 2^x = k$ have exactly one solution?
:::
