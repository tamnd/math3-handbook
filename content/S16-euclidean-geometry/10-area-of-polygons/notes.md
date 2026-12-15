---
title: Notes
---

## History

Euclid never gave a number to an area. In Book I of the *Elements* two figures are "equal" when they have the same size, and his rules for this equality are close to Axiom 7 (b) and (c) [@heath1908]. Congruent figures are equal, equals added to equals are equal, equals taken from equals are equal. Propositions 35 to 41 of Book I are the theorems of @sec:ara-formulas and @sec:ara-same-base in this language. Parallelograms on the same base and between the same parallels are equal, triangles on the same base and between the same parallels are equal, and a triangle is half of a parallelogram on the same base between the same parallels [@joyce1996c]. Propositions 42 to 45 build a parallelogram equal to a given polygon, and Book II, Proposition 14, makes a square equal to it. This is the step from a polygon to a square that @sec:ara-bolyai does with pieces.

Euclid's proofs of Propositions 35 and 37 use subtraction: from two equal figures he takes away a common part. That is the proof of @thm:ara-parallelogram, where we added a common triangle instead. It shows that the two figures have equal area, but not that one can be cut into pieces that make the other. Hilbert studied the difference with care in his *Foundations of Geometry* [@hilbert1902]. He called figures equidecomposable when they can be cut into congruent pieces, and "equal in content" when one can add congruent pieces to both and make them equidecomposable. In the plane, with our axioms, the two ideas agree, and that is the theorem of Bolyai and Gerwien. Hilbert also proved that the sum of half base times height over the triangles of a cut does not depend on the cut, so that an area function exists.

The question of @sec:ara-bolyai goes back to William Wallace in the early 1800s. Farkas Bolyai, the father of János Bolyai of the notes to Chapter 3, published a proof in 1832, and Paul Gerwien published another in 1833. Hilbert's lecture of 1900 asked the same question in space, as his third problem [@hilbert1902b], and Max Dehn answered it at once [@dehn1901]. Dehn's invariant uses the lengths of the edges of a solid and the angles between its faces. In 1965 Jean-Pierre Sydler proved that two solids with the same volume and the same Dehn invariant are equidecomposable.

Area axioms like ours, with a number for each polygonal region and the rectangle formula as an axiom, come from the school geometry courses of the 1960s in the United States. Kiselev [@kiselev2006] proves the rectangle formula with a squeeze, as in @rem:ara-rectangle-axiom, and the other formulas from it. Jacobs [@jacobs2003] takes the properties of area as postulates, as we do. Hadamard [@hadamard2008] treats area in the same order and adds many problems.

## Where it goes

Chapter 11 asks which lengths a ruler and a compass can draw. Euclid's construction of a square equal to a polygon is one answer: the side of the square is a constructible length. The circle is another matter. No finite cut turns a disc into a square, and in a later volume you meet the proof that $\pi$ is not a constructible number. So no construction with ruler and compass makes a square with the area of a given circle.

Chapter 12 computes areas with coordinates. The formula of @exr:ara-shoelace becomes the area of any polygon from the coordinates of its vertices. In S23 the number $x_1 y_2 - x_2 y_1$ is the determinant of a $2 \times 2$ matrix, and the area of the image of a square under a linear map is the absolute value of the determinant. For regions with curved edges, area needs a limit. The squeeze of @rem:ara-rectangle-axiom, with rectangles inside and outside a region, is the start of the integral in calculus.
