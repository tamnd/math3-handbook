---
title: "Exponential inequalities"
---

Many questions ask "when is it more than" or "when is it less than", not "when is it equal". A medicine is safe when less than 1 % of it is left. A deposit is enough when it is more than a price. The answers are inequalities, and their solution sets are intervals.

## The direction depends on the base

An exponential function with base $b > 1$ is increasing, and with base $0 < b < 1$ it is decreasing (@thm:expf-shape). This decides the direction of the inequality.

::: proposition prop:xeq-compare-ineq (Comparing powers)
Let $b > 0$ with $b \ne 1$, and let $s$ and $t$ be real numbers.

1. If $b > 1$, then $b^s < b^t \iff s < t$.
2. If $0 < b < 1$, then $b^s < b^t \iff s > t$.
:::

::: proof
For $b > 1$ the function $x \mapsto b^x$ is increasing, so $s < t$ gives $b^s < b^t$. Conversely, if $s \ge t$ then $b^s \ge b^t$, so $b^s < b^t$ gives $s < t$. For $0 < b < 1$ the function is decreasing, and the same argument gives the opposite direction.
:::

The same holds for logarithms, because the [[log-function|logarithmic function]] $\log_b$ is increasing for $b > 1$ and decreasing for $0 < b < 1$, as its graph in Chapter 7 shows (@thm:logd-inverse). With the common logarithm, which has the base $10 > 1$, taking logarithms keeps the direction of an inequality between positive numbers.

::: example ex:xeq-ineq-up
Solve $2^{x - 1} > 8$.

Since $8 = 2^3$ and the base $2 > 1$, the inequality is equivalent to $x - 1 > 3$, so $x > 4$.
:::

::: example ex:xeq-ineq-down
Solve $\left(\frac{1}{3}\right)^x \ge 9$.

Since $9 = \left(\frac{1}{3}\right)^{-2}$ and the base $\frac{1}{3} < 1$, the inequality is equivalent to $x \le -2$. The direction turns. @fig:xeq-ineq-bases compares the two cases.
:::

::: figure fig:xeq-ineq-bases {fig=s18-xeq-ineq-bases width=0.95}
(a) The curve $y = 2^{x - 1}$ is above the line $y = 8$ for $x > 4$. (b) The curve $y = \left(\frac{1}{3}\right)^x$ is on or above the line $y = 9$ for $x \le -2$. The solution sets are on the $x$-axis.
:::

## Taking logarithms in an inequality

When the right side is no power of the base, we take logarithms, as in @sec:xeq-take-logs. The common logarithm keeps the direction. But then we often divide by $\log b$, and $\log b < 0$ when $b < 1$. Division by a negative number turns the direction, as for linear inequalities.

::: example ex:xeq-medicine
After each hour, 80 % of a medicine in the blood is left. After how many whole hours is less than 1 % of it left?

After $n$ hours the part $0.8^n$ is left. We need $0.8^n < 0.01$. Take common logarithms; the direction stays:
$$ n \log 0.8 < \log 0.01 = -2. $$
Now $\log 0.8 \approx -0.09691$ is negative, so the division turns the direction:
$$ n > \frac{-2}{\log 0.8} \approx 20.64. $$
The first whole number is $n = 21$. Check: $0.8^{20} \approx 0.0115$ and $0.8^{21} \approx 0.0092$. @fig:xeq-medicine shows the steps.
:::

::: figure fig:xeq-medicine {fig=s18-xeq-medicine width=0.85}
The part $0.8^n$ left after $n$ hours, from $n = 14$ to $n = 24$. The values go below the line $0.01$ for the first time at $n = 21$.
:::

::: pitfall pit:xeq-negative-log (Forgetting that $\log 0.8 < 0$)
Lin gets $n < 20.64$ for @ex:xeq-medicine. That says the medicine is almost gone at the start, which is false: $0.8^0 = 1$. The error is the division by $\log 0.8$ without turning the direction. A check with one number, such as $n = 0$, finds this error.
:::

::: example ex:xeq-deposit
A deposit of 1000 grows at 5 % a year. After how many whole years is it more than 2000?

We need $1000 \cdot 1.05^t > 2000$, so $1.05^t > 2$. Here $\log 1.05 > 0$, so $t > \frac{\log 2}{\log 1.05} \approx 14.21$. After 15 years the deposit is more than 2000.
:::

## Logarithmic and quadratic inequalities

For a logarithmic inequality, the domain is again the first step.

::: example ex:xeq-log-ineq
Solve $\log_2 (x - 1) < 3$.

Domain: $x > 1$. On the domain, the base $2 > 1$ keeps the direction: $x - 1 < 2^3 = 8$, so $x < 9$. With the domain, the solution set is $1 < x < 9$. @fig:xeq-log-line shows both conditions.
:::

::: figure fig:xeq-log-line {fig=s18-xeq-log-line width=0.7}
The domain $x > 1$ and the condition $x < 9$ on one number line. The solution set is the interval where both hold, $1 < x < 9$.
:::

If we forget the domain, we get $x < 9$, which includes $x = 0$, where $\log_2 (-1)$ is not defined.

::: example ex:xeq-quadratic-ineq
Solve $4^x - 3 \cdot 2^x - 4 < 0$.

With $u = 2^x > 0$: $u^2 - 3u - 4 = (u - 4)(u + 1) < 0$. Since $u + 1 > 0$, this is equivalent to $u - 4 < 0$, so $2^x < 4$ and $x < 2$.
:::

## Choosing a method

We now have four methods for equations, and each of them also works for inequalities. @fig:xeq-methods shows which form of equation leads to which method. Before you start, look at the form, not only at the numbers.

::: figure fig:xeq-methods {fig=s18-xeq-methods width=0.85}
Four forms of equation and the method for each, with the section where it is explained.
:::

::: check chk:xeq-inequalities
1. Solve $3^{2x} \le 27$.
2. Solve $0.5^x > 0.1$. Give the exact bound and a decimal.
3. After how many whole years does a car that loses 15 % of its value each year have less than half of its first value?
4. Solve $\log_{0.5} x > -2$.
:::
