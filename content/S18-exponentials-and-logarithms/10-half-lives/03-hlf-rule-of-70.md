---
title: The rule of 70
---

People who work with money often find a doubling time with no calculator. They divide 70 by the rate in percent. At 5 % a year, $\frac{70}{5} = 14$ years, and the exact value is 14.21 years. In this section we see why the rule works and how large its error can be.

## Where 70 comes from

Let a quantity grow by $p$ % in each period, so that its growth factor is $b = 1 + r$ with $r = \frac{p}{100}$. By @thm:hlf-doubling, its doubling time in periods is
$$ T = \frac{\ln 2}{\ln(1 + r)}. $$
Two facts make this close to $\frac{70}{p}$. First, $\ln 2 \approx 0.693$. Second, $\ln(1 + r) \approx r$ when $r$ is small. Then $T \approx \frac{0.693}{r} = \frac{69.3}{p}$, and 70 is a round number near 69.3. For the second fact we need an inequality about $e^x$.

::: remark rem:hlf-tangent (The graph of e to the x above its tangent)
For every real number $x \ne 0$, $e^x > 1 + x$. Chapter 6 proved this for $x = \pm\frac1k$ with a whole number $k$ (@prop:enum-above). N1 Calculus proves it for every $x$, and we take it from there.
:::

::: proposition prop:hlf-ln-bounds (Bounds for the logarithm of 1 + r)
Let $r > -1$ with $r \ne 0$. Then
$$ \frac{r}{1 + r} < \ln(1 + r) < r. $$
:::

::: proof
Put $x = \ln(1 + r)$, so that $e^x = 1 + r$. Since $r \ne 0$, $1 + r \ne 1$, and so $x \ne 0$. By @rem:hlf-tangent, $e^x > 1 + x$, that is, $1 + r > 1 + \ln(1 + r)$. So $\ln(1 + r) < r$. Next, use @rem:hlf-tangent with $-x$: $e^{-x} > 1 - x$. Here $e^{-x} = \frac{1}{1 + r}$, so $\frac{1}{1 + r} > 1 - \ln(1 + r)$, and
$$ \ln(1 + r) > 1 - \frac{1}{1 + r} = \frac{r}{1 + r}. $$
:::

@fig:hlf-ln-bounds shows the three graphs. Near $r = 0$, the two bounds come together, and the logarithm is caught between them.

::: figure fig:hlf-ln-bounds {fig=s18-hlf-ln-bounds width=0.8}
The graph of $y = \ln(1 + r)$ (solid) between the line $y = r$ above it and the curve $y = \frac{r}{1 + r}$ below it. All three pass through $(0, 0)$ with the slope 1.
:::

## The rule and its error

::: theorem thm:hlf-seventy-bounds (Bounds for the doubling time)
Let a quantity grow by $p$ % in each period, with $p > 0$. Its doubling time $T$, in periods, satisfies
$$ \frac{100 \ln 2}{p} < T < \frac{100 \ln 2}{p} + \ln 2. $$
:::

::: proof
Put $r = \frac{p}{100} > 0$. By @prop:hlf-ln-bounds, $\frac{r}{1 + r} < \ln(1 + r) < r$, and all three numbers are positive. Reciprocals of positive numbers come in the opposite order:
$$ \frac1r < \frac{1}{\ln(1 + r)} < \frac{1 + r}{r} = \frac1r + 1. $$
Multiply by $\ln 2 > 0$. The middle term becomes $T$, and $\frac{\ln 2}{r} = \frac{100 \ln 2}{p}$.
:::

Since $100 \ln 2 \approx 69.3$, the doubling time is between $\frac{69.3}{p}$ and $\frac{69.3}{p} + 0.693$, an interval of length less than 0.7.

::: definition def:hlf-rule-of-70 (The rule of 70)
The **rule of 70** says: a quantity that grows by $p$ % in each period doubles after about $\frac{70}{p}$ periods.
:::

::: proposition prop:hlf-seventy-error (The error of the rule of 70)
Let a quantity grow by $p$ % in each period, with $p \ge 1$. Then its doubling time $T$ differs from $\frac{70}{p}$ by less than 0.7 periods.
:::

::: proof
Put $L = \frac{100 \ln 2}{p}$. By @thm:hlf-seventy-bounds, $T$ lies between $L$ and $L + \ln 2$. Since $100 \ln 2 < 69.32$, we have $\frac{70}{p} - L > \frac{0.68}{p} > 0$, and since $100 \ln 2 > 69.31$, we have $\frac{70}{p} - L < \frac{0.69}{p} \le 0.69 < \ln 2$ for $p \ge 1$. So $\frac{70}{p}$ also lies between $L$ and $L + \ln 2$. Two numbers in an interval of length $\ln 2 < 0.7$ differ by less than 0.7.
:::

::: example ex:hlf-prices (Prices that rise)
Prices rise by 3 % a year. When are they twice as high? And at 10 % a year?

At 3 %, the rule gives $\frac{70}{3} \approx 23.3$ years, and the exact value is $\frac{\ln 2}{\ln 1.03} \approx 23.45$ years. At 10 %, the rule gives 7 years, and the exact value is $\frac{\ln 2}{\ln 1.1} \approx 7.27$ years. Both errors are less than 0.7 years, as @prop:hlf-seventy-error says.
:::

@fig:hlf-rule-error compares the rules with the exact doubling time for rates from 2 % to 20 %. For $p \ge 2$ the rule gives a little less than $T$. The reason is that $T$ lies near the middle of the interval of @thm:hlf-seventy-bounds, and $\frac{70}{p}$ lies nearer its lower end.

::: figure fig:hlf-rule-error {fig=s18-hlf-rule-error width=0.9}
(a) The exact doubling time $T$ (dots) and the estimates $\frac{70}{p}$ and $\frac{72}{p}$ for the rates $p = 2, 3, \ldots, 20$ %. (b) The errors $\frac{70}{p} - T$ and $\frac{72}{p} - T$ in periods. The rule of 72 is best near 8 %, and the rule of 70 is best near 2 %.
:::

The middle of the interval is $\frac{69.3}{p} + 0.35$, and at $p = 8$ it is $\frac{72}{8} = 9$. For this reason bankers often use the rule of 72. The number 72 also has many divisors: 2, 3, 4, 6, 8, 9 and 12. The rule of 72 is in a book on arithmetic that Luca Pacioli printed in Venice in 1494 [@vacca1915].

## Continuous growth and decay

With [[continuous-compounding]] at the rate $r$, the amount is $P e^{rt}$, and $e^{rT} = 2$ gives $T = \frac{\ln 2}{r}$ exactly. So for continuous growth the rule of 69.3 has no error. Chapter 6 came close to this rule in @exr:enum-doubling-time.

A decay by $p$ % in each period has the factor $1 - s$ with $s = \frac{p}{100}$. Use @prop:hlf-ln-bounds with $r = -s$, and multiply by $-1$: $s < -\ln(1 - s) < \frac{s}{1 - s}$. As in the proof of @thm:hlf-seventy-bounds, this gives
$$ \frac{100 \ln 2}{p} - \ln 2 < H < \frac{100 \ln 2}{p}. $$
So the rule of 70 also estimates a half-life, but it gives a value that is a little too large.

::: pitfall pit:hlf-large-rates (The rule for large rates)
The rule of 70 is for small rates. The medicine of @sec:hlf-half-life loses 30 % each hour. The rule gives $\frac{70}{30} \approx 2.33$ hours, but the half-life is 1.94 hours, an error of 20 %. A quantity that doubles in each period grows by 100 %, and the rule gives 0.7 periods instead of 1.
:::

::: check chk:hlf-rule-of-70
1. Use the rule of 70 to estimate the doubling time at 2 %, 7 % and 14 % a year. Then compute the exact values.
2. A country has 1.2 % growth of its population each year. In about how many years does the population double, if the growth continues?
3. What rate in percent doubles a sum in 10 years, by the rule of 70? By the exact formula?
4. Use @thm:hlf-seventy-bounds to give an interval for the doubling time at 35 %.
:::
