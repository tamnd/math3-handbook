---
title: Square roots and surds
---

A family wants a square garden with an area of 50 m². How long is each side? The side $s$ must satisfy $s^2 = 50$. Since $7^2 = 49$, the side is a little more than 7 m. A calculator says 7.0710678, but this is not exact either: $7.0710678^2 = 49.99999986\ldots$. The exact side is the square root of 50, written $\sqrt{50}$.

There is a second way to see this side. Draw the square with its corners at four points of a grid of squares of side 1 m, as in @fig:surd-opening. The tilted square in panel (b) is made of 25 small tilted squares, in 5 rows of 5. Each small square is made of four half grid squares, so its area is 2 m². Its side is the diagonal of a grid square, which is $\sqrt{1^2 + 1^2} = \sqrt{2}$ m long. So the side of the garden is 5 small sides: $\sqrt{50} = 5\sqrt{2}$.

::: figure fig:surd-opening {fig=s15-surd-opening width=1}
A square garden of area 50 m² on a grid of 1 m. (a) Its corners are grid points: one side goes 7 m to the right and 1 m up, and $7^2 + 1^2 = 50$. (b) The same area as a tilted square made of 25 small squares of area 2 m², in 5 rows of 5. Each side is 5 diagonals of a grid square, so it is $5\sqrt{2}$ m.
:::

The two answers $\sqrt{50}$ and $5\sqrt{2}$ name the same number. This chapter gives the rules that turn one form into the other. We use them to simplify roots, to add and multiply them, and to remove them from the denominator of a fraction. At the end, we solve the equation $x^2 = c$. It is the first quadratic equation of this book, and Chapters 6 to 8 build on it.

::: note {for=teachers}
Students met $\sqrt{a}$ in S12, Chapter 7, and the proof that $\sqrt{2}$ is not a fraction in S12, Chapter 8. Here we recall both and then prove the rules for products and quotients of roots from one fact: two numbers that are 0 or positive and have the same square are equal (@lem:surd-unique). The chapter insists on the condition $a \ge 0$ in each rule, because the usual errors come from rules used outside their range: $\sqrt{a^2} = a$ for negative $a$ (@pit:surd-sqrt-square), $\sqrt{a} + \sqrt{b} = \sqrt{a + b}$ (@pit:surd-sum) and $\sqrt{9} = \pm 3$ (@pit:surd-plus-minus). The last section prepares Chapters 6 to 8: the equation $x^2 = c$ has two, one or no solutions (@prop:surd-square-equation).
:::

## Goals

After this chapter you can:

1. state what $\sqrt{a}$ means, and use $\sqrt{a^2} = |a|$ and the order of square roots;
2. prove and use the rules $\sqrt{a}\sqrt{b} = \sqrt{ab}$ and $\frac{\sqrt{a}}{\sqrt{b}} = \sqrt{\frac{a}{b}}$ for $a, b \ge 0$;
3. write a surd in simplest form, and add and subtract like surds;
4. rationalize the denominator of a fraction with $\sqrt{b}$ or $p + q\sqrt{r}$ in the denominator;
5. solve the equations $x^2 = c$ and $(x - h)^2 = c$, and tell when they have two, one or no solutions.

## What you need

You need the laws of exponents for whole exponents from Chapter 1, in particular $(ab)^2 = a^2 b^2$ and $\left(\frac{a}{b}\right)^2 = \frac{a^2}{b^2}$. You need square roots and the absolute value $|a|$ (S12, Chapter 7), and the fact that $\sqrt{2}$ is not a fraction (S12, Chapter 8). The theorem of Pythagoras (S12, Chapter 9) appears in some examples. We also use the distributive law to expand a product of two sums.
