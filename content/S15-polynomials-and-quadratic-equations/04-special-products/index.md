---
title: "Special products: $(a + b)^2$ and $(a + b)(a - b)$"
---

Can you compute $51^2$ and $49 \cdot 51$ in your head, in a few seconds? Here is a way. Think of 51 as $50 + 1$. A square of side $50 + 1$ is made of a square of side 50, a square of side 1, and two strips of 50 by 1 (@fig:sp-opening). So
$$ 51^2 = 2500 + 50 + 50 + 1 = 2601. $$
For $49 \cdot 51$, think of $(50 - 1)(50 + 1)$. In this chapter we prove that this product is $50^2 - 1^2 = 2499$.

::: figure fig:sp-opening {fig=s15-sp-opening width=0.55}
A square of side $51 = 50 + 1$. It splits into a square of $50 \cdot 50 = 2500$, two strips of $50 \cdot 1 = 50$, and a small square of $1 \cdot 1 = 1$. So $51^2 = 2601$.
:::

These tricks are not tricks: they are rules for the product of two polynomials of a special form. The rules are short, they hold for all numbers, and they come back on almost every page of the rest of this book. In Chapter 5 we read them from right to left to factor polynomials, in Chapter 7 the square of a sum is the base of completing the square, and in Chapter 10 the fact that a square is never negative finds largest and smallest values.

::: note {for=teachers}
The five identities of the chapter are the squares $(a \pm b)^2$, the difference of two squares, the cubes $(a \pm b)^3$ and the sum and difference of two cubes. Each one has a proof by expansion and a picture of areas or volumes; the pictures need positive lengths, and the algebra does not, so we give both. The usual error of the whole volume is $(a + b)^2 = a^2 + b^2$ (@pit:sp-square-sum). Ask students to test it at $a = b = 1$, and to draw the square. Section 4 gives the first inequality of the book, $a^2 + b^2 \ge 2ab$, with its case of equality; Chapter 10 uses it for problems of maximum. Students who know the identities by heart but cannot use them with $a = 3x$ or $b = -\frac{1}{2}$ need the worked examples with a substitution.
:::

## Goals

After this chapter you can:

1. expand $(a + b)^2$, $(a - b)^2$ and $(a + b)(a - b)$ at once, and prove these rules by algebra and with a picture;
2. use the rules with any expressions in the place of $a$ and $b$, such as $3x$, $-y^2$ or $\sqrt{2}$;
3. expand $(a + b)^3$ and $(a - b)^3$, and write $a^3 + b^3$ and $a^3 - b^3$ as products;
4. compute products and squares of numbers in your head with the rules;
5. prove an identity, and prove that $a^2 + b^2 \ge 2ab$, with equality exactly when $a = b$.

## What you need

You need the product of polynomials from Chapter 3: multiply each term of one polynomial by each term of the other, and collect like terms. You also need the [[laws-of-exponents|laws of exponents]] of Chapter 1, the rules for surds of Chapter 2, and the area of a rectangle and the volume of a box.
