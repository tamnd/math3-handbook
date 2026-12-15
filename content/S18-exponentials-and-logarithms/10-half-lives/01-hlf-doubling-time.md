---
title: The doubling time
---

In Chapter 1 a quantity doubled at each step: the grains of rice on a chessboard, or a culture of bacteria that split every 20 minutes. Most quantities in nature grow by another factor in each unit of time, such as 1.15 in an hour or 1.05 in a year. They still double, but after a time that we must compute. In this section we prove that this time does not depend on the start.

## The same time from every start

Take an [[exponential-model]] $Q(t) = a \cdot b^t$ with the [[initial-value]] $a > 0$ and the [[growth-factor]] $b > 1$, so that $Q$ shows [[exponential-growth]]. Start at a time $t$, with the amount $Q(t)$. After how much time has the amount doubled?

::: theorem thm:hlf-doubling (The doubling time)
Let $Q(t) = a \cdot b^t$ with $a > 0$ and $b > 1$. There is exactly one number $T > 0$ such that $Q(t + T) = 2\,Q(t)$ for every real number $t$. It is
$$ T = \log_b 2 = \frac{\log 2}{\log b} = \frac{\ln 2}{\ln b}. $$
:::

::: proof
Fix a time $t$ and let $s$ be a real number. By the law of the sum of exponents (@thm:rexp-laws), $Q(t + s) = a \, b^{t + s} = a \, b^t \, b^s = Q(t) \, b^s$. The number $Q(t) = a \, b^t$ is positive, so we can divide by it:
$$ Q(t + s) = 2\,Q(t) \quad \text{exactly when} \quad b^s = 2. $$
The condition $b^s = 2$ does not contain $t$. By the definition of the logarithm in Chapter 7, the one solution is $s = \log_b 2$. There is only one, because $x \mapsto b^x$ is increasing for $b > 1$ (@thm:expf-shape). Since $2 > 1 = b^0$, the solution is larger than 0. The change of base (@thm:logl-change) gives the two quotients.
:::

::: definition def:hlf-doubling-time (Doubling time)
The **doubling time** of a growing exponential model $Q(t) = a \cdot b^t$ is the number $T = \log_b 2$. In each time of length $T$, the quantity doubles, whatever the start.
:::

@fig:hlf-same-time shows the theorem. Each step of length $T$ on the time axis doubles the height of the graph. The first step adds a small amount and the third step adds a large amount, but each multiplies by 2.

::: figure fig:hlf-same-time {fig=s18-hlf-same-time width=0.85}
The model $Q(t) = 3 \cdot 1.5^t$ has the doubling time $T = \frac{\log 2}{\log 1.5} \approx 1.71$. From the start $t = 0.5$, the heights $3.67$, $7.35$, $14.7$ and $29.4$ each double the one before. The gaps on the time axis are equal.
:::

::: example ex:hlf-culture (A culture of bacteria)
A culture of bacteria grows by 15 % each hour. Find its doubling time.

The growth factor is $b = 1.15$. So $T = \frac{\log 2}{\log 1.15} \approx \frac{0.30103}{0.06070} \approx 4.96$ hours. Check: $1.15^{4.96} \approx 2.00$. The culture doubles in a little less than 5 hours, from 8:00 to 13:00 and again from 20:00 to 1:00.
:::

The same steps give the doubling time of money. Money that earns 5 % a year, compounded yearly, has $b = 1.05$ and $T = \frac{\log 2}{\log 1.05} \approx 14.21$ years. This is the answer to the question of Chapter 8 (@ex:logl-calculator).

## Doubling time and the base 2

The doubling time gives a second form of the model. It shows at once how many times the quantity has doubled.

::: proposition prop:hlf-base-two (The model with the base 2)
Let $Q(t) = a \cdot b^t$ with $a > 0$, $b > 1$ and the doubling time $T$. Then
$$ Q(t) = a \cdot 2^{t/T} \qquad \text{for every real number } t. $$
:::

::: proof
By @thm:hlf-doubling, $b^T = 2$. Raise both sides to the power $\frac1T$, and use the law of a power of a power (@thm:rexp-laws): $b = \left(b^T\right)^{1/T} = 2^{1/T}$. So $b^t = \left(2^{1/T}\right)^t = 2^{t/T}$, and $Q(t) = a \cdot 2^{t/T}$.
:::

The exponent $\frac{t}{T}$ counts the doublings in the time $t$. In 10 hours, the culture of @ex:hlf-culture doubles $\frac{10}{4.96} \approx 2.02$ times, and grows by the factor $2^{2.02} \approx 4.05$.

## The doubling time from two measurements

Often we do not know $b$. We measure the quantity twice and find the doubling time from the ratio.

::: example ex:hlf-two-counts (Two counts of cells)
A biologist counts 500 cells at 2 hours and 4500 cells at 8 hours. Suppose that the growth is exponential. Find the doubling time.

In 6 hours the number grows by the factor $\frac{4500}{500} = 9$. The number of doublings in 6 hours is $\log_2 9 = \frac{\log 9}{\log 2} \approx 3.17$. So $T \approx \frac{6}{3.17} \approx 1.89$ hours. In the form of @thm:expf-two-points, $b = 9^{1/6} \approx 1.442$ and $T = \frac{\log 2}{\log 1.442} \approx 1.89$ hours, the same result. @fig:hlf-two-counts shows the counts and the curve.
:::

::: figure fig:hlf-two-counts {fig=s18-hlf-two-counts width=0.8}
The counts of @ex:hlf-two-counts and the curve through them. Between 2 and 8 hours, the doubling times $T \approx 1.89$ hours fit $3.17$ times. The dashed lines mark the heights 1000, 2000 and 4000.
:::

The method of the example works for every pair of measurements. If $Q$ grows by the factor $F > 1$ in the time $D$, then $F = 2^{D/T}$, so $\frac{D}{T} = \log_2 F$ and
$$ T = \frac{D}{\log_2 F} = \frac{D \log 2}{\log F}. $$
The same idea gives the time to triple: it is $T \log_2 3 \approx 1.585\,T$.

::: check chk:hlf-doubling-time
1. Find the doubling time of $Q(t) = 7 \cdot 1.08^t$, with $t$ in years.
2. A town grows from 20 000 to 26 000 people in 6 years. Suppose that the growth is exponential. Find its doubling time.
3. The doubling time of a model is 3 days. By what factor does the quantity grow in 12 days? In 1 day?
4. Show that the time to grow by the factor 8 is three doubling times.
:::
