---
title: The division theorem
---

Both equations
$$ 47 = 5 \cdot 9 + 2 \qquad \text{and} \qquad 47 = 5 \cdot 8 + 7 $$
are true. But only the first one is the division of 47 by 5 with a remainder. In the second one, 7 is not less than 5, so one more 5 fits into the part that is left over (@fig:pdiv-number-line). For whole numbers, the rule is: the remainder is at least 0 and less than the divisor. With this rule, the quotient and the remainder are unique.

::: figure fig:pdiv-number-line {fig=s17-pdiv-number-line width=1}
Two ways to write 47 with jumps of 5. Nine jumps leave 2, which is less than 5. Eight jumps leave 7, which still holds one more jump.
:::

For polynomials, the size of the part that is left over is its degree. In this section we prove that the rule of Section 1 gives a unique answer, whatever method we use to find it.

## Quotient and remainder

::: definition def:pdiv-quotient (Quotient and remainder)
Let $p$ and $d$ be polynomials, with $d \ne 0$. Suppose that $q$ and $r$ are polynomials with
$$ p = d\,q + r, \qquad r = 0 \ \text{ or } \ \text{(degree of } r) < (\text{degree of } d). $$
Then $q$ is the **quotient** and $r$ is the **remainder** of the division of $p$ by $d$. We call $p$ the *dividend* and $d$ the *divisor*. If $r = 0$, then $p$ is *divisible* by $d$, and $d$ is a *factor* of $p$.
:::

The remainder may be a number, such as the remainder 3 of the first division in Section 1. For a divisor of degree 2, it may have the degree 1, such as the remainder $7 - 2x$ in @ex:pdiv-long-examples[(b)].

::: example ex:pdiv-not-remainder
The equation
$$ x^3 - 2x^2 - 5x + 6 = (x - 2)\left(x^2 - 4\right) + (-x - 2) $$
is true for every $x$. But $-x - 2$ is not the remainder of the division by $x - 2$, because its degree 1 is not less than the degree 1 of $x - 2$. So $x^2 - 4$ is not the quotient. The quotient is $x^2 - 5$, and the remainder is $-4$.
:::

@fig:pdiv-graphs shows the remainder as a gap between two graphs. If $p = d\,q + r$, then the graph of $p$ lies at the height $r(x)$ above the graph of $d\,q$, over each number $x$ (below it if $r(x) < 0$).

::: figure fig:pdiv-graphs {fig=s17-pdiv-graphs width=1}
(a) The graphs of $p(x) = x^3 - 2x^2 - 5x + 6$ and $(x - 2)\left(x^2 - 5\right)$. The remainder is $-4$, so the first graph is the second one moved down by 4. (b) The graphs of $2x^3 - 3x^2 + 4$ and $\left(x^2 + 1\right)(2x - 3)$. The remainder is $7 - 2x$, so the gap changes with $x$: it is 9 at $x = -1$ and 3 at $x = 2$.
:::

## The division theorem

::: theorem thm:pdiv-division (The division theorem)
Let $p$ and $d$ be polynomials, with $d \ne 0$. Then there are polynomials $q$ and $r$ with
$$ p = d\,q + r, \qquad r = 0 \ \text{ or } \ \text{(degree of } r) < (\text{degree of } d). $$
There is only one such pair $q$, $r$.
:::

::: proof
The existence comes from long division. By @prop:pdiv-stops, long division of $p$ by $d$ stops, and at the end $p = d\,q + r$ with $r = 0$ or a degree of $r$ less than the degree of $d$.

For the uniqueness, let $n$ be the degree of $d$, and suppose that two pairs work:
$$ p = d\,q_1 + r_1 \qquad \text{and} \qquad p = d\,q_2 + r_2, $$
where each of $r_1$ and $r_2$ is 0 or has a degree less than $n$. We subtract the two equations and get $0 = d\,(q_1 - q_2) + r_1 - r_2$, or
$$ d\,(q_1 - q_2) = r_2 - r_1. $$
Suppose that $q_1 \ne q_2$. Then $q_1 - q_2 \ne 0$. By @prop:poly-degree-product, the left side is not 0, and its degree is $n + (\text{degree of } q_1 - q_2)$, which is at least $n$. On the right side, $r_1$ and $r_2$ have no terms of degree $n$ or more, so by @prop:poly-degree-sum $r_2 - r_1$ is 0 or has a degree less than $n$. So the two sides cannot be equal, and this is impossible.

So $q_1 = q_2$. Then the left side is $d \cdot 0 = 0$, so $r_2 - r_1 = 0$ and $r_1 = r_2$.
:::

The uniqueness has a use. Any method that gives $p = d\,q + r$ with a remainder of the right degree gives the quotient and the remainder. We may even guess them.

::: example ex:pdiv-guess
Find the quotient and the remainder of $x^4 + 1$ divided by $x^2 + 1$. We know that $\left(x^2 + 1\right)\left(x^2 - 1\right) = x^4 - 1$. So
$$ x^4 + 1 = \left(x^2 + 1\right)\left(x^2 - 1\right) + 2. $$
The number 2 has the degree 0, which is less than 2. By @thm:pdiv-division, the quotient is $x^2 - 1$ and the remainder is 2.
:::

::: pitfall pit:pdiv-remainder-degree
The rule for the remainder is about degrees. When you divide by $x^2 + 1$, a remainder such as $7 - 2x$ is correct. When you divide by $x + 2$, the remainder must be a number: if you get $x + 5$, you stopped one step too early.
:::

## The degree of the quotient

If the dividend has a smaller degree than the divisor, there is nothing to do: $p = d \cdot 0 + p$, so the quotient is 0 and the remainder is $p$. In the other case, the degree of the quotient is the difference of the degrees.

::: proposition prop:pdiv-quotient-degree (The degree of the quotient)
Let $p$ and $d$ be polynomials that are not 0, with the degrees $k$ and $n$ and the leading coefficients $a$ and $b$. Let $q$ be the quotient of $p$ by $d$.

1. If $k < n$, then $q = 0$ and the remainder is $p$.
2. If $k \ge n$, then $q$ has the degree $k - n$ and the leading coefficient $\frac{a}{b}$.
:::

::: proof
1. The equation $p = d \cdot 0 + p$ is true, and $p$ has the degree $k < n$. So $q = 0$ and $r = p$ are a quotient and a remainder, and by the uniqueness in @thm:pdiv-division they are the only ones.

2. Let $r$ be the remainder. Then $p - r = d\,q$. The polynomial $r$ is 0 or has a degree less than $n$, and $n \le k$. So $r$ has no term of degree $k$, and $p - r$ has the same leading term $ax^k$ as $p$. In particular $d\,q = p - r \ne 0$, so $q \ne 0$. By @prop:poly-degree-product, the degree of $d\,q$ is $n + (\text{degree of } q)$, and its leading coefficient is $b$ times the leading coefficient of $q$. These must be $k$ and $a$. So $q$ has the degree $k - n$ and the leading coefficient $\frac{a}{b}$.
:::

## Whole number coefficients

In @ex:pdiv-long-examples[(c)], the division of $x^2 + 1$ by $2x + 1$ gave a quotient with fractions. The fractions came from the leading coefficient 2 of the divisor.

::: definition def:pdiv-monic (Monic polynomial)
A polynomial is **monic** if its leading coefficient is 1.
:::

So $x - 3$, $x^2 + 1$ and $x^3 - 2x^2 - 5x + 6$ are monic. The polynomials $2x - 1$ and $-x^2 + 4$ are not monic, and neither is the polynomial 0, which has no leading coefficient.

::: proposition prop:pdiv-integer (A monic divisor keeps whole numbers)
Let $p$ and $d$ be polynomials whose coefficients are integers, and let $d$ be monic. Then the quotient and the remainder of $p$ by $d$ have integer coefficients.
:::

::: proof
We look at the long division of $p$ by $d$. At the start, the running remainder is $r = p$, which has integer coefficients. Suppose that before a step, $r$ has integer coefficients, and let $ax^k$ be its leading term. Then $a$ is an integer. The leading term of $d$ is $x^n$, so the new term of the quotient is $m = \frac{a}{1}x^{k - n} = ax^{k - n}$, with an integer coefficient. The product $m\,d$ has integer coefficients, because each of its coefficients is a sum of products of integers. So the new running remainder $r - m\,d$ has integer coefficients too.

So every running remainder and every new term of the quotient has integer coefficients. By @thm:pdiv-division, the final $q$ and $r$ are the quotient and the remainder.
:::

The condition is enough, but it is not needed: $6x^3 + x^2 - 4x + 1 = (2x - 1)\left(3x^2 + 2x - 1\right)$, although $2x - 1$ is not monic. Chapter 9 uses @prop:pdiv-integer to find the roots of polynomials with integer coefficients.

::: check chk:pdiv-theorem
1. Is $x^3 + x = \left(x^2 + 1\right) \cdot x + 0$ a division with remainder? What are the quotient and the remainder of $x^3 + x$ by $x^2 + 1$?
2. Find the quotient and the remainder of $x^4 + 3$ by $x^2 - 1$ without long division.
3. A polynomial of degree 7 with the leading coefficient 6 is divided by a polynomial of degree 3 with the leading coefficient 2. Give the degree and the leading coefficient of the quotient.
4. Can $x + 5$ be the remainder of a division by $x^2 + 1$? Can it be the remainder of a division by $x - 1$?
:::
