---
title: Notes
---

## History

Moulton published his plane in 1902 [@moulton1902]. The title of his paper speaks of a simple geometry that is not Desarguesian. In his paper the lines of positive slope bend. The reflection $(x, y) \mapsto (-x, y)$ turns his planes into the planes $M_c$ of @exr:plax-moulton-factor. Hall gave free planes in 1943, in a long paper that also introduces coordinates for each projective plane [@hall1943]. He showed that a free plane contains no confined configuration, which is @thm:plax-free for a set $X$ that contains none.

De Bruijn and Erdős published their theorem in 1948 as a statement on subsets of a finite set [@debruijnerdos1948]. A corollary is about points of the real projective plane, and the paper also proves it in another way, from a theorem of Gallai. A footnote in the paper says that Szekeres proved the theorem too. The proof with two sums of fractions is ascribed to Motzkin or Conway [@aigner2018, Chapter 11]. Section 1.3 has this proof, and @exr:plax-fisher gives another one with a matrix.

Baer studied in 1946 the collineations that have a fixed point on each line, and those of order two among them [@baer1946b]. The name of Baer subplanes comes from this paper. Bruck proved the bound of @thm:plax-bruck in a paper on difference sets [@bruck1955, Lemma 3.1]. A difference set modulo $n^2 + n + 1$ is what we used in @ex:plax-small-decks and in @ex:plax-order-four.

## Where it goes

Chapter 2 proves that a plane has the central collineations that one can hope for if and only if it is Desarguesian, and it builds coordinates from them. Chapter 5 uses the counts of this chapter for the theorem of Bruck and Ryser. Chapter 6 builds planes of order $9$ that are not Desarguesian. Chapter 8 extends @prop:plax-graph to generalized polygons, and there is a free completion for them too.

In Mathlib [@mathlib2026] the file `Mathlib/Combinatorics/Configuration.lean` treats points and lines as two types `P` and `L` with a relation `p ∈ l`. The class `Configuration.Nondegenerate` says that two points lie on at most one common line, and that each line misses a point and each point misses a line. The class `Configuration.HasLines` adds a line through any two points, and `Configuration.HasPoints` adds a common point of any two lines. A `Configuration.ProjectivePlane` has both, and in place of P3 it has three points and three lines in a special position. The theorem `Configuration.HasLines.card_le` is the inequality of @thm:plax-de-bruijn-erdos, and `Configuration.ProjectivePlane.card_points` is the count $n^2 + n + 1$. Mathlib has no free completion, no subplanes and no central collineations.

## Other books

Hughes and Piper [@hughespiper1973] is the standard course on projective planes. It treats free planes, subplanes and collineations at length. Dembowski [@dembowski1968] collects what was known on finite geometries in 1968, with the sources. The notes of Cameron [@cameronpps] go quickly from planes to projective spaces and polar spaces, and those of Moorhouse [@moorhouse2007] have many examples of planes of small order. Both are free to read.
