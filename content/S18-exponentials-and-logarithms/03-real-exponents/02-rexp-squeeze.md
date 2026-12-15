---
title: "Squeezing $2^{\\sqrt{2}}$"
---

The number $\sqrt{2}$ is not a fraction (S15, @thm:surd-root2). So Chapter 2 gives no meaning to $2^{\sqrt{2}}$. In this section we catch this number between powers with rational exponents, and we show that the trap closes on exactly one number.

## Decimals of the exponent

The decimals of $\sqrt{2} = 1.41421356\ldots$ give rational numbers below and above it:
$$1.4 < \sqrt{2} < 1.5, \quad 1.41 < \sqrt{2} < 1.42, \quad 1.414 < \sqrt{2} < 1.415, \quad \ldots$$
Each bound is a fraction, such as $1.41 = \frac{141}{100}$, so 2 to its power has a meaning. If $2^{\sqrt{2}}$ is to obey the rule of order of @sec:rexp-order, it must lie between $2^{1.4}$ and $2^{1.5}$, between $2^{1.41}$ and $2^{1.42}$, and so on. The table shows these bounds.

| exponents | lower power | upper power | width |
|---|---|---|---|
| 1.4 and 1.5 | 2.639016 | 2.828427 | 0.19 |
| 1.41 and 1.42 | 2.657372 | 2.675855 | 0.018 |
| 1.414 and 1.415 | 2.664750 | 2.666597 | 0.0018 |
| 1.4142 and 1.4143 | 2.665119 | 2.665304 | 0.00018 |
| 1.41421 and 1.41422 | 2.665138 | 2.665156 | 0.000018 |

Each row fixes one more decimal of the answer. The table says that $2^{\sqrt{2}} = 2.66514\ldots$ @fig:rexp-nested shows the first three rows as intervals, and @fig:rexp-zoom shows them on the graph.

::: figure fig:rexp-nested {fig=s18-rexp-nested width=1}
The squeeze. (a) The intervals of exponents $[1.4, 1.5]$, $[1.41, 1.42]$ and $[1.414, 1.415]$ around $\sqrt{2}$. (b) The intervals of powers $\left[2^{1.4}, 2^{1.5}\right]$, $\left[2^{1.41}, 2^{1.42}\right]$ and $\left[2^{1.414}, 2^{1.415}\right]$. Each interval lies inside the one above it.
:::

::: figure fig:rexp-zoom {fig=s18-rexp-zoom width=1}
The squeeze on the graph. (a) The points of $y = 2^x$ at $x = 1.4$ and $x = 1.5$ make a box around the missing point above $\sqrt{2}$. (b) A zoom into the box: the points at $1.41$ and $1.42$ make a smaller box inside it.
:::

## Why the trap closes

Three facts make the squeeze work. The lower powers grow from row to row, and the upper powers fall, by the rule of order. Each lower power is below each upper power, by the same rule. And the width of the rows goes down to 0. The third fact needs a proof, and the proof rests on an inequality for roots.

::: proposition prop:rexp-root-bound (A bound for a root of a base above 1)
Let $b > 1$, and let $n \ge 1$ be a whole number. Then $b^{1/n} - 1 \le \frac{b - 1}{n}$.
:::

::: proof
Let $c = b^{1/n}$. Then $c > 1$ by @prop:rexp-above-one, and $c^n = b$. Multiply out to check that
$$b - 1 = c^n - 1 = (c - 1)\left(c^{n-1} + c^{n-2} + \cdots + c + 1\right).$$
The second bracket has $n$ terms, and each term is at least 1, because $c > 1$. So $b - 1 \ge (c - 1) \cdot n$. Divide by $n$.
:::

For $b = 2$ the bound says $2^{1/n} - 1 \le \frac{1}{n}$. @fig:rexp-root-bound shows both sides for $n = 1$ to $10$.

::: figure fig:rexp-root-bound {fig=s18-rexp-root-bound width=0.75}
The numbers $2^{1/n} - 1$ (dots) and the bound $\frac{1}{n}$ (rings) for $n = 1$ to $10$. The dots never go above the rings, so $2^{1/n}$ comes as close to 1 as we wish.
:::

Now take a row of the table with $k$ decimals. Its exponents are $r$ and $s = r + \frac{1}{10^k}$, and $r < 1.5$. By the law of the product, the width of the row is
$$2^s - 2^r = 2^r\left(2^{1/10^k} - 1\right) \le 2^{1.5} \cdot \frac{1}{10^k} < \frac{3}{10^k},$$
by @prop:rexp-root-bound with $n = 10^k$. So the width of the row with $k$ decimals is less than $3$ units in the $k$-th decimal place. After enough rows the width is smaller than any positive number that you name.

## One number in all the intervals

The intervals of powers sit one inside the other, and their widths go down to 0. Can two different numbers lie in all of them? No. If two numbers $u < v$ lay in all the intervals, then each width would be at least $v - u$. But the widths become smaller than $v - u$. So at most one number lies in all the intervals.

That at least one number lies in all the intervals is a property of the real numbers. On the number line it says that the real numbers have no gaps.

::: remark rem:rexp-complete (The completeness of the real numbers)
If closed intervals sit one inside the other, and their widths go down to 0, then exactly one real number lies in all of them. In this book we take this property on trust. N1 Calculus starts from it and proves the facts of this chapter in full.
:::

This is the meaning that we give to $2^{\sqrt{2}}$: the one real number that lies in all the intervals of powers. The same squeeze works for every base larger than 1 and every real exponent.

::: definition def:rexp-real-power (A real exponent)
Let $b > 1$, and let $x$ be a real number. The power $b^x$ is the one real number $c$ with $b^r \le c \le b^s$ for all rational numbers $r$ and $s$ with $r \le x \le s$. A number $x$ in the place of the exponent is a **real exponent**.
:::

For a rational $x$ the definition gives the old power: the old $b^x$ lies between $b^r$ and $b^s$ by the rule of order, and only one number does. So the new meaning agrees with Chapter 2 wherever Chapter 2 had a meaning.

::: example ex:rexp-three-pi
Squeeze $3^{\pi}$ with two decimals. From $3.14 < \pi < 3.15$ we get $3^{3.14} < 3^{\pi} < 3^{3.15}$, that is, $31.489 < 3^{\pi} < 31.837$. The width is about 0.35. With the bound $3.141 < \pi < 3.142$ the calculator gives $31.52 < 3^{\pi} < 31.56$, so $3^{\pi} = 31.5\ldots$
:::

With every real exponent allowed, the points $(x, 2^x)$ fill a curve with no gaps. @fig:rexp-curve shows it.

::: figure fig:rexp-curve {fig=s18-rexp-curve width=0.8}
The graph of $y = 2^x$ for $-3 \le x \le 2$. It goes through every point $(r, 2^r)$ with $r$ rational, and through the point $\left(\sqrt{2}, 2^{\sqrt{2}}\right) \approx (1.414, 2.665)$.
:::

::: check chk:rexp-squeeze
1. Use $1.7 < \sqrt{3} < 1.8$ to find two powers of 2 with rational exponents between which $2^{\sqrt{3}}$ lies. Compute them with a calculator.
2. Check @prop:rexp-root-bound for $b = 9$ and $n = 2$.
3. A row of the squeeze of $2^{\sqrt{2}}$ uses 6 decimals. Find a bound for its width.
4. Why can two different numbers not lie in all the intervals of the squeeze?
:::
