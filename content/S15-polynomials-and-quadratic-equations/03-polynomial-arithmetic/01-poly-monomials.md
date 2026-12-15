---
title: Monomials
---

A square garden bed has the side $3x$ metres. Its area is $3x \cdot 3x = 9x^2$ square metres. A box with the edges $x$, $2x$ and $5x$ cm has the volume $x \cdot 2x \cdot 5x = 10x^3$ cm³. Expressions such as $9x^2$ and $10x^3$ are a number times a power of a letter. They are the bricks from which we build polynomials.

## Monomials and their degree

::: definition def:poly-monomial (Monomial)
A **monomial** in the letter $x$ is an expression $ax^n$, where $a$ is a number and $n$ is a whole number $0, 1, 2, \ldots$. The number $a$ is the *coefficient* of the monomial.
:::

So $9x^2$, $-4x^3$, $\frac{1}{2}x$ and $x^5$ are monomials. Their coefficients are $9$, $-4$, $\frac{1}{2}$ and $1$. The number 7 is a monomial too, since $7 = 7x^0$ by the zero exponent of Chapter 1. Also $-x^2 = (-1)x^2$ is a monomial with the coefficient $-1$. A coefficient can be a fraction or a surd, as in $\sqrt{2}\,x^3$.

::: example ex:poly-not-monomial
These expressions are not monomials.

(a) $\dfrac{3}{x} = 3x^{-1}$. The exponent $-1$ is not a whole number.

(b) $\sqrt{x}$. It is not $x^n$ for a whole number $n$, because $\left(\sqrt{x}\right)^2 = x$ would give $x^{2n} = x$ for all $x > 0$, and so $2n = 1$.

(c) $x^2 + x$. This is a sum of two monomials, not one monomial.
:::

The exponent of a monomial tells us how many factors $x$ it has. This number gets a name.

::: definition def:poly-degree-monomial (Degree of a monomial)
Let $a \ne 0$. The **degree of a monomial** $ax^n$ is the exponent $n$. A monomial in several letters, such as $ax^my^k$, has the degree $m + k$, the sum of the exponents of all its letters. The monomial 0 has no degree.
:::

So $9x^2$ has the degree 2, $-4x^3$ has the degree 3, $5x$ has the degree 1, and the number 7 has the degree 0. In two letters, $3x^2y$ has the degree $2 + 1 = 3$, and $xy$ has the degree 2. In geometry, the degree tells us the kind of quantity: lengths such as $3x$ have the degree 1, areas such as $xy$ the degree 2, and volumes such as $xyz$ the degree 3.

Why does 0 have no degree? We can write $0 = 0x^2 = 0x^7 = 0x^{100}$. All these forms are correct, so no exponent is better than another. This is why the definition asks $a \ne 0$.

::: example ex:poly-degree-monomial
(a) The monomial $-\frac{2}{3}x^4$ has the coefficient $-\frac{2}{3}$ and the degree 4.

(b) The monomial $x^3y^2z$ has the coefficient 1 and the degree $3 + 2 + 1 = 6$.

(c) The monomial $0.5$ has the degree 0. The monomial $0x^5$ is the monomial 0, so it has no degree.
:::

## The product of two monomials

To multiply monomials, we multiply the coefficients, and we add the exponents. @fig:poly-mono-product shows this as an area: a rectangle $2x$ by $3x$ splits into 6 squares $x$ by $x$, so its area is $6x^2$.

::: figure fig:poly-mono-product {fig=s15-poly-mono-product width=0.6}
A rectangle with the sides $2x$ and $3x$. It splits into $2 \cdot 3 = 6$ squares with the side $x$, so its area is $(2x)(3x) = 6x^2$. One square is shaded.
:::

::: proposition prop:poly-mono-product (Product of monomials)
For numbers $a$ and $b$ and whole numbers $m$ and $n$,
$$ \left(ax^m\right)\left(bx^n\right) = ab\,x^{m+n}. $$
If $a \ne 0$ and $b \ne 0$, then the degree of the product is $m + n$, the sum of the degrees.
:::

::: proof
In a product of numbers we may change the order of the factors and put brackets where we like. So
$$ \left(ax^m\right)\left(bx^n\right) = (ab)\left(x^m x^n\right) = ab\,x^{m+n}, $$
by the product law $x^m x^n = x^{m+n}$ of @prop:exp-product. If $a \ne 0$ and $b \ne 0$, then $ab \ne 0$, because a product of two numbers that are not 0 is not 0. So the product is a monomial with a coefficient that is not 0, and its degree is $m + n$.
:::

::: example ex:poly-mono-product
(a) $\left(4x^3\right)\left(-5x^2\right) = -20x^5$.

(b) $\left(\frac{1}{2}x\right)\left(6x^4\right) = 3x^5$.

(c) $\left(3x^2y\right)\left(2xy^3\right) = 6x^3y^4$. We add the exponents of each letter separately: $2 + 1 = 3$ for $x$ and $1 + 3 = 4$ for $y$. The degrees are $3$ and $4$, and the product has the degree $7 = 3 + 4$.

(d) $\left(-2x^3\right)^2 = (-2)^2\left(x^3\right)^2 = 4x^6$, by the laws for the power of a product and the power of a power (@prop:exp-product-base and @prop:exp-power).
:::

::: pitfall pit:poly-mono-product
A product of monomials adds the exponents. It does not multiply them, and the coefficients do not go into the exponent.

| Wrong | Right |
| --- | --- |
| $2x \cdot 3x = 6x$ | $2x \cdot 3x = 6x^2$ |
| $x^2 \cdot x^3 = x^6$ | $x^2 \cdot x^3 = x^5$ |
| $\left(3x^2\right)^2 = 3x^4$ | $\left(3x^2\right)^2 = 9x^4$ |
:::

## Like monomials

Two monomials in $x$ are *like* when they have the same power of $x$. So $3x^2$ and $-7x^2$ are like monomials, but $3x^2$ and $3x^3$ are not. We add like monomials as we add like terms in S11: by the distributive law,
$$ ax^n + bx^n = (a + b)x^n. $$
For example $3x^2 + 5x^2 = 8x^2$ and $4x^3 - 9x^3 = -5x^3$. If the coefficients add up to 0, the sum is the monomial 0: $2x^4 - 2x^4 = 0$.

The sum of two monomials that are not like has no shorter form. For example $x^2 + x^3$ is not $x^5$: for $x = 2$ the sum is $4 + 8 = 12$, and $2^5 = 32$.

::: pitfall pit:poly-add-unlike
Do not add the exponents when you add monomials. The rule "add the exponents" is for products. For sums, only like monomials combine, and the exponent stays the same: $x^2 + x^2 = 2x^2$, not $x^4$.
:::

## The quotient of two monomials

A quotient of monomials can be a monomial. For $b \ne 0$ and $n \ge m$, the quotient law of @prop:exp-quotient gives
$$ \frac{ax^n}{bx^m} = \frac{a}{b}\,x^{n - m} \quad (x \ne 0). $$
For example $\frac{12x^5}{4x^2} = 3x^3$ and $\frac{-6x^4}{9x^4} = -\frac{2}{3}$.

If $n < m$, the quotient is not a monomial. For example $\frac{2x^2}{x^5} = 2x^{-3} = \frac{2}{x^3}$, and the exponent $-3$ is not a whole number.

::: check chk:poly-monomials
1. Which of these are monomials: $-x^4$, $\frac{x}{5}$, $\frac{5}{x}$, $x^2 - 1$, $\sqrt{3}\,x^2$? Give the degree of each monomial.
2. Find the degree of $7x^2y^5$ and of $-y$.
3. Compute $\left(-3x^2\right)\left(4x^5\right)$, $\left(2x^3\right)^3$ and $\frac{15x^6}{5x^2}$.
4. Simplify $6x^3 - 2x^3 + x^3$. Can you simplify $6x^3 + 2x^2$?
:::
