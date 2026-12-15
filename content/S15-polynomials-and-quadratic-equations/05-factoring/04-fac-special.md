---
title: Recognising the special products
---

The tiles of $x^2 + 6x + 9$ make a square: one tile $x^2$, three strips on each of two sides, and nine unit squares in the corner (@fig:fac-perfect). Its side is $x + 3$, so $x^2 + 6x + 9 = (x + 3)^2$. The tiles of $x^2 + 6x + 8$ almost make the same square, but one unit square is missing. They make a rectangle $(x + 2)(x + 4)$ instead.

::: figure fig:fac-perfect {fig=s15-fac-perfect width=0.9}
(a) The tiles of $x^2 + 6x + 9$ form a square of side $x + 3$. (b) The tiles of $x^2 + 6x + 8$ do not form a square: in the same place one unit square is missing (dashed). They form the rectangle $(x + 2)(x + 4)$.
:::

Each special product of Chapter 4, read from right to left, is a rule of factoring. In this section we learn to see when a rule applies.

## Perfect squares

::: definition def:fac-perfect-square (Perfect square trinomial)
A **perfect square trinomial** is a trinomial of the form $A^2 + 2AB + B^2$ or $A^2 - 2AB + B^2$, where $A$ and $B$ are monomials. It factors as $(A + B)^2$ or $(A - B)^2$.
:::

To test a trinomial, ask three questions. Is the first term a square $A^2$? Is the last term a square $B^2$? Is the middle term $2AB$ or $-2AB$? If all three answers are yes, the trinomial is a perfect square.

::: example ex:fac-perfect
(a) $9x^2 - 12x + 4$. Here $9x^2 = (3x)^2$ and $4 = 2^2$, and $2 \cdot 3x \cdot 2 = 12x$. The middle term is $-12x$, so $9x^2 - 12x + 4 = (3x - 2)^2$.

(b) $4a^2 + 20ab + 25b^2 = (2a)^2 + 2 \cdot 2a \cdot 5b + (5b)^2 = (2a + 5b)^2$.

(c) $x^4 - 2x^2 + 1 = \left(x^2\right)^2 - 2 \cdot x^2 \cdot 1 + 1^2 = \left(x^2 - 1\right)^2 = (x - 1)^2(x + 1)^2$.
:::

::: example ex:fac-not-perfect
$4x^2 + 10x + 25$ is not a perfect square trinomial. Its first and last terms are the squares of $2x$ and $5$, but $2 \cdot 2x \cdot 5 = 20x$, and the middle term is $10x$. A test with the split of Section 3 shows more: $ac = 100$, the pairs with the product 100 and both numbers positive have the sums 101, 52, 29, 25 and 20, and none is 10. So $4x^2 + 10x + 25$ does not factor with whole numbers at all.
:::

::: pitfall pit:fac-square-sign
The last term of a perfect square trinomial is always positive, as it is a square. So $x^2 - 6x - 9$ is not $(x - 3)^2$: the expansion of $(x - 3)^2$ is $x^2 - 6x + 9$.
:::

## Differences of two squares

A polynomial with two terms that is a square minus a square factors with $A^2 - B^2 = (A + B)(A - B)$. Look for squares in both terms, and for a minus sign between them.

::: example ex:fac-difference
(a) $25x^2 - 49 = (5x)^2 - 7^2 = (5x + 7)(5x - 7)$.

(b) $x^4 - 16 = \left(x^2\right)^2 - 4^2 = \left(x^2 + 4\right)\left(x^2 - 4\right) = \left(x^2 + 4\right)(x + 2)(x - 2)$. The factor $x^2 - 4$ is again a difference of two squares.

(c) $(x + 1)^2 - 9 = (x + 1 + 3)(x + 1 - 3) = (x + 4)(x - 2)$. Here $A$ is the bracket $x + 1$.

(d) $(2a - b)^2 - (a + b)^2 = \left((2a - b) + (a + b)\right)\left((2a - b) - (a + b)\right) = 3a(a - 2b)$.

(e) $3x^2 - 12 = 3\left(x^2 - 4\right) = 3(x + 2)(x - 2)$. First take out the common factor 3.
:::

A sum of two squares, such as $x^2 + 4$, does not factor with whole numbers. If $x^2 + 4 = (x + p)(x + q)$, then $p + q = 0$ and $pq = 4$ by @prop:fac-monic. So $q = -p$ and $-p^2 = 4$, and no number has a negative square.

## Sums and differences of two cubes

For two terms that are cubes, the identities of Chapter 4 give
$$ A^3 + B^3 = (A + B)\left(A^2 - AB + B^2\right), \qquad A^3 - B^3 = (A - B)\left(A^2 + AB + B^2\right). $$
A help for memory: the sign in the short bracket is the sign between the cubes, and the middle sign in the long bracket is the opposite one.

::: example ex:fac-cubes
(a) $8x^3 - 27 = (2x)^3 - 3^3 = (2x - 3)\left(4x^2 + 6x + 9\right)$.

(b) $x^3 + 125 = (x + 5)\left(x^2 - 5x + 25\right)$.

(c) $a^6 - b^6$. As a difference of two squares, $a^6 - b^6 = \left(a^3 + b^3\right)\left(a^3 - b^3\right)$. Then each bracket is a sum or a difference of two cubes:
$$ a^6 - b^6 = (a + b)\left(a^2 - ab + b^2\right)(a - b)\left(a^2 + ab + b^2\right). $$
:::

## Factors of whole numbers

The same rules factor large numbers that are close to squares or cubes.

::: example ex:fac-numbers
(a) $899 = 900 - 1 = 30^2 - 1^2 = 31 \cdot 29$.

(b) $1001 = 10^3 + 1^3 = 11 \cdot (100 - 10 + 1) = 11 \cdot 91 = 7 \cdot 11 \cdot 13$.

(c) $2021 = 2025 - 4 = 45^2 - 2^2 = 47 \cdot 43$.

(d) $9991 = 10000 - 9 = 103 \cdot 97$.
:::

These numbers look prime at first sight, but each one is a difference of two squares or a sum of two cubes. This idea is the base of a method of Fermat for finding factors of large numbers (@exr:fac-fermat).

::: check chk:fac-special
1. Which are perfect square trinomials? Factor those that are: $x^2 - 14x + 49$, $9a^2 + 6a + 4$, $16x^2 + 40xy + 25y^2$.
2. Factor $81 - x^2$ and $(x - 2)^2 - 25$.
3. Factor $x^3 - 8$ and $27a^3 + 1$.
4. Write 391 as a difference of two squares, and factor it.
:::
