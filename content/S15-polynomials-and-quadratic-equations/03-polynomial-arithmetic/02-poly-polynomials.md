---
title: Polynomials
---

Let us come back to the box of the opening. Its volume is $V = x(30 - 2x)(20 - 2x)$ cm³, and in Section 4 we prove that this product equals $4x^3 - 100x^2 + 600x$. The second form is a sum of three [[monomial|monomials]]. For each cut $x$ we can compute the volume from either form. The table gives the volumes for whole numbers $x$ from 0 to 10.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $V$ | 0 | 504 | 832 | 1008 | 1056 | 1000 | 864 | 672 | 448 | 216 | 0 |

The volume grows from 0, has its top near $x = 4$, and falls back to 0 at $x = 10$. @fig:poly-volume shows the points of the table and the curve through them. The best cut is a little less than 4 cm: for $x = 3.9$ the volume is about $1056.3$ cm³, a little more than $1056$. To find the best cut exactly we need calculus, which comes in a later volume. For polynomials of degree 2, Chapter 10 finds the largest value with algebra only.

::: figure fig:poly-volume {fig=s15-poly-volume width=0.85}
The volume $V = 4x^3 - 100x^2 + 600x$ of the box for $0 \le x \le 10$. The dots are the values of the table. The highest dot is at $x = 4$, and the curve has its top a little to the left of it, near $x = 3.9$.
:::

## Polynomials

::: definition def:poly-polynomial (Polynomial)
A **polynomial** in the letter $x$ is a sum of monomials in $x$. The monomials are the *terms* of the polynomial. A single monomial is a polynomial with one term.
:::

So $4x^3 - 100x^2 + 600x$, $x^2 + 1$, $\frac{1}{2}x - 3$, $5x^4$ and the number 7 are polynomials. A difference such as $x^2 - 3x$ is a sum too: $x^2 - 3x = x^2 + (-3x)$. So the sign in front of a term belongs to the term. The terms of $x^2 - 3x + 2$ are $x^2$, $-3x$ and $2$.

::: example ex:poly-not-polynomial
These expressions are not polynomials.

(a) $x^2 + \dfrac{1}{x}$. The term $\frac{1}{x} = x^{-1}$ is not a monomial.

(b) $\sqrt{x} + 1$. The term $\sqrt{x}$ is not a monomial (@ex:poly-not-monomial).

But $\frac{x^2 + 2x}{3} = \frac{1}{3}x^2 + \frac{2}{3}x$ is a polynomial. A division by a number is a multiplication by a number. Only a letter in a denominator is not allowed.
:::

@fig:poly-tiles shows a polynomial with tiles. A large square of side $x$ has the area $x^2$, a long tile $x$ by 1 has the area $x$, and a small square has the area 1. Two large squares, three long tiles and one small square show $2x^2 + 3x + 1$.

::: figure fig:poly-tiles {fig=s15-poly-tiles width=0.8}
Tiles for the polynomial $2x^2 + 3x + 1$: two squares $x$ by $x$, three tiles $x$ by 1 and one square 1 by 1. Tiles of one kind stand for like terms.
:::

## Standard form, degree and leading coefficient

A polynomial can have several forms. The forms $3x + x^2 - x + 4$ and $x^2 + 2x + 4$ are equal for every $x$, but the second is shorter and easier to read. We agree on one form.

::: definition def:poly-standard-form (Standard form)
A polynomial in $x$ is in **standard form** when it has at most one term for each power of $x$ and no term with the coefficient 0. Also, its terms stand in the order of falling powers of $x$. So a polynomial in standard form reads
$$ a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0, $$
with $a_n \ne 0$, where some of the other coefficients $a_{n-1}, \ldots, a_0$ can be 0 and are then left out.
:::

To bring a polynomial to standard form, collect the like terms, leave out the terms with the coefficient 0, and put the terms in order. The small numbers in $a_n, \ldots, a_0$ are labels: $a_k$ is the coefficient of $x^k$.

::: example ex:poly-standard-form
(a) $3x + x^2 - x + 4 = x^2 + (3 - 1)x + 4 = x^2 + 2x + 4$.

(b) $5 - 2x^3 + 7x - x^2 + 2x^3 = -x^2 + 7x + 5$. The terms $-2x^3$ and $2x^3$ add up to 0, so the standard form has no $x^3$.

(c) $x^4 - 1$ is in standard form. Its coefficients of $x^3$, $x^2$ and $x$ are 0, so we do not write these terms.

(d) $2x - x^2$ is not in standard form, because the powers do not fall. Its standard form is $-x^2 + 2x$.
:::

::: definition def:poly-degree (Degree of a polynomial)
Let $p$ be a polynomial that is not 0. Write $p$ in standard form $a_nx^n + \cdots + a_1x + a_0$ with $a_n \ne 0$. The **degree of the polynomial** $p$ is $n$, the largest exponent of its terms. The term $a_nx^n$ is the *leading term*, the number $a_n$ is the **leading coefficient**, and $a_0$ is the *constant term*. The polynomial 0 has no degree.
:::

For $V = 4x^3 - 100x^2 + 600x$, the degree is 3, the leading term is $4x^3$, the leading coefficient is 4, and the constant term is 0. For $-x^2 + 7x + 5$, the degree is 2 and the leading coefficient is $-1$.

::: pitfall pit:poly-degree-first
Find the degree only after you write the polynomial in standard form. The polynomial $x^3 + 2x - x^3$ seems to have the degree 3, but its standard form is $2x$, so its degree is 1. The polynomial $(x + 1) - (x - 1)$ is the number 2, so its degree is 0.
:::

Polynomials of small degree have names. A polynomial of degree 0 is a number that is not 0, a *constant*. A polynomial of degree 1, $ax + b$ with $a \ne 0$, is *linear*. A polynomial of degree 3 is *cubic*. The degree 2 is the main one of this book.

::: definition def:poly-quadratic (Quadratic polynomial)
A **quadratic polynomial** in $x$ is a polynomial of degree 2. In standard form it reads
$$ ax^2 + bx + c, \qquad a \ne 0. $$
:::

So $x^2$, $2x^2 - 3x + 1$, $-x^2 + 4$ and $\frac{1}{2}x^2 + x$ are quadratic polynomials. The polynomial $0x^2 + 3x + 1 = 3x + 1$ is not quadratic: it is linear. This is why the condition $a \ne 0$ is in the definition. The word comes from the Latin quadratus, "square", since $x^2$ is the area of a square of side $x$.

::: example ex:poly-names
| Polynomial | Standard form | Degree | Leading coefficient | Constant term | Name |
| --- | --- | --- | --- | --- | --- |
| $5 - 2x$ | $-2x + 5$ | 1 | $-2$ | 5 | linear |
| $x(x + 3)$ | $x^2 + 3x$ | 2 | 1 | 0 | quadratic |
| $3 - x^2 + x^3$ | $x^3 - x^2 + 3$ | 3 | 1 | 3 | cubic |
| $\frac{1}{2}$ | $\frac{1}{2}$ | 0 | $\frac{1}{2}$ | $\frac{1}{2}$ | constant |

For $x(x + 3)$ we used the distributive law to get the standard form. Section 4 shows how to multiply any two polynomials.
:::

## Values of a polynomial

We often give a polynomial a name such as $p$ and write $p(x)$ to show its letter. For a number $r$, the number $p(r)$ is the *value* of $p$ at $r$: put $r$ in the place of each $x$ and compute. For $p(x) = x^2 - 3x + 2$,
$$ p(0) = 2, \quad p(1) = 1 - 3 + 2 = 0, \quad p(-2) = 4 + 6 + 2 = 12, \quad p\!\left(\tfrac{1}{2}\right) = \tfrac{1}{4} - \tfrac{3}{2} + 2 = \tfrac{3}{4}. $$
The constant term is always the value at 0: $p(0) = a_0$, because every other term has a factor $x$.

For a long polynomial there is a fast way to compute a value. Take the $x$ out of the terms again and again:
$$ 4x^3 - 100x^2 + 600x = \left((4x - 100)x + 600\right)x. $$
To find $V(3)$, start with 4, multiply by 3 and add $-100$, multiply by 3 and add 600, and multiply by 3:
$$ 4 \cdot 3 - 100 = -88, \quad -88 \cdot 3 + 600 = 336, \quad 336 \cdot 3 = 1008. $$
This needs only three multiplications. It is called the scheme of Horner, and computers use it for polynomials of high degree.

::: example ex:poly-value
Let $p(x) = 2x^3 - 5x^2 + x - 4$. To find $p(3)$ with the nested form $\left((2x - 5)x + 1\right)x - 4$:
$$ 2 \cdot 3 - 5 = 1, \quad 1 \cdot 3 + 1 = 4, \quad 4 \cdot 3 - 4 = 8. $$
So $p(3) = 8$. The usual way gives the same: $54 - 45 + 3 - 4 = 8$.
:::

::: pitfall pit:poly-negative-value
When you put a negative number in a polynomial, use brackets. For $p(x) = x^2 - 3x + 2$ and $x = -2$, write $p(-2) = (-2)^2 - 3(-2) + 2 = 4 + 6 + 2 = 12$. Without brackets, $-2^2$ means $-(2^2) = -4$, which is wrong here.
:::

## Equal polynomials

Two polynomials in standard form with the same coefficients have the same value at every number. Is the other direction true? If two polynomials have the same value at every number, do they have the same coefficients?

For linear polynomials, the answer is yes. Suppose that $ax + b$ and $cx + d$ have the same value for every $x$. At $x = 0$ we get $b = d$. At $x = 1$ we get $a + b = c + d$, and so $a = c$. In Chapter 6 we prove that a quadratic equation has at most two roots, and from this the answer is yes for quadratic polynomials too (@exr:poly-equal-quadratic). The answer is yes for all polynomials, but we do not prove the general case in this book.

So we may compare coefficients. If $ax^2 + bx + c = 2x^2 - 5$ for every $x$, then $a = 2$, $b = 0$ and $c = -5$.

::: check chk:poly-polynomials
1. Write $4 - x + 3x^2 - 2x^2 + x$ in standard form. Give its degree, its leading coefficient and its constant term.
2. Is $\frac{x^2 - 4}{2}$ a polynomial? Is $\frac{2}{x^2 - 4}$ a polynomial?
3. For which numbers $k$ is $(k - 1)x^2 + 3x - 2$ a quadratic polynomial?
4. Let $p(x) = x^3 - 2x + 5$. Find $p(0)$, $p(2)$ and $p(-1)$.
:::
