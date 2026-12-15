---
title: Interest at every moment
---

A bank that adds interest every second still adds it in steps. We can think of the end of this process: interest that is added at every moment, so that the amount grows with no steps at all. This section finds the amount for such interest.

## From 100 % to any rate

At the rate $r$ a year with $n$ parts, one coin grows in one year to $\left(1 + \frac{r}{n}\right)^n$. Take $r = 0.05$, and put $m = 20n$. Then $\frac{r}{n} = \frac{0.05}{n} = \frac{1}{20n} = \frac1m$, and $n = 0.05m$. By the law of a power of a power,
$$ \left(1 + \frac{0.05}{n}\right)^n = \left(1 + \frac1m\right)^{0.05m} = \left(\left(1 + \frac1m\right)^m\right)^{0.05} = a_m^{0.05}. $$
So the amount at 5 % with $n$ parts is the amount at 100 % with $m = 20n$ parts, raised to the power $0.05$. As $n$ grows, $a_m$ comes close to $e$, and the amount comes close to $e^{0.05}$.

::: proposition prop:enum-any-rate (The amount at a rate r)
Let $r > 0$, and let $m \ge 1$ be a whole number. Then
$$ a_m^r < e^r < b_m^r, \qquad \text{and} \qquad \frac{b_m^r}{a_m^r} = \left(1 + \frac1m\right)^r. $$
:::

::: proof
By @def:enum-e, $a_m < e < b_m$. All three numbers are positive and $r > 0$, so the rule "larger base, larger power" (@prop:rexp-base-order) gives $a_m^r < e^r < b_m^r$. For the ratio, $b_m = a_m \left(1 + \frac1m\right)$, and the law of the power of a product gives $b_m^r = a_m^r \left(1 + \frac1m\right)^r$.
:::

The ratio $\left(1 + \frac1m\right)^r$ comes close to 1 as $m$ grows (@exr:enum-ratio-one). So $e^r$ is caught between two amounts that close in, in the same way as $e$. For $r = 0.05$:

| $m$ | 10 | 100 | 1000 |
|---|---|---|---|
| $a_m^{0.05}$ | 1.048 81 | 1.051 01 | 1.051 24 |
| $b_m^{0.05}$ | 1.053 82 | 1.051 53 | 1.051 30 |

and $e^{0.05} = 1.051\,27\ldots$ When $r = \frac1k$ for a whole number $k$, the same steps with $m = kn$ work for every $n$. For other rates the proof needs the tools of N1 Calculus, and we take the result on trust.

## Continuous compounding

::: definition def:enum-continuous (Continuous compounding)
Interest at the rate $r$ a year is **compounded continuously** when it is added at every moment. One coin then grows to $e^r$ in one year, the number that the amounts $\left(1 + \frac{r}{n}\right)^n$ approach as $n$ grows.
:::

After $t$ years the coin is multiplied by $e^r$ each year, so by the law of a power of a power it becomes $\left(e^r\right)^t = e^{rt}$. A principal $P$ becomes
$$ A = P e^{rt}. $$

::: example ex:enum-ten-years (Ten years at 5 %)
A sum of 1000 earns 5 % a year for 10 years. Compare yearly, monthly and continuous compounding.

Yearly: $1000 \cdot 1.05^{10} \approx 1628.89$. Monthly: $1000 \cdot \left(1 + \frac{0.05}{12}\right)^{120} \approx 1647.01$. Continuously: $1000 \cdot e^{0.5} \approx 1648.72$. Monthly interest is already close to continuous interest, and continuous interest is the most that more frequent payments can give (@fig:enum-continuous).
:::

::: figure fig:enum-continuous {fig=s18-enum-continuous width=0.85}
A sum of 1000 at 5 % a year for 10 years. Yearly compounding gives the points; continuous compounding gives the curve $y = 1000 e^{0.05t}$, which lies above them. After 10 years the gap is about 20.
:::

In one year, continuous interest at 5 % multiplies the amount by $e^{0.05} \approx 1.051\,27$. So it has the same effect as 5.127 % added once a year. @fig:enum-rates compares the yearly growth for the rate 5 % with different numbers of parts.

::: figure fig:enum-rates {fig=s18-enum-rates width=0.85}
The growth in one year, in percent, of a sum at 5 % a year, when the interest is added once, twice, 4 times, 12 times, 365 times and continuously. The bars rise from 5 % towards 5.127 % and never pass it.
:::

::: example ex:enum-backwards (How much to put in now?)
How much must Mai put in now, at 4 % a year compounded continuously, to have 10 000 after 5 years?

We need $P e^{0.04 \cdot 5} = 10\,000$, so $P = 10\,000 \cdot e^{-0.2} \approx 8187.31$. The negative exponent runs the growth backwards, as in Chapter 1.
:::

::: check chk:enum-continuous
1. Compute $2000 e^{0.03 \cdot 4}$, the amount after 4 years at 3 % compounded continuously.
2. At which rate, added once a year, does a sum grow as much as at 10 % compounded continuously?
3. Write $\left(1 + \frac{0.5}{n}\right)^n$ as a power of $a_m$, with $m = 2n$.
4. Which is more: 6 % compounded every month, or 5.9 % compounded continuously?
:::
