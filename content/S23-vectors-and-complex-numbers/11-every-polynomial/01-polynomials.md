---
title: Polynomials with complex coefficients
---

In earlier volumes a polynomial had real coefficients, and we looked for real roots. Now the coefficients and the roots can be complex numbers. Most rules stay the same, and the proofs use only addition and multiplication, so they work over $\mathbb{C}$ as well.

::: definition def:fta-polynomial (Polynomials and roots)
A [polynomial]{.idx} with complex coefficients is an expression
$$ p(z) = a_n z^n + a_{n - 1} z^{n - 1} + \dots + a_1 z + a_0, $$ {#eq:fta-polynomial}
where $a_0, a_1, \dots, a_n$ are complex numbers, the [coefficients]{.idx}. If $a_n \ne 0$, the number $n$ is the [degree]{.idx} of $p$, and $a_n$ is its *leading coefficient*. A complex number $c$ with $p(c) = 0$ is a [root]{.idx} of $p$.
:::

::: lean def:fta-polynomial
:::

A constant $a_0 \ne 0$ is a polynomial of degree $0$, and it has no roots. The zero polynomial, with all coefficients $0$, has no degree, and every number is a root of it. In this chapter "a polynomial of degree $n$" always has $a_n \ne 0$.

::: example ex:fta-quadratic
Chapter 10 solved $z^2 - 2z + (1 - 2i) = 0$ with the quadratic formula. The roots are $2 + i$ and $-i$. Check the first one:
$$ (2 + i)^2 - 2(2 + i) + 1 - 2i = (3 + 4i) - (4 + 2i) + 1 - 2i = 0. $$
Now multiply the two factors that belong to the roots:
$$ (z - (2 + i))(z + i) = z^2 + iz - (2 + i)z - (2 + i)i = z^2 - 2z + (1 - 2i). $$
So the polynomial is the product of $z - (2 + i)$ and $z - (-i)$. The two roots are symmetric about their midpoint $1$ (@fig:fta-quadratic).
:::

::: figure fig:fta-quadratic {fig=s23-fta-quadratic width=0.45}
The roots $2 + i$ and $-i$ of $z^2 - 2z + (1 - 2i)$. Their midpoint is $1$, half the sum of the roots. Section 4 explains why the sum of the roots is $2$.
:::

## The factor theorem

The example shows a general fact: each root $c$ gives a factor $z - c$. The proof needs one identity. For $k \ge 1$,
$$ z^k - c^k = (z - c)\left(z^{k - 1} + z^{k - 2}c + \dots + z c^{k - 2} + c^{k - 1}\right). $$ {#eq:fta-difference}
To prove it, multiply out the right side. The terms $z \cdot z^{k - 1 - j}c^j$ and $c \cdot z^{k - j}c^{j - 1}$ cancel in pairs, and only $z^k - c^k$ is left. For $k = 2$ it is the rule $z^2 - c^2 = (z - c)(z + c)$.

::: theorem thm:fta-factor (Factor theorem)
Let $p$ be a polynomial of degree $n \ge 1$ with complex coefficients, and let $c$ be a complex number. Then $p(c) = 0$ exactly when
$$ p(z) = (z - c)\,q(z) $$
for a polynomial $q$ of degree $n - 1$. The leading coefficient of $q$ is the leading coefficient of $p$.
:::

::: proof
If $p(z) = (z - c)\,q(z)$, then $p(c) = 0 \cdot q(c) = 0$.

Conversely, let $p(c) = 0$, and write $p$ as in @eq:fta-polynomial. Then
$$ p(z) = p(z) - p(c) = a_n(z^n - c^n) + a_{n - 1}(z^{n - 1} - c^{n - 1}) + \dots + a_1(z - c). $$
The term $a_0$ cancels. By @eq:fta-difference, each bracket $z^k - c^k$ is $z - c$ times a polynomial of degree $k - 1$ with the leading coefficient $1$. Take $z - c$ out of all the terms. What is left is a polynomial $q$, and its only term of degree $n - 1$ is $a_n z^{n - 1}$.
:::

::: lean thm:fta-factor
:::

::: example ex:fta-factor-cubic
Factor $p(z) = z^3 - z^2 + z - 1$.

Since $p(1) = 1 - 1 + 1 - 1 = 0$, the number $1$ is a root, and $z - 1$ is a factor. Group the terms: $p(z) = z^2(z - 1) + (z - 1) = (z - 1)(z^2 + 1)$. The roots of $z^2 + 1$ are $i$ and $-i$, so
$$ z^3 - z^2 + z - 1 = (z - 1)(z - i)(z + i). $$
The real polynomial has one real root and two roots that are not real.
:::

::: pitfall pit:fta-factor-sign (The factor of the root $-c$)
The root $c$ gives the factor $z - c$. So the root $-i$ gives $z - (-i) = z + i$, and the root $-2 + 3i$ gives $z + 2 - 3i$. A factor with the wrong sign gives a polynomial with the wrong roots. To check a factor $z - c$, put $z = c$: the factor must become $0$.
:::

## At most n roots

::: corollary cor:fta-at-most-n (At most n roots)
A polynomial of degree $n \ge 1$ with complex coefficients has at most $n$ different roots.
:::

::: proof
We use induction on $n$. A polynomial $a_1 z + a_0$ of degree $1$ has the one root $-\frac{a_0}{a_1}$. Let $n \ge 2$, and suppose that the statement is true for degree $n - 1$. If $p$ has no root, there is nothing to prove. Otherwise let $c$ be a root, and write $p(z) = (z - c)\,q(z)$ by @thm:fta-factor. Let $d \ne c$ be another root. Then $(d - c)\,q(d) = 0$ and $d - c \ne 0$, so $q(d) = 0$. A product of two complex numbers is $0$ only if one factor is $0$, because $|uv| = |u|\,|v|$. So each root other than $c$ is a root of $q$. By the induction hypothesis, $q$ has at most $n - 1$ different roots, and $p$ has at most $n$.
:::

::: lean cor:fta-at-most-n
:::

@cor:fta-at-most-n completes a count from Chapter 10. The polynomial $z^n - 1$ has degree $n$, so it has at most $n$ roots, and the $n$ different numbers $\omega^k$ are all of them. The corollary gives an upper limit. It does not say that a root exists. The next section states that a root always exists.

::: check chk:fta-polynomials
1. Give the degree and the leading coefficient of $(z - i)^2(2z + 1)$.
2. Is $1 + i$ a root of $z^2 - 2z + 2$? If so, write the polynomial as $(z - 1 - i)\,q(z)$.
3. Factor $z^3 + 4z$ into factors of degree $1$.
:::
