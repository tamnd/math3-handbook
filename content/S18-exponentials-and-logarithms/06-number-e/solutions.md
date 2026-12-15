---
title: Solutions
---

## Check yourself

::: answer chk:enum-more-often
1. $a_3 = \frac{64}{27} \approx 2.370$.
2. The factor of a quarter is $1.01$, so the amount is $5000 \cdot 1.01^4 \approx 5203.02$.
3. $\left(\frac34\right)^2 = 0.5625$ and $1 + 2 \cdot \left(-\frac14\right) = 0.5$. So $0.5625 > 0.5$.
4. Larger: @prop:enum-rise with $n = 100$ gives $a_{99} < a_{100}$.
:::

::: answer chk:enum-limit
1. $b_4 = \frac{3125}{1024} \approx 3.052$. So $e < 3.052$.
2. $2.594 < e < 2.853$, an interval of width $0.259$.
3. $a_{1000} \approx 2.7169$, and $e > a_{1000} > 2.7$.
4. $\frac3n \le 0.0001$ for $n \ge 30\,000$. So $n = 30\,000$ works.
:::

::: answer chk:enum-continuous
1. $2000 e^{0.12} \approx 2254.99$.
2. The factor of a year is $e^{0.1} \approx 1.105\,17$, so the rate is about 10.517 %.
3. $\frac{0.5}{n} = \frac{1}{2n} = \frac1m$ and $n = \frac{m}{2}$, so the amount is $a_m^{0.5}$.
4. Monthly: $1.005^{12} \approx 1.061\,68$. Continuous: $e^{0.059} \approx 1.060\,78$. The 6 % offer gives more.
:::

::: answer chk:enum-natural-exp
1. $2^{0.5} < e^{0.5} < 3^{0.5}$, since $2 < e < 3$ and $0.5 > 0$. The order turns round for $x = -1$: $3^{-1} < e^{-1} < 2^{-1}$.
2. $1.2 < e^{0.2} < \frac{1}{0.8} = 1.25$. A calculator gives $1.2214$.
3. $\frac{e - 1}{1} \approx 1.718$, larger than 1.
4. $y = 1 + x$. At $x = 1$ the line has the height 2, and $e > 2$.
:::

::: answer chk:enum-series
1. $5! = 120$, $6! = 720$ and $\frac{8!}{6!} = 7 \cdot 8 = 56$.
2. $a_4 = 1 + 1 + \frac12 \cdot \frac34 + \frac16 \cdot \frac34 \cdot \frac24 + \frac{1}{24} \cdot \frac34 \cdot \frac24 \cdot \frac14 = 2 + \frac38 + \frac{1}{16} + \frac{1}{256} = \frac{625}{256}$.
3. $s_5 = \frac{163}{60} \approx 2.716\,67$. With $\frac{1}{5! \cdot 5} = \frac{1}{600}$, we get $2.716\,66 < e \le \frac{1631}{600} \approx 2.718\,33$.
4. For $k \ge 2$ the term is $\frac{1}{k!}$ times factors $1 - \frac{i}{n}$, and each of these factors is less than 1.
:::

## Exercises

::: solution exr:enum-table
$a_5 \approx 2.488$, $b_5 \approx 2.986$, $a_6 \approx 2.522$ and $b_6 \approx 2.942$. So $2.522 < e < 2.942$, and the interval for $n = 6$ is the shorter one.
:::

::: solution exr:enum-daily
$\left(1 + \frac{1}{365}\right)^{365} \approx 2.714\,57$, about $0.0037$ less than $e$.
:::

::: solution exr:enum-three-banks
Quarterly: $2500 \cdot 1.02^{12} \approx 3170.60$. Monthly: $2500 \left(1 + \frac{0.08}{12}\right)^{36} \approx 3175.59$. Continuously: $2500 e^{0.24} \approx 3178.12$.
:::

::: solution exr:enum-powers
$2^{1.5} \approx 2.828 < e^{1.5} \approx 4.482 < 3^{1.5} \approx 5.196$, but $3^{-2} \approx 0.111 < e^{-2} \approx 0.135 < 2^{-2} = 0.25$. For $0 < a < c$, @prop:rexp-base-order gives $a^x < c^x$ when $x > 0$, and the reverse order when $x < 0$.
:::

::: solution exr:enum-factorials
$7! = 5040$ and $s_7 \approx 2.718\,254$. With $\frac{1}{5040 \cdot 7} \approx 0.000\,028$, we get $2.718\,253 < e < 2.718\,283$.
:::

::: solution exr:enum-present
$5000 e^{-0.18} \approx 4176.35$.
:::

::: solution exr:enum-offers
7 %; $e^{0.068} - 1 \approx 7.037$ %; $\left(1 + \frac{0.069}{12}\right)^{12} - 1 \approx 7.122$ %. The monthly offer is the best.
:::

::: solution exr:enum-chord-bounds
$1.5 < e^{0.5} < 2$, $1.25 < e^{0.25} < 1.334$ and $1.1 < e^{0.1} < 1.112$. A calculator gives $1.6487$, $1.2840$ and $1.1052$.
:::

::: solution exr:enum-any-rate
The quotient is $\frac{(n + r)(n - 1)}{n(n - 1 + r)}$, and the numerator is $r$ less than the denominator. Let $x = -\frac{r}{n(n-1+r)}$. Then $-1 < x < 0$, and the strict inequality of Bernoulli gives $(1 + x)^n > 1 + nx = \frac{n - 1}{n - 1 + r}$. So
$$\frac{c_n}{c_{n-1}} = \left(1 + \frac{r}{n-1}\right)(1 + x)^n > \frac{n - 1 + r}{n - 1} \cdot \frac{n - 1}{n - 1 + r} = 1.$$
:::

::: solution exr:enum-ratio-one
(a) The base is larger than 1, and $r \le k$; use @prop:rexp-order-real. (b) Bernoulli gives $\left(1 - \frac{1}{m+1}\right)^k \ge 1 - \frac{k}{m+1} > 0$. Take reciprocals. (c) The bound is $1 + \frac{k}{m + 1 - k}$, which comes close to 1. For $r = 0.05$, take $k = 1$: the bound $1 + \frac1m$ is less than $1.0001$ for $m > 10\,000$.
:::

::: solution exr:enum-left-chords
Take reciprocals in $1 + h < e^h < \frac{1}{1-h}$: $1 - h < e^{-h} < \frac{1}{1+h}$. So $1 - e^{-h}$ lies between $1 - \frac{1}{1+h} = \frac{h}{1+h}$ and $h$. Divide by $h$.
:::

::: solution exr:enum-minus
(a) $0.25$, $0.3487$ and $0.3660$. (b) $1 - \frac1n = \frac{n-1}{n} = \frac{1}{1 + \frac{1}{n-1}}$, and the power $n$ gives $\frac{1}{b_{n-1}}$. The numbers $b_{n-1}$ fall towards $e$, so their reciprocals rise towards $\frac1e$.
:::

::: solution exr:enum-e-squared
(a) $\left(1 + \frac1m\right)^{2m} = a_m^2$, and $0 < a_m < e$ gives $a_m^2 < e^2$. (b) $7.3743$ and $7.388\,995$; $e^2 \approx 7.389\,056$. The series is much closer.
:::

::: solution exr:enum-doubling-time
$e^{0.65} \approx 1.916 < 2 < e^{0.7} \approx 2.014$, so $e^{0.05t} = 2$ for a $t$ between 13 and 14. At $p$ %, the time $t = \frac{70}{p}$ gives the factor $e^{0.7} \approx 2$.
:::

::: hint exr:enum-not-fraction
The numbers $q! \, e = p \cdot (q-1)!$ and $q! \, s_q$ are whole numbers. Their difference is larger than 0 and at most $\frac1q < 1$.
:::

::: hint exr:enum-factorial-bounds
(a) In the product, the factors $\frac{(k+1)^k}{k^k}$ cancel in a chain. (b) Each $a_k$ is less than $e$ and each $b_k$ is larger than $e$, so the products lie on the two sides of $e^{n-1}$.
:::

::: hint exr:enum-pi
$e^{\pi/e - 1} > \frac{\pi}{e}$. Raise both sides to the power $e$.
:::
