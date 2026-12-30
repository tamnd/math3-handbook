---
title: "The laws stay true"
---

We built $b^x$ for real $x$ so that the rule of order stays true. Do the laws of exponents stay true as well? Is $2^{\sqrt{2}} \cdot 2^{\sqrt{2}}$ equal to $2^{2\sqrt{2}}$? In this section we prove that all the laws of S15 hold for real exponents, with the same squeeze as in @sec:rexp-squeeze.

## The rule of order for real exponents

We need one fact about the number line: between two different real numbers there is always a rational number. For $x < y$, round $y$ down to $n$ decimal places. For example, with $n = 1$ we get $1.4$ from $1.41$, and $-1.5$ from $-1.41$. The rounded number is a fraction, it is at most $y$, and it is larger than $x$ when $n$ is large enough.

::: proposition prop:rexp-order-real (The rule of order for real exponents)
Let $b > 1$, and let $x < y$ be real numbers. Then $b^x < b^y$.
:::

::: proof
Choose rational numbers $r$ and $s$ with $x < r < s < y$. By @def:rexp-real-power, $b^x \le b^r$, because $x \le r$. In the same way $b^s \le b^y$. By @prop:rexp-order, $b^r < b^s$. Together, $b^x \le b^r < b^s \le b^y$.
:::

So the function $x \mapsto b^x$ on all real numbers is increasing for $b > 1$. Also $b^x > 0$ for every $x$: for a rational $r \le x$ we have $b^x \ge b^r > 0$.

## The law of the product

::: theorem thm:rexp-laws (The laws of exponents for real exponents)
Let $a > 0$ and $b > 0$, and let $x$ and $y$ be real numbers. Then
$$b^x \cdot b^y = b^{x + y}, \qquad \frac{b^x}{b^y} = b^{x - y}, \qquad \left(b^x\right)^y = b^{xy}, \qquad (ab)^x = a^x b^x.$$
:::

We prove the first law for $b > 1$ in full, and the second and third after it. The fourth law has a proof of the same kind, in @exr:rexp-product-bases. The case $0 < b < 1$ follows from the case $\frac{1}{b} > 1$, as in @sec:rexp-bases.

::: proof
Let $\varepsilon$ be a small positive number. Choose rational numbers $r \le x \le s$ and $r' \le y \le s'$ with $s - r \le \frac{1}{n}$ and $s' - r' \le \frac{1}{n}$, for a whole number $n$ that we fix later. By the definition,
$$b^r \le b^x \le b^s \quad \text{and} \quad b^{r'} \le b^y \le b^{s'}.$$
All these numbers are positive, so we may multiply the two rows: $b^{r + r'} \le b^x b^y \le b^{s + s'}$, by the law for rational exponents. Also $r + r' \le x + y \le s + s'$, so $b^{r + r'} \le b^{x + y} \le b^{s + s'}$ by the rule of order. So both numbers $b^x b^y$ and $b^{x + y}$ lie in the interval from $b^{r + r'}$ to $b^{s + s'}$. Its width is
$$b^{s + s'} - b^{r + r'} = b^{r + r'}\left(b^{(s - r) + (s' - r')} - 1\right) \le b^{s + s'}\left(b^{2/n} - 1\right) \le b^{s + s'} \cdot \frac{b^2 - 1}{n},$$
by the rule of order and @prop:rexp-root-bound for the base $b^2$. Here $s + s' \le x + y + 2$, so the factor $b^{s + s'}$ stays below a fixed number, such as $b^t$ for a whole number $t \ge x + y + 2$. So for large $n$ the width is less than $\varepsilon$. Two numbers that lie in intervals of every small width are equal, as in @sec:rexp-squeeze. So $b^x b^y = b^{x + y}$.
:::

@fig:rexp-product-squeeze shows the idea of the proof: two numbers caught in the same small interval.

::: figure fig:rexp-product-squeeze {fig=s18-rexp-product-squeeze width=0.9}
The proof of the law of the product for $b = 2$ and $x = y = \sqrt{2}$, with one decimal. Both $2^{\sqrt{2}} \cdot 2^{\sqrt{2}}$ and $2^{2\sqrt{2}}$ lie between $2^{2.8}$ and $2^{3.0}$. With more decimals the interval shrinks, and it holds both numbers each time.
:::

The law of the quotient follows from the law of the product: $b^{x - y} \cdot b^y = b^x$, so $b^{x - y} = \frac{b^x}{b^y}$. With $x = 0$ it gives $b^{-y} = \frac{1}{b^y}$.

For the law of the power, let $b > 1$ and $x, y > 0$. The main step is the order of the bases: for $0 < u < v$ and a rational $q > 0$ we have $u^q < v^q$, which you prove in @exr:rexp-base-order. With rational numbers $0 < r \le x \le s$ and $0 < r' \le y \le s'$, this step and the rule of order give
$$b^{rr'} = \left(b^r\right)^{r'} \le \left(b^x\right)^{r'} \le \left(b^x\right)^y \le \left(b^x\right)^{s'} \le \left(b^s\right)^{s'} = b^{ss'}.$$
Also $b^{rr'} \le b^{xy} \le b^{ss'}$, since $rr' \le xy \le ss'$. The interval shrinks as before, so $\left(b^x\right)^y = b^{xy}$. The other signs of $x$ and $y$ follow with $b^{-x} = \frac{1}{b^x}$.

## Using the laws

::: example ex:rexp-root-two-twice
$\left(2^{\sqrt{2}}\right)^{\sqrt{2}} = 2^{\sqrt{2} \cdot \sqrt{2}} = 2^2 = 4$. An irrational exponent applied twice gives a whole number. @fig:rexp-two-steps shows the two steps.
:::

::: figure fig:rexp-two-steps {fig=s18-rexp-two-steps width=0.85}
Two steps of the power $\sqrt{2}$. The first step takes 2 to $2^{\sqrt{2}} \approx 2.665$. The second takes $2^{\sqrt{2}}$ to $\left(2^{\sqrt{2}}\right)^{\sqrt{2}} = 2^2 = 4$.
:::

::: example ex:rexp-simplify
Simplify for $a > 0$:

(a) $3^{1 + \sqrt{5}} \cdot 3^{1 - \sqrt{5}} = 3^{(1 + \sqrt{5}) + (1 - \sqrt{5})} = 3^2 = 9$.

(b) $\dfrac{a^{\pi + 2}}{a^{\pi}} = a^{(\pi + 2) - \pi} = a^2$.

(c) $\left(a^{\sqrt{3}}\right)^{\sqrt{12}} = a^{\sqrt{36}} = a^6$.

(d) $2^{\sqrt{2}} \cdot 5^{\sqrt{2}} = 10^{\sqrt{2}}$, by the law of the product of bases.
:::

::: pitfall pit:rexp-multiply-exponents (Multiplying when you should add)
Ben writes $2^{\sqrt{2}} \cdot 2^{\sqrt{2}} = 2^{\sqrt{2} \cdot \sqrt{2}} = 2^2 = 4$. But a product of powers adds the exponents: $2^{\sqrt{2}} \cdot 2^{\sqrt{2}} = 2^{2\sqrt{2}} \approx 7.10$. The exponents multiply only for a power of a power, as in @ex:rexp-root-two-twice. A check with whole numbers catches the error: $2^3 \cdot 2^3 = 64$, not $2^9$.
:::

::: check chk:rexp-laws
1. Simplify $5^{\sqrt{3}} \cdot 5^{2 - \sqrt{3}}$ and $\left(7^{\sqrt{2}}\right)^{\sqrt{8}}$.
2. Write $\dfrac{4^{\pi}}{2^{\pi}}$ as one power.
3. Is $\left(3^{\sqrt{2}}\right)^2$ equal to $3^{\sqrt{2} + 2}$ or to $3^{2\sqrt{2}}$?
4. Find two rational numbers between $\sqrt{2}$ and $1.415$.
:::
