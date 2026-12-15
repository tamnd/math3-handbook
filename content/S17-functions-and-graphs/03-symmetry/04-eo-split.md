---
title: "Every function has an even part and an odd part"
---

The polynomial $x^3 + x^2 - 2x + 1$ is neither even nor odd. But it splits into two parts in a natural way: the terms with even exponents, $x^2 + 1$, and the terms with odd exponents, $x^3 - 2x$. The first part is even and the second is odd. In this section we show that every function with a symmetric domain splits in this way, even when it has no terms to sort.

## Finding the parts

Suppose that $f = E + O$, with $E$ even and $O$ odd. Then for every $x$ in the domain
$$ f(x) = E(x) + O(x), \qquad f(-x) = E(x) - O(x). $$
Add the two equations and divide by 2, and then subtract them and divide by 2. This gives
$$ E(x) = \frac{f(x) + f(-x)}{2}, \qquad O(x) = \frac{f(x) - f(-x)}{2}. $$
So if the parts exist, they are given by these formulas. Now we check that these formulas always work.

::: theorem thm:eo-split (Even part and odd part)
Let $f$ be a function with a symmetric domain $D$. Put
$$ E(x) = \frac{f(x) + f(-x)}{2}, \qquad O(x) = \frac{f(x) - f(-x)}{2} $$
for $x$ in $D$. Then $E$ is even, $O$ is odd, and $f = E + O$. These are the only functions with these three properties.
:::

::: proof
The functions $E$ and $O$ are defined on $D$, because $D$ is symmetric. For $x$ in $D$,
$$ E(-x) = \frac{f(-x) + f(x)}{2} = E(x), \qquad O(-x) = \frac{f(-x) - f(x)}{2} = -O(x). $$
So $E$ is even and $O$ is odd. Also $E(x) + O(x) = \frac{2f(x)}{2} = f(x)$.

Let $E_1$ be even and $O_1$ odd, with $f = E_1 + O_1$. The computation before the theorem shows that $E_1(x) = \frac{f(x) + f(-x)}{2} = E(x)$ and $O_1(x) = O(x)$ for every $x$. So $E_1 = E$ and $O_1 = O$.
:::

The function $E$ is the **even part** of $f$, and $O$ is the **odd part**. The even part is the average of $f$ and its mirror image in the $y$-axis. The odd part is half the difference.

::: example ex:eo-split-poly
Let $f(x) = x^3 + x^2 - 2x + 1$. Then $f(-x) = -x^3 + x^2 + 2x + 1$, and
$$ E(x) = \frac{2x^2 + 2}{2} = x^2 + 1, \qquad O(x) = \frac{2x^3 - 4x}{2} = x^3 - 2x. $$
The formulas sort the terms by the parity of the exponent. @fig:eo-split shows $f$ and its two parts. At every $x$, the height of $f$ is the sum of the two other heights. For example, at $x = 2$ we get $E(2) = 5$, $O(2) = 4$ and $f(2) = 9$.
:::

::: figure fig:eo-split {fig=s17-eo-split width=0.8}
The function $y = x^3 + x^2 - 2x + 1$ (solid), its even part $y = x^2 + 1$ (dashed) and its odd part $y = x^3 - 2x$ (dotted). Above every $x$, the height of the solid curve is the sum of the two other heights.
:::

## Functions without terms

For a fraction we cannot sort terms, but the formulas still work.

::: example ex:eo-split-fraction
Let $f(x) = \frac{1}{1 - x}$ on the symmetric domain $(-1, 1)$. Then
$$ E(x) = \frac12\left(\frac{1}{1 - x} + \frac{1}{1 + x}\right) = \frac12 \cdot \frac{(1 + x) + (1 - x)}{1 - x^2} = \frac{1}{1 - x^2}, $$
$$ O(x) = \frac12\left(\frac{1}{1 - x} - \frac{1}{1 + x}\right) = \frac12 \cdot \frac{(1 + x) - (1 - x)}{1 - x^2} = \frac{x}{1 - x^2}. $$
Check: $\frac{1}{1 - x^2} + \frac{x}{1 - x^2} = \frac{1 + x}{(1 - x)(1 + x)} = \frac{1}{1 - x}$. The even part is even and the odd part is odd, by the rules of @prop:eo-rules.
:::

::: example ex:eo-split-shift
Let $f(x) = (x + 1)^2$. Then $f(x) = x^2 + 2x + 1$. The even part is $x^2 + 1$ and the odd part is $2x$. So the shifted parabola is a parabola $x^2 + 1$ plus a line through the origin.
:::

::: example ex:eo-split-even
If $f$ is even, then $f(-x) = f(x)$, so its even part is $f$ and its odd part is 0. If $f$ is odd, its even part is 0 and its odd part is $f$. So $f$ is even exactly when its odd part is the zero function.
:::

The split also works for the exponential functions of S18, whose domain is $\mathbb{R}$. For example, the even part of $2^x$ is $\frac{2^x + 2^{-x}}{2}$, and its odd part is $\frac{2^x - 2^{-x}}{2}$.

::: pitfall pit:eo-split-domain (The split needs a symmetric domain)
The function $\sqrt x$ has no even part and no odd part, because $\sqrt{-x}$ is not defined for $x > 0$. Before you use the formulas, check that the domain is symmetric.
:::

::: check chk:eo-split
1. Find the even part and the odd part of $f(x) = 2x^4 - x^3 + 5x - 3$.
2. Find the even part and the odd part of $f(x) = (x - 2)^2$.
3. The function $f$ has $f(3) = 10$ and $f(-3) = 4$. Find $E(3)$, $O(3)$, $E(-3)$ and $O(-3)$.
4. Show that the odd part of $f(x) = \frac{1}{x + 2}$ on the domain $(-2, 2)$ is $\frac{-x}{4 - x^2}$.
:::
