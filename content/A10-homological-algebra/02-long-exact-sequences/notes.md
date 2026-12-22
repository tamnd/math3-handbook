---
title: Notes
---

## History

The idea of an exact sequence appears in an abstract of Hurewicz from 1941. Kelley and Pitcher gave it its name in 1947 [@kelley1947]. For a short exact sequence of chain complexes they built the boundary morphism and proved that the long homology sequence is exact. They also showed that direct limits keep exactness and that inverse limits do not. Eilenberg and Steenrod made the long exact sequence an axiom of homology theory, and they named the sequence of Mayer and Vietoris [@eilenbergsteenrod1952]. We follow the history in [@weibel1999] here.

Bockstein studied the homology with different coefficients in 1942 [@bockstein1942], and the connecting morphism of @sec:lexh-bockstein has his name. Puppe found in 1958 that a map of spaces and its cone give a sequence that goes on without end, and that the map returns after three steps as a suspension with a sign [@puppe1958]. @thm:lexh-rotation is the form of this for complexes.

## Where it goes

Chapter 4 uses @thm:lexh-long-exact and @prop:lexh-natural to build the long exact sequence of a derived functor, and it finds the term that a limit adds. Chapter 5 splits @eq:lexh-bockstein. Chapter 8 repeats the step of @exr:lexh-couple without end, and this gives a spectral sequence. Chapter 11 makes @thm:lexh-rotation and the braid into axioms. In Chapter 12 the morphism $\varphi$ of @eq:lexh-phi becomes invertible, so there every short exact sequence is a triangle.

In Mathlib [@mathlib2026] the long exact sequence is `CategoryTheory.ShortComplex.ShortExact.homology_exact₁` with its two companions, and the connecting morphism is `CategoryTheory.ShortComplex.ShortExact.δ`. The cone is `CochainComplex.mappingCone`.

## Other books {#sec:lexh-other-books}

Kashiwara and Schapira [@kashiwaraschapira2006, Chapter 11] treat the cone in an additive category, as we do. The signs are not the same everywhere.

- Mathlib has the cone of @def:lexh-cone. But the third morphism of its cone triangle is $-\pi$. So for it the comparison with $\delta$ in @prop:lexh-triangle-sign has no sign, and the connecting morphism of @eq:lexh-cone-ses is minus the third morphism on cohomology. By @exr:lexh-negative its triangles turn by the same rule.
- Weibel [@weibel1994, Section 1.5] writes $d(a, b) = (-da,\ db - fa)$, with the opposite sign of $f$. The isomorphism $(a, b) \mapsto (-a, b)$ leads from one cone to the other. His shift goes the other way, so his $A[-1]$ is $A[1]$ of this book.

Before you copy a statement on triangles, compare the third morphism on a small example such as @ex:lexh-sign.
