---
title: Notes
---

## History

Methods for systems of linear equations are old. In Europe, the first published results on determinants are in the *Treatise of Algebra* of Colin Maclaurin, published in 1748, two years after his death [@oconnor1996]. The book proves a rule for systems of two and of three linear equations [@oconnor1996]. Gabriel Cramer gave the general rule for any number of equations in 1750, without a proof [@oconnor1996]. Today this rule is called Cramer's rule.

For two equations, Cramer's rule is a formula for the solution of $px + qy = r$, $sx + ty = u$. Its first coordinate is $x = \frac{rt - qu}{pt - qs}$ when $pt - qs \neq 0$. In @exr:sub-formula you prove this formula by substitution. The number $pt - qs$ plays the role of $p + qm$ in @thm:sub-cases: when it is 0, the system has no solution or infinitely many.

::: note {for=history}
Did you know? In Japan, Seki Takakazu wrote a book in 1683 that solves systems with tables of numbers, as the Chinese *Nine Chapters* did [@oconnor1996]. The first determinant in Europe appeared ten years later, in a letter of Leibniz from 1693 [@oconnor1996].
:::

## Where this leads

Chapter 8 solves systems by elimination, which adds or subtracts whole equations. Substitution is easier when one equation already gives one unknown, and elimination is often easier when no coefficient is 1. Chapter 10 uses substitution to find where two plans cost the same. In S15, Chapter 12, substitution of a line into the equation of a parabola gives a quadratic equation, and the system can then have two solutions. In A1, Cramer's rule returns with determinants, for systems of any size.

## Other books

Gelfand, Glagoleva and Kirillov [@gelfand1990] solve systems by substitution and show why it can fail to give one solution. Rusczyk [@rusczyk2007] solves many story problems by substitution, including ages and digits. Wu [@wu2020] proves that substitution keeps the solutions of a system, as in @thm:sub-works. The Japanese grade 8 book [@kodaira1992c] teaches substitution next to elimination, and compares the two methods.
