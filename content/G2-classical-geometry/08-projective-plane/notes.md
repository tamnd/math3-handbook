---
title: Notes
---

## History

Painters of the Italian Renaissance learned to draw a floor so that its parallel edges meet on the horizon. Girard Desargues, an architect in Lyon and Paris, turned this practice into geometry. In 1639 he treated parallel lines as lines that meet at a point at infinity, and he studied conics as images of a circle under central projection. His theorem on two triangles appeared in 1648 in a book on perspective by Abraham Bosse. The writings of Desargues were nearly lost, and Field and Gray give them in English with a commentary [@field1987]. Pappus of Alexandria proved the theorem of @thm:rpp-pappus in his Collection, about the year 320, as a lemma in the real plane [@heath1921].

Gino Fano wrote axioms for projective geometry in 1892 and tested them with models, among them the plane of seven points of @fig:rpp-fano [@fano1892]. David Hilbert showed in 1899 that Desargues's theorem lets one build coordinates from the plane, and that the coordinates commute exactly when Pappus's theorem holds [@hilbert1902]. Forest Ray Moulton gave his plane in 1902 [@moulton1902], and Gerhard Hessenberg proved in 1905 that Pappus's theorem implies Desargues's theorem [@hessenberg1905]. In the same year Joseph Wedderburn proved that a finite division ring is a field [@wedderburn1905]. William Rowan Hamilton had found the quaternions in 1844 [@hamilton1844], and August Ferdinand Möbius described his band in 1865 [@mobius1865].

## Where it goes

Chapter 9 studies the maps of $\mathbf{P}^2(F)$ that send lines to lines, and the cross ratio that they keep. It extends the package examples/G2/projective with these maps and with Pascal's theorem for conics. Chapter 7 meets $\mathbb{RP}^2$ again as the sphere with antipodal points glued, and gives it a distance, the elliptic plane. Chapter 12 builds the Klein model of the hyperbolic plane inside a conic of $\mathbb{RP}^2$, with chords as lines and a distance from the cross ratio of Chapter 9. The finite planes lead to designs and codes, and the incidence matrix of @exr:rpp-incidence-matrix is the start of that theory.

## Other books

Hartshorne reads Euclid with Hilbert's axioms, and he builds a field of coordinates from the segments of a Hilbert plane [@hartshorne2000]. This is a cousin of the coordinates of @rem:rpp-coordinatization. Stillwell builds the projective plane from perspective and proves Pappus and Desargues by coordinates and by space in Chapters 5 and 6 [@stillwell2005]. Coxeter and Greitzer give the classical theorems of the real plane with many figures, in Chapter 3 [@coxeter1967].

Mathlib has projective spaces as `Projectivization`, with points built by `Projectivization.mk` and the test `Projectivization.mk_eq_mk_iff` for two vectors that give the same point. Its subspaces are `Projectivization.Subspace`. In dimension $3$ the cross product gives the join, as `Projectivization.cross`, and the test of @thm:rpp-join-meet is `Projectivization.mk_eq_mk_iff_crossProduct_eq_zero`. The count of points over a finite field is `Projectivization.card`. Mathlib has no statement of the theorems of Desargues and Pappus [@mathlib2026].
