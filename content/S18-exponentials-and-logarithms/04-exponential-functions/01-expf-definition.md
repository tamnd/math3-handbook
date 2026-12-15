---
title: "The function $b^x$"
---

In Chapter 1 a colony of bacteria doubled every hour, and we knew its size only at whole hours. Chapter 3 gave a meaning to $2^x$ for every real number $x$. Now we can ask for the size at any time, and draw one curve instead of separate points.

## The definition

::: definition def:expf-function (Exponential function)
Let $b$ be a positive number with $b \ne 1$. The function $f$ with $f(x) = b^x$ for every real number $x$ is the **exponential function** with the base $b$.
:::

By Chapter 3, the power $b^x$ has a meaning for every real $x$ when $b > 0$. So the [[function-domain|domain]] of an exponential function is the set of all real numbers. The base 1 is left out, because $1^x = 1$ for every $x$, and the function would be the constant 1. Negative bases are left out because $b^x$ has no meaning for them when $x$ is not a whole number (@prop:rexp-no-negative).

The variable sits in the exponent. This is the difference between the exponential function $2^x$ and the square $x^2$, where the variable is the base.

::: pitfall pit:expf-power (A power of $x$ is not exponential)
Ben calls $y = x^3$ an exponential function, "because it has an exponent". It is not. In $x^3$ the exponent is fixed and the base changes; in $3^x$ the base is fixed and the exponent changes. Test both at $x = 2$ and $x = 4$: $x^3$ goes from 8 to 64, and $3^x$ goes from 9 to 81.
:::

## From a table to a curve

::: example ex:expf-table
The table gives $2^x$ and $\left(\frac{1}{2}\right)^x = 2^{-x}$ for some values of $x$. The values at the halves come from $2^{1/2} = \sqrt{2} \approx 1.414$.

| $x$ | $-3$ | $-2$ | $-1$ | $-\frac{1}{2}$ | $0$ | $\frac{1}{2}$ | $1$ | $\frac{3}{2}$ | $2$ | $3$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $2^x$ | $\frac{1}{8}$ | $\frac{1}{4}$ | $\frac{1}{2}$ | $0.707$ | $1$ | $1.414$ | $2$ | $2.828$ | $4$ | $8$ |
| $2^{-x}$ | $8$ | $4$ | $2$ | $1.414$ | $1$ | $0.707$ | $\frac{1}{2}$ | $0.354$ | $\frac{1}{4}$ | $\frac{1}{8}$ |

@fig:expf-table plots the points of the first row, and then the whole [[function-graph|graph]].
:::

::: figure fig:expf-table {fig=s18-expf-table width=0.9}
(a) The points $(x, 2^x)$ for the whole numbers and the halves from $-3$ to $3$. (b) Chapter 3 fills the gaps, and the points join into one smooth curve, the graph of $y = 2^x$.
:::

Each step of 1 to the right doubles the height, and each step of 1 to the left halves it. A step of $\frac{1}{2}$ multiplies the height by $\sqrt{2}$. In general, a step of $h$ to the right multiplies the height by $2^h$, because $2^{x + h} = 2^x \cdot 2^h$ by the law of the product. So the shape of the curve is the same at every place: what changes is only the scale of the heights.

## Growth at every moment

::: example ex:expf-bacteria
A colony has 500 bacteria at noon and doubles every hour. After $t$ hours it has $Q(t) = 500 \cdot 2^t$ bacteria. Chapter 1 gave $Q(t)$ for whole numbers $t$. Now $t$ can be any real number. After an hour and a half, $Q(1.5) = 500 \cdot 2^{1.5} = 500 \cdot 2\sqrt{2} \approx 1414$. Half an hour before noon, $Q(-0.5) = \frac{500}{\sqrt{2}} \approx 354$. @fig:expf-bacteria shows the curve.

The factor for half an hour is $\sqrt{2} \approx 1.414$, so the colony grows by about 41 % in each half hour. Two half hours give $\sqrt{2} \cdot \sqrt{2} = 2$, the factor of one hour.
:::

::: figure fig:expf-bacteria {fig=s18-expf-bacteria width=0.75}
The colony of @ex:expf-bacteria. The dots are the counts at whole hours from Chapter 1. The curve $Q(t) = 500 \cdot 2^t$ gives the count at every time, here $Q(1.5) \approx 1414$.
:::

## Many bases

@fig:expf-family shows exponential functions with the bases $1.5$, $2$, $3$ and $5$. All of them pass through $(0, 1)$, since $b^0 = 1$. To the right of the $y$-axis a larger base gives a higher curve, and to the left a lower one. This is the rule "larger base, larger power" of @prop:rexp-base-order. A base close to 1 gives a flat curve: $1.5^x$ needs about 1.7 steps to double, while $5^x$ multiplies by 5 in each step.

::: figure fig:expf-family {fig=s18-expf-family width=0.7}
The exponential functions with the bases $1.5$, $2$, $3$ and $5$. All pass through $(0, 1)$. For $x > 0$ the larger base is higher, and for $x < 0$ it is lower.
:::

::: check chk:expf-definition
1. Which of these functions are exponential functions? $y = 4^x$, $y = x^4$, $y = 1^x$, $y = 0.3^x$, $y = (-2)^x$.
2. Compute $9^x$ for $x = -1$, $-\frac{1}{2}$, $0$, $\frac{1}{2}$ and $\frac{3}{2}$.
3. In @ex:expf-bacteria, how many bacteria are there at a quarter past one? Give the exact value and a decimal.
4. Which is larger, $1.5^{-2}$ or $5^{-2}$? Use @fig:expf-family, and then check with numbers.
:::
