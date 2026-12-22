---
title: Notes
---

## History

Puppe wrote down axioms of this kind in 1962 for the stable homotopy category, without the octahedron. Verdier found them independently in his thesis under Grothendieck, with the octahedral axiom and the quotient $\mathcal{T}/\mathcal{N}$. The thesis was defended in 1967 and printed in full only in 1996 [@verdier1996]. Neeman's book [@neeman2001] studies large triangulated categories and the theorem of Brown.

## Where it goes

Chapter 12 applies @thm:tria-verdier-quotient to the acyclic complexes and gets the derived category. It uses telescopes to resolve unbounded complexes, and it finds the compact objects. Chapter 13 extends functors to the quotient, and @thm:tria-adjoint makes its adjoint pairs triangulated.

In Mathlib [@mathlib2026] the axioms TR1 to TR3 are `CategoryTheory.Pretriangulated`, and the octahedral axiom is added in `CategoryTheory.IsTriangulated`. The two sides of a calculus of fractions are `HasLeftCalculusOfFractions` and `HasRightCalculusOfFractions` in the namespace `CategoryTheory.MorphismProperty`. The second one is our @def:tria-calculus.

## Other books {#sec:tria-other-books}

Weibel [@weibel1994, Chapter 10] has the same path to the derived category with the other sign of the cone. Kashiwara and Schapira [@kashiwaraschapira2006, Chapters 7 and 10] treat localization first and in more generality. In Neeman's book the octahedral axiom has another form: the filling in TR3 can be chosen so that its cone is again distinguished.
