---
title: A plan for factoring
---

Factor $2x^3 - 18x$. A student sees the common factor $2x$ and writes $2x\left(x^2 - 9\right)$. Is this the end? No: the bracket is a difference of two squares, so
$$ 2x^3 - 18x = 2x(x + 3)(x - 3). $$
Now no factor can be split further. A factorization is finished only when each factor is checked again.

::: definition def:fac-complete (Factored completely)
A polynomial with whole number coefficients is **factored completely** when it is written as a product of a whole number and of polynomials with whole number coefficients, with two conditions. The coefficients of each polynomial factor have no common divisor greater than 1. No polynomial factor is a product of two polynomials of lower degree with whole number coefficients.
:::

So $2x\left(x^2 - 9\right)$ is not factored completely, as $x^2 - 9 = (x + 3)(x - 3)$. The product $2x(x + 3)(x - 3)$ is factored completely: a factor of degree 1 cannot be split into factors of lower degree. The number factor 2 is taken out; a factorization of numbers into primes is a different question.

## The plan

The plan in @fig:fac-plan puts the methods of this chapter in order.

1. Take out the greatest common factor of all the terms. If the leading coefficient is negative, take out a negative factor.
2. Count the terms of the bracket. Two terms: try the difference of two squares and the sum or difference of two cubes. Three terms: try a perfect square, then the rule of the sum and the product, or the split of the middle term. Four terms: try grouping.
3. Look at each new factor again, and go back to step 2 for it.
4. Check by expansion.

::: figure fig:fac-plan {fig=s15-fac-plan width=1}
A plan for factoring. Take out the common factor first. Then the number of terms chooses the method: two terms, three terms, or four terms. Each new factor goes back into the plan, and the answer is checked by expansion.
:::

::: example ex:fac-plan
(a) $3x^3 - 3x^2 - 18x = 3x\left(x^2 - x - 6\right) = 3x(x - 3)(x + 2)$. Step 1 takes out $3x$; the bracket has three terms, and the pair $-3$, $2$ has the product $-6$ and the sum $-1$.

(b) $x^4 - 13x^2 + 36$. With $t = x^2$, it is $t^2 - 13t + 36 = (t - 4)(t - 9)$. So $x^4 - 13x^2 + 36 = \left(x^2 - 4\right)\left(x^2 - 9\right) = (x - 2)(x + 2)(x - 3)(x + 3)$.

(c) $x^3 - x^2 - 4x + 4 = x^2(x - 1) - 4(x - 1) = (x - 1)\left(x^2 - 4\right) = (x - 1)(x - 2)(x + 2)$. Grouping gives a difference of two squares, and step 3 finds it.

(d) $-4a^2 + 24ab - 36b^2 = -4\left(a^2 - 6ab + 9b^2\right) = -4(a - 3b)^2$.

(e) $x^6 - 64$. As a difference of two squares, $\left(x^3 - 8\right)\left(x^3 + 8\right)$, and then two cubes:
$$ x^6 - 64 = (x - 2)\left(x^2 + 2x + 4\right)(x + 2)\left(x^2 - 2x + 4\right). $$
:::

In (e) we started with squares. We could also start with cubes: $x^6 - 64 = \left(x^2\right)^3 - 4^3 = \left(x^2 - 4\right)\left(x^4 + 4x^2 + 16\right)$. This product is correct, but not complete: the second bracket splits as $\left(x^2 + 2x + 4\right)\left(x^2 - 2x + 4\right)$, which is hard to see. So when both rules apply, use the difference of two squares first.

::: pitfall pit:fac-not-complete
An answer such as $\left(x^2 - 1\right)\left(x^2 + 4\right)$ for $x^4 + 3x^2 - 4$ is a correct product, but it is not complete: $x^2 - 1 = (x - 1)(x + 1)$. Look at every factor again before you stop.
:::

## Trinomials that do not factor

How do we know that a trinomial does not factor? A failed search is not a proof, unless the search covers all cases. For whole numbers, the cases are finite.

::: proposition prop:fac-no-integer-factors
There are no whole numbers $p$ and $q$ with $x^2 + x + 1 = (x + p)(x + q)$ for all $x$.
:::

::: proof
Let us assume that such whole numbers $p$ and $q$ exist. By @prop:fac-monic, $p + q = 1$ and $pq = 1$. The only whole numbers with the product 1 are $p = q = 1$ and $p = q = -1$. Their sums are $2$ and $-2$, and neither is 1. This contradicts $p + q = 1$, so $p$ and $q$ do not exist.
:::

@fig:fac-fail shows the same fact with tiles. There is only one strip $x$, so it can lie along only one side of the square.

::: figure fig:fac-fail {fig=s15-fac-fail width=0.9}
Two tries to lay out the tiles of $x^2 + x + 1$ as a rectangle. (a) The square and the strip form a rectangle $x$ by $x + 1$, and the unit square is left over. (b) With the unit square in the corner, a second strip is missing (dashed): these would be the tiles of $(x + 1)^2 = x^2 + 2x + 1$.
:::

By @prop:fac-split-converse the same holds for any factorization $(px + q)(rx + s)$ with whole numbers: the search over the pairs with the product $ac$ is finite. In fact $x^2 + x + 1$ has no factor $x - r$ with any number $r$, not even a fraction or a surd. Such a factor would make the value 0 at $x = r$. But expansion gives $x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4}$, and a square is never negative, so the value is always at least $\frac{3}{4}$. Chapter 7 shows how to find such a form, and Chapter 8 gives a test for all trinomials.

What counts as factored depends on the numbers we allow. With whole numbers, $x^2 - 2$ does not factor: the pairs with the product $-2$ are $1, -2$ and $-1, 2$, with the sums $-1$ and $1$, not 0. With surds it does: $x^2 - 2 = \left(x + \sqrt{2}\right)\left(x - \sqrt{2}\right)$. In this chapter "factor" means "factor with whole numbers", unless we say otherwise.

## Using factoring

A product is easier to read than a sum. Here are three uses that come back in later chapters.

::: example ex:fac-uses
(a) Fractions. For $x \ne 3$ and $x \ne -3$,
$$ \frac{x^2 - 5x + 6}{x^2 - 9} = \frac{(x - 2)(x - 3)}{(x + 3)(x - 3)} = \frac{x - 2}{x + 3}. $$
We may cancel $x - 3$ only where it is not 0.

(b) Values. $x^2 + 5x + 6 = (x + 2)(x + 3)$ is 0 at $x = -2$ and at $x = -3$. Chapter 6 shows that there are no other such $x$.

(c) Signs. $x^2 - 4 = (x + 2)(x - 2)$ is negative exactly when the two factors have opposite signs, that is, when $-2 < x < 2$.
:::

::: check chk:fac-strategy
1. Factor completely: $5x^3 - 20x$, $2x^3 + 4x^2 - 30x$ and $x^4 - 1$.
2. Factor completely: $x^3 + 2x^2 - 9x - 18$.
3. A student factors $x^4 - 16$ as $\left(x^2 - 4\right)\left(x^2 + 4\right)$. Is the answer complete?
4. Prove that $x^2 + 5$ does not factor as $(x + p)(x + q)$ with whole numbers $p$ and $q$.
:::
