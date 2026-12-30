---
title: Exercises
---

::: exercise exr:bnt-expand {level=1}
Expand (a) $(x + 1)^4$, (b) $(x - 2)^4$, (c) $(2 + y)^5$.
:::

::: exercise exr:bnt-six {level=1}
Write row 6 of Pascal's triangle, and expand $(a + b)^6$ and $(a - b)^6$.
:::

::: exercise exr:bnt-coefficients {level=1}
Find (a) the coefficient of $x^4$ in $(x + 3)^7$, (b) the coefficient of $x^2$ in $(1 - 2x)^6$.
:::

::: exercise exr:bnt-third {level=1}
Find the third term of $(x - 2)^{10}$.
:::

::: exercise exr:bnt-estimate-two {level=1}
Estimate $1.01^8$ and $0.98^5$ to four decimal places with the first terms of an expansion. Then check with a calculator.
:::

::: exercise exr:bnt-hundred-one {level=1}
Compute $101^4$ and $1001^3$ with the binomial theorem, with no calculator.
:::

::: exercise exr:bnt-no-x {level=2}
Find the term with no $x$ in (a) $\left(x + \frac{1}{x}\right)^8$, (b) $\left(2x - \frac{1}{x^2}\right)^6$.
:::

::: exercise exr:bnt-plus-minus {level=2}
Simplify $(a + b)^4 + (a - b)^4$. Then find $\left(\sqrt{2} + 1\right)^4 + \left(\sqrt{2} - 1\right)^4$ with no calculator.
:::

::: exercise exr:bnt-find-n {level=2}
(a) In $(1 + x)^n$ the coefficient of $x^2$ is 45. Find $n$. (b) In $(1 + 2x)^n$ the coefficient of $x$ is 24. Find $n$ and the coefficient of $x^2$.
:::

::: exercise exr:bnt-middle {level=2}
Find the middle term of $\left(x - \frac{1}{x}\right)^{10}$.
:::

::: exercise exr:bnt-largest {level=2}
Which coefficients of $(1 + x)^{15}$ are the largest? Find their value.
:::

::: exercise exr:bnt-three {level=2}
Prove that $\sum_{k=0}^{n} \binom{n}{k} 2^k = 3^n$ with the binomial theorem. Then prove it by counting the ways to give each of $n$ students a red, a white or a blue badge.
:::

::: exercise exr:bnt-odd-committee {level=2}
A club has 10 members. How many committees with an odd number of members can it form?
:::

::: exercise exr:bnt-two-chairs {level=3}
Prove that $\sum_{k=2}^{n} k(k - 1) \binom{n}{k} = n(n - 1) 2^{n-2}$ for every $n \ge 2$, by a count.
:::

::: exercise exr:bnt-thousand {level=3}
Is $1.01^{1000}$ greater than 1000? Decide with no calculator.
:::

::: exercise exr:bnt-divisible {level=3}
Use the binomial theorem to prove that $6^n - 1$ is divisible by 5 and that $9^n - 1$ is divisible by 8, for every whole number $n \ge 1$.
:::

::: exercise exr:bnt-last-digits {level=3}
Find the last two digits of $11^{10}$ and of $9^{10}$ with no calculator.
:::

::: exercise exr:bnt-vandermonde {level=4}
Let $m, n, r$ be whole numbers with $r \le m$ and $r \le n$. Compare the coefficients of $x^r$ on the two sides of $(1 + x)^m (1 + x)^n = (1 + x)^{m+n}$, and prove that
$$ \sum_{k=0}^{r} \binom{m}{k} \binom{n}{r - k} = \binom{m + n}{r}. $$
Give a second proof with a committee of $r$ people from $m$ women and $n$ men. Then show that $\sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$.
:::

::: exercise exr:bnt-root-three {level=4}
Prove that $\left(2 + \sqrt{3}\right)^n + \left(2 - \sqrt{3}\right)^n$ is an even whole number for every $n \ge 1$. Deduce that $\left(2 + \sqrt{3}\right)^n$ is a little less than a whole number, and find that whole number for $n = 5$.
:::

## Talk about it

1. The powers of 11 show the rows of Pascal's triangle up to row 4. The powers of 101 show them as blocks of two digits, such as $101^2 = 10201$. Up to which row do they work? Why?
2. The chapter proves the binomial theorem twice, by counting strings and by induction. Which proof helps you more to remember the formula? Explain the counting proof to a friend with the strings of length 3.
3. A friend writes $(a + b)^2 = a^2 + b^2$ "because the power goes into the bracket". Which example with numbers, and which picture, would you use to convince your friend?

Project: The estimate $1.05^n \approx 1 + 0.05n + \frac{n(n - 1)}{2} 0.05^2$ uses the first three terms of the binomial theorem. Make a table with $n = 1, 2, \dots, 20$, the estimate and the value from a calculator. From which $n$ on is the estimate wrong by more than 1%? Explain why the estimate is too small for every $n \ge 3$.
