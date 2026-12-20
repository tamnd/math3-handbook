---
title: Polynomials of small degree
---

A polynomial of degree 1 over a field is always irreducible. For degree 2 and 3 one question settles the matter: does the polynomial have a root? This section proves the test, applies it over $\mathbb{Q}$ and over $\mathbb{F}_p$, and shows where it stops.

## Roots and factors of degree 1

::: theorem thm:irrt-degree-three (Degree 2 and 3)
Let $F$ be a field, and let $f \in F[x]$ have degree 2 or 3. Then $f$ is irreducible over $F$ exactly when $f$ has no root in $F$.
:::

::: proof
Suppose $f$ has a root $c$ in $F$. By the factor theorem (@prop:pring-factor-theorem), $f = (x - c)q$, and $q$ has degree $\deg f - 1 \geq 1$. So $f$ is a product of two polynomials of smaller degree, and $f$ is reducible.

Conversely, suppose $f = gh$ with $1 \leq \deg g$ and $1 \leq \deg h$. The degrees add up to 2 or 3, so one factor, say $g$, has degree 1. Then $g = ax + b$ with $a \neq 0$, and $c = -b/a$ is a root of $g$. So $f(c) = g(c) h(c) = 0$, and $f$ has a root.
:::

::: lean thm:irrt-degree-three
:::

The proof uses only that a factorization of a polynomial of degree at most 3 has a factor of degree 1. For degree 4 the factors can have degrees 2 and 2, and a search for roots does not see them.

Over $\mathbb{Q}$ we find the roots with the rational root test. If $f = a_n x^n + \dots + a_0$ has integer coefficients and $r/s$ is a root in lowest terms, then $r \mid a_0$ and $s \mid a_n$ (@cor:pring-rational-roots). So only finitely many fractions need a test.

::: example ex:irrt-cubic-q (A cubic over Q)
Let $f = x^3 - 3x - 1$. A rational root $r/s$ has $r \mid -1$ and $s \mid 1$, so it is $1$ or $-1$. But $f(1) = -3$ and $f(-1) = 1$. So $f$ has no rational root, and by @thm:irrt-degree-three it is irreducible over $\mathbb{Q}$. Its content is 1, so it is also irreducible in $\mathbb{Z}[x]$ (@prop:pring-irreducible-over-fraction-field). This cubic has three real roots, among them $2\cos 20^\circ$, and its irreducibility is the reason why the angle of $60^\circ$ cannot be divided into three equal parts with ruler and compass.
:::

The two rings $\mathbb{Q}[x]$ and $\mathbb{Z}[x]$ can disagree on constants. The polynomial $2x^2 + 4$ has no rational root, so it is irreducible over $\mathbb{Q}$. In $\mathbb{Z}[x]$ it is $2 \cdot (x^2 + 2)$, and $2$ is not a unit of $\mathbb{Z}[x]$, so it is reducible there. For a primitive polynomial the two rings agree, by Gauss's lemma. In this chapter "irreducible over $\mathbb{Q}$" is the main question, and a polynomial in $\mathbb{Z}[x]$ is first divided by its content.

## Small degree over a finite field

Over $\mathbb{F}_p$ there are only $p$ candidates for a root, and we can try them all. This is the first finite test of the chapter.

::: example ex:irrt-cubics-f5 (Three cubics over $\mathbb{F}_5$)
Take $p = 5$ and the three cubics
$$ f_1 = x^3 + x + 1 , \qquad f_2 = x^3 + 2x + 1 , \qquad f_3 = x^3 + x + 2 . $$
Their values at $0, 1, 2, 3, 4$ are, modulo 5,
$$ f_1 : 1, 3, 1, 1, 4 ; \qquad f_2 : 1, 4, 3, 4, 3 ; \qquad f_3 : 2, 4, 2, 2, 0 . $$
So $f_1$ and $f_2$ have no root, and they are irreducible over $\mathbb{F}_5$. The cubic $f_3$ has the root $4 = -1$, and division by $x + 1$ gives $f_3 = (x + 1)(x^2 - x + 2)$. The quadratic $x^2 - x + 2$ takes the values $2, 2, 4, 3, 4$, so it has no root and is irreducible (@fig:irrt-roots-cubic).
:::

::: figure fig:irrt-roots-cubic {fig=a4-irrt-roots-cubic width=0.95}
The values of three cubics over $\mathbb{F}_5$ at the five points of $\mathbb{F}_5$, drawn as columns over $0, 1, 2, 3, 4$. Left: $x^3 + x + 1$. Middle: $x^3 + 2x + 1$. Right: $x^3 + x + 2$. Only the right cubic takes the value $0$, at $x = 4$, so it is the only one of the three with a factor of degree 1.
:::

For degree 4 and 5 the same idea works with one more step. A factorization of a polynomial of degree 4 or 5 has a factor of degree 1 or a factor of degree 2. So $f$ is irreducible when it has no root and no irreducible factor of degree 2. Over $\mathbb{F}_2$ there is only one irreducible quadratic, $x^2 + x + 1$, since $x^2$, $x^2 + 1 = (x + 1)^2$ and $x^2 + x = x(x + 1)$ have roots.

::: example ex:irrt-quintic-f2 (A quintic over $\mathbb{F}_2$)
Let $f = x^5 + x^2 + 1$ over $\mathbb{F}_2$. Then $f(0) = 1$ and $f(1) = 1$, so $f$ has no root. To divide by $q = x^2 + x + 1$, note that $x^3 - 1 = (x - 1)q$, so $x^3 \equiv 1$ modulo $q$. Then $x^5 = x^2 \cdot x^3 \equiv x^2$, and
$$ f \equiv x^2 + x^2 + 1 = 1 \pmod q . $$
So $q$ does not divide $f$, and $f$ is irreducible over $\mathbb{F}_2$.
:::

## Where the test stops

::: pitfall pit:irrt-degree-four (No root does not mean irreducible)
A polynomial of degree 4 or more can have no root and still factor. Over $\mathbb{Q}$,
$$ x^4 + 4 = (x^2 + 2x + 2)(x^2 - 2x + 2) , $$
and neither quadratic has a real root, since their discriminants are $-4$. Over $\mathbb{F}_2$, the polynomial $x^4 + x^2 + 1$ has no root, but it is $(x^2 + x + 1)^2$. The test of @thm:irrt-degree-three holds only for degree 2 and 3.
:::

The identity for $x^4 + 4$ is due to Sophie Germain. It comes from $x^4 + 4 = (x^2 + 2)^2 - (2x)^2$, a difference of two squares. In the same way $x^4 + 4a^4$ factors for every $a$.

For larger degree a complete search for factors over $\mathbb{Z}$ is possible in principle. @sec:irrt-factoring bounds the coefficients of a factor, and then only finitely many candidates remain. But the number of candidates grows fast, and the tests of the next two sections are much quicker when they apply.

::: check chk:irrt-small-degree
1. Is $x^3 + 2x + 3$ irreducible over $\mathbb{Q}$? Over $\mathbb{F}_5$?
2. Find the monic irreducible quadratics over $\mathbb{F}_3$.
3. Show that $x^4 + 2$ has no rational root. Why does this not prove that it is irreducible?
4. Factor $x^3 + 1$ over $\mathbb{F}_2$ and over $\mathbb{F}_3$.
:::
