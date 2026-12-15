---
title: Quotients and powers
---

A product becomes a sum. In the same way a quotient becomes a difference, and a power becomes a product. Each of these two laws is again a law of exponents read backwards.

## The law of the quotient

::: theorem thm:logl-quotient (The law of the quotient)
Let $b > 0$ with $b \ne 1$, and let $x > 0$ and $y > 0$. Then
$$ \log_b \frac{x}{y} = \log_b x - \log_b y. $$
:::

::: proof
Write $x = \frac{x}{y} \cdot y$. Both factors are positive, so the law of the product (@thm:logl-product) gives $\log_b x = \log_b \frac{x}{y} + \log_b y$. Subtract $\log_b y$ from both sides.
:::

A second proof goes as in @sec:logl-product. Put $m = \log_b x$ and $n = \log_b y$. Then $\frac{x}{y} = \frac{b^m}{b^n} = b^{m - n}$ by @thm:rexp-laws, so $\log_b \frac{x}{y} = m - n$.

::: example ex:logl-quotient (A quotient)
Compute $\log_2 96 - \log_2 3$ without a calculator.

By the law of the quotient, $\log_2 96 - \log_2 3 = \log_2 \frac{96}{3} = \log_2 32 = 5$. Neither $\log_2 96$ nor $\log_2 3$ is a whole number, but their difference is.
:::

## The law of the power

The third law brings an exponent down in front of the logarithm.

::: theorem thm:logl-power (The law of the power)
Let $b > 0$ with $b \ne 1$, let $x > 0$, and let $r$ be a real number. Then
$$ \log_b \left(x^r\right) = r \log_b x. $$
:::

::: proof
Put $m = \log_b x$, so $b^m = x$. By the law of the power of a power for real exponents (@thm:rexp-laws),
$$ x^r = \left(b^m\right)^r = b^{rm}. $$
So $rm$ is the exponent that gives $x^r$ from the base $b$, and $\log_b \left(x^r\right) = rm = r \log_b x$.
:::

For a whole number $r = k$, the law of the power is the law of the product with $k$ equal factors: $\log_b x^k = \log_b x + \dots + \log_b x = k \log_b x$. But the theorem holds for every real $r$. For $r = \frac12$ it gives the logarithm of a square root, and for $r = -1$ it gives @prop:logl-reciprocal again.

::: example ex:logl-root (Roots and powers)
Compute $\log_3 \sqrt{27}$ and $\log 0.001^5$.

Since $\sqrt{27} = 27^{1/2}$, $\log_3 \sqrt{27} = \frac12 \log_3 27 = \frac{3}{2}$. Next, $\log 0.001^5 = 5 \log 0.001 = 5 \cdot (-3) = -15$.
:::

@fig:logl-power shows the law of the power for $r = 2$. The graph of $y = \log_2 (x^2)$ for $x > 0$ is the graph of $y = \log_2 x$ stretched upright by the factor 2.

::: figure fig:logl-power {fig=s18-logl-power width=0.75}
The law of the power on a graph. The curve $y = \log_2 (x^2)$ and the curve $y = 2 \log_2 x$ are one curve for $x > 0$: at each $x$ the height of $\log_2 x$ is doubled. The dashed curve is $y = \log_2 x$. At $x = 4$ the heights are 2 and 4.
:::

## The three laws together

The **laws of logarithms** are the three laws of this chapter, side by side with the laws of exponents that prove them. In the table, $b > 0$ with $b \ne 1$, the numbers $x$ and $y$ are positive, and $r$ is real.

| law of logarithms | law of exponents behind it |
|---|---|
| $\log_b (xy) = \log_b x + \log_b y$ | $b^m b^n = b^{m+n}$ |
| $\log_b \frac{x}{y} = \log_b x - \log_b y$ | $\frac{b^m}{b^n} = b^{m-n}$ |
| $\log_b \left(x^r\right) = r \log_b x$ | $\left(b^m\right)^r = b^{mr}$ |

With the three laws we can open the logarithm of a long expression into a sum of simple terms. This is "expanding" a logarithm.

::: example ex:logl-expand (Expanding a logarithm)
Expand $\log_2 \dfrac{8x^3}{\sqrt{y}}$ for $x > 0$ and $y > 0$.

First the quotient, then the product, then the powers:
$$ \log_2 \frac{8x^3}{\sqrt{y}} = \log_2 \left(8x^3\right) - \log_2 y^{1/2} = \log_2 8 + \log_2 x^3 - \frac12 \log_2 y = 3 + 3\log_2 x - \frac12 \log_2 y. $$
:::

The other way, we combine a sum of logarithms into one logarithm. The laws are equations, so we can read them from right to left. First bring each number in front of a logarithm up into the exponent with the law of the power. Then combine with the laws of the product and the quotient.

::: example ex:logl-combine (Combining logarithms)
Write $2\log 5 + \log 12 - \log 3$ as one logarithm, and compute it.

By the law of the power, $2 \log 5 = \log 25$. Then
$$ \log 25 + \log 12 - \log 3 = \log \frac{25 \cdot 12}{3} = \log 100 = 2. $$
:::

## Large powers

The law of the power answers questions about numbers that are too large for a calculator.

::: example ex:logl-digits (How many digits?)
How many digits does $2^{100}$ have? With which digit does it start?

By the law of the power, $\log 2^{100} = 100 \log 2 \approx 30.103$. So $2^{100} = 10^{30.103} = 10^{0.103} \cdot 10^{30}$. Since $10^{0.103} \approx 1.27$, the number is about $1.27 \cdot 10^{30}$. It has 31 digits, and its first digit is 1.
:::

In Chapter 1 the chessboard held $2^{64} - 1$ grains of rice. The same method gives $\log 2^{64} = 64 \log 2 \approx 19.27$, so $2^{64} \approx 1.8 \cdot 10^{19}$, a number with 20 digits.

In general, a whole number $N \ge 1$ has $k$ digits when $10^{k-1} \le N < 10^k$, so when $k - 1 \le \log N < k$. The number of digits is the whole part of $\log N$, plus 1. For the powers $N = 2^n$ this whole part follows the line $y = n \log 2$, as @fig:logl-digits shows.

::: figure fig:logl-digits {fig=s18-logl-digits width=0.75}
The number of digits of $2^n$ for $n = 1, \dots, 40$ (dots). The dots climb a stair, one step for each 3 or 4 values of $n$, and they lie between the lines $y = n \log 2$ and $y = n \log 2 + 1$.
:::

::: check chk:logl-quotient-power
1. Compute $\log_6 72 - \log_6 2$.
2. Compute $\log_2 \sqrt[3]{16}$ and $\log 10^{-4.5}$.
3. Expand $\ln \dfrac{x^2 y}{e^3}$ for $x > 0$ and $y > 0$.
4. Write $3 \log_2 6 - \log_2 27$ as one logarithm, and compute it.
5. How many digits does $3^{50}$ have? Use $\log 3 \approx 0.4771$.
:::
