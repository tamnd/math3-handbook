---
title: "The sum and the product of the roots"
---

Find two numbers whose sum is 10 and whose product is 21. A few tries give the answer: $1 \cdot 9 = 9$, $2 \cdot 8 = 16$, $3 \cdot 7 = 21$. The numbers are 3 and 7. But tries do not always work. Which two numbers have the sum 10 and the product 20? Which have the sum 10 and the product 26?

There is a method that needs no tries. Take half of the sum, $5$, and square it: $25$. Subtract the product: $25 - 21 = 4$. The square root of $4$ is $2$. The numbers are $5 + 2 = 7$ and $5 - 2 = 3$. @fig:vieta-opening shows why the method works. Cut the rectangle with the sides 7 and 3 at the middle of its perimeter, and move the strip. The result is a square of side 5 with a corner of side 2 missing.

::: figure fig:vieta-opening {fig=s15-vieta-opening width=1}
(a) A rectangle with the sides 7 and 3, so with the half perimeter 10 and the area 21. The dashed line cuts off a strip 2 by 3. (b) The strip moves to the top. The figure is a square of side 5 without a corner square of side 2: $25 - 4 = 21$.
:::

Scribes in Babylon solved problems of this kind about 4000 years ago, with the same steps of halving, squaring and taking a root [@oconnor2000z]. In this chapter we connect such problems with quadratic equations. The numbers 3 and 7 are the roots of $x^2 - 10x + 21 = 0$. Their sum $10$ and their product $21$ are visible in the coefficients. This is true for every quadratic equation, and it gives many results without solving the equation.

::: note {for=teachers}
Section 1 proves Vieta's formulas in two ways and the factored form $a(x - r)(x - s)$. Section 2 reverses the formulas: two numbers with a given sum and product are the roots of one equation. Section 3 computes symmetric expressions such as $r^2 + s^2$ from the coefficients. Section 4 reads the signs of the roots from the coefficients and gives quick checks of a solution. Section 5 treats equations with a parameter. The formulas are easy to state, and students like the mental solving of Section 2. The common error is to forget that the formulas need real roots: always compute the discriminant first. In the books of Vietnam this chapter has a large place, with many problems with a parameter. Choose from Section 5 according to the class.
:::

## Goals

After this chapter you can:

1. state and prove Vieta's formulas, and write a quadratic polynomial as $a(x - r)(x - s)$;
2. find two numbers from their sum and their product, and solve simple equations mentally;
3. compute expressions such as $r^2 + s^2$ and $\frac1r + \frac1s$ from the coefficients, without the roots;
4. find the signs of the roots without solving the equation, and check a solution quickly;
5. solve problems where a condition on the roots decides a parameter.

## What you need

From Chapter 4 you need the square of a sum (@thm:sp-square-sum). From Chapter 6 you need the equation with given roots (@prop:zp-given-roots). From Chapter 8 you need the quadratic formula (@thm:qf-formula), the discriminant and the number of roots (@thm:qf-discriminant), the double root (@def:qf-double-root) and the reduced discriminant (@def:qf-reduced). From Chapter 10 you need the largest product of two numbers with a given sum (@prop:mm-square-largest).
