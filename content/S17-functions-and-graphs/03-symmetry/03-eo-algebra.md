---
title: "Sums and products"
---

The names come from the powers. The function $x^n$ is even when the exponent $n$ is even, and odd when $n$ is odd, because $(-x)^n = (-1)^n x^n$ and $(-1)^n$ is $1$ or $-1$. @fig:eo-powers shows the two families. In this section we build more even and odd functions from these, with sums, products and quotients.

::: figure fig:eo-powers {fig=s17-eo-powers width=1}
(a) The even powers $y = x^2$ and $y = x^4$: symmetric in the $y$-axis. (b) The odd powers $y = x$ and $y = x^3$: symmetric about the origin. All four graphs pass through $(1, 1)$.
:::

## Rules for sums and products

Think of an even function as a function with the sign $+1$, and of an odd function as a function with the sign $-1$. Then the rules for products are the rules for the product of signs.

::: proposition prop:eo-rules (Rules for even and odd)
Let $f$ and $g$ have the same symmetric domain $D$.

1. If $f$ and $g$ are even, then $f + g$, $f - g$ and $fg$ are even.
2. If $f$ and $g$ are odd, then $f + g$ and $f - g$ are odd, and $fg$ is even.
3. If $f$ is even and $g$ is odd, then $fg$ is odd.
4. For every number $c$, the function $cf$ is even when $f$ is even, and odd when $f$ is odd.
:::

::: proof
Let $x$ be in $D$.

1. $(f + g)(-x) = f(-x) + g(-x) = f(x) + g(x) = (f + g)(x)$. The proofs for $f - g$ and $fg$ are the same.
2. $(f + g)(-x) = -f(x) - g(x) = -(f + g)(x)$, and $f - g$ is the same. For the product, $(fg)(-x) = \big(-f(x)\big)\big(-g(x)\big) = f(x)g(x)$.
3. $(fg)(-x) = f(x)\big(-g(x)\big) = -(fg)(x)$.
4. $c f(-x) = c f(x)$ in the even case, and $c f(-x) = -c f(x)$ in the odd case.
:::

The same proofs work for quotients. Where $g(x) \ne 0$, the quotient $\frac fg$ follows the rule for the product $fg$.

::: example ex:eo-rules-use
(a) $x^3 \cdot x^2 = x^5$: odd times even is odd.

(b) $\frac{x}{x^2 + 1}$: odd divided by even is odd. This is the function of @ex:eo-range-odd.

(c) $x \cdot \frac1x = 1$ for $x \ne 0$: odd times odd is even, and a constant is even.

(d) $x^3 + x^2$ is the sum of an odd and an even function. The proposition says nothing about such a sum, and indeed it is neither even nor odd.
:::

## Polynomials

::: proposition prop:eo-polynomial (Even and odd polynomials)
A polynomial in which every power of $x$ has an even exponent is an even function. A polynomial in which every power of $x$ has an odd exponent is an odd function.
:::

::: proof
Each term $a x^n$ with an even $n$ is even, by the remark at the start of the section and rule 4. A sum of even functions is even, by rule 1. The odd case is the same, with rule 2. A constant term is $a x^0$, and its exponent 0 is even.
:::

So $x^6 - 2x^2 + 7$ is even, and $4x^5 - x^3 + x$ is odd. The converse is also true: an even polynomial has no terms of odd degree. The proof needs the fact that a polynomial which is 0 at every $x$ has all its coefficients 0. Chapter 8 proves this fact. A polynomial with both kinds of terms and nonzero coefficients is neither even nor odd.

## Half the work for odd functions

To draw an odd function, draw the graph for $x \ge 0$ and add its half turn about the origin. The values for $x < 0$ are the opposites of the values for $x > 0$.

::: example ex:eo-half-turn
Draw $f(x) = \frac{x}{x^2 + 1}$. For $x \ge 0$ the function is 0 at 0 and positive after it. Chapter 1 showed that its largest value is $\frac12$, at $x = 1$: indeed $\frac12 - \frac{x}{x^2 + 1} = \frac{(x - 1)^2}{2(x^2 + 1)} \ge 0$. For large $x$ the values come close to 0, since $f(10) = \frac{10}{101}$. @fig:eo-half shows the right half and then the whole graph. The lowest value is $f(-1) = -\frac12$.
:::

::: figure fig:eo-half {fig=s17-eo-half width=1}
(a) The graph of $y = \frac{x}{x^2 + 1}$ for $x \ge 0$, with its highest point $\left(1, \frac12\right)$. (b) The half turn about the origin adds the left half (dashed), with the lowest point $\left(-1, -\frac12\right)$.
:::

::: pitfall pit:eo-sum-odd-even (A sum of an even and an odd function)
The sum of an even and an odd function is usually neither. Do not reason "even plus odd is odd", by analogy with integers. For $x^2 + x$ the analogy fails: the function is neither even nor odd.
:::

::: check chk:eo-algebra
1. Decide whether each function is even, odd or neither: $x^7 - 3x$, $x^4 + x^2 - 1$, $x^5 + 1$, $\frac{x^2}{x^4 + 1}$, $\frac{x^3}{x^2 - 1}$.
2. Let $f$ be odd and $g$ be even. Is $f^2$ even or odd? Is $f g^2$ even or odd?
3. Explain why the graph of $y = 2x^4 - x^2$ is symmetric in the $y$-axis.
4. Find all numbers $a$ for which $x^3 + a x^2 + x$ is odd.
:::
