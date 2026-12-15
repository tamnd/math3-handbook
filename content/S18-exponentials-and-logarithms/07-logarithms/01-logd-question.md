---
title: "Which power gives 10?"
---

We look for the number $x$ with $2^x = 10$. Is there such a number? Is there only one? And how do we find its decimals? In this section we answer the three questions, for every positive base except 1, with the tools of Chapters 3 and 4.

## A search by decimals

Since $2^3 = 8 < 10 < 16 = 2^4$, the rule of order (@prop:rexp-order-real) says that the exponent lies between 3 and 4. Now try the exponents $3.1$, $3.2$, and so on, with a calculator. We get $2^{3.3} \approx 9.85 < 10$ and $2^{3.4} \approx 10.56 > 10$, so the exponent lies between $3.3$ and $3.4$. One more decimal: $2^{3.32} \approx 9.987 < 10$ and $2^{3.33} \approx 10.056 > 10$. The table shows the first steps.

| exponents | lower power | upper power |
|---|---|---|
| 3 and 4 | 8 | 16 |
| 3.3 and 3.4 | 9.849 | 10.556 |
| 3.32 and 3.33 | 9.987 | 10.056 |
| 3.321 and 3.322 | 9.9936 | 10.0005 |
| 3.3219 and 3.3220 | 9.99981 | 10.00050 |

Each row fixes one more decimal of the exponent: $x = 3.3219\ldots$ This is the squeeze of Chapter 3, run backwards. There we knew the exponent and caught the power. Here we know the power and catch the exponent. @fig:logd-search shows the first three steps.

::: figure fig:logd-search {fig=s18-logd-search width=1}
The search for the exponent $x$ with $2^x = 10$. (a) On the graph of $y = 2^x$, the line $y = 10$ meets the curve between $x = 3$ and $x = 4$. (b) The intervals of exponents $[3, 4]$, $[3.3, 3.4]$ and $[3.32, 3.33]$, each inside the one before.
:::

## Exactly one solution

The search works for every base $b > 1$ and every target $y > 0$. Chapter 4 turned a search of this kind into a proof. There the interval of exponents was halved at each step, and here it is cut into ten parts, but the argument is the same.

::: theorem thm:logd-exists (One exponent for each positive number)
Let $b > 0$ with $b \ne 1$. If $y > 0$, there is exactly one real number $x$ with $b^x = y$. If $y \le 0$, there is no real number $x$ with $b^x = y$.
:::

::: proof
For $y > 0$, this is @thm:expf-range. Its proof catches the exponent in nested intervals, and the completeness of the real numbers (@rem:rexp-complete) gives one number in all of them. For $y \le 0$, every power $b^x$ with $b > 0$ is positive (@thm:expf-shape for $b > 1$, and @def:rexp-small-base for $0 < b < 1$). So no power is equal to $y$.
:::

On the graph, the theorem says that every horizontal line above the $x$-axis meets the curve $y = b^x$ exactly once, and a line on the axis or below it never meets the curve (@fig:expf-hline). The base 1 is excluded, because $1^x = 1$ for every $x$. The equation $1^x = 1$ has every real number as a solution, and $1^x = 2$ has none.

## Each step is a comparison of whole numbers

A calculator gives $2^{3.3} \approx 9.85$. Can we check that $2^{3.3} < 10$ with no calculator? The exponent $3.3$ is the fraction $\frac{33}{10}$, and a fraction exponent can be removed with a power.

::: proposition prop:logd-compare (Compare with whole powers)
Let $b > 0$ and $y > 0$, and let $p$ and $q$ be whole numbers with $q \ge 1$. Then $b^{p/q} < y$ if and only if $b^p < y^q$. The same holds with $>$ or $=$ in place of $<$.
:::

::: proof
For positive numbers $u$ and $v$, the rule "$u < v$ implies $u^q < v^q$" follows by multiplying the inequality $u < v$ by itself $q$ times. Its converse also holds: if $u \ge v$, then $u^q \ge v^q$. So $u < v$ if and only if $u^q < v^q$, and in the same way for $>$ and $=$. Apply this to $u = b^{p/q}$ and $v = y$. By the law of the power of a power (@thm:rexp-laws), $u^q = b^{(p/q) \cdot q} = b^p$.
:::

::: example ex:logd-compare
(a) Is $2^{3.3} < 10$? By @prop:logd-compare with $p = 33$ and $q = 10$, this holds if and only if $2^{33} < 10^{10}$. Since $2^{33} = 8\,589\,934\,592 < 10\,000\,000\,000$, the answer is yes.

(b) Is $2^{3.4} > 10$? Here $3.4 = \frac{17}{5}$, so we compare $2^{17} = 131\,072$ with $10^5 = 100\,000$. The power of 2 is larger, so $2^{3.4} > 10$.

So the solution of $2^x = 10$ lies between $3.3$ and $3.4$, with no calculator at all.
:::

::: example ex:logd-whole
Find the exponent $x$ in each case.

(a) $3^x = 81$. Since $3^4 = 81$, the solution is $x = 4$, and by @thm:logd-exists it is the only one.

(b) $5^x = \frac{1}{25}$. Since $5^{-2} = \frac{1}{25}$, $x = -2$.

(c) $8^x = 2$. Since $8^{1/3} = 2$, $x = \frac{1}{3}$.

(d) $2^x = -4$. There is no solution, because every power of 2 is positive.
:::

::: pitfall pit:logd-negative-power
A student writes: "$2^x = -4$, so $x = -2$." But $2^{-2} = \frac{1}{4}$, a positive number. A negative exponent gives a small positive power, never a negative one. Check any answer by putting it back into the equation.
:::

::: check chk:logd-question
1. Between which two whole numbers does the solution of $3^x = 50$ lie? Give a reason.
2. Solve $4^x = 64$, $10^x = 0.01$ and $9^x = 3$.
3. Use a calculator to find the solution of $2^x = 5$ to one decimal.
4. Why does the equation $\left(\frac{1}{3}\right)^x = 0$ have no solution?
:::
