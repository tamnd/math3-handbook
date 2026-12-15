---
title: The square of a sum
---

In Chapter 3 we multiplied [[polynomial|polynomials]] with a grid. Some products come so often that we want their result at once, without a grid. The first of them is the square of a sum, $(a + b)^2 = (a + b)(a + b)$.

::: definition def:sp-special-product (Special product)
A **special product** is an identity that gives the expansion of a product of a fixed form, for all values of its letters. We learn it by heart, and we use it with any numbers or expressions in the place of the letters.
:::

An identity is an equality that holds for every value of its letters, such as $2(a + b) = 2a + 2b$. The equality $a + 1 = 5$ is not an identity: it holds only for $a = 4$.

## Squares of a sum and of a difference

::: theorem thm:sp-square-sum (Square of a sum and of a difference)
For all numbers $a$ and $b$,
$$ (a + b)^2 = a^2 + 2ab + b^2, \qquad (a - b)^2 = a^2 - 2ab + b^2. $$
:::

The first formula is the **square of a sum**: the square of the first, plus twice the product, plus the square of the second. The second formula is the square of a difference. It differs only in the sign of the middle term.

::: proof
We expand with the distributive law, as in Chapter 3.

| Step | Reason |
| --- | --- |
| $(a + b)^2 = (a + b)(a + b)$ | definition of the square |
| $= a \cdot a + a \cdot b + b \cdot a + b \cdot b$ | each term times each term |
| $= a^2 + ab + ab + b^2$ | $b \cdot a = a \cdot b$ |
| $= a^2 + 2ab + b^2$ | collect like terms |

For the difference, put $-b$ in the place of $b$ in the first formula. Since $(-b)^2 = b^2$ and $2a(-b) = -2ab$,
$$ (a - b)^2 = \left(a + (-b)\right)^2 = a^2 + 2a(-b) + (-b)^2 = a^2 - 2ab + b^2. $$
:::

The proof of the second formula shows a method that we use again and again: a formula with letters holds for all numbers, so we may put any number, or any expression, in the place of a letter.

@fig:sp-square-sum shows the first formula for positive $a$ and $b$. A square of side $a + b$ splits into a square $a^2$, a square $b^2$ and two rectangles $ab$.

::: figure fig:sp-square-sum {fig=s15-sp-square-sum width=0.5}
A square of side $a + b$. It splits into a square of area $a^2$, a square of area $b^2$, and two rectangles of area $ab$ (shaded). So $(a + b)^2 = a^2 + 2ab + b^2$.
:::

@fig:sp-square-diff shows the second formula for $a > b > 0$. From the square $a^2$ we cut two strips $a$ by $b$. The strips overlap in a small square $b^2$, so we cut it twice, and we must give it back once.

::: figure fig:sp-square-diff {fig=s15-sp-square-diff width=0.5}
The square of side $a - b$ (shaded) in the corner of a square of side $a$. Remove a strip $a$ by $b$ on the right and a strip $a$ by $b$ at the top. The two strips overlap in the small square $b^2$ in the corner, so $(a - b)^2 = a^2 - 2ab + b^2$.
:::

## Using the formulas

To use a formula, first decide what plays the part of $a$ and what plays the part of $b$. Then write each part of the formula with brackets.

::: example ex:sp-square-sum
(a) $(x + 5)^2 = x^2 + 2 \cdot x \cdot 5 + 5^2 = x^2 + 10x + 25$.

(b) $(2x + 3)^2 = (2x)^2 + 2 \cdot 2x \cdot 3 + 3^2 = 4x^2 + 12x + 9$.

(c) $(3x - 2y)^2 = (3x)^2 - 2 \cdot 3x \cdot 2y + (2y)^2 = 9x^2 - 12xy + 4y^2$.

(d) $\left(x - \frac{1}{2}\right)^2 = x^2 - x + \frac{1}{4}$.

(e) $\left(x^2 + 1\right)^2 = x^4 + 2x^2 + 1$.

(f) $\left(1 + \sqrt{2}\right)^2 = 1 + 2\sqrt{2} + 2 = 3 + 2\sqrt{2}$.
:::

::: example ex:sp-square-numbers
The formulas square numbers near a round number.

(a) $102^2 = (100 + 2)^2 = 10000 + 400 + 4 = 10404$.

(b) $99^2 = (100 - 1)^2 = 10000 - 200 + 1 = 9801$.

(c) $4.1^2 = (4 + 0.1)^2 = 16 + 0.8 + 0.01 = 16.81$.

(d) For a number that ends in 5, write it as $10n + 5$. Then $(10n + 5)^2 = 100n^2 + 100n + 25 = 100n(n + 1) + 25$. So $35^2$ is $3 \cdot 4 = 12$ hundreds and 25, that is 1225, and $85^2 = 7225$.
:::

::: pitfall pit:sp-square-sum
The most common error in this book is $(a + b)^2 = a^2 + b^2$. It forgets the middle term $2ab$. A test with numbers shows the error at once: $(1 + 1)^2 = 4$, but $1^2 + 1^2 = 2$. In @fig:sp-square-sum, the two shaded rectangles are missing. The same error appears in the forms $(x + 3)^2 = x^2 + 9$ and $(x - 3)^2 = x^2 - 9$. The correct forms are $x^2 + 6x + 9$ and $x^2 - 6x + 9$.
:::

The square of a difference does not depend on the order: $(b - a)^2 = (a - b)^2$, since $b - a = -(a - b)$, and a number and its opposite have the same square. Also $(-a - b)^2 = (a + b)^2$. So $(5 - x)^2 = (x - 5)^2 = x^2 - 10x + 25$.

## Reading the formula backward

A polynomial of the form $a^2 + 2ab + b^2$ is a square. Then we can write it as $(a + b)^2$. Such a polynomial is a perfect square.

::: example ex:sp-perfect-square
(a) $x^2 + 6x + 9 = x^2 + 2 \cdot x \cdot 3 + 3^2 = (x + 3)^2$.

(b) $4x^2 - 20x + 25 = (2x)^2 - 2 \cdot 2x \cdot 5 + 5^2 = (2x - 5)^2$.

(c) $x^2 + 6x + 10$ is not a perfect square, but it is a square plus 1: $x^2 + 6x + 10 = (x + 3)^2 + 1$. So its value is never less than 1.
:::

Part (c) is a first look at completing the square, the method of Chapter 7. To test whether $x^2 + px + q$ is a perfect square, compare $q$ with $\left(\frac{p}{2}\right)^2$. For $x^2 + 6x + 9$, half of 6 is 3, and $3^2 = 9$.

## Consecutive squares

The formula explains a pattern of the squares. The differences of consecutive squares are the odd numbers:
$$ 1 - 0 = 1, \quad 4 - 1 = 3, \quad 9 - 4 = 5, \quad 16 - 9 = 7, \quad \ldots $$
Indeed $(n + 1)^2 - n^2 = n^2 + 2n + 1 - n^2 = 2n + 1$. @fig:sp-odd-numbers shows the same as a picture: to go from a square of side $n$ to a square of side $n + 1$, we add an L-shaped row of $n + n + 1 = 2n + 1$ small squares. So the sum of the first $n$ odd numbers is a square: $1 + 3 + 5 + \cdots + (2n - 1) = n^2$.

::: figure fig:sp-odd-numbers {fig=s15-sp-odd-numbers width=0.45}
A square of 5 by 5 dots, cut into L-shaped layers of 1, 3, 5, 7 and 9 dots. Each layer turns a square of side $n$ into a square of side $n + 1$, and it has $2n + 1$ dots. So $1 + 3 + 5 + 7 + 9 = 25 = 5^2$.
:::

::: check chk:sp-square-sum
1. Expand $(x + 4)^2$, $(3x - 1)^2$ and $\left(2a + \frac{1}{2}b\right)^2$.
2. Compute $201^2$ and $98^2$ in your head.
3. Is $x^2 - 8x + 16$ a perfect square? Is $x^2 - 8x - 16$?
4. A student writes $(x - 7)^2 = x^2 - 49$. Find the error with $x = 0$.
:::
