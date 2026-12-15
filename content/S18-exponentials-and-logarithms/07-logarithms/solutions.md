---
title: Solutions
---

## Check yourself

::: answer chk:logd-question
1. Between 3 and 4, since $3^3 = 27 < 50 < 81 = 3^4$.
2. $x = 3$, $x = -2$ and $x = \frac{1}{2}$.
3. $2^{2.3} \approx 4.92 < 5 < 5.10 \approx 2^{2.35}$, so $x \approx 2.3$.
4. Every power of $\frac{1}{3}$ is positive, so none is 0.
:::

::: answer chk:logd-definition
1. $2$, $-4$, $0$ and $\frac{1}{3}$.
2. $\log_6 216 = 3$, and $4^{1/2} = 2$.
3. $12$ and $-4$, by @prop:logd-cancel.
4. $x = 5^{-1} = \frac{1}{5}$. From $x^4 = 16$ and $x > 0$, $x = 2$.
:::

::: answer chk:logd-common-natural
1. $5$, $-3$, $5$ and $0$.
2. $1000 \le 4321 < 10\,000$, so $3 \le \log 4321 < 4$, and 4321 has 4 digits.
3. $\log 3^{50} = 50 \log 3 \approx 23.86$, so $3^{50}$ has 24 digits.
4. Larger: $e < 10$, so $\ln 10 > \ln e = 1 = \log 10$, since $\ln$ is increasing.
:::

::: answer chk:logd-graphs
1. The domain is all $x > 0$, the range is all real numbers, and the point is $(5, 1)$.
2. $\log_3 10 > \log_3 9 = 2$, and $\log_{1/3} 10 < \log_{1/3} 9 = -2$.
3. The domain is $x > -2$, and the asymptote is $x = -2$.
4. For $x > 2^{20} = 1\,048\,576$.
:::

::: answer chk:logd-estimate
1. $2^5 > 5^2$, so $\frac{5}{2} > \log_2 5$, an upper bound.
2. $10^2 > 3^4$, so $\log 3 < \frac{2}{4} = 0.5$.
3. $8 = 2^3$, so $\log_2 8 = 3$. If $\log_2 3 = \frac{p}{q}$, then $2^p = 3^q$, even equal to odd.
4. Larger: $3^{12} = 531\,441 > 524\,288 = 2^{19}$. Divide by $2^{12}$.
:::

## Exercises

::: solution exr:logd-compute
$6$, $-3$, $7$, $\frac{1}{2}$, $\frac{3}{2}$ (since $9^{3/2} = 27$) and $-4$ (since $\left(\frac{1}{2}\right)^{-4} = 16$).
:::

::: solution exr:logd-forms
$\log_7 49 = 2$, $\log_2 \frac{1}{32} = -5$, $\log_{100} 10 = \frac{1}{2}$, $3^5 = 243$, $10^{-1} = 0.1$ and $e^0 = 1$.
:::

::: solution exr:logd-solve
$x = 3^5 = 243$. From $x^4 = 81$ and $x > 0$, $x = 3$. From $x + 1 = 8$, $x = 7$. From $2x = 6^0 = 1$, $x = \frac{1}{2}$. Last, $x = \log_2 7 \approx 2.807$.
:::

::: solution exr:logd-search
$3^2 = 9 < 20 < 27 = 3^3$. Then $3^{2.7} \approx 19.42$ and $3^{2.8} \approx 21.67$, so $2.7 < x < 2.8$. Then $3^{2.72} \approx 19.85$ and $3^{2.73} \approx 20.07$, so $2.72 < x < 2.73$. The quotient gives $2.7268\ldots$
:::

::: solution exr:logd-digits
$64 \log 2 \approx 19.27$, so $2^{64}$ has 20 digits. $100 \log 5 \approx 69.90$, so $5^{100}$ has 70 digits. $20 \log 7 \approx 16.90$, so $7^{20}$ has 17 digits.
:::

::: solution exr:logd-domain
$x > -4$, with the asymptote $x = -4$. $x < 5$, with the asymptote $x = 5$. $x > 3$, with the asymptote $x = 3$.
:::

::: solution exr:logd-bounds
$3^2 = 9 < 10 = 10^1$, so $\frac{2}{1} < \log_3 10$ by @prop:logd-estimate. $3^{21} > 10^{10}$, so $\frac{21}{10} > \log_3 10$.
:::

::: solution exr:logd-compare-logs
$25 < 27 = 3^3$, so $\log_3 25 < 3$, and $10 > 8 = 2^3$, so $\log_2 10 > 3$. So $\log_3 25 < 3 < \log_2 10$. In the same way, $2 < 3$ gives $\log_3 2 < 1 < \log_2 3$.
:::

::: solution exr:logd-irrational-log2
Since $1 < 2 < 10$, $0 < \log 2 < 1$. Suppose $\log 2 = \frac{p}{q}$ with whole numbers $p, q \ge 1$. By @prop:logd-estimate, $10^p = 2^q$. The number 5 divides $10^p$. It does not divide $2^q$, whose only prime factor is 2. This is impossible.
:::

::: solution exr:logd-irrational-more
If $\log_2 5 = \frac{p}{q}$, then $p \ge 1$ and $2^p = 5^q$, even equal to odd. If $\log_3 2 = \frac{p}{q}$, then $0 < \frac{p}{q} < 1$ and $3^p = 2^q$, odd equal to even. But $\log_4 8 = \frac{3}{2}$ is a fraction, since $4^{3/2} = 8$.
:::

::: solution exr:logd-slope-three
$c = \ln 3 \approx 1.0986$ and $h = \frac{1}{10c} \approx 0.0910$. The slope lies between $1.0986$ and $\frac{10}{9} \cdot 1.0986 \approx 1.2207$. A calculator gives about $1.1554$. The slope of $10^x$ at $(0, 1)$ is $\ln 10 \approx 2.303$.
:::

::: solution exr:logd-inverse
The range of $2^x$ is all positive numbers, so the range of $f$ is all $y > -1$. From $y = 3 \cdot 2^x - 1$ we get $2^x = \frac{y + 1}{3}$, so $f^{-1}(y) = \log_2 \frac{y + 1}{3}$, with the domain $y > -1$. Then $f\left(f^{-1}(y)\right) = 3 \cdot \frac{y + 1}{3} - 1 = y$.
:::

::: solution exr:logd-bacteria
After $t$ minutes the culture has grown by $2^{t/20}$. From $2^{t/20} = 1000$ we get $t = 20 \log_2 1000 \approx 199.3$. Since $9 < \log_2 1000 < 10$, $180 < t < 200$.
:::

::: hint exr:logd-first-digit
Put $a = 10^f$, so $n = a \cdot 10^k$ with $1 \le a < 10$: this is scientific notation, and the first digit of $n$ is the whole part of $a$. Now $d \le a < d + 1$ if and only if $\log d \le f < \log (d + 1)$. For $2^{100}$, $f = 0.103 < 0.301 = \log 2$, so the first digit is 1.
:::

::: hint exr:logd-not-power
From $\log_2 n = \frac{p}{q}$ you get $2^p = n^q$. Write $n = 2^a m$ with $m$ odd. If $m > 1$, then $m$ divides $2^p$, but the only odd divisor of a power of 2 is 1.
:::

::: hint exr:logd-slower
For $x < 0$, $2^x > 0 > x$. For $x \ge 0$, let $n$ be the whole part of $x$, so $n \le x < n + 1$. By @prop:dbl-bernoulli, $2^x \ge 2^n \ge 1 + n > x$. Then apply the increasing function $\log_2$ to $2^x > x$ for $x > 0$.
:::
