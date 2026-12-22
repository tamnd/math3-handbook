---
title: Notes
---

## History

Puppe gave axioms for exact triangles in 1962, for the stable homotopy category [@may1999, Section 20]. Verdier's thesis under Grothendieck has the octahedral axiom and the quotient $\mathcal{T}/\mathcal{N}$. It is of 1967, and was printed in full in 1996 [@verdier1996]. Neeman [@neeman2001] studies large triangulated categories.

## Where it goes

Chapter 12 applies @thm:tria-verdier-quotient to the acyclic complexes and gets the derived category. It resolves unbounded complexes by telescopes. Chapter 13 extends functors to the quotient, and @thm:tria-adjoint makes its adjoint pairs triangulated.

In Mathlib [@mathlib2026] the axioms TR1 to TR3 are `CategoryTheory.Pretriangulated`, and the octahedral axiom is added in `CategoryTheory.IsTriangulated`. The two calculi of fractions are `HasLeftCalculusOfFractions` and `HasRightCalculusOfFractions` in the namespace `CategoryTheory.MorphismProperty`. The second one is our @def:tria-calculus.

## Other books {#sec:tria-other-books}

Weibel [@weibel1994, Chapter 10] has the same path to the derived category with the other sign of the cone. Kashiwara and Schapira [@kashiwaraschapira2006, Chapters 7 and 10] treat localization first and in more generality. In Neeman's book the octahedral axiom has another form: the filling in TR3 can be chosen so that its cone is again distinguished.
