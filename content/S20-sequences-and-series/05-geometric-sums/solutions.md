---
title: Solutions
---

## Check yourself

::: answer chk:gsm-formula
1. The last term is $2 \cdot 5^7$, so there are 8 terms, and the sum is $2 \cdot \frac{5^8 - 1}{4} = 195\,312$.
2. $4 \cdot \frac{3^n - 1}{2} = 4372$ gives $3^n = 2187 = 3^7$, so $n = 7$.
3. $S_n = 2\left(2^n - 1\right)$, so by @prop:gsm-sums-rule with $c = 2$ and $r = 2$, $a_1 = 2$ and the ratio is 2.
:::

::: answer chk:gsm-factor
1. $x^4 - 1 = (x - 1)\left(x^3 + x^2 + x + 1\right)$. Also $x^3 + x^2 + x + 1 = x^2(x + 1) + (x + 1)$, so $x^4 - 1 = (x - 1)(x + 1)\left(x^2 + 1\right)$.
2. $15 = 3 \cdot 5$, so by @prop:gsm-not-prime both $2^3 - 1 = 7$ and $2^5 - 1 = 31$ divide $2^{15} - 1 = 32\,767$.
3. $a = 2$, $r = -3$, $n = 6$: $2 \cdot \frac{1 - (-3)^6}{1 + 3} = \frac{2(1 - 729)}{4} = -364$.
4. Eight terms with $a = 3^5$ and $r = 3$: $243 \cdot \frac{3^8 - 1}{2} = 243 \cdot 3280 = 797\,040$.
:::

::: answer chk:gsm-savings
1. $n = 20$ quarters: $250 \cdot \frac{1.01^{20} - 1}{0.01} \approx 5504.75$.
2. $P = \frac{30\,000 \cdot 0.04}{1.04^{10} - 1} \approx 2498.73$.
3. For $g = i$ the ratio $q$ is 1, and @thm:gsm-sum has no fraction. Each of the $n$ terms is $D(1 + i)^{n-1}$, so the plan holds $nD(1 + i)^{n-1}$.
:::

::: answer chk:gsm-loans
1. $5000 \cdot 1.03^{-4} \approx 4442.44$.
2. $300 \cdot \frac{1 - 1.005^{-60}}{0.005} \approx 15\,517.67$.
3. $P = \frac{9000 \cdot 0.01}{1 - 1.01^{-24}} \approx 423.66$. First row: interest 90.00, paid back 333.66, debt after 8666.34.
4. $3547.93 \cdot 1.06^4 \approx 4479.18$, which agrees with the table up to rounding.
:::

::: answer chk:gsm-how-long
1. $n = -\frac{\log(1 - \frac{50}{150})}{\log 1.01} \approx 40.7$, so 41 payments.
2. The interest of one month is 160, more than the payment. By @prop:gsm-how-many the debt never falls, and it grows.
3. Offer B is worth $3600 \cdot \frac{1 - 1.04^{-3}}{0.04} \approx 9990.33$ now, so offer B is a little cheaper.
:::

## Exercises

::: solution exr:gsm-sums
(a) Eight terms: $5 \cdot \frac{3^8 - 1}{2} = 16\,400$. (b) Seven terms: $\frac{1 - 3^{-7}}{1 - \frac13} = \frac{3}{2} \cdot \frac{2186}{2187} = \frac{1093}{729}$. (c) $1024 = 2 \cdot 2^9$, so there are 10 terms with $r = -2$: $2 \cdot \frac{1 - (-2)^{10}}{3} = -682$.
:::

::: solution exr:gsm-count-terms
(a) $2916 = 4 \cdot 3^6$, so 7 terms, and the sum is $4 \cdot \frac{3^7 - 1}{2} = 4372$. (b) $31.25 = 1000 \cdot \left(\frac12\right)^5$, so 6 terms, and the sum is $2000\left(1 - \frac{1}{64}\right) = 1968.75$.
:::

::: solution exr:gsm-st-ives
$7 + 49 + 343 + 2401 = 7 \cdot \frac{7^4 - 1}{6} = 2800$. This is $2801 - 1$: the number 2801 of the papyrus is the same sum with the term 1 in front. If the man counts too, the total is 2801.
:::

::: solution exr:gsm-annuity-values
(a) $150 \cdot \frac{1.0035^{180} - 1}{0.0035} \approx 37\,523.42$. (b) $1.0035 \cdot 37\,523.42 \approx 37\,654.75$. She pays in $180 \cdot 150 = 27\,000$, so 10 523.42 of (a) is interest.
:::

::: solution exr:gsm-present-values
$2000 \cdot \frac{1 - 1.04^{-8}}{0.04} \approx 13\,465.49$. The last payment on its own is worth $2000 \cdot 1.04^{-8} \approx 1461.38$ now.
:::

::: solution exr:gsm-loan-payment
$P = \frac{15\,000 \cdot 0.006}{1 - 1.006^{-48}} \approx 360.59$. The payments total $48 \cdot 360.59 = 17\,308.32$, so the interest is about 2308.32.
:::

::: solution exr:gsm-table
$P = \frac{6000 \cdot 0.08}{1 - 1.08^{-3}} \approx 2328.20$. Year 1: interest 480.00, paid back 1848.20, debt 4151.80. Year 2: interest 332.14, paid back 1996.06, debt 2155.74. Year 3: interest 172.46, paid back 2155.74, debt 0.00. The parts paid back grow by the factor 1.08.
:::

::: solution exr:gsm-factor-numbers
(a) $12 = 2 \cdot 6 = 3 \cdot 4 = 4 \cdot 3 = 6 \cdot 2$. By @prop:gsm-not-prime, $2^2 - 1 = 3$, $2^3 - 1 = 7$, $2^4 - 1 = 15$ and $2^6 - 1 = 63$ divide $2^{12} - 1$. (b) $2^{12} - 1 = 4095 = 63 \cdot 65 = 3^2 \cdot 5 \cdot 7 \cdot 13$.
:::

::: solution exr:gsm-find-ratio
$3\left(1 + r + r^2\right) = 39$ gives $r^2 + r - 12 = 0$, so $(r - 3)(r + 4) = 0$. For $r = 3$: $3 + 9 + 27$. For $r = -4$: $3 - 12 + 48$.
:::

::: solution exr:gsm-from-sums
$S_n = 1 \cdot \left(4^n - 1\right)$, so by @prop:gsm-sums-rule with $c = 1$ and $r = 4$, $a_1 = 3$ and the ratio is 4. Then $a_6 = 3 \cdot 4^5 = 3072$. Check: $S_2 - S_1 = 15 - 3 = 12 = 3 \cdot 4$.
:::

::: solution exr:gsm-divides
By @prop:gsm-difference, $x - y$ divides $x^n - y^n$. (a) $7 - 1 = 6$. (b) $11 - 4 = 7$. (c) For odd $n$, $5^n + 1 = 5^n - (-1)^n$, and $5 - (-1) = 6$ divides it.
:::

::: solution exr:gsm-pension
(a) The present value of the pension: $1500 \cdot \frac{1 - 1.003^{-240}}{0.003} \approx 256\,361.41$. (b) $P \cdot \frac{1.004^{420} - 1}{0.004} = 256\,361.41$ gives $P \approx 176.90$ a month.
:::

::: solution exr:gsm-how-long-loan
The interest of the first month is 60. With 400: $n = -\frac{\log 0.85}{\log 1.005} \approx 32.6$, so 33 payments. With 250: $n = -\frac{\log 0.76}{\log 1.005} \approx 55.0$, so 56 payments. Only the part above the interest pays back the debt at the start: 340 against 190, almost twice as much.
:::

::: solution exr:gsm-phone
The payments are worth $40 \cdot \frac{1 - 1.01^{-24}}{0.01} \approx 849.74$ now, less than 900, so paying monthly is cheaper. Their total is 960, but this ignores the interest that the money earns until each payment is due.
:::

::: hint exr:gsm-perfect
The divisors of $N = 2^{n-1}p$ are $2^k$ and $2^k p$ for $k = 0, 1, \dots, n - 1$. Add them all with @thm:gsm-sum, and show that the total is $2N$.
:::

::: hint exr:gsm-weighted-sum
Compute $T - xT$. The result is a geometric series minus one term. The answer is $T = \frac{1 - (n + 1)x^n + nx^{n+1}}{(1 - x)^2}$.
:::

::: hint exr:gsm-bound
Each added payment adds a positive present value. In @thm:gsm-present, the number $(1 + i)^{-n}$ is positive. A fund of $\frac{P}{i}$ pays the interest $P$ each period and never shrinks.
:::
