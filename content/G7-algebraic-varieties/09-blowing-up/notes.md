---
title: Notes
---

## History

Max Noether explained in a note of 1871 how a plane curve is carried to a curve with only ordinary multiple points [@noether1871]. He used the quadratic transformation, applied again and again at the bad points, as in @exr:blw-noether-ordinary. In 1874 Alexander Brill and Noether studied the groups of points that other curves cut out on a given curve [@brillnoether1874].

Patrick Du Val described in 1934 the isolated singular points of surfaces that do not change the conditions of adjunction [@duval1934]. The surfaces of @exr:blw-double-points belong to them. Oscar Zariski gave in 1939 an algebraic proof that every projective surface in characteristic $0$ has a resolution [@zariski1939]. Heisuke Hironaka proved the resolution in every dimension in 1964, again in characteristic $0$ [@hironaka1964].

## Where it goes

In Chapter 11 a smooth cubic surface is the plane blown up at six points. The classes of Section 9.8 then describe its lines. Chapter 12 glues affine varieties without an ambient space, and the two charts of $B$ are an example.

In the language of schemes, the blow-up of an affine variety along the ideal $I$ of its coordinate ring $A$ is $\operatorname{Proj}$ of the graded ring $A \oplus I \oplus I^2 \oplus \cdots$. For the maximal ideal of a point this is the blow-up of @def:blw-variety. Volume G13 is about schemes. Volume G29 treats resolution in higher dimension. For curves in characteristic $0$ it also uses power series with fractional exponents.

In Mathlib [@mathlib2026] `reesAlgebra` is the graded ring above. There is no blow-up of a variety and no resolution of a curve yet. Mathlib has the normalization of one scheme in another.

## Other books

Fulton resolves plane curves in Chapter 7 by blow-ups and by quadratic transformations [@fulton1969]. Harris has the blow-up in Lecture 7 and tangent cones in Lecture 20 [@harris1992]. Shafarevich treats blow-ups in Chapter II, Section 4, and intersection numbers, with the birational maps of surfaces, in Chapter IV [@shafarevich2013]. Kollár's book is about resolution only. Its first chapter gives many proofs for curves [@kollar2007].
