---
title: "The quadratic formula and the discriminant"
---

Solve the equation
$$ 2x^2 + 3x - 1 = 0. $$
Chapter 5 tells us that it does not factor with whole numbers: the pairs with the product $ac = -2$ are $1, -2$ and $-1, 2$, with the sums $-1$ and $1$, and neither sum is 3. Chapter 7 still solves it. Divide by 2, complete the square, and take square roots:
$$ \left(x + \frac{3}{4}\right)^2 = \frac{17}{16}, \quad\text{so}\quad x = \frac{-3 \pm \sqrt{17}}{4}. $$
The graph of $y = 2x^2 + 3x - 1$ crosses the $x$-axis at these two numbers, near 0.28 and $-1.78$ (@fig:qf-opening).

::: figure fig:qf-opening {fig=s15-qf-opening width=0.75}
The graph of $y = 2x^2 + 3x - 1$. It crosses the $x$-axis at $x = \frac{-3 + \sqrt{17}}{4} \approx 0.28$ and at $x = \frac{-3 - \sqrt{17}}{4} \approx -1.78$. Neither root is a fraction.
:::

Each new equation needs the same steps again: divide, move, add the corner, take roots. In this chapter we take these steps once, with letters $a$, $b$ and $c$ in the place of the numbers. The result is a formula that gives the roots of every quadratic equation from its three coefficients. Inside the formula sits the number $b^2 - 4ac$. Its sign tells, before any other work, whether there are two roots, one root or none.

::: note {for=teachers}
Section 1 derives the formula from @prop:cs-equivalent of Chapter 7, with care for the sign of $a$ under the root. Section 2 names the discriminant and proves the theorem on the number of roots. Section 3 gives the reduced discriminant for an even middle coefficient; it is the usual form in the school books of Vietnam. Section 4 compares the methods, and proves that the roots of an equation with integer coefficients are rational exactly when the discriminant is a perfect square, which is the test for factoring promised in Chapter 5. Section 5 solves equations that become quadratic after a substitution, and shows how squaring and clearing fractions can add false roots. Let students derive the formula once by themselves, with a worksheet of the steps. Typical errors are the sign of $b$, the product $4ac$ with a negative $c$, and the fraction bar under only a part of the numerator.
:::

## Goals

After this chapter you can:

1. derive the quadratic formula by completing the square, and use it to solve any quadratic equation;
2. compute the discriminant, and say from its sign how many roots an equation has, without solving;
3. use the reduced discriminant when the coefficient of $x$ is even;
4. choose a fast method for a given equation, and tell from the discriminant whether the roots are rational;
5. solve biquadratic equations and other equations that become quadratic, and check for false roots.

## What you need

From Chapter 7 you need completing the square and the equivalence of $ax^2 + bx + c = 0$ with $\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$ (@prop:cs-equivalent). From Chapter 2 you need the rules for square roots and the simplest form of a surd. From Chapter 6 you need the zero-product property and the steps that lose or add roots.
