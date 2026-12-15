---
title: "A larger exponent gives a larger power"
---

In Chapter 2 we gave a meaning to $b^r$ for every base $b > 0$ and every rational exponent $r$. For example, $2^{1/2} = \sqrt{2} \approx 1.414$, $2^{2/3} = \sqrt[3]{4} \approx 1.587$ and $2^{3/4} = \sqrt[4]{8} \approx 1.682$. The exponents grow, $\frac{1}{2} < \frac{2}{3} < \frac{3}{4}$, and the powers grow too. In this section we prove that this always happens when the base is larger than 1. This rule of order is the tool of the whole chapter.

## The powers of 2 in steps of a quarter

@fig:rexp-ladder shows the powers $2^{k/4}$ for $k = -4, -3, \ldots, 8$. Each step of $\frac{1}{4}$ to the right multiplies the height by the same number $2^{1/4} \approx 1.189$, because $2^{(k+1)/4} = 2^{k/4} \cdot 2^{1/4}$ by the laws of exponents for rational exponents. A factor larger than 1 makes each bar taller than the bar before it.

::: figure fig:rexp-ladder {fig=s18-rexp-ladder width=0.85}
The powers $2^{k/4}$ for $k = -4$ to $8$, as bars. Each bar is $2^{1/4} \approx 1.189$ times the bar on its left. Four steps double the height: the bars at 0, 1 and 2 have the heights 1, 2 and 4.
:::

The picture suggests the rule. The proof needs two steps. First we show that a positive rational power of a base larger than 1 is larger than 1. Then we compare two powers by their quotient.

::: proposition prop:rexp-above-one (Positive powers of a base above 1)
Let $b > 1$, and let $q > 0$ be a rational number. Then $b^q > 1$.
:::

::: proof
Write $q = \frac{m}{n}$ with whole numbers $m \ge 1$ and $n \ge 1$, and let $c = b^{1/n}$, the positive [[nth-root|$n$-th root]] of $b$. Suppose that $c \le 1$. A product of $n$ positive factors, each at most 1, is at most 1, so $c^n \le 1$. But $c^n = b > 1$, a contradiction. So $c > 1$. Then $c^m$ is a product of $m$ factors larger than 1, and so $b^q = c^m > 1$.
:::

::: proposition prop:rexp-order (The rule of order for rational exponents)
Let $b > 1$, and let $r < s$ be rational numbers. Then $b^r < b^s$.
:::

::: proof
The number $s - r$ is rational and positive, so $b^{s - r} > 1$ by @prop:rexp-above-one. By the law of the product for rational exponents, $b^s = b^r \cdot b^{s - r}$. Here $b^r > 0$, and we multiply it by a number larger than 1. So $b^s > b^r$.
:::

@fig:rexp-order-proof shows the proof as a picture. To go from the exponent $r$ to the larger exponent $s$, we multiply the height by the factor $b^{s - r}$, which is larger than 1.

::: figure fig:rexp-order-proof {fig=s18-rexp-order-proof width=0.7}
The proof of @prop:rexp-order for $b = 2$, $r = \frac{1}{2}$ and $s = \frac{3}{2}$. The point at $s$ is $2^{s - r} = 2$ times as high as the point at $r$.
:::

In the language of S17, the rule says that the function $r \mapsto b^r$ on the rational numbers is [[increasing-function|increasing]] when $b > 1$.

::: example ex:rexp-order-use
Which is larger, $5^{0.7}$ or $5^{3/4}$? Since $0.7 = \frac{7}{10} < \frac{3}{4}$ and $5 > 1$, the rule of order gives $5^{0.7} < 5^{3/4}$. We did not compute either power.
:::

## Bases between 0 and 1

For a base $b$ with $0 < b < 1$, the order turns round. The powers of $\frac{1}{2}$ in steps of $\frac{1}{4}$ are the bars of @fig:rexp-ladder read from right to left, because $\left(\frac{1}{2}\right)^r = 2^{-r}$.

::: proposition prop:rexp-order-small (The rule of order for a base below 1)
Let $0 < b < 1$, and let $r < s$ be rational numbers. Then $b^r > b^s$.
:::

::: proof
Let $c = \frac{1}{b}$. Then $c > 1$, and $b^r = c^{-r}$ and $b^s = c^{-s}$ by the laws of exponents. From $r < s$ we get $-s < -r$. By @prop:rexp-order for the base $c$, $c^{-s} < c^{-r}$, that is, $b^s < b^r$.
:::

For the base $b = 1$, every power is 1, so there is no order at all. @fig:rexp-two-bases shows the two cases side by side.

::: figure fig:rexp-two-bases {fig=s18-rexp-two-bases width=1}
The points $(r, b^r)$ for $r = \frac{k}{4}$ between $-2$ and $2$. (a) For $b = 2$ the points rise from left to right. (b) For $b = \frac{1}{2}$ they fall. Each picture is the mirror image of the other in the $y$-axis.
:::

::: pitfall pit:rexp-larger-exponent (A larger exponent always gives a larger power)
Lan says: "$0.5^3$ is larger than $0.5^2$, because 3 is larger than 2." But $0.5^3 = 0.125$ and $0.5^2 = 0.25$. The rule "larger exponent, larger power" needs a base larger than 1. For a base between 0 and 1, the larger exponent gives the smaller power.
:::

## Equal powers have equal exponents

The rule of order has a useful consequence. Two different rational exponents give two different powers, as long as the base is not 1.

::: proposition prop:rexp-equal (Equal powers, equal exponents)
Let $b > 0$ with $b \ne 1$, and let $r$ and $s$ be rational numbers with $b^r = b^s$. Then $r = s$.
:::

::: proof
Suppose that $r \ne s$, say $r < s$. If $b > 1$, then $b^r < b^s$ by @prop:rexp-order. If $0 < b < 1$, then $b^r > b^s$ by @prop:rexp-order-small. In both cases $b^r \ne b^s$, which is false. So $r = s$.
:::

::: example ex:rexp-equal-use
Solve $8^r = 2^{5/2}$ for a rational $r$. Since $8 = 2^3$, the left side is $2^{3r}$. By @prop:rexp-equal, $3r = \frac{5}{2}$, so $r = \frac{5}{6}$.
:::

::: check chk:rexp-order
1. Without a calculator, order the numbers $3^{0.6}$, $3^{2/3}$ and $3^{0.65}$ from the smallest to the largest.
2. Which is larger, $0.8^{1/3}$ or $0.8^{1/2}$? Give a reason.
3. Find the rational number $r$ with $9^r = 3^{-1/2}$.
4. Explain why $b^{1/3} > 1$ for every $b > 1$, with the proof of @prop:rexp-above-one.
:::
