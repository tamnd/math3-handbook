---
title: Notes
---

## History

The theorem is much older than Pythagoras. Scribes in Babylon used it between 1900 BC and 1600 BC. The tablet YBC 7289 shows a square with its diagonal and a value of $\sqrt{2}$. The tablet Plimpton 322 has a table of numbers that come from Pythagorean triples, such as 119, 120 and 169 [@oconnor2000py]. The scribes give no proof.

In China, the *Nine Chapters on the Mathematical Art* has a full chapter on right triangles. The Chinese name of the theorem is *gougu*, from the names of the short leg (*gou*) and the long leg (*gu*). The chapter has problems such as the broken bamboo of @exr:pyth-bamboo. In the year 263, Liu Hui explained the rule by cutting squares and moving the pieces [@shen1999].

Pythagoras lived on the Greek island of Samos and in the south of Italy in the 500s BC. None of his writings survive, and later writers say that he proved the theorem. They also give him the rule for odd numbers of @prop:pyth-odd, and they give Plato a rule for even numbers like the one in @exr:pyth-even-rule [@heath1921v1]. The oldest proof that we still have is in the *Elements* of Euclid, about 300 BC. Proposition 47 of Book I is the theorem, and Proposition 48 is the converse [@joyce1996c; @heath1908]. Euclid's proof also uses squares on the three sides, but it cuts the square on the hypotenuse into two rectangles.

::: note {for=history}
Did you know? There are hundreds of different proofs of the theorem. The proof with the trapezoid in @exr:pyth-trapezoid is half of the picture in @fig:pyth-proof.
:::

## Where this leads

Chapter 10 uses the theorem to find the distance between two points in the coordinate plane, and the diagonal of a box. Chapter 12 uses it to find the slant height of a cone and the volume of a sphere. In S14, the distance from a point to a line is the length of the perpendicular, because the perpendicular is the shortest way (@prop:pyth-shortest). In S15, the spiral of @fig:pyth-spiral draws each root $\sqrt{n}$ as a length, and the rules for surds make the answers of this chapter simpler. A later book on trigonometry writes the theorem as $\sin^2 x + \cos^2 x = 1$, and a book on vectors writes it with the dot product. The question of whole numbers with $a^n + b^n = c^n$ for $n \ge 3$ is Fermat's Last Theorem, which was proved only in 1995.

In the Lean library Mathlib, the theorem `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two` is about a triangle with two sides at a corner. It says that the square of the third side is the sum of their squares exactly when the angle at the corner is a right angle. It is @thm:pyth-theorem and @thm:pyth-converse together. The predicate `PythagoreanTriple` describes the triples of @def:pyth-triple, and Mathlib proves a formula that gives all of them [@mathlib2026].

## Other books

Kodaira [@kodaira1992b] proves the theorem in the Japanese grade 9 with squares and areas, and then uses it in plane figures and in solids. Kiselev [@kiselev2006] proves it with similar triangles, a method of a later chapter. Jacobs [@jacobs2003] has a chapter on the theorem with many problems.
