---
title: "Logarithmic equations"
---

In an exponential equation the unknown is in an exponent. In this section the unknown is inside a logarithm. Such equations come from the same questions read in the opposite direction, for example "at which loudness is the decibel level 70?".

::: definition def:xeq-log-equation
A **logarithmic equation** is an equation in which the unknown $x$ is in the argument or in the base of a logarithm, for example $\log_2 (x + 1) = 5$ or $\log_x 16 = 2$.
:::

## One logarithm: go back to the power

The definition of the logarithm gives the basic step. For $b > 0$ with $b \ne 1$ and every number $c$,
$$ \log_b y = c \iff y = b^c. $$
The right side is automatically positive, so it already contains the condition $y > 0$.

::: example ex:xeq-one-log
Solve $\log_2 (x + 1) = 5$.

The equation is equivalent to $x + 1 = 2^5 = 32$, so $x = 31$. Check: $\log_2 32 = 5$.
:::

::: example ex:xeq-unknown-base
Solve $\log_x 16 = 2$.

A base must be positive and not 1, so we need $x > 0$ and $x \ne 1$. The equation says $x^2 = 16$, so $x = 4$ or $x = -4$. Only $x = 4$ is an allowed base. The solution is $x = 4$.
:::

## The domain comes first

With two or more logarithms, we use the laws of logarithms to join them into one, as in @thm:logl-product. But the laws hold only for positive numbers. A joined equation can have a larger domain than the original one, and then it can have solutions that the original equation does not have. These are false roots, as in S15 when we squared both sides of an equation (@prop:zp-squaring).

::: example ex:xeq-false-root
Solve $\log_2 x + \log_2 (x - 2) = 3$.

Domain: the logarithms need $x > 0$ and $x - 2 > 0$, so $x > 2$.

On this domain the product law gives $\log_2 \left(x(x - 2)\right) = 3$, so $x(x - 2) = 8$, or $x^2 - 2x - 8 = (x - 4)(x + 2) = 0$. The roots are $x = 4$ and $x = -2$.

Check against the domain: $4 > 2$, but $-2$ is not in it. So the only solution is $x = 4$. Check: $\log_2 4 + \log_2 2 = 2 + 1 = 3$.
:::

Where does $x = -2$ come from? It solves the joined equation $\log_2 \left(x(x - 2)\right) = 3$, because $(-2)(-4) = 8$. The joined expression is defined for $x < 0$ and for $x > 2$, but the original sum only for $x > 2$. @fig:xeq-domains shows the two graphs.

::: figure fig:xeq-domains {fig=s18-xeq-domains width=0.85}
The graph of $y = \log_2 \left(x(x - 2)\right)$ has two branches, on $x < 0$ and on $x > 2$. The graph of $y = \log_2 x + \log_2 (x - 2)$ is only the right branch. The line $y = 3$ meets the right branch at $x = 4$ and the left branch at the false root $x = -2$.
:::

::: proposition prop:xeq-log-method (Method for logarithmic equations)
To solve an equation with logarithms of expressions in $x$:

1. Find the domain: every argument must be positive, and every base positive and not 1.
2. On the domain, use the laws to join the logarithms, then use $\log_b y = c \iff y = b^c$.
3. Solve the new equation.
4. Keep only the roots in the domain. They are the solutions.
:::

::: proof
On the domain of step 1, the laws of logarithms are true, and $\log_b y = c \iff y = b^c$ is true. So for $x$ in the domain, the equations of steps 2 and 3 are equivalent to the original equation. A root outside the domain is not a solution, because the original equation is not defined there.
:::

The check in step 4 is part of the solution, not an extra. If we leave it out, the answer can be false.

::: example ex:xeq-natural-log
Solve $\ln (x + 1) - \ln x = 1$.

Domain: $x + 1 > 0$ and $x > 0$, so $x > 0$. The quotient law gives $\ln \frac{x + 1}{x} = 1$, so $\frac{x + 1}{x} = e$. Then $x + 1 = ex$, and $x = \frac{1}{e - 1} \approx 0.582$. This is positive, so it is the solution.
:::

::: example ex:xeq-equal-logs
Solve $\log (2x + 3) = \log (x^2)$.

Domain: $2x + 3 > 0$ and $x^2 > 0$, so $x > -\frac{3}{2}$ and $x \ne 0$. Since the logarithm is one-to-one, $2x + 3 = x^2$, so $x^2 - 2x - 3 = (x - 3)(x + 1) = 0$. Both $x = 3$ and $x = -1$ are in the domain, so both are solutions. Check $x = -1$: $\log 1 = 0$ on both sides.
:::

@ex:xeq-equal-logs shows that a negative root is not always false. The test is the domain, not the sign of the root.

## A quadratic in $\log x$

The substitution of @sec:xeq-quadratic also works with logarithms. Here every real value of $u$ is allowed, because $\log x$ takes every real value.

::: example ex:xeq-log-quadratic
Solve $\left(\log x\right)^2 - 3 \log x + 2 = 0$.

Domain: $x > 0$. Put $u = \log x$: $u^2 - 3u + 2 = (u - 1)(u - 2) = 0$. So $\log x = 1$ or $\log x = 2$, and $x = 10$ or $x = 100$.
:::

::: pitfall pit:xeq-log-power (The square of a logarithm)
Ken reads $\left(\log x\right)^2$ as $\log \left(x^2\right) = 2 \log x$. These are different. For $x = 1000$, $\left(\log 1000\right)^2 = 3^2 = 9$, but $\log \left(1000^2\right) = 2 \cdot 3 = 6$. The square is on the logarithm, not on $x$.
:::

::: check chk:xeq-log-equations
1. Solve $\log_3 (2x - 1) = 2$.
2. Solve $\log_6 x + \log_6 (x + 5) = 2$.
3. Solve $\ln x + \ln (x - 3) = \ln 10$.
4. Solve $\left(\log_2 x\right)^2 = \log_2 x + 6$.
:::
