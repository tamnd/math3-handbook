---
title: At most n roots
---

In S15, Chapter 6 we proved that a quadratic equation has at most two roots (@prop:zp-at-most-two). Is there a cubic with four roots, or a polynomial of degree 5 with six roots? Try to build one. By @cor:rft-distinct-roots, a polynomial with the four different roots 1, 2, 3 and 4 is a multiple of $(x - 1)(x - 2)(x - 3)(x - 4)$, and this product already has the degree 4. A multiple that is not 0 has the degree 4 or more. So no cubic has these four roots. In this section we turn this argument into a proof for every degree.

## The zero polynomial

The polynomial 0 has the value 0 at every number, so every number is a root of it. We must keep it apart from all the other polynomials.

::: definition def:rft-zero-polynomial (The zero polynomial)
The **zero polynomial** is the polynomial 0, whose coefficients are all 0. It has no degree. Every other polynomial has a degree $n \ge 0$, because in standard form it has a coefficient that is not 0.
:::

A nonzero number such as 5 is a polynomial of degree 0. It has no root at all. The zero polynomial has every number as a root. So the polynomials of degree 0 and the zero polynomial behave in opposite ways, and the theorem below needs the words "not the zero polynomial".

## The theorem

::: theorem thm:rft-at-most-n (At most n roots)
Let $p$ be a polynomial of degree $n \ge 0$, so $p$ is not the zero polynomial. Then $p$ has at most $n$ different roots.
:::

::: proof
Suppose that $p$ has $k$ different roots $a_1, \ldots, a_k$. We show that $k \le n$. By @cor:rft-distinct-roots there is a polynomial $s$ with
$$ p(x) = (x - a_1)(x - a_2) \cdots (x - a_k)\,s(x). $$
Since $p$ is not 0, the polynomial $s$ is not 0 either. The product $(x - a_1) \cdots (x - a_k)$ has the degree $k$, by @prop:poly-degree-product. Let $m \ge 0$ be the degree of $s$. By @prop:poly-degree-product again, the degree of $p$ is $k + m$. So $n = k + m \ge k$.
:::

For $n = 2$ this is @prop:zp-at-most-two of S15 again. That proof used the zero-product property for two factors. The proof above uses the same property, through @cor:rft-distinct-roots, for any number of factors.

The theorem gives a bound. It does not say how many roots there are. @fig:rft-root-counts shows three cubics: one has three roots, one has two and one has a single root. The polynomial $x^2 + 1$ of degree 2 has no root at all.

::: figure fig:rft-root-counts {fig=s17-rft-root-counts width=1}
Three cubics and their roots. (a) $x^3 - x = x(x - 1)(x + 1)$ has the three roots $-1$, 0 and 1. (b) $(x - 1)^2(x + 1)$ has the two roots $-1$ and 1, and the graph touches the axis at 1. (c) $x^3 + x = x\left(x^2 + 1\right)$ has the root 0 only.
:::

::: example ex:rft-count-roots
(a) The polynomial $x^5 - x$ has the degree 5, so it has at most five roots. We find three of them: $x^5 - x = x\left(x^4 - 1\right) = x\left(x^2 - 1\right)\left(x^2 + 1\right)$, with the roots 0, 1 and $-1$. The factor $x^2 + 1$ has no roots, so there are exactly three.

(b) The equation $x^4 - 5x^2 + 4 = 0$ has at most four roots. With $x^2 = t$ we get $t^2 - 5t + 4 = (t - 1)(t - 4)$, so $x^2 = 1$ or $x^2 = 4$. The four roots are $\pm 1$ and $\pm 2$, and the bound is reached.
:::

## Horizontal lines

The roots of $p(x) - c$ are the numbers $x$ with $p(x) = c$. These are the first coordinates of the points where the line $y = c$ meets the graph of $p$.

::: corollary cor:rft-horizontal (A horizontal line meets the graph at most n times)
Let $p$ be a polynomial of degree $n \ge 1$ and let $c$ be a number. Then the line $y = c$ meets the graph of $y = p(x)$ at most $n$ times.
:::

::: proof
The polynomial $p(x) - c$ differs from $p$ only in the constant term. Since $n \ge 1$, the constant term is not the leading term, so $p(x) - c$ has the same degree $n$ and is not 0. The line meets the graph at the points $(x, c)$ with $p(x) = c$, that is, at the roots of $p(x) - c$. By @thm:rft-at-most-n there are at most $n$ of them.
:::

::: example ex:rft-horizontal
The polynomial $p(x) = x^4 - 5x^2 + 4$ has the degree 4 (@fig:rft-horizontal). The line $y = 2$ meets the graph four times: $x^4 - 5x^2 + 2 = 0$ gives $x^2 = \frac{5 \pm \sqrt{17}}{2}$, and both values are positive. The line $y = 5$ meets it twice: $x^4 - 5x^2 - 1 = 0$ gives $x^2 = \frac{5 + \sqrt{29}}{2}$, since the other value is negative. The line $y = -3$ misses the graph: $p(x) = \left(x^2 - \frac{5}{2}\right)^2 - \frac{9}{4} \ge -\frac{9}{4}$.
:::

::: figure fig:rft-horizontal {fig=s17-rft-horizontal width=0.8}
The graph of $y = x^4 - 5x^2 + 4$ and three horizontal lines. The number at the right of each line counts the meeting points: 4 for $y = 2$, 2 for $y = 5$ and 0 for $y = -3$. No horizontal line meets this graph more than 4 times.
:::

The corollary gives a test that a graph does not belong to a polynomial of small degree. A wave that meets the $x$-axis twenty times cannot be the graph of a polynomial of degree 10.

## Too many roots

Sometimes we know that a polynomial has many roots, and we do not know its degree exactly. We know only a bound. Then the theorem says that the polynomial is 0.

::: corollary cor:rft-zero (Too many roots give the zero polynomial)
Let $p$ be a polynomial that is 0 or has a degree at most $n$. If $p$ has more than $n$ different roots, then $p$ is the zero polynomial: all its coefficients are 0.
:::

::: proof
Suppose that $p$ is not the zero polynomial. Then $p$ has a degree $m \le n$, and by @thm:rft-at-most-n it has at most $m \le n$ different roots. This contradicts the assumption. So $p$ is the zero polynomial.
:::

::: example ex:rft-zero-test
Show that $(x + 1)^2 - (x - 1)^2 - 4x$ is the zero polynomial without an expansion. It is 0 or has a degree at most 2. Its values at 0, 1 and 2 are $1 - 1 - 0 = 0$, $4 - 0 - 4 = 0$ and $9 - 1 - 8 = 0$. So it has at least three roots, more than 2, and by @cor:rft-zero it is 0. So $(x + 1)^2 - (x - 1)^2 = 4x$ for every $x$.
:::

This is a proof with values, and it is correct. S15, Chapter 3 warned that a check with values cannot prove an expansion. The difference is the count: here we checked more values than the degree bound allows as roots.

::: example ex:rft-hundred-roots
This is a non-example. The polynomial $(x - 1)(x - 2)(x - 3) \cdots (x - 100)$ has the 100 roots $1, 2, \ldots, 100$, and it is not the zero polynomial: its value at 0 is $100 \cdot 99 \cdots 1$, which is not 0. There is no contradiction, because its degree is 100. Many roots prove nothing by themselves: we need more roots than the degree.
:::

::: pitfall pit:rft-exactly-n
The theorem says "at most $n$ roots", not "exactly $n$ roots". The cubic $x^3 + x$ has one real root, and the quadratic $x^2 + 1$ has none. A polynomial of degree $n$ can have fewer than $n$ roots, so a list of fewer than $n$ roots may be complete. But when you have found $n$ roots, there are no more.
:::

::: check chk:rft-at-most-n
1. How many roots can a polynomial of degree 6 have? Give a polynomial of degree 6 with no root.
2. Find all roots of $x^3 - 4x$. Why are there no more?
3. The polynomial $p$ is 0 or has a degree at most 3, and $p(1) = p(2) = p(3) = p(4) = 0$. What is $p$?
4. Can the line $y = 7$ meet the graph of a cubic four times? Explain.
:::
