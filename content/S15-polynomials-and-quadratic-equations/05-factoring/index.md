---
title: "Factoring: multiplication undone"
---

Take one square tile of side $x$, five strips of $x$ by 1, and six unit squares. Their total area is $x^2 + 5x + 6$. Can you put all twelve tiles together into one rectangle, with no gaps and no overlaps? What are the sides of the rectangle?

::: figure fig:fac-opening {fig=s15-fac-opening width=0.9}
(a) The tiles of $x^2 + 5x + 6$: one square $x^2$, five strips $x$ and six unit squares. (b) The same tiles in one rectangle. Its sides are $x + 2$ and $x + 3$, so $x^2 + 5x + 6 = (x + 2)(x + 3)$.
:::

After a few tries, the tiles fit (@fig:fac-opening). The square goes in a corner, three strips go along one side and two strips along the other, and the six unit squares fill the corner that is left. The rectangle has the sides $x + 2$ and $x + 3$. So
$$ x^2 + 5x + 6 = (x + 2)(x + 3). $$
In Chapter 3 we went from the right side to the left side: we multiplied. Now we go back, from a polynomial to a product. This is *factoring*. It is harder than multiplying, in the same way that $391 = 17 \cdot 23$ is harder to find than to check.

Why do we want products? A product tells more than a sum. From $(x + 2)(x + 3)$ we see at once that the value is 0 at $x = -2$ and at $x = -3$, and Chapter 6 uses this to solve equations. A product is also easier to simplify in a fraction, and it shows the sides of a rectangle with a given area.

::: note {for=teachers}
The chapter turns the identities of Chapters 3 and 4 around. Section 1 takes out common factors and groups terms. Section 2 factors $x^2 + bx + c$ with the rule "product $c$, sum $b$", and proves it. Section 3 extends the rule to $ax^2 + bx + c$ by splitting the middle term, with a proof that the method finds a factorization with integers whenever one exists. Section 4 reads the special products backward, and Section 5 puts all methods into one plan. The tiles are worth a lesson: a student who has built $x^2 + 5x + 6$ as a rectangle knows why the sum and the product matter. Factoring is a search, so allow time for trial and error, and insist on a check by expansion after each answer. Over the integers $x^2 + x + 1$ does not factor; Chapter 8 gives a test for all trinomials.
:::

## Goals

After this chapter you can:

1. take out the greatest common factor of the terms of a polynomial, and factor by grouping;
2. factor $x^2 + bx + c$ by finding two numbers with the sum $b$ and the product $c$, and prove why this works;
3. factor $ax^2 + bx + c$ by splitting the middle term;
4. recognise a difference of two squares, a perfect square trinomial and a sum or difference of two cubes, and factor them;
5. follow a plan to factor a polynomial completely, and prove that some trinomials do not factor with integers.

## What you need

You need the product of polynomials from Chapter 3 and the special products of Chapter 4: $(a \pm b)^2 = a^2 \pm 2ab + b^2$, $(a + b)(a - b) = a^2 - b^2$ and $a^3 \pm b^3 = (a \pm b)\left(a^2 \mp ab + b^2\right)$. From earlier years you need the distributive law, the factors of a whole number and the greatest common divisor of two whole numbers.
