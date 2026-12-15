---
title: Notes
---

## History

Euclid wrote the Elements in Alexandria about 300 years before the common era. His fifth postulate says: if a line falling on two lines makes the interior angles on one side less than two right angles, then the two lines, extended without limit, meet on that side [@heath1908]. This is @thm:pll-euclid-fifth. Euclid proves the first 28 propositions of Book I without it. Proposition 16 is the exterior angle inequality, @thm:pll-exterior-inequality, and Propositions 27 and 28 are the tests for parallel lines of @sec:pll-alternate. Proposition 29, the converse @thm:pll-parallel-alternate, is the first place where he uses the postulate. Proposition 32 is the angle sum. Our order of theorems is the order of Euclid.

The postulate is longer and less obvious than the other four, and readers from the start tried to prove it from them. In the fifth century of the common era, Proclus wrote a commentary on Book I. He reports an attempt by Ptolemy, rejects it, and gives a proof of his own [@heath1908]. His proof uses, without saying so, the statement of @exr:pll-proclus, which is the postulate in another form. Many later proofs failed in the same way: each one assumed a statement that is equal in strength to the postulate. The form of Axiom 6 is due to John Playfair, who used it in his edition of Euclid in 1795.

In 1733 the Italian priest Giovanni Girolamo Saccheri published a book called "Euclid freed of every flaw". He studied the quadrilateral of @exr:pll-saccheri. Its two equal angles are right, obtuse or acute. Saccheri proved that the obtuse case is impossible, and he spent many pages on the acute case, hoping for a contradiction. He found none that was real, but he proved many theorems of a new geometry on the way. Adrien-Marie Legendre proved, about 1800, that the angle sum of a triangle is at most $180^\circ$ without the postulate (@exr:pll-legendre). He gave several proofs of the postulate itself in the editions of his school book, and each one had a gap.

The answer came in the 1820s. Carl Friedrich Gauss became convinced that a geometry with the acute case has no contradiction, but he did not publish this. Nikolai Lobachevsky in Kazan published such a geometry in 1829, and János Bolyai in Hungary published it in 1832, as an appendix to a book of his father. In their geometry, through a point not on a line there are many parallels, and the angle sum of every triangle is less than $180^\circ$. Historians are not sure that Gauss meant his survey triangle of the opening as a test of Axiom 6, but the measurement could have been one.

The last step was a proof that the new geometry is free of contradictions if Euclid's geometry is. Eugenio Beltrami gave a model of it in 1868, built inside Euclidean space. So Axiom 6 does not follow from the other axioms. David Hilbert took this into his axioms of geometry in 1899 [@hilbert1902], with the parallel axiom in Playfair's form. The history of the Greek side of the story is in [@heath1921v1].

## Where it goes

The geometry of Lobachevsky and Bolyai is now called hyperbolic geometry. In it, the angle sum of a triangle is $180^\circ$ minus a positive number, and that number is proportional to the area of the triangle. Small triangles have angle sums close to $180^\circ$, so a measurement on a small piece of space cannot tell the two geometries apart. On a sphere, with great circles as lines, the angle sum is more than $180^\circ$, as @rem:pll-sphere shows. In the theory of general relativity, the geometry of space depends on the matter in it, so the question that the story gives to Gauss is a question of physics.

In this book, Axiom 6 stays with us. Chapter 4 uses the angle sum for the larger side opposite the larger angle and for the test of right triangles. Chapter 5 uses @thm:pll-parallel-alternate for every theorem about parallelograms. Chapter 6 needs similar triangles of different sizes, and John Wallis showed in 1663 that their existence is one more form of the parallel postulate. The angle sums of @thm:pll-polygon-sum come back with the inscribed angles of Chapter 8.

## Other books

Kiselev [@kiselev2006] has the same order: the exterior angle inequality before the parallels, then the axiom, then the angle sum and the polygons. Jacobs [@jacobs2003] gives many exercises on parallel lines and angle sums with proofs in two columns. Hadamard [@hadamard2008] proves the theorems of this chapter with care and has many harder exercises, some of them on the sums of angles. Rusczyk [@rusczyk2006] has a chapter of angle problems from competitions, in the style of @exr:pll-star and @exr:pll-bisectors-angle.
