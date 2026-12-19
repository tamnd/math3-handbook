---
title: Notes
---

## History

Poincaré asked in 1901 for the least number of rational points of a cubic from which chords and tangents give all the others [@poincare1901]. He did not know whether this number is finite.

Mordell proved in 1922 that it is [@mordell1922]. His proof combines a descent by halving points with a bound on the size of the numbers, which is the descent theorem of @sec:mord-descent. He also conjectured that a curve of genus at least 2 has only finitely many rational points, which Faltings proved in 1983.

Weil's thesis of 1929 extended the theorem to number fields and to the Jacobians of curves of any genus [@weil1929]. Néron built the canonical height on abelian varieties as a sum of local terms, one for each absolute value [@neron1965]. Tate found the shorter construction by the limit of $h(2^nP)/4^n$, used in @sec:mord-canonical. Silverman and Tate give the whole proof for curves with a rational point of order 2, at the level of this chapter [@silvermantate2015, Chapter 3].

## Where it goes

Chapter 5 turns @sec:mord-weak into a method that computes ranks, with local tests that rule out candidates. Chapter 9 places the 2-isogeny of @prop:mord-two-isogeny in the theory of isogenies and dual isogenies. The canonical height and the regulator return in the conjecture of Birch and Swinnerton-Dyer.

## Other books

[@silvermantate2015, Chapter 3] proves Mordell's theorem with the same descent and the same 2-isogeny. [@silverman2009, Chapter VIII] proves the weak Mordell-Weil theorem over number fields (Section VIII.1), the Mordell-Weil theorem (Section VIII.6), and the properties of the canonical height (Section VIII.9).

In Mathlib [@mathlib2026], `AddCommGroup.fg_of_descent` and `AddCommGroup.fg_of_descent'` are versions of @thm:mord-descent. The naive height of a point is `WeierstrassCurve.Affine.Point.naiveHeight`, its finiteness property is `WeierstrassCurve.Affine.finite_naiveHeight_le`, and `WeierstrassCurve.Affine.approx_parallelogram_law` is the approximate parallelogram law used in part (d) of @prop:mord-canonical-quadratic.

## Links

A3, Chapter 8 gives the structure of finitely generated abelian groups (@thm:fab-structure), which turns Mordell's theorem into @eq:mord-structure. A5, Chapter 8 shows that a root of $x^n - a$ changes under the Galois group by a root of unity (@thm:kumm-pure), the model for @lem:mord-kernel. T1, Chapter 9 states the principle of descent (@prop:dio-descent): a decreasing height on solutions forces the set of solutions to be empty. @thm:mord-descent uses a decreasing height to reach a finite set of generators.
