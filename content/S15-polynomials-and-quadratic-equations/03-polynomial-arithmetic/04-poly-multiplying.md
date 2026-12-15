---
title: Multiplying
---

The volume of the box of the opening is $x(30 - 2x)(20 - 2x)$. We claimed that this equals $4x^3 - 100x^2 + 600x$. To prove it, we must multiply polynomials. In this section we learn a method that works for any two polynomials, and we prove the main fact about the degree of a product.

## A monomial times a polynomial

By the distributive law, a monomial times a sum is the sum of the products with each term:
$$ 3x^2\left(2x^2 - 5x + 1\right) = 6x^4 - 15x^3 + 3x^2. $$
Each product of two monomials follows @prop:poly-mono-product: multiply the coefficients and add the exponents. The signs come with the terms: $3x^2 \cdot (-5x) = -15x^3$.

::: example ex:poly-monomial-times
(a) $-2x\left(x^2 - 4x + 3\right) = -2x^3 + 8x^2 - 6x$.

(b) $\frac{1}{2}x^3\left(4x - 6\right) = 2x^4 - 3x^3$.

(c) $x(30 - 2x) = 30x - 2x^2 = -2x^2 + 30x$.
:::

## Two binomials and the area model

A polynomial with two terms is a *binomial*. To multiply two binomials, we multiply each term of the first by each term of the second, and we add the four products. @fig:poly-area shows why. A rectangle with the sides $2x + 3$ and $x + 4$ splits into four parts. The area of the whole is the sum of the four areas.

::: figure fig:poly-area {fig=s15-poly-area width=0.8}
The area model for $(2x + 3)(x + 4)$. The side $2x + 3$ splits into $2x$ and 3, and the side $x + 4$ splits into $x$ and 4. The four parts have the areas $2x^2$, $8x$, $3x$ and 12. The two parts with $x$ terms are shaded, since they are like terms: $8x + 3x = 11x$.
:::

$$ (2x + 3)(x + 4) = 2x \cdot x + 2x \cdot 4 + 3 \cdot x + 3 \cdot 4 = 2x^2 + 8x + 3x + 12 = 2x^2 + 11x + 12. $$
The picture needs lengths that are positive. The algebra does not: the distributive law holds for all numbers. Here is the proof of the rule as a two-column proof, for any numbers $a$, $b$, $c$ and $d$.

| Step | Reason |
| --- | --- |
| $(a + b)(c + d) = a(c + d) + b(c + d)$ | distributive law, with $c + d$ as one number |
| $a(c + d) = ac + ad$ | distributive law |
| $b(c + d) = bc + bd$ | distributive law |
| $(a + b)(c + d) = ac + ad + bc + bd$ | put the last two lines in the first |

So the product of two binomials has four products before we collect like terms. With a minus sign in a binomial, we treat the minus as part of the term.

::: example ex:poly-binomials
(a) $(3x - 2)(2x + 5) = 6x^2 + 15x - 4x - 10 = 6x^2 + 11x - 10$.

(b) $(30 - 2x)(20 - 2x) = 600 - 60x - 40x + 4x^2 = 4x^2 - 100x + 600$.

(c) $(x^2 + 1)(x - 2) = x^3 - 2x^2 + x - 2$. Here no terms are like, so all four products stay.
:::

## The grid method

For longer polynomials we write the products in a grid. Put the terms of one polynomial along the top and the terms of the other down the side. Each cell gets the product of the term at the top of its column and the term at the start of its row. @fig:poly-grid shows the product $\left(x^2 + 2x - 1\right)(x - 3)$.

::: figure fig:poly-grid {fig=s15-poly-grid width=0.75}
The grid for $\left(x^2 + 2x - 1\right)(x - 3)$. Three terms along the top and two down the side give $3 \cdot 2 = 6$ cells. Like terms lie on the same slanted line, from the upper right to the lower left; the two shaded cells hold the $x^2$ terms $-3x^2$ and $2x^2$.
:::

We collect the six cells. The like terms lie on lines that go down to the left, because one step right raises the power by 1 and one step down lowers it by 1.
$$ \left(x^2 + 2x - 1\right)(x - 3) = x^3 + (-3x^2 + 2x^2) + (-6x - x) + 3 = x^3 - x^2 - 7x + 3. $$

Now we can prove the claim of the opening. First $(30 - 2x)(20 - 2x) = 4x^2 - 100x + 600$, by @ex:poly-binomials. Then
$$ V = x\left(4x^2 - 100x + 600\right) = 4x^3 - 100x^2 + 600x. $$

::: example ex:poly-grid
Compute $\left(x^2 + 3x - 1\right)\left(2x^2 - x + 4\right)$. The grid has $3 \cdot 3 = 9$ cells.

| $\times$ | $2x^2$ | $-x$ | $4$ |
| --- | --- | --- | --- |
| $x^2$ | $2x^4$ | $-x^3$ | $4x^2$ |
| $3x$ | $6x^3$ | $-3x^2$ | $12x$ |
| $-1$ | $-2x^2$ | $x$ | $-4$ |

We collect by powers: $x^4$: $2$; $x^3$: $-1 + 6 = 5$; $x^2$: $4 - 3 - 2 = -1$; $x$: $12 + 1 = 13$; constant: $-4$. So the product is $2x^4 + 5x^3 - x^2 + 13x - 4$.
:::

::: pitfall pit:poly-missing-term
A product of a polynomial with $k$ terms and one with $l$ terms has $kl$ products before we collect like terms. If you write fewer, a product is missing. The most common error is $(x + 3)(x - 2) = x^2 - 6$: the two middle products $-2x$ and $3x$ are lost. The correct product is $x^2 + x - 6$. Count the cells of the grid, or the products of your line, before you collect.
:::

## The degree of a product

In each product so far, the degree of the product is the sum of the degrees: $2 + 1 = 3$ for $\left(x^2 + 2x - 1\right)(x - 3)$ and $2 + 2 = 4$ for @ex:poly-grid. The leading term of the product is the product of the leading terms: $x^2 \cdot x = x^3$ and $x^2 \cdot 2x^2 = 2x^4$. This always holds.

::: proposition prop:poly-degree-product (The degree of a product)
Let $p$ and $q$ be polynomials that are not 0, with the degrees $m$ and $n$ and the leading coefficients $a$ and $b$. Then $pq$ is not 0, its degree is $m + n$, and its leading coefficient is $ab$.
:::

::: proof
Write $p = ax^m + (\text{terms of degree less than } m)$ and $q = bx^n + (\text{terms of degree less than } n)$, with $a \ne 0$ and $b \ne 0$. In the grid for $pq$, each cell holds a product of a term of $p$ and a term of $q$. By @prop:poly-mono-product its exponent is the sum of the two exponents.

The cell of the two leading terms holds $ax^m \cdot bx^n = abx^{m+n}$. Every other cell has a term of $p$ with an exponent less than $m$ or a term of $q$ with an exponent less than $n$, or both. Its exponent is at most $m + n - 1$. So the only cell with the power $x^{m+n}$ is the cell of the leading terms, and no cell has a higher power.

So after we collect like terms, the coefficient of $x^{m+n}$ in $pq$ is $ab$, and no higher power is in $pq$. Since $a \ne 0$ and $b \ne 0$, also $ab \ne 0$. So $pq$ is not 0, its degree is $m + n$, and its leading coefficient is $ab$.
:::

The proof uses the fact that a product of two numbers that are not 0 is not 0. This is why the degree of a product cannot fall, though the degree of a sum can fall (@prop:poly-degree-sum).

::: corollary cor:poly-product-nonzero (No zero divisors)
If $p$ and $q$ are polynomials and $pq = 0$, then $p = 0$ or $q = 0$.
:::

::: proof
If $p \ne 0$ and $q \ne 0$, then $pq \ne 0$ by @prop:poly-degree-product. So if $pq = 0$, one of $p$ and $q$ must be 0.
:::

::: example ex:poly-degree-product
(a) $\left(x^2 + 1\right)^3$ has the degree $2 + 2 + 2 = 6$ and the leading coefficient $1$. The full product is $x^6 + 3x^4 + 3x^2 + 1$.

(b) The volume $x(30 - 2x)(20 - 2x)$ has the degree $1 + 1 + 1 = 3$ and the leading coefficient $1 \cdot (-2) \cdot (-2) = 4$, as in $4x^3 - 100x^2 + 600x$.

(c) The constant term of a product is the product of the constant terms, since the cell of the two constant terms is the only cell without $x$. For $(x + 2)(x + 3)(x + 4)$ it is $2 \cdot 3 \cdot 4 = 24$. The full product is $x^3 + 9x^2 + 26x + 24$.
:::

Products of polynomials have the rules of products of numbers: $pq = qp$, $(pq)r = p(qr)$ and $p(q + r) = pq + pr$. For example, the grid for $qp$ is the grid for $pq$ with the rows and the columns swapped, so it has the same cells. So in $(x + 2)(x + 3)(x + 4)$ we may first multiply any two of the factors.

::: example ex:poly-three-factors
To compute $(x + 2)(x + 3)(x + 4)$, first $(x + 2)(x + 3) = x^2 + 5x + 6$. Then
$$ \left(x^2 + 5x + 6\right)(x + 4) = x^3 + 4x^2 + 5x^2 + 20x + 6x + 24 = x^3 + 9x^2 + 26x + 24. $$
A check at $x = 1$: the left side is $3 \cdot 4 \cdot 5 = 60$, and the right side is $1 + 9 + 26 + 24 = 60$.
:::

::: pitfall pit:poly-power
The power of a sum is not the sum of the powers. $(x + 3)^2$ is $(x + 3)(x + 3) = x^2 + 6x + 9$, not $x^2 + 9$. A check at $x = 1$ shows it: $(1 + 3)^2 = 16$, but $1 + 9 = 10$. Chapter 4 gives formulas for such squares.
:::

::: check chk:poly-multiplying
1. Compute $-4x\left(x^2 - 3x + 2\right)$ and $(2x - 5)(x + 3)$.
2. Compute $\left(x^2 - x + 2\right)(x + 1)$ with a grid.
3. Without the full product, give the degree, the leading coefficient and the constant term of $(2x^3 - 1)(3x^2 + x + 5)$.
4. Is $(x - 1)(x + 1) = x^2 - 1$? Check by expanding.
:::
