---
title: Solutions
---

## Check yourself

::: answer chk:hlf-doubling-time
1. $T = \frac{\log 2}{\log 1.08} \approx 9.01$ years.
2. The factor is 1.3 in 6 years, so $T = \frac{6 \log 2}{\log 1.3} \approx 15.9$ years.
3. $2^{12/3} = 16$, and $2^{1/3} \approx 1.26$.
4. $8 = 2^3$, so three doublings: $Q(t + 3T) = 2^3 Q(t)$.
:::

::: answer chk:hlf-half-life
1. $H = \frac{\log 2}{\log \frac{1}{0.9}} \approx 6.58$ hours.
2. $80 \left(\frac12\right)^{40/8.02} \approx 2.5$ mg.
3. One day is 6 half-lives: $\frac{1}{64}$.
4. $2 - \frac{1}{2^{n-1}} > 1.99$ when $2^{n-1} > 100$, so from $n = 8$.
:::

::: answer chk:hlf-rule-of-70
1. Rule: 35, 10 and 5 years. Exact: 35.0, 10.24 and 5.29 years.
2. About $\frac{70}{1.2} \approx 58$ years.
3. Rule: 7 %. Exact: $2^{0.1} - 1 \approx 7.18$ %.
4. $1.98 < T < 2.67$. The exact value is 2.31.
:::

::: answer chk:hlf-dating
1. $\frac14 = \left(\frac12\right)^2$, two half-lives: 11 460 years.
2. $5730 \log_2 1.25 \approx 1840$ years.
3. $\left(\frac12\right)^{1000/5730} \approx 0.886$.
4. $5730 \log_2 \frac{0.62}{0.60} \approx 270$ years.
:::

::: answer chk:hlf-semi-log
1. $\log 3 \approx 0.477$ and $\log 30 \approx 1.477$ steps.
2. The factor 16 in 5 units is 4 doublings, so $T = 1.25$ and $Q(t) = 40 \cdot 2^{t/1.25}$.
3. $Q(t) = 1000 \cdot 10^{-0.15t} \approx 1000 \cdot 0.708^t$, and $H = \frac{0.301}{0.15} \approx 2.0$.
4. $\log(2^t + 100)$ is not of the form $mt + c$. For small $t$ the graph is almost flat near $\log 101$, and for large $t$ it comes close to the line $t \log 2$.
:::

## Exercises

::: solution exr:hlf-compute
1. 3.80 hours. 2. 10.24 hours. 3. 0.63 hours. 4. Half-life 13.5 hours. 5. Half-life 3 hours. 6. Half-life $\frac{\ln 2}{0.1} \approx 6.93$ hours.
:::

::: solution exr:hlf-table
640, 320, 160, 80, 40 and 20 g. The mass is less than 1 g when $640 \left(\frac12\right)^{t/3} < 1$, that is, $t > 3 \log_2 640 \approx 28.0$ days.
:::

::: solution exr:hlf-forms
$T = \frac{\log 2}{\log 1.26} \approx 3.00$, so $Q(t) \approx 5 \cdot 2^{t/3}$. $H = \frac{\log 2}{\log 1.25} \approx 3.11$, so $R(t) \approx 80 \left(\frac12\right)^{t/3.11}$.
:::

::: solution exr:hlf-mental
Rule: 70, 20, 10 and 2 years. Exact: 69.66, 20.15, 10.24 and 2.31 years. The rule is good for small rates. At 35 % its error is 13 %.
:::

::: solution exr:hlf-carbon-quick
5730, 17 190 and 22 920 years. 11 460 years are two half-lives, so $\frac14$ is left.
:::

::: solution exr:hlf-caffeine
1. $5 \log_2 100 \approx 33.2$ hours after 8:00, at about 17:13 the next day.
2. At 23:00 the first cup has $100 \left(\frac12\right)^3 = 12.5$ mg and the second $100 \left(\frac12\right)^2 = 25$ mg. Together 37.5 mg.
:::

::: solution exr:hlf-radon
$1 - \left(\frac12\right)^{1/3.82} \approx 0.166$, so about 16.6 % a day.
:::

::: solution exr:hlf-two-doses
In 3 hours the factor is $\frac{45}{120} = 0.375$, so $H = \frac{3 \log 2}{\log \frac{1}{0.375}} \approx 2.12$ hours. The hourly factor is $b = 0.375^{1/3} \approx 0.721$, and the dose was $\frac{120}{b} \approx 166$ mg.
:::

::: solution exr:hlf-factor-k
By @prop:hlf-base-two, $Q(t + s) = Q(t) \, 2^{s/T}$. This is $k \, Q(t)$ exactly when $2^{s/T} = k$, that is, $s = T \log_2 k$. At 6 %, $T \approx 11.90$ and $T \log_2 3 \approx 18.9$ years.
:::

::: solution exr:hlf-transistors
The factor is $\frac{5.7 \cdot 10^{10}}{2300} \approx 2.48 \cdot 10^7$. Its logarithm to the base 2 is about 24.6, so in 50 years there were 24.6 doublings, and $T \approx 2.0$ years.
:::

::: solution exr:hlf-any-interval
Induction: $A_1 = D$, and $A_{n+1} = q A_n + D = D(1 + q + \cdots + q^n)$. Multiply the sum $S = 1 + q + \cdots + q^{n-1}$ by $1 - q$: the terms cancel in pairs, and $(1 - q) S = 1 - q^n$. Since $q^n > 0$, $A_n < \frac{D}{1 - q}$. Here $q = 2^{-4/3} \approx 0.397$, and the level is about 166 mg.
:::

::: solution exr:hlf-continuous
$e^{0.02T} = 2$ gives $T = \frac{\ln 2}{0.02} \approx 34.66$ years. The rule of 70 gives 35 years, and the rule of 69.3 is exact.
:::

::: solution exr:hlf-cloth
$5730 \log_2 \frac{1}{0.92} \approx 690$ years. With $0.92 \cdot 1.01$ and $\frac{0.92}{1.01}$, the ages are about 610 and 770 years.
:::

::: solution exr:hlf-fit
The logarithms are 3.08, 3.28, 3.49, 3.68, 3.90 and 4.10, almost on a line. A trend line through $(0, 3.08)$ and $(5, 4.10)$ has the slope $0.204$. So $b \approx 10^{0.204} \approx 1.60$, $N(t) \approx 1200 \cdot 1.60^t$, and $T \approx \frac{0.301}{0.204} \approx 1.48$ hours.
:::

::: solution exr:hlf-half-from-slope
From 800 to 50 is the factor $\frac{1}{16}$, four halvings in 12 units, so $H = 3$. Then $Q(t) = a \left(\frac12\right)^{t/3}$ with $a = 800 \cdot 2^{2/3} \approx 1270$.
:::

::: hint exr:hlf-seventy-two
With $L = \frac{100 \ln 2}{p}$, show that $L < \frac{72}{p} < L + \ln 2$ when $\frac{72 - 69.32}{p} < 0.693$. For the second question, compare $\frac{69.3}{p} + 0.35$ with $L$ and with $L + \ln 2$. It lies between them for every $p > 0.05$.
:::

::: hint exr:hlf-uranium
Going back $t$ million years multiplies each amount by $2^{t/H}$. So the ratio is multiplied by $2^{t/704 - t/4470}$. Solve $2^{t/704 - t/4470} = \frac{3}{0.72}$. The answer is about 1700 million years ago.
:::

::: hint exr:hlf-not-converse
If $n \le t < n + 1$, then $n + 1 \le t + 1 < n + 2$. An exponential model is increasing, but $Q$ is constant on each hour. The theorem says that a model has a doubling time, not that a function with a doubling time is a model.
:::
