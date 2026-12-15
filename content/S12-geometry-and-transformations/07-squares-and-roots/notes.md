---
title: Notes
---

## History

The scribes of Babylon worked with squares and square roots almost 4000 years ago. They had tables of squares, and to find a square root, they looked in a table of squares and read it backwards [@oconnor2000z]. A clay tablet at Yale University, YBC 7289, shows a square with its two diagonals. Near the centre it has the number $1;24,51,10$ in base 60 [@oconnor2000py]. In our base 10, this is about $1.414213$, and the root of 2 is about $1.414214$. The two numbers agree in the first 5 decimal places.

The Chinese book *Nine Chapters on the Mathematical Art* was written between about 200 BC and 50 AD. Its fourth chapter, "Short Width", has problems that find the side of a square field from its area, and the edge of a cube from its volume. Problems 12 to 18 extract square roots, and the last problems extract cube roots [@oconnor2003nc]. The method finds one digit after the other, much as the squeeze of @sec:sqr-between does.

::: note {for=history}
Did you know? An old Greek story says that the people of the island of Delos asked an oracle how to stop a plague. The answer was to make the cube altar of Apollo twice as big. The workers doubled each edge, and so they made the altar 8 times as big, not twice as big [@heath1921v1, Chapter VII]. To double a cube, you need the edge $\sqrt[3]{2}$, as in @ex:sqr-double-cube.
:::

The Greek geometers wanted to construct the edge $\sqrt[3]{2}$ with a ruler and compasses, and they could not. Menaechmus, who lived in the 300s BC, found a way with new curves: the parabola and the hyperbola. He discovered these curves while he worked on the problem of doubling the cube [@oconnor1999m].

The sign $\sqrt{\phantom{a}}$ appeared in print in the algebra book *Die Coss* of Christoff Rudolff in 1525. Many writers think that it comes from a small letter r, for the Latin word *radix*, "root". The bar over the number under the sign was added later, and René Descartes joined it to the sign in 1637 [@cajori1928, Volume 1].

## Where this leads

Chapter 8 proves that $\sqrt{2}$ is not a fraction. It is the first number in the series that is not a fraction. Chapter 9 uses square roots to find the sides of a right triangle with the theorem of Pythagoras, and Chapter 10 uses them for the distance between two points. Chapters 11 and 12 use squares and cubes in the formulas for the areas and volumes of solids. In S15, square roots come back as surds, with rules to simplify them, and with the formula that solves every quadratic equation.

In the Lean library Mathlib, the square root of a real number is `Real.sqrt`. It gives 0 for a negative number, so that it has a value for every number. The fact $\sqrt{x^2} = |x|$ of @prop:sqr-root-abs is called `Real.sqrt_sq_eq_abs`, and the rule for a product of @thm:sqr-product is called `Real.sqrt_mul` [@mathlib2026].

## Other books

Rusczyk [@rusczyk2011] has a chapter on squares and square roots with many problems, and his problems on estimating roots are a good next step after @sec:sqr-between. Kodaira [@kodaira1992b] teaches square roots in the Japanese grade 9, with the rules for products and quotients. Jacobs [@jacobs1979] has a chapter on square roots for a first course in algebra.
