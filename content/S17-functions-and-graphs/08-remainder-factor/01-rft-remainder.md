---
title: The remainder theorem
---

At the end of Chapter 7 we saw a link between two computations. Synthetic division of $p(x) = 2x^3 - 5x^2 + x - 4$ by $x - 3$ gives the bottom row $2, 1, 4, 8$, and the last number 8 is the remainder (@thm:pdiv-synthetic). The scheme of Horner of S15, Chapter 3 computes the value $p(3)$ with the same steps, and it also ends with 8 (@ex:poly-value). So the remainder of $p$ by $x - 3$ is the value $p(3)$. In this section we prove that this is true for every polynomial and every number, with a proof of two lines.

## The theorem

By the division theorem (@thm:pdiv-division), a polynomial $p$ and the divisor $x - a$ give a quotient $q$ and a remainder $r$ with
$$ p(x) = (x - a)\,q(x) + r. $$
The remainder is 0 or has a degree less than 1, so it is a number. Now put $x = a$ into this equation.

::: theorem thm:rft-remainder (The remainder theorem)
Let $p$ be a polynomial and let $a$ be a number. Then the remainder of $p$ on division by $x - a$ is the value $p(a)$. In other words, there is a polynomial $q$ with
$$ p(x) = (x - a)\,q(x) + p(a). $$
This statement is the **remainder theorem**.
:::

::: proof
By @thm:pdiv-division there are a polynomial $q$ and a remainder $r$ with $p(x) = (x - a)\,q(x) + r$, where $r = 0$ or the degree of $r$ is less than 1. So $r$ is a number. Two polynomials that are equal have the same value at each number, so we can put $x = a$ on both sides:
$$ p(a) = (a - a)\,q(a) + r = 0 \cdot q(a) + r = r. $$
So the remainder $r$ is $p(a)$.
:::

The proof does not tell us the quotient $q$. For the quotient we still need a division. But for the remainder we need only one value, and a value is often easier to find than a division.

@fig:rft-shift shows the theorem for $p(x) = x^3 - 4x^2 + x + 6$ and $a = 4$. The remainder is $p(4) = 10$, and $p(x) - 10 = (x - 4)\left(x^2 + 1\right)$. So if we move the graph of $p$ down by 10, the new graph crosses the $x$-axis at 4.

::: figure fig:rft-shift {fig=s17-rft-shift width=0.8}
The graph of $p(x) = x^3 - 4x^2 + x + 6$ and the graph of $p(x) - 10 = (x - 4)\left(x^2 + 1\right)$. Each point of the upper graph is 10 above the point of the lower graph. The lower graph crosses the $x$-axis at 4, and 10 is the remainder $p(4)$.
:::

::: example ex:rft-remainder-examples
(a) The remainder of $x^{100} - 2x^{51} + 3$ by $x - 1$ is the value at 1: $1 - 2 + 3 = 2$. The division would have 100 steps.

(b) The remainder of the same polynomial by $x + 1$ is the value at $-1$, because $x + 1 = x - (-1)$. Here $(-1)^{100} = 1$ and $(-1)^{51} = -1$, so the remainder is $1 - 2(-1) + 3 = 6$.

(c) The remainder of $2x^3 - 5x^2 + x - 4$ by $x - 3$ is $p(3) = 54 - 45 + 3 - 4 = 8$, as in synthetic division.

(d) The remainder of $x^3 - 4x^2 + x + 6$ by $x$ is $p(0) = 6$, the constant term. In general, the remainder of a polynomial by $x$ is its constant term.
:::

## Division by $ax - b$

For a divisor $ax - b$ with $a \ne 0$, we use @prop:pdiv-linear-divisor of Chapter 7. The remainder by $ax - b$ is the same number as the remainder by $x - \frac{b}{a}$.

::: corollary cor:rft-linear (The remainder by a linear polynomial)
Let $a \ne 0$. The remainder of a polynomial $p$ on division by $ax - b$ is $p\left(\frac{b}{a}\right)$.
:::

::: proof
By @prop:pdiv-linear-divisor, the remainder by $ax - b$ is the remainder by $x - \frac{b}{a}$. By @thm:rft-remainder, this remainder is $p\left(\frac{b}{a}\right)$.
:::

The number $\frac{b}{a}$ is the root of the divisor $ax - b$. So in all cases, the remainder by a linear polynomial is the value of $p$ at the root of the divisor.

::: example ex:rft-linear
Find the remainder of $p(x) = 4x^3 - 2x^2 + 6x - 1$ by $2x - 1$. The root of $2x - 1$ is $\frac{1}{2}$, so the remainder is
$$ p\left(\tfrac{1}{2}\right) = 4 \cdot \tfrac{1}{8} - 2 \cdot \tfrac{1}{4} + 6 \cdot \tfrac{1}{2} - 1 = \tfrac{1}{2} - \tfrac{1}{2} + 3 - 1 = 2. $$
:::

## Unknown coefficients

The theorem also works in the other direction. If we know a remainder, we know a value of $p$, and this gives an equation for an unknown coefficient.

::: example ex:rft-find-k
For which number $k$ does $x^3 + kx + 4$ leave the remainder 10 on division by $x - 2$? By @thm:rft-remainder, the remainder is the value at 2:
$$ 2^3 + 2k + 4 = 12 + 2k. $$
So $12 + 2k = 10$, and $k = -1$. Check: synthetic division of $x^3 + 0x^2 - x + 4$ by $x - 2$ gives the bottom row $1, 2, 3, 10$.
:::

## Divisors of higher degree

The remainder theorem is about a divisor of degree 1. For a divisor of degree 2 the remainder is not a number in general, and it is not a value of $p$.

::: example ex:rft-not-number
This is a non-example. The remainder of $x^3$ by $x^2 - 1$ is not a number. Long division gives
$$ x^3 = x\left(x^2 - 1\right) + x, $$
and the remainder is $x$, of degree 1. The roots of $x^2 - 1$ are 1 and $-1$, and the values $p(1) = 1$ and $p(-1) = -1$ are two different numbers. So "the remainder is the value at the root" does not make sense here.
:::

The values at the roots still tell us much. Suppose that we know $p(1) = 3$ and $p(2) = 5$ for a polynomial $p$, and we want its remainder by $(x - 1)(x - 2)$. The divisor has the degree 2, so the remainder is $cx + d$ for some numbers $c$ and $d$:
$$ p(x) = (x - 1)(x - 2)\,q(x) + cx + d. $$
At $x = 1$ and $x = 2$ the first product is 0. So $c + d = p(1) = 3$ and $2c + d = p(2) = 5$. Subtract the first equation from the second: $c = 2$, and then $d = 1$. The remainder is $2x + 1$.

::: example ex:rft-two-remainders
For $p(x) = x^3 - 3x^2 + 4x + 1$ we have $p(1) = 1 - 3 + 4 + 1 = 3$ and $p(2) = 8 - 12 + 8 + 1 = 5$. By the computation above, its remainder by $(x - 1)(x - 2) = x^2 - 3x + 2$ is $2x + 1$. Long division agrees:
$$ x^3 - 3x^2 + 4x + 1 = x\left(x^2 - 3x + 2\right) + 2x + 1. $$
In @fig:rft-two-remainders, the line $y = 2x + 1$ goes through the points $(1, 3)$ and $(2, 5)$ of the graph of $p$.
:::

::: figure fig:rft-two-remainders {fig=s17-rft-two-remainders width=0.8}
The graph of $p(x) = x^3 - 3x^2 + 4x + 1$ and the line $y = 2x + 1$, the remainder of $p$ by $(x - 1)(x - 2)$. The line goes through the points of the graph over 1 and 2.
:::

So for a divisor $(x - a)(x - b)$ with $a \ne b$, the remainder is the line through the points $(a, p(a))$ and $(b, p(b))$. Section 5 extends this idea to more points.

::: pitfall pit:rft-sign
The divisor $x + 2$ is $x - (-2)$, so the remainder of $p$ by $x + 2$ is $p(-2)$, not $p(2)$. In the same way, the remainder by $3x + 1$ is $p\left(-\frac{1}{3}\right)$. Before you substitute, solve the equation "divisor $= 0$" and use its root.
:::

::: check chk:rft-remainder
1. Find the remainder of $x^4 - 3x^2 + 5$ by $x - 2$ and by $x + 2$.
2. Find the remainder of $x^{20} + x^{10} + 1$ by $x + 1$.
3. Find the remainder of $3x^2 - x + 2$ by $3x - 2$.
4. The polynomial $x^2 + kx - 3$ leaves the remainder 7 on division by $x - 2$. Find $k$.
:::
