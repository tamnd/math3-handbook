---
title: Notes
---

## History

Hensel built the arithmetic of the fields that contain $\mathbb{Q}_p$ on series in a uniformizer [@hensel1908]. In 1916 he wrote the numbers of such a field as products of powers of fixed generators, and this is the structure of $K^\times$ in @thm:lcdv-units-zero [@hensel1916].

The structure of a complete field with a given residue field was the next question. Hasse and Schmidt gave the first general treatment in 1934 [@hasseschmidt1934]. Teichmüller found a short way for a perfect residue field in 1936, with the multiplicative representatives that carry his name [@teichmuller1936]. Witt then described the carries by universal polynomials, and Chapter 9 follows him. Cohen extended the theory in 1946 to complete Noetherian local rings of every dimension [@cohen1946].

## Where it goes

Chapter 5 applies @prop:lcdv-larger-ring to the ring of integers of an extension. Chapter 6 uses the representatives $[a]$ for the unramified extensions and the square classes for the quadratic ones. In Chapter 7 the ramification groups have a filtration like that of the units, with quotients in $k^\times$ and in $k$. Chapter 9 constructs all complete rings with $e_K = 1$ and a perfect residue field. Chapter 11 uses @thm:lcdv-power-index for the Hilbert symbol.

The norm of an extension $L/K$ maps units to units, and its effect on the levels is the first step to local class field theory. T6 takes it up.

## Other books

[@serre1979, Chapters II and XIV] has the structure theorems for complete fields and for the group of units. [@neukirch1999, Chapter II, Section 5] is close to our @sec:lcdv-logarithm and @sec:lcdv-units. [@gouvea1997, Chapter 4] treats the logarithm and the exponential over $\mathbb{Q}_p$ with many computations. [@robert2000] continues with analysis over larger fields.

Mathlib has the Teichmüller representatives for Witt vectors, and the class `IsDiscreteValuationRing` with several equivalent definitions [@mathlib2026]. The higher unit groups with their quotients, and the logarithm as an isomorphism in part 2 of @thm:lcdv-log-exp, are open tasks for the Lean text of this handbook.
