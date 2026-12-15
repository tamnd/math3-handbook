---
title: Notes
---

## History

E. Klein asked in the early 1930s whether many points in general position must contain the corners of a convex polygon with $n$ corners. She proved that five points contain a convex quadrilateral. P. Erdős and G. Szekeres answered her question in 1935, and their paper reports that E. Makai had proved that nine points contain a convex pentagon [@erdos1935]. The first published proof of the case of nine points is due to J. D. Kalbfleisch, J. G. Kalbfleisch and R. G. Stanton [@kalbfleisch1970], and it is @exr:cgeo-pentagon-nine.

The monotone chain of @alg:cgeo-hull is due to A. M. Andrew, who published it in 1979 as a variant of an earlier method that sorts the points by angle [@andrew1979]. It needs only the sign of @eq:cgeo-cross, so with integer coordinates it makes no rounding errors.

V. Klee asked in 1973 how many guards an art gallery with $n$ corners needs. V. Chvátal proved two years later that $\lfloor n/3 \rfloor$ guards are always enough [@chvatal1975]. His proof cut the polygon in a careful way. S. Fisk found the proof by three colours in 1978, and it fills one page of the journal [@fisk1978].

G. Pick published his formula for the area of a lattice polygon in Prague in 1899 [@pick1899]. J. E. Reeve showed in 1957 that no such formula holds for lattice polyhedra in space, with the tetrahedra of @exr:cgeo-reeve, and he found a formula that also counts the points of a finer lattice [@reeve1957].

Three named problems come from the International Mathematical Olympiad. The 2006-gon of @prop:cgeo-isosceles is Problem 2 of the 47th olympiad, held in Ljubljana in 2006 [@imo2006]. The windmill of @prop:cgeo-windmill is Problem 2 of the 52nd olympiad, held in Amsterdam in 2011 [@imo2011]. The red and blue points of @prop:cgeo-colombian are Problem 2 of the 54th olympiad, held in Santa Marta in 2013 [@imo2013].

## Where it goes

G26, Convex Geometry, studies convex sets in all dimensions: the theorems of Helly, Radon and Carathéodory, polytopes, and volumes of sums of convex bodies. D13 counts the regions of arrangements of lines and hyperplanes with the characteristic polynomial, which gives @prop:cgeo-bounded and its form in higher dimensions. D23 bounds the number of incidences of points and lines with the Szemerédi-Trotter theorem and the crossing lemma, the tools that also bound the number of halving lines of @exr:cgeo-halving-count from above. D12 proves that sorting needs about $n \log_2 n$ comparisons, and the hull needs as many, since a hull algorithm can sort numbers placed on a parabola.

The question of Klein is still open. Erdős and Szekeres conjectured that $2^{n-2} + 1$ points in general position always contain a convex polygon with $n$ corners. A. Suk proved in 2017 that $2^{n + o(n)}$ points are enough, and D23 tells this part of the story.

## Other books

[@engel1998] has chapters on the extremal principle and on invariants with many problems about points, lines and polygons. [@zeitz2017] treats the convex hull and the rotating line as tools of problem solving, with several olympiad problems in geometry that need no geometry beyond the sides of a line.
