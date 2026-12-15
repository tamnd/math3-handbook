---
title: The factor theorem
---

The polynomial $p(x) = x^3 - 4x^2 + x + 6$ of the opening has the value 0 at 2: $p(2) = 8 - 16 + 2 + 6 = 0$. By the remainder theorem, the remainder of $p$ by $x - 2$ is 0, so $x - 2$ is a factor of $p$. Synthetic division by $x - 2$ gives the bottom row $1, -2, -3, 0$, so
$$ x^3 - 4x^2 + x + 6 = (x - 2)\left(x^2 - 2x - 3\right) = (x - 2)(x - 3)(x + 1). $$
One root gave a factor of degree 1, and the rest was a quadratic that we can factor. In this section we prove that each root gives a factor in this way, and that each factor $x - a$ gives a root.

## The theorem

Recall from Chapter 7 that $d$ is a *factor* of $p$ when $p = d\,q$ for some polynomial $q$ (@def:pdiv-quotient). In other words, the remainder of $p$ by $d$ is 0.

::: theorem thm:rft-factor (The factor theorem)
Let $p$ be a polynomial and let $a$ be a number. Then $x - a$ is a factor of $p$ exactly when $p(a) = 0$, that is, when $a$ is a root of $p$. This statement is the **factor theorem**.
:::

::: proof
There are two directions.

Suppose that $x - a$ is a factor of $p$, so $p(x) = (x - a)\,q(x)$ for a polynomial $q$. We put $x = a$: $p(a) = (a - a)\,q(a) = 0$. So $a$ is a root.

Suppose that $p(a) = 0$. By the remainder theorem (@thm:rft-remainder), $p(x) = (x - a)\,q(x) + p(a) = (x - a)\,q(x)$. So $x - a$ is a factor of $p$.
:::

The theorem joins two ways to look at a polynomial. A root is a fact about a value: the graph crosses or touches the $x$-axis at $a$. A factor is a fact about the algebra: $p$ is a product. Each root of $p$ gives a factor, and each factor $x - a$ gives a root.

For a factor $ax - b$ with $a \ne 0$ the theorem gives the same result: $ax - b$ is a factor of $p$ exactly when $p\left(\frac{b}{a}\right) = 0$. The reason is $ax - b = a\left(x - \frac{b}{a}\right)$, so the two divisors have the same multiples.

## Factoring with roots

The factor theorem gives a method to factor a polynomial. Guess a root $a$, check that $p(a) = 0$, and divide by $x - a$. The quotient has a smaller degree, and we repeat. Chapter 9 shows where to look for the roots. Here we try small integers.

::: example ex:rft-factor-cubic
Factor $p(x) = x^3 - 6x^2 + 11x - 6$. Try $x = 1$: $p(1) = 1 - 6 + 11 - 6 = 0$. So $x - 1$ is a factor. Synthetic division by $x - 1$ gives the bottom row $1, -5, 6, 0$, so
$$ p(x) = (x - 1)\left(x^2 - 5x + 6\right) = (x - 1)(x - 2)(x - 3). $$
@fig:rft-cubic-factors shows the graph. It crosses the $x$-axis at 1, 2 and 3, and each of these roots gives one factor.
:::

::: figure fig:rft-cubic-factors {fig=s17-rft-cubic-factors width=0.8}
The graph of $y = x^3 - 6x^2 + 11x - 6$. Each root $a$ gives the factor $x - a$, and the three factors give $(x - 1)(x - 2)(x - 3)$.
:::

The theorem can also show that a polynomial has a factor when the division is long.

::: example ex:rft-powers
(a) For each whole number $n \ge 1$ and each number $a$, the polynomial $x^n - a^n$ has the root $a$. So $x - a$ is a factor of $x^n - a^n$. For $a = 1$ this is $x^n - 1$ (@fig:rft-powers (a)), with
$$ x^n - 1 = (x - 1)\left(x^{n-1} + x^{n-2} + \cdots + x + 1\right). $$
(b) Let $n$ be odd. Then $(-1)^n = -1$, so $x^n + 1$ has the root $-1$, and $x + 1$ is a factor of $x^n + 1$. For example, $x^3 + 1 = (x + 1)\left(x^2 - x + 1\right)$. For $n$ even, the value at $-1$ is 2, and $x + 1$ is not a factor (@fig:rft-powers (b)).
:::

::: figure fig:rft-powers {fig=s17-rft-powers width=1}
(a) The graphs of $y = x^n - 1$ for $n = 2, 3, 4, 5$ all go through the point $(1, 0)$, so $x - 1$ is a factor of each. (b) The graphs of $y = x^n + 1$: for odd $n$ they go through $(-1, 0)$, and for even $n$ they stay above the $x$-axis.
:::

We check the formula of (a) by multiplication. The product $(x - 1)\left(x^{n-1} + \cdots + x + 1\right)$ is $\left(x^n + x^{n-1} + \cdots + x\right) - \left(x^{n-1} + \cdots + x + 1\right)$, and all terms cancel except $x^n - 1$.

## Several roots

If $p$ has two different roots $a$ and $b$, then $x - a$ and $x - b$ are both factors. Is their product a factor too? Yes. Write $p(x) = (x - a)\,q(x)$. At $b$ we get $0 = p(b) = (b - a)\,q(b)$, and $b - a \ne 0$, so $q(b) = 0$. So $b$ is a root of $q$, and $q(x) = (x - b)\,s(x)$. Then $p(x) = (x - a)(x - b)\,s(x)$. The same step works for any number of roots.

::: corollary cor:rft-distinct-roots (Different roots give a product of factors)
Let $a_1, a_2, \ldots, a_k$ be different roots of a polynomial $p$. Then there is a polynomial $s$ with
$$ p(x) = (x - a_1)(x - a_2) \cdots (x - a_k)\,s(x). $$
:::

::: proof
We use induction on $k$. For $k = 1$ this is the factor theorem (@thm:rft-factor).

Suppose that the statement is true for $k - 1$ different roots. Then $p(x) = (x - a_1) \cdots (x - a_{k-1})\,t(x)$ for a polynomial $t$. Put $x = a_k$. Since $p(a_k) = 0$,
$$ (a_k - a_1)(a_k - a_2) \cdots (a_k - a_{k-1})\,t(a_k) = 0. $$
The roots are different, so each number $a_k - a_i$ with $i < k$ is not 0. By the zero-product property (@thm:zp-zero-product), applied again and again, $t(a_k) = 0$. By the factor theorem, $t(x) = (x - a_k)\,s(x)$ for a polynomial $s$. So $p(x) = (x - a_1) \cdots (x - a_k)\,s(x)$.
:::

The roots in the corollary must be different. The polynomial $x^2 - 1$ has the root 1, but $(x - 1)(x - 1)$ is not a factor of it: $x^2 - 1 = (x - 1)(x + 1)$. Chapter 10 studies roots that come with a square factor, such as 1 in $(x - 1)^2(x + 1)$.

::: example ex:rft-build
Find a polynomial of degree 3 with the roots 1, 2 and $-3$ and the value 12 at 0. By the corollary, such a polynomial is $(x - 1)(x - 2)(x + 3)\,s(x)$, and the degree 3 forces $s$ to be a number $c$. At 0 the value is $(-1)(-2)(3)\,c = 6c$, so $c = 2$. The polynomial is $2(x - 1)(x - 2)(x + 3)$.
:::

## Polynomials without a linear factor

The factor theorem finds only factors of degree 1. A polynomial with no real root has no factor $x - a$, but it can still have factors of higher degree.

::: example ex:rft-no-linear
This is a non-example for the method. The polynomial $x^2 + 1$ is positive for every number $x$, so it has no root. By the factor theorem it has no factor $x - a$, and the method finds nothing.

The polynomial $x^4 + 4$ has no root either, since $x^4 + 4 \ge 4$. But it is a product of two quadratics:
$$ x^4 + 4 = \left(x^4 + 4x^2 + 4\right) - 4x^2 = \left(x^2 + 2\right)^2 - (2x)^2 = \left(x^2 + 2x + 2\right)\left(x^2 - 2x + 2\right). $$
So "no root" means "no factor of degree 1". It does not mean "no factor at all".
:::

::: pitfall pit:rft-root-sign
The root $-3$ gives the factor $x + 3$, not $x - 3$: the factor is $x - a$ with $a = -3$, and $x - (-3) = x + 3$. A check helps: put the root into your factor, and you must get 0. Here $-3 + 3 = 0$, but $-3 - 3 \ne 0$.
:::

::: check chk:rft-factor
1. Is $x - 2$ a factor of $x^3 - 3x^2 + 4$? Is $x + 1$ a factor?
2. Factor $x^3 - 7x + 6$. Hint: try $x = 1$.
3. For which numbers $k$ is $x - 1$ a factor of $x^3 + kx^2 + kx - 6$?
4. A polynomial $p$ has $p(3) = 0$ and $p(-1) = 0$. Which polynomial of degree 2 is a factor of $p$?
:::
