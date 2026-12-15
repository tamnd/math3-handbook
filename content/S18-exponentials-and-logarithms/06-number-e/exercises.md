---
title: Exercises
---

::: exercise exr:enum-table {level=1}
Compute $a_5$, $b_5$, $a_6$ and $b_6$ to three decimals. Which interval for $e$ do they give? Which of the two intervals is shorter?
:::

::: exercise exr:enum-daily {level=1}
The bank of the opening pays 100 % a year, and adds the interest every day. How much does 1 become after one year? How far is this amount from $e$?
:::

::: exercise exr:enum-three-banks {level=1}
You put 2500 in a bank at 8 % a year for 3 years. Compute the amount if the bank adds the interest every quarter, every month and continuously.
:::

::: exercise exr:enum-powers {level=1}
Use a calculator to compute $2^{1.5}$, $e^{1.5}$ and $3^{1.5}$, and then $2^{-2}$, $e^{-2}$ and $3^{-2}$. In which order are the three numbers in each row? Explain the two orders with @prop:rexp-base-order.
:::

::: exercise exr:enum-factorials {level=1}
Compute $7!$ and $s_7 = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{7!}$. Use @thm:enum-series to give an interval for $e$ with the length $\frac{1}{7! \cdot 7}$.
:::

::: exercise exr:enum-present {level=1}
Which amount must you put in a bank today to have 5000 after 6 years, at 3 % a year compounded continuously?
:::

::: exercise exr:enum-offers {level=1}
Three banks make offers for one year: 7 % paid once, 6.8 % compounded continuously, and 6.9 % compounded monthly. Give the effective growth of each offer. Which offer is the best?
:::

::: exercise exr:enum-chord-bounds {level=1}
Use @prop:enum-chord to give an interval for $e^{0.5}$, for $e^{0.25}$ and for $e^{0.1}$. Compare with the values of a calculator.
:::

::: exercise exr:enum-any-rate {level=2}
Let $r > 0$ and $c_n = \left(1 + \frac{r}{n}\right)^n$. Prove that $c_{n-1} < c_n$ for $n \ge 2$. Follow the proof of @prop:enum-rise, and show first that
$$\frac{1 + \frac{r}{n}}{1 + \frac{r}{n-1}} = 1 - \frac{r}{n(n - 1 + r)}.$$
:::

::: exercise exr:enum-ratio-one {level=2}
Let $r > 0$, and let $k$ be a whole number with $k \ge r$. Let $m$ be a whole number with $m \ge k$.

(a) Explain why $\left(1 + \frac1m\right)^r \le \left(1 + \frac1m\right)^k$.

(b) Use $1 + \frac1m = \frac{1}{1 - \frac{1}{m+1}}$ and the inequality of Bernoulli to show $\left(1 + \frac1m\right)^k \le \frac{m + 1}{m + 1 - k}$.

(c) Why does this show that $\left(1 + \frac1m\right)^r$ comes close to 1 as $m$ grows? For $r = 0.05$, which $m$ makes the ratio smaller than $1.0001$?
:::

::: exercise exr:enum-left-chords {level=2}
Let $h = \frac1k$ with $k \ge 2$. The chord of $y = e^x$ from $(-h, e^{-h})$ to $(0, 1)$ has the slope $\frac{1 - e^{-h}}{h}$. Use @prop:enum-chord to prove that this slope lies between $\frac{1}{1+h}$ and $1$.
:::

::: exercise exr:enum-minus {level=2}
(a) Compute $\left(1 - \frac1n\right)^n$ for $n = 2$, $10$ and $100$, and compare with $\frac1e \approx 0.3679$.

(b) Show that $\left(1 - \frac1n\right)^n = \frac{1}{b_{n-1}}$ for $n \ge 2$. Explain with @prop:enum-fall why these numbers rise towards $\frac1e$.
:::

::: exercise exr:enum-e-squared {level=2}
(a) Show that $\left(1 + \frac{2}{2m}\right)^{2m} = a_m^2$. Why is this number smaller than $e^2$?

(b) Compute $\left(1 + \frac{2}{1000}\right)^{1000}$ and the sum $1 + 2 + \frac{2^2}{2!} + \dots + \frac{2^{10}}{10!}$. Compare both with $e^2$ on a calculator.
:::

::: exercise exr:enum-doubling-time {level=2}
Money grows at 5 % a year, compounded continuously. Compute $e^{0.65}$ and $e^{0.7}$, and show that the money doubles between year 13 and year 14. At the rate $p$ %, why does the money double after about $\frac{70}{p}$ years?
:::

::: exercise exr:enum-not-fraction {level=3}
Prove that $e$ is not a fraction. Suppose that $e = \frac{p}{q}$ with whole numbers $p$ and $q \ge 2$. Use @thm:enum-series with $j = q$, and multiply by $q!$.
:::

::: exercise exr:enum-factorial-bounds {level=3}
(a) Show that $a_1 a_2 \cdots a_{n-1} = \frac{n^n}{n!}$ and $b_1 b_2 \cdots b_{n-1} = \frac{n^n}{(n-1)!}$.

(b) Use @prop:enum-between to prove that $e \left(\frac{n}{e}\right)^n < n! < e\,n \left(\frac{n}{e}\right)^n$ for $n \ge 2$. Check the bounds for $n = 5$ and $n = 10$.
:::

::: exercise exr:enum-pi {level=3}
Which number is larger, $e^\pi$ or $\pi^e$? Take on trust that $e^x > 1 + x$ for every real $x \ne 0$, a fact that N1 Calculus proves. Use $x = \frac{\pi}{e} - 1$.
:::

## Talk about it

1. Banks show two rates: the rate they quote and the effective rate of a year. Why do both exist? Find two real offers and compare them.
2. The opening shows that more payments give more money, but not without end. Explain the reason to a friend without formulas.
3. Why do mathematicians call $e$ natural, when 10 is the base of our numerals? Use the slopes of @sec:enum-natural-exp in your answer.
4. Project: on a spreadsheet, compute $a_n$, $b_n$ and $s_j$ in three columns for $n, j = 1, \dots, 30$. How many decimals of $e$ does each column give? Which column is the fastest, and why?
