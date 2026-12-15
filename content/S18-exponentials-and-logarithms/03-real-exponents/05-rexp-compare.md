---
title: "Comparing powers"
---

Which is larger, $2^{100}$ or $3^{60}$? Which is larger, $2^{\sqrt{3}}$ or $3^{\sqrt{2}}$? A calculator answers the second question, but it overflows on bigger numbers. The rules of this chapter answer both questions with no calculator. There are two tools: compare powers with the same base by their exponents, and compare powers with the same exponent by their bases.

## The same base

For the same base, @prop:rexp-order-real decides. For a base above 1 the larger exponent wins, and for a base below 1 the smaller exponent wins.

::: example ex:rexp-same-base
(a) $2^{\sqrt{3}}$ or $2^{1.8}$? Since $1.8^2 = 3.24 > 3$, we have $\sqrt{3} < 1.8$. The base 2 is above 1, so $2^{\sqrt{3}} < 2^{1.8}$.

(b) $0.9^{\pi}$ or $0.9^{3}$? Since $\pi > 3$ and the base is below 1, $0.9^{\pi} < 0.9^{3}$.
:::

## The same exponent

::: proposition prop:rexp-base-order (Larger base, larger power)
Let $0 < a < c$, and let $x$ be a real number. If $x > 0$, then $a^x < c^x$. If $x < 0$, then $a^x > c^x$.
:::

::: proof
The number $\frac{c}{a}$ is larger than 1. By the law of the product of bases, $c^x = \left(\frac{c}{a}\right)^x a^x$. If $x > 0$, then $\left(\frac{c}{a}\right)^x > \left(\frac{c}{a}\right)^0 = 1$ by the rule of order, so $c^x > a^x$, because $a^x > 0$. If $x < 0$, then $\left(\frac{c}{a}\right)^x < 1$ in the same way, so $c^x < a^x$.
:::

@fig:rexp-cross shows the proposition on the graphs of $y = 2^x$ and $y = 3^x$. They cross at $(0, 1)$. On the right the larger base gives the higher graph, and on the left it gives the lower graph.

::: figure fig:rexp-cross {fig=s18-rexp-cross width=0.75}
The graphs of $y = 2^x$ and $y = 3^x$ cross at $(0, 1)$. At $x = 1.5$ the graph of $3^x$ is above the graph of $2^x$. At $x = -1.5$ it is below.
:::

::: pitfall pit:rexp-larger-base (A larger base always gives a larger power)
Ben says: "$3^{-2}$ is larger than $2^{-2}$, because 3 is larger than 2." But $3^{-2} = \frac{1}{9}$ and $2^{-2} = \frac{1}{4}$. For a negative exponent the larger base gives the smaller power. Look at the sign of the exponent before you compare.
:::

## Making the bases or the exponents equal

When neither the bases nor the exponents agree, the laws of exponents can often make one of them equal.

::: example ex:rexp-race
Compare $2^{100}$ and $3^{60}$. Both exponents are multiples of 20:
$$2^{100} = \left(2^5\right)^{20} = 32^{20}, \qquad 3^{60} = \left(3^3\right)^{20} = 27^{20}.$$
Since $32 > 27$ and the exponent 20 is positive, $2^{100} > 3^{60}$. @fig:rexp-race shows the two products.
:::

::: figure fig:rexp-race {fig=s18-rexp-race width=1}
The race of @ex:rexp-race. The number $2^{100}$ is a product of 20 factors 32, and $3^{60}$ is a product of 20 factors 27. Factor by factor, the upper row wins.
:::

::: example ex:rexp-roots-race
Compare $2^{\sqrt{3}}$ and $3^{\sqrt{2}}$. Raise both to the positive power $\sqrt{3}$. By @prop:rexp-base-order this keeps the order. By the law of the power,
$$\left(2^{\sqrt{3}}\right)^{\sqrt{3}} = 2^3 = 8, \qquad \left(3^{\sqrt{2}}\right)^{\sqrt{3}} = 3^{\sqrt{6}}.$$
Since $6 > 4$, we have $\sqrt{6} > 2$, and so $3^{\sqrt{6}} > 3^2 = 9 > 8$. So $3^{\sqrt{2}} > 2^{\sqrt{3}}$. A calculator agrees: $3^{\sqrt{2}} \approx 4.73$ and $2^{\sqrt{3}} \approx 3.32$.
:::

The last step used a useful fact: for $x > 0$, if $u^x < v^x$ with $u, v > 0$, then $u < v$. Indeed, $u = v$ would give equal powers, and $u > v$ would give $u^x > v^x$ by @prop:rexp-base-order.

## Estimating a power

A power with an awkward exponent lies between two powers with simple exponents. Use exponents whose powers you know, such as halves and whole numbers.

::: example ex:rexp-estimate
Estimate $5^{1.3}$. Since $1 < 1.3 < 1.5$, we get $5 < 5^{1.3} < 5^{1.5} = 5\sqrt{5} \approx 11.2$. For a closer bound, $1.3 > \frac{5}{4}$ and $5^{5/4} = 5 \cdot \sqrt[4]{5} \approx 5 \cdot 1.495 \approx 7.48$. So $7.4 < 5^{1.3} < 11.2$. A calculator gives $5^{1.3} \approx 8.10$.
:::

::: check chk:rexp-compare
1. Compare $5^{30}$ and $2^{70}$ by writing both with the exponent 10.
2. Which is larger, $0.5^{-\sqrt{2}}$ or $0.5^{-1.5}$?
3. Compare $2^{\sqrt{2}}$ and $\sqrt{2}^{\,2}$.
4. Show that $3^{\sqrt{5}}$ lies between 9 and 27.
:::
