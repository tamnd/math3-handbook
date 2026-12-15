---
title: When is a product zero? Solving by factoring
---

A rectangle has an area of 24 square metres, and one side is 2 m longer than the other. How long are the sides? If the shorter side is $x$ metres, the longer side is $x + 2$ metres, and the area gives the equation
$$ x(x + 2) = 24. $$
You can find one answer by trying whole numbers: $4 \times 6 = 24$, so $x = 4$ works (@fig:zp-opening). But a trial gives no reason to stop. Is there a second rectangle with the same property, perhaps with sides that are not whole numbers? And what do we do when the area is 30 square metres, where no pair of whole numbers works?

::: figure fig:zp-opening {fig=s15-zp-opening width=1}
A rectangle with the area 24 square metres whose length is 2 m more than its width. (a) The sides are $x$ and $x + 2$. (b) For $x = 4$ the rectangle holds $4 \times 6 = 24$ squares of 1 square metre.
:::

The equation $x(x + 2) = 24$ is not linear: when we expand the left side, we get $x^2 + 2x$, with the square of the unknown. The methods of S11 do not solve it. This chapter gives a method that does, and that also proves that we have found every solution. The method rests on one fact about the number 0: a product of two numbers is 0 only when one of the numbers is 0. With it, and with the factoring of Chapter 5, we write
$$ x^2 + 2x - 24 = (x - 4)(x + 6) = 0, $$
and we read off the solutions $x = 4$ and $x = -6$. Only the first one can be a length, so the sides are 4 m and 6 m, and there is no other rectangle.

## Goals

After this chapter you can:

1. state and prove the zero-product property, for two factors and for more;
2. recognise a quadratic equation, and write it in the standard form $ax^2 + bx + c = 0$;
3. solve a quadratic equation by factoring, and check the roots;
4. prove that a quadratic equation has at most two roots;
5. avoid the steps that lose roots (division by an unknown) or add roots (squaring both sides);
6. turn a problem about areas, numbers or motion into a quadratic equation, and keep only the roots that answer the problem;
7. solve equations of higher degree that factor, and write an equation with given roots.

## What you need

You need to factor quadratic polynomials as in Chapter 5: common factors, trinomials such as $x^2 - x - 6 = (x - 3)(x + 2)$, and the special products of Chapter 4, such as $x^2 - 16 = (x - 4)(x + 4)$. You need the words of S11, Chapter 5 about equations: an equation, its solutions, its solution set, and the steps that give equivalent equations. S11, Chapter 12 showed that some steps can change the set of solutions (@sec:steps-that-change-solutions); Section 3 of this chapter meets such steps again. In Section 3 you need the square root of Chapter 2. The graphs in this chapter are graphs of functions as in S14, Chapter 1: the points $(x, y)$ with $y$ computed from $x$.

::: note {for=teachers}
The chapter is about one theorem, the zero-product property, and about its correct use. The proof in Section 1 uses only the reciprocal of a number other than 0, and students should be able to repeat it. Section 2 defines the quadratic equation and the roots, and proves that a quadratic equation has at most two roots by a short computation that does not need the quadratic formula. Section 3 is the place for the usual difficulty of the volume: the division by an unknown that can be zero. From $x^2 = 3x$, many students divide by $x$ and lose the root 0 (@pit:zp-divide). A second error is to treat $(x - 2)(x + 3) = 6$ as if the right side were 0 (@pit:zp-not-zero). Ask the students to move every term to one side before they factor, and to check each root in the first equation. Section 4 is about modelling, and Section 5 about equations of degree three and four that factor. Equations that do not factor over the integers wait for Chapters 7 and 8.
:::
