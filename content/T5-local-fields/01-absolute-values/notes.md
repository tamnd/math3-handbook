---
title: Notes
---

## History

Dedekind and Weber treated algebraic functions like algebraic numbers in 1882 [@dedekindweber1882]. A point of the curve became a prime of the function field. Kürschák defined valued fields in general and constructed their completions in 1913 [@kurschak1913]. Ostrowski answered questions from that paper in the same year [@ostrowski1913]. In 1916 he found all absolute values on $\mathbb{Q}$ and all complete fields with an archimedean one [@ostrowski1916]. Krull replaced the real numbers by any ordered group in 1932 [@krull1932]. Artin and Whaples took the product formula as an axiom. They showed that together with one condition on the places it holds only for number fields and for function fields of one variable [@artinwhaples1945].

## Where it goes

Chapter 2 completes $K$ at one place. Chapter 5 extends an absolute value to a larger field and reads the sizes of the zeros from the corners of @fig:labs-gauss-norm. Chapter 10 returns to $\mathbb{F}_q((t))$. T6 uses all places of a number field at once, and T8 asks how small a solution of an approximation problem can be.

In the version of 16 November 2026, Mathlib [@mathlib2026] has the equivalence of absolute values (`AbsoluteValue.isEquiv_iff_lt_one_iff`), weak approximation (`AbsoluteValue.denseRange_algebraMap_pi`), the Gauss norm on $K[x]$ (`Polynomial.gaussNorm_isAbsoluteValue`) and the places of $k(t)$ (`RatFunc.valuation_isEquiv_infty_or_adic`). Of @thm:labs-archimedean it has Step 3 and the first half of Step 4: a field that is a normed algebra over $\mathbb{R}$ is isomorphic to $\mathbb{R}$ or $\mathbb{C}$ as an algebra (`NormedAlgebra.Real.nonempty_algEquiv_or`). In that version the same file names the full theorem as open work.

## Other books

[@cassels1986] starts with this material and has many short applications to equations. [@neukirch1999, Chapter II] treats valuations and completions in Sections 3 and 4. [@gouvea1997] is a slow course on $\mathbb{Q}_p$ that explains the geometry of discs with many problems.
