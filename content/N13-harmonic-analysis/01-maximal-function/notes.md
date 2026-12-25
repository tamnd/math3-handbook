---
title: Notes
---

## History

Hardy and Littlewood introduced the maximal function on the line in 1930, with means over the intervals that end at a point. They bounded it by rearranging the function in decreasing order, and applied it to the boundary values of analytic functions [@hardylittlewood1930]. In 1932 F. Riesz found a short proof with the lemma that is now called the rising sun lemma [@rieszf1932]. Wiener passed to balls in $\mathbb{R}^n$ with a covering lemma in 1939, in a paper on the ergodic theorem [@wiener1939].

Jessen, Marcinkiewicz and Zygmund treated rectangles in 1935 and found the class with $n - 1$ logarithms [@jessen1935]. Besicovitch proved his covering theorem in 1945 and used it to differentiate one measure by another [@besicovitch1945]. The converse half of @thm:hmx-llogl is a note of Stein of 1969 [@stein1969]. The bound with a weight is in the paper of Fefferman and Stein of 1971, where it is a step to a bound for sequences of functions [@feffermanstein1971]. In 2003 Melas found the best constant in the weak bound for the centred maximal function on the line [@melas2003].

## Where it goes

Chapter 2 turns weak bounds into strong ones, and Chapter 4 bounds singular integrals with the stopping cubes. Chapter 7 repeats the stopping inside each cube to prove the inequality of John and Nirenberg. Chapter 9 treats weights, Chapter 10 means over spheres, and Chapter 12 rectangles in all directions.

## Other books

N6 has the first theory, with Vitali's lemma, in its Chapter 10. [@stein1970, Chapter I] is the classical account, with the function $u(x, t)$ in its Chapter III. [@duoandikoetxea2001, Chapter 2] starts from convolutions and treats the dyadic maximal function and the comparison of @prop:hmx-compare. [@grafakos2014, Chapter 1] has weak $L^p$, and its Chapter 2 has many exercises on maximal functions. [@stein1993, Chapters I and II] replaces balls by general families of sets, and has the inequality of Fefferman and Stein. [@mattila1995] proves the theorem of Besicovitch and the differentiation of Radon measures.

Mathlib has the covering theorem as `Besicovitch.exist_disjoint_covering_families`, with a constant that depends on the space, and part 2 of @cor:hmx-differentiation as `Besicovitch.ae_tendsto_rnDeriv`. The layer-cake formula @eq:hmx-layer-cake is `MeasureTheory.lintegral_rpow_eq_lintegral_meas_lt_mul` [@mathlib2026]. The maximal function, weak $L^p$ and dyadic cubes in $\mathbb{R}^n$ are not in the library at the time of writing.
