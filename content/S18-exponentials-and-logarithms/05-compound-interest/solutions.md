---
title: Solutions
---

## Check yourself

::: answer chk:cmpd-yearly
1. $2500 \cdot 1.03^8 \approx 3166.93$.
2. $20\,000 \cdot 1.05^{-6} \approx 14\,924.31$.
3. $(1 + r)^5 = \frac{5000}{4000} = 1.25$, so $1 + r = 1.25^{1/5} \approx 1.0456$, and the rate is about 4.56 %.
4. In each year the compound account earns $r$ times its amount, and by @prop:cmpd-beats-simple this amount is larger than the simple amount, which is at least $P$. The simple account earns only $rP$. So the compound account gains more in each year, and the gap grows.
:::

::: answer chk:cmpd-periods
1. $8000 \cdot 1.005^{24} \approx 9017.28$.
2. The rate for one period is 2.5 %, and 4 years have 8 periods.
3. Take $r = 0.12$, $n = 6$ and $k = 2$ in @prop:cmpd-split: $1.01^{12} > 1.02^6$. A calculator gives $1.01^{12} \approx 1.12683$ and $1.02^6 \approx 1.12616$.
4. For a small $s$, the square $s^2$ is much smaller than $s$. For example, $s = 0.01$ gives $\frac{s^2}{4} = 0.000025$, which is 400 times smaller than $s$.
:::

::: answer chk:cmpd-effective
1. $1.02^4 - 1 \approx 0.0824$, so 8.24 %.
2. $\left(1 + \frac{0.049}{12}\right)^{12} \approx 1.05012$. So 4.9 % added monthly is better, by a small amount.
3. $1.015^{12} - 1 \approx 0.1956$, so 19.56 %.
4. 9 months are $\frac34$ of a year: $2000 \cdot 1.06^{3/4} \approx 2089.34$.
:::

::: answer chk:cmpd-saving
1. $\frac{3^8 - 1}{3 - 1} = \frac{6560}{2} = 3280$.
2. $500 \cdot \frac{1.03^6 - 1}{0.03} \approx 3234.20$.
3. $R = \frac{4000 \cdot 0.06 \cdot 1.06^3}{1.06^3 - 1} \approx 1496.44$.
4. The interest of each year is $r$ times the debt. The debt falls, so the interest falls, and a larger part of the same payment goes to the debt.
:::

::: answer chk:cmpd-depreciation
1. $600 \cdot 0.75^3 = 253.125 \approx 253.13$.
2. $0.88^5 \approx 0.5277$, so about 52.77 %.
3. $1000 \cdot 1.02^{-10} \approx 820.35$.
4. $1.1^{10} \approx 2.5937$. Yes, it is between $2.4414$ and $2.6130$. Note that @prop:cmpd-split does not prove this, since 10 is not a multiple of 4 and 12 is not a multiple of 10.
:::

## Exercises

::: solution exr:cmpd-amounts
(a) $3000 \cdot 1.04^6 \approx 3795.96$. (b) $3000 \cdot 1.01^{24} \approx 3809.20$. (c) $3000 \cdot \left(1 + \frac{0.04}{12}\right)^{72} \approx 3812.23$.
:::

::: solution exr:cmpd-present-values
At 3 %: $15\,000 \cdot 1.03^{-10} \approx 11\,161.41$. At 6 %: $15\,000 \cdot 1.06^{-10} \approx 8375.92$. At the higher rate a smaller deposit grows to the same 15 000.
:::

::: solution exr:cmpd-effective-rates
(a) $\left(1 + \frac{0.09}{12}\right)^{12} - 1 \approx 9.381$ %. (b) $1.045^2 - 1 = 9.2025$ %. (c) $1.025^4 - 1 \approx 10.381$ %.
:::

::: solution exr:cmpd-sums
(a) $\frac{1.1^5 - 1}{0.1} = 6.1051$. (b) With $m = \frac12$ and $n = 10$: $\frac{(1/2)^{10} - 1}{1/2 - 1} = 2 - \frac{1}{2^9} = 1.998046875$.
:::

::: solution exr:cmpd-laptop
The values are 1050, 735, 514.50 and 360.15 after 1 to 4 years. After 5 years the value is about 252.10, so it is first below 300 after 5 years.
:::

::: solution exr:cmpd-simple-compound
Simple: $5000 \cdot 1.7 = 8500$. Compound: $5000 \cdot 1.07^{10} \approx 9835.76$. The interest on interest is about 1335.76.
:::

::: solution exr:cmpd-double-rate
$(1 + r)^8 = 2$ gives $1 + r = 2^{1/8} \approx 1.0905$, about 9.05 %. $(1 + r)^{20} = 3$ gives $1 + r = 3^{1/20} \approx 1.0565$, about 5.65 %.
:::

::: solution exr:cmpd-not-multiple
(a) Monthly: $1000 \cdot 1.01^{12} \approx 1126.83$. Daily: $1000 \cdot \left(1 + \frac{0.12}{365}\right)^{365} \approx 1127.47$. (b) The proposition compares $n$ with $kn$ for a whole number $k$. But 365 is not a multiple of 12, so no $k$ fits. (c) Take $n = 12$, $k = 2$, and then $n = 365$, $k = 2$. The values are about 1127.16 and 1127.49.
:::

::: solution exr:cmpd-three-offers
A: 7 %. B: $\left(1 + \frac{0.068}{12}\right)^{12} - 1 \approx 7.016$ %. C: $\left(1 + \frac{0.0685}{365}\right)^{365} - 1 \approx 7.089$ %. So C is the best and A is the worst, although A has the highest nominal rate.
:::

::: solution exr:cmpd-monthly-plan
Use @prop:cmpd-savings with months as periods: $D = 100$, rate $0.005$, and $n = 60$. Then $S = 100 \cdot \frac{1.005^{60} - 1}{0.005} \approx 6977.00$. The deposits are 6000, so the interest is about 977.00.
:::

::: solution exr:cmpd-car-loan
With months as periods, $m = 1.005$ and $n = 36$: $R = \frac{15\,000 \cdot 0.005 \cdot 1.005^{36}}{1.005^{36} - 1} \approx 456.33$. The payments add up to about $36 \cdot 456.33 = 16\,427.88$, so the interest is about 1428.
:::

::: solution exr:cmpd-real-growth
In one year the savings grow by the factor 1.04, and prices by the factor 1.025. So the real value grows by the factor $\frac{1.04}{1.025} \approx 1.0146$, about 1.46 % a year. After 10 years: $10\,000 \cdot \left(\frac{1.04}{1.025}\right)^{10} \approx 11\,563.64$.
:::

::: solution exr:cmpd-half-value
$0.85^4 \approx 0.522$ and $0.85^5 \approx 0.444$, so the value is first below half after 5 years. For exactly 4 years we need $(1 - d)^4 = \frac12$, so $1 - d = \left(\frac12\right)^{1/4} \approx 0.8409$ and $d \approx 15.91$ %.
:::

::: solution exr:cmpd-start-of-year
Let $m = 1 + r$. The deposit at the start of year $k$ earns interest for $n - k + 1$ years, so it grows to $D m^{n-k+1}$. The sum is $D(m + m^2 + \dots + m^n) = D m (1 + m + \dots + m^{n-1}) = D(1 + r) \cdot \frac{(1 + r)^n - 1}{r}$ by @prop:cmpd-sum. Each deposit is one year earlier than in @prop:cmpd-savings, so the total is $1 + r$ times larger.
:::

::: solution exr:cmpd-two-accounts
B holds $6000 \cdot 1.06^t$ and A holds $10\,000 \cdot 1.03^t$. Their ratio is $0.6 \cdot \left(\frac{1.06}{1.03}\right)^t$, and the factor $\frac{1.06}{1.03} > 1$ makes it grow above every bound, so it passes 1. After 17 years B holds about 16 156.64 and A about 16 528.48. After 18 years B holds about 17 126.03 and A about 17 024.33. So B first holds more in year 18.
:::

::: hint exr:cmpd-loan-present
Take out the factor $\frac{R}{m}$ and use @prop:cmpd-sum with the factor $\frac1m$. Then compare with the formula for $R$ in @prop:cmpd-loan.
:::

::: hint exr:cmpd-forever
Write $B_k = \left(L - \frac{R}{r}\right) m^k + \frac{R}{r}$. The sign of $L - \frac{R}{r}$ decides the three cases, and $m^k \ge 1 + kr$ by @prop:dbl-bernoulli. The prize fund needs $\frac{5000}{0.04} = 125\,000$.
:::

::: hint exr:cmpd-ceiling
First show $\left(1 + \frac{r}{n}\right)\left(1 - \frac{r}{n}\right) < 1$, and raise to the power $n$. Then use @prop:dbl-bernoulli: $\left(1 - \frac{r}{n}\right)^n \ge 1 - r$. For $r = 0.12$, the bound is $\frac{1}{0.88} \approx 1.13636$.
:::
