---
title: Notes
---

## History

Hardy and Littlewood introduced the maximal function on the line in 1930, with means over the intervals that end at a point. They bounded it by rearranging the function in decreasing order, and applied it to the boundary values of analytic functions [@hardylittlewood1930]. In 1932 F. Riesz found the short proof with the shadows of the rising sun, and with it the equality of @lem:hmx-rising-sun [@rieszf1932]. Wiener passed to balls in $\mathbb{R}^n$ with a covering lemma in 1939, in a paper on the ergodic theorem [@wiener1939].

Jessen, Marcinkiewicz and Zygmund treated rectangles in 1935 and found the class with $n - 1$ logarithms [@jessen1935]. Besicovitch proved his covering theorem in 1945 and used it to differentiate one measure by another [@besicovitch1945]. The converse half of @thm:hmx-llogl is a note of Stein of 1969 [@stein1969]. The bound with a weight is in the paper of Fefferman and Stein of 1971, where it is a step to a bound for sequences of functions [@feffermanstein1971]. In 2003 Melas found the best constant in the weak bound for the centred maximal function on the line [@melas2003].

## Where it goes

Chapter 2 turns the step from weak bounds to strong bounds into the theorem of Marcinkiewicz. Chapter 4 cuts a function along its stopping cubes and bounds singular integrals with the good and the bad part. Chapter 7 uses means over cubes for functions of bounded mean oscillation. Chapter 9 finds all weights $w$ for which $M$ is bounded on $L^p$ of the measure $w \, dx$, and it starts from @thm:hmx-weighted. Chapter 12 returns to rectangles in all directions and to Besicovitch's set. The maximal function on spheres, which @exr:hmx-dimension uses, is in Chapter 10.

## Other books

N6 has the first theory, with Vitali's lemma, in its Chapter 10. [@stein1970, Chapter I] is the classical account, with the function $u(x, t)$ in its Chapter III. [@duoandikoetxea2001, Chapter 2] starts from convolutions and treats the dyadic maximal function and the comparison of @prop:hmx-compare. [@grafakos2014, Chapter 1] has weak $L^p$, and its Chapter 2 has many exercises on maximal functions. [@stein1993, Chapters I and II] replaces balls by general families of sets, and has the inequality of Fefferman and Stein. [@mattila1995] proves the theorem of Besicovitch and the differentiation of Radon measures.

Mathlib has the covering theorem as `Besicovitch.exist_disjoint_covering_families`, with a constant that depends on the space, and part 2 of @cor:hmx-differentiation as `Besicovitch.ae_tendsto_rnDeriv`. The layer-cake formula @eq:hmx-layer-cake is `MeasureTheory.lintegral_rpow_eq_lintegral_meas_lt_mul` [@mathlib2026]. The maximal function, weak $L^p$ and dyadic cubes in $\mathbb{R}^n$ are not in the library at the time of writing.
