---
title: Notes
---

## History

Chevalley proved the theorem on images in the seminar on algebraic geometry of 1955 and 1956 [@chevalley1955, Exposé 7]. The same exposé has the normalization of a scheme in his sense, and the remark that a constructible set is closed when it is stable under specialization. Zariski's paper on birational correspondences [@zariski1943] is the origin of the name of @thm:mph-zariski. Grothendieck gave the general forms with morphisms of finite presentation: the theorem on images [@grothendieck1964, Theorem 1.8.4], spreading out and the main theorem [@grothendieck1966, Section 8]. Ax found the proof of @exr:mph-ax by finite sets [@ax1969].

## Where it goes

Chapter 6 adds the words separated and proper, and it answers when the image of a closed set is closed after each base change. Chapter 8 describes affine morphisms by sheaves of algebras. Chapter 11 returns to spreading out and to the points where a property of the fibres holds, and it treats the fibre dimension of a flat morphism. The algebra behind this chapter is in A7: integral extensions in Chapter 5, normalization over a field in Chapter 6, and the dimension of fibres in Chapter 7. The versions of these results for varieties are in Chapters 4 and 12 of G7.

In Mathlib [@mathlib2026] the properties are `AlgebraicGeometry.IsAffineHom`, `QuasiCompact`, `LocallyOfFiniteType`, `LocallyOfFinitePresentation`, `IsFinite`, `IsIntegralHom` and `LocallyQuasiFinite`, all in the same namespace. Chevalley's theorem is `AlgebraicGeometry.Scheme.Hom.isConstructible_image`, for morphisms of finite presentation. The file `Normalization.lean` has the relative normalization, `Scheme.Hom.normalization`. For $\operatorname{Spec} L \to X$ it is the scheme $X'$ of @thm:mph-normalization. The main theorem in `ZariskisMainTheorem.lean` uses it: a separated quasi-finite morphism $X \to Y$ is an open immersion into the normalization of $Y$ in $X$, followed by an integral morphism. We found no class for normal schemes.

## Other books

Hartshorne has most properties of this chapter in Chapter II, Section 3, and many of them as exercises [@hartshorne1977]. Görtz and Wedhorn treat finiteness conditions and Chevalley's theorem in Chapter 10, and affine, finite and quasi-finite morphisms in Chapter 12 [@gortzwedhorn2010]. Vakil has a chapter on classes of morphisms with many pictures, and he proves Chevalley's theorem early [@vakil2025]. The Stacks project collects the statements without conditions that you do not need [@stacksproject2026].
