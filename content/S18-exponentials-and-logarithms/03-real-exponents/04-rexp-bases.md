---
title: "Which bases?"
---

So far the base was larger than 1. In this section we allow every positive base, and we explain why the book never writes $b^x$ for a negative base $b$ and an exponent $x$ that is not a whole number.

## The base 1 and the bases below 1

For the base 1 there is nothing to squeeze: every rational power of 1 is 1, so we put $1^x = 1$ for every real $x$.

For a base $b$ with $0 < b < 1$, the number $\frac{1}{b}$ is larger than 1, so $\left(\frac{1}{b}\right)^x$ already has a meaning. The laws of exponents tell us what $b^x$ must be.

::: definition def:rexp-small-base (A base between 0 and 1)
Let $0 < b < 1$, and let $x$ be a real number. Then $b^x = \left(\dfrac{1}{b}\right)^{-x}$.
:::

For a rational $x$ this is the old power, because $b^r = \left(\frac{1}{b}\right)^{-r}$ for rational exponents. The laws of @thm:rexp-laws carry over: for example $b^x b^y = \left(\frac{1}{b}\right)^{-x}\left(\frac{1}{b}\right)^{-y} = \left(\frac{1}{b}\right)^{-x-y} = b^{x+y}$. The rule of order turns round, as in @prop:rexp-order-small: for $0 < b < 1$ and $x < y$ we get $b^x > b^y$.

::: example ex:rexp-half-root-two
$\left(\frac{1}{2}\right)^{\sqrt{2}} = 2^{-\sqrt{2}} = \dfrac{1}{2^{\sqrt{2}}} \approx \dfrac{1}{2.665} \approx 0.375$.
:::

@fig:rexp-bases shows the graphs for the bases 3, 2, 1, $\frac{1}{2}$ and $\frac{1}{3}$. All of them pass through the point $(0, 1)$, because $b^0 = 1$. The graph for $\frac{1}{b}$ is the mirror image of the graph for $b$ in the $y$-axis, because $\left(\frac{1}{b}\right)^x = b^{-x}$. Chapter 4 studies these graphs as functions.

::: figure fig:rexp-bases {fig=s18-rexp-bases width=0.8}
The graphs of $y = b^x$ for $b = 3$, 2, 1, $\frac{1}{2}$ and $\frac{1}{3}$. They all pass through $(0, 1)$. The graphs for $2$ and $\frac{1}{2}$ are mirror images in the $y$-axis, and so are the graphs for $3$ and $\frac{1}{3}$.
:::

## The base 0

For $x > 0$ it is natural to put $0^x = 0$. For $x < 0$ the power would be $\frac{1}{0^{-x}} = \frac{1}{0}$, which has no meaning. The power $0^0$ is a long story, and S15 left it out. In this book the base of $b^x$ is always positive, so the base 0 does not appear.

## Negative bases

For a whole exponent a negative base is harmless: $(-2)^3 = -8$ and $(-2)^{-2} = \frac{1}{4}$. Trouble starts with fractions. In Chapter 2 we met the pitfall $(-8)^{1/3}$ and $(-8)^{2/6}$. The cube root of $-8$ is $-2$, but $(-8)^{2/6}$ read as $\sqrt[6]{(-8)^2} = \sqrt[6]{64}$ is $2$. Two names of one exponent, $\frac{1}{3} = \frac{2}{6}$, give two different values.

Even if we use only fractions in lowest terms with odd denominators, where an odd root of a negative number exists, the points do not form a curve. @fig:rexp-negative shows the points $\left(\frac{p}{q}, (-2)^{p/q}\right)$ for odd $q \le 9$. An even numerator gives a positive power, and an odd numerator gives a negative power. Near every exponent there are points of both kinds, about $2^x$ above the axis and about $-2^x$ below it.

::: figure fig:rexp-negative {fig=s18-rexp-negative width=0.85}
The points $\left(\frac{p}{q}, (-2)^{p/q}\right)$ for fractions $\frac{p}{q}$ in lowest terms between 0 and 2 with $q = 1, 3, 5, 7, 9$. Filled dots have an even numerator and lie above the axis. Rings have an odd numerator and lie below it. The dashed curves are $y = 2^x$ and $y = -2^x$.
:::

So there is no squeeze for $(-2)^{\sqrt{2}}$: the powers near the exponent $\sqrt{2}$ do not come close to one number. The laws of exponents give a second reason, in a proof of one line.

::: proposition prop:rexp-no-negative (No real power for a negative base)
There is no real number $c$ with $c^2 = -2$. So no meaning of $(-2)^{1/2}$ as a real number can obey the law $\left(b^x\right)^y = b^{xy}$, which would give $\left((-2)^{1/2}\right)^2 = (-2)^1 = -2$.
:::

::: proof
For every real number $c$, the square $c^2 = c \cdot c$ is a product of two numbers with the same sign, or 0, so $c^2 \ge 0$. But $-2 < 0$.
:::

::: pitfall pit:rexp-calculator (The calculator knows best)
Kim types $(-8)^{\wedge}(1/3)$ into a calculator and gets an error, or a strange number with $i$ in it. She types $(-8)^{\wedge}(2/6)$ and gets 2. The calculator is not broken. Powers with a fractional exponent need a positive base. For the cube root of $-8$, write $\sqrt[3]{-8} = -2$, and use the rules for odd roots from Chapter 2.
:::

From now on, the base of a power with a real exponent is a positive number. The result is always positive: $b^x > 0$ for every $b > 0$ and every real $x$.

::: check chk:rexp-bases
1. Write $\left(\frac{1}{3}\right)^{\pi}$ as a power of 3, and decide whether it is larger or smaller than $\left(\frac{1}{3}\right)^{3}$.
2. Which of the points $(0, 1)$, $(1, 2)$ and $(-1, 2)$ lie on the graph of $y = \left(\frac{1}{2}\right)^x$?
3. Compute $(-2)^{1/3}$, $(-2)^{2/3}$ and $(-2)^{3/3}$ as real numbers, with odd roots. Are they above or below the axis?
4. Why does the book not define $(-3)^{\sqrt{2}}$?
:::
