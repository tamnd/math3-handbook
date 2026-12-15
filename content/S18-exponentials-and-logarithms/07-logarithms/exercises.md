---
title: Exercises
---

::: exercise exr:logd-compute {level=1}
Compute from the definition: $\log_2 64$, $\log_5 \frac{1}{125}$, $\log 10^7$, $\log_4 2$, $\log_9 27$ and $\log_{1/2} 16$.
:::

::: exercise exr:logd-forms {level=1}
Write each power form in logarithm form, and each logarithm form in power form: $7^2 = 49$, $2^{-5} = \frac{1}{32}$, $100^{1/2} = 10$, $\log_3 243 = 5$, $\log 0.1 = -1$ and $\ln 1 = 0$.
:::

::: exercise exr:logd-solve {level=1}
Solve each equation: $\log_3 x = 5$, $\log_x 81 = 4$, $\log_2 (x + 1) = 3$, $\log_6 (2x) = 0$ and $2^x = 7$.
:::

::: exercise exr:logd-search {level=1}
Use a calculator and the search of @sec:logd-question to find the solution of $3^x = 20$ to two decimals. Compare with the value of $\frac{\log 20}{\log 3}$ on the calculator. Chapter 8 proves that this quotient is $\log_3 20$.
:::

::: exercise exr:logd-digits {level=1}
Given $\log 2 \approx 0.30103$, $\log 5 \approx 0.69897$ and $\log 7 \approx 0.84510$, find the number of digits of $2^{64}$, $5^{100}$ and $7^{20}$. Use @ex:logd-power-digits as a model.
:::

::: exercise exr:logd-domain {level=1}
Give the domain and the vertical asymptote of $y = \log_2 (x + 4)$, $y = \log (5 - x)$ and $y = \ln (2x - 6)$.
:::

::: exercise exr:logd-bounds {level=2}
Prove that $2 < \log_3 10 < 2.1$. Use $3^2 < 10$ and $3^{21} = 10\,460\,353\,203$ with @prop:logd-estimate.
:::

::: exercise exr:logd-compare-logs {level=2}
Without a calculator, put the numbers $\log_2 10$, $\log_3 25$ and $3$ in order. Then put $\log_2 3$, $\log_3 2$ and $1$ in order.
:::

::: exercise exr:logd-irrational-log2 {level=2}
Prove that $\log 2$ is not a fraction. Follow the proof of @prop:logd-irrational.
:::

::: exercise exr:logd-irrational-more {level=2}
Prove that $\log_2 5$ and $\log_3 2$ are not fractions. Is $\log_4 8$ a fraction?
:::

::: exercise exr:logd-slope-three {level=2}
Use @prop:logd-slope with $b = 3$ and $k = 10$. Compute $h$, and give an interval for the slope of the chord of $y = 3^x$ from $(0, 1)$ to $(h, 3^h)$. Check it with a calculator. What is the slope of $y = 10^x$ at $(0, 1)$?
:::

::: exercise exr:logd-inverse {level=2}
Let $f(x) = 3 \cdot 2^x - 1$. Give the range of $f$. Find the inverse $f^{-1}$, with its domain, and check that $f\left(f^{-1}(y)\right) = y$.
:::

::: exercise exr:logd-bacteria {level=2}
A culture of bacteria doubles every 20 minutes. After how many minutes is it 1000 times as large? Write the answer with a logarithm. Use $2^9 < 1000 < 2^{10}$ to catch it between two whole numbers of minutes.
:::

::: exercise exr:logd-first-digit {level=3}
Let $n \ge 1$ be a whole number, and let $f$ be the part of $\log n$ after the decimal point, so that $\log n = k + f$ with $k$ whole and $0 \le f < 1$. Prove that the first digit of $n$ is the digit $d$ with $\log d \le f < \log (d + 1)$. Use this and $\log 2^{100} = 30.103$ to find the first digit of $2^{100}$.
:::

::: exercise exr:logd-not-power {level=3}
Let $n \ge 2$ be a whole number. Prove that $\log_2 n$ is a fraction only when $n$ is a power of 2.
:::

::: exercise exr:logd-slower {level=3}
Prove that $\log_2 x < x$ for every $x > 0$. First show that $2^x > x$ for every real $x$, with the inequality of Bernoulli for the whole part of $x$.
:::

## Talk about it

1. A friend says: "A logarithm is a power." Is this right? Explain the difference between a power and an exponent with the example $\log_2 8 = 3$.
2. Why does a calculator have a button for $\log$ and one for $\ln$, but not one for every base? What would you do to find $\log_7 100$ with no button for the base 7?
3. Earthquakes, the loudness of sound and the acidity of water are measured on scales of common logarithms. Find one of these scales, and explain what a step of 1 on it means.
4. Project: list the pairs $(p, q)$ with $q \le 60$ for which $3^q$ and $2^p$ are close. Which fractions $\frac{p}{q}$ come closest to $\log_2 3$? Explain why music uses 12 notes, and why some theories of music split the octave into 53 steps.
