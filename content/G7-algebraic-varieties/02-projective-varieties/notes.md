---
title: Notes
---

## History

In his treatise of 1822 Jean-Victor Poncelet studied the properties of figures that central projection keeps [@poncelet1822]. He used points at infinity and imaginary points as if they were usual points. August Ferdinand Möbius described each point of the plane in 1827 by three weights at the corners of a triangle [@mobius1827]. Only the ratios of the weights matter, so these are homogeneous coordinates, and part (b) of @fig:pvar-five shows them. Julius Plücker used the values of three linear functions as coordinates in his book of 1835, and applied them to the curves of degree $3$ [@plucker1835]. In 1865 he described a line in space by six homogeneous coordinates [@plucker1865].

## Where it goes

Chapter 3 defines maps between projective varieties and shows that the conic $xz = y^2$ is isomorphic to a line. Chapter 6 studies the singular points of plane curves, and cusps are among them. Chapter 7 completes @prop:pvar-line-hypersurface: two plane curves of degrees $d$ and $e$ without a common component meet in $de$ points, counted with multiplicities. Chapter 10 makes a projective variety out of the lines of $\mathbb{P}^3$, and there the three skew lines of @exr:pvar-transversals come back.

G2 Classical Geometry treats the projective plane with pictures and axioms, and its Chapter 8 proves the theorem of @exr:pvar-pappus. The conics of its Chapters 6 and 9 are the first examples of the varieties of this book. T4 Elliptic Curves uses the projective plane for cubic curves, whose point $[0 : 1 : 0]$ at infinity is the zero of the group law.

In Mathlib [@mathlib2026] projective space is `Projectivization`, and forms are `MvPolynomial.IsHomogeneous`. @lem:pvar-radical is `Ideal.IsHomogeneous.radical`. @thm:pvar-nullstellensatz is not in the library in this form.

## Other books

Reid starts with plane conics and the conic through five points, and turns to projective varieties in Section 5 [@reid1988]. Shafarevich treats projective varieties together with their open subsets in Chapter I, Section 4 [@shafarevich2013]. Lecture 1 of [@harris1992] contains the twisted cubic and the theorem of @exr:pvar-rational-normal-curve. Hartshorne's small book [@hartshorne1967] builds the projective plane from axioms and proves the theorem of @exr:pvar-pappus. Fulton treats projective varieties in Chapter 4 and Bézout's theorem for projective plane curves in Chapter 5, and gives several hundred problems [@fulton1969].
