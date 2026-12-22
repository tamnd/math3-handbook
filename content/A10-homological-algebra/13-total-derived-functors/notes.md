---
title: Notes
---

## History

Total derived functors and the universal property belong to the first definition of derived categories by Grothendieck and Verdier [@verdier1996]. Brenner and Butler introduced tilting functors for finite dimensional algebras in 1980 [@brennerbutler1980]. Happel moved the subject to the derived category in 1987 [@happel1987]. Rickard's theorem of 1989 [@rickard1989] is the Morita theorem for derived categories. Lunts and Orlov proved the uniqueness of enhancements in 2010 [@luntsorlov2010].

## Where it goes

This chapter closes the volume. In algebraic geometry the functors $\mathbf{R}f_\ast$ and $\mathbf{L}f^\ast$ satisfy the projection formula and base change of Section 13.5 on schemes. The duality theorems there say that $\mathbf{R}f_\ast$ has a right adjoint. In representation theory, Broué's conjecture compares the blocks of two finite groups by a derived equivalence (@exr:tdrf-broue).

Mathlib [@mathlib2026] has the universal property as `CategoryTheory.Functor.IsRightDerivedFunctor`, for a functor and a class of morphisms that become invertible. It is the subject of @exr:tdrf-lean.

## Other books {#sec:tdrf-other-books}

Weibel [@weibel1994, Chapter 10] defines $\mathbf{R}F$ by the same universal property, and has the composition theorem and $\mathbf{R}\operatorname{Hom}$. Gelfand and Manin [@gelfandmanin2003, Chapter III] work with adapted classes, as we do. Kashiwara and Schapira [@kashiwaraschapira2006] treat unbounded complexes and sheaves in detail. Keller's survey [@keller2006] is the best next text on dg categories.
