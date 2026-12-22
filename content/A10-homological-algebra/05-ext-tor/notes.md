---
title: Notes
---

## History

The parts are older than the functors. Hilbert proved the syzygy theorem and found the series of @eq:exto-hilbert-series in 1890, for ideals of forms and their invariants [@hilbert1890]. Künneth computed the Betti numbers and the torsion of a product of manifolds in 1923 [@kunneth1923]. Baer studied the classes of extensions of abelian groups and their sum in 1934 [@baer1934].

Eilenberg and Mac Lane brought topology and extensions together in 1942. They named the group $\operatorname{Ext}$ and proved the universal coefficient theorem for cohomology [@eilenbergmaclane1942]. The book of Cartan and Eilenberg made both functors into derived functors over any ring, and it has the global dimension of a polynomial ring [@cartaneilenberg1956]. Yoneda described $\operatorname{Ext}^n$ without resolutions [@yoneda1954]. The complex of @sec:exto-koszul has its name from Koszul's work on Lie algebras [@koszul1950], and @thm:exto-cyclic-test is due to Auslander [@auslander1955]. See [@weibel1999] for the whole story.

## Where it goes

Chapter 6 takes $R = \mathbb{Z}[G]$, and Chapter 7 takes enveloping algebras. There $\operatorname{Ext}^1$ and $\operatorname{Ext}^2$ classify extensions of groups and of algebras. Chapter 8 gives a spectral sequence for each change of rings. In Chapter 12 an element of $\operatorname{Ext}^n(A, B)$ becomes a morphism $A \to B[n]$, and the Yoneda product becomes a composition. The Koszul complex returns in commutative algebra, where its homology measures the depth of a module.

In Mathlib [@mathlib2026] `CategoryTheory.Abelian.Ext` is defined in every abelian category by morphisms in the derived category, and `CategoryTheory.ShortComplex.ShortExact.extClass` is the class of an extension.

## Other books {#sec:exto-other-books}

Weibel [@weibel1994, Chapters 3 and 4] has all these theorems, with many more examples. Mac Lane [@maclane1963, Chapter III] starts with extensions and treats the signs of long extensions with care. Eisenbud [@eisenbud1995] shows what free resolutions say about geometry.

Compare the sign of the class first. Many books use cochains without signs. Their cocycle of an extension is $h$ of @lem:exto-class and not $-h$, and for extensions of length $n$ the difference is the sign $\varepsilon_n$ of @eq:exto-epsilon.
