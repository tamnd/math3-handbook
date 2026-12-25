---
title: Notes
---

## History

Julius Plücker used homogeneous equations for plane curves in his book of 1835, which treats the cubic curves in detail [@plucker1835]. The numbers that connect a plane curve with its dual curve are now called the Plücker formulas.

Eugenio Bertini stated two theorems on linear systems of hypersurfaces in a paper that is dated December 1880 and appeared in 1882 [@bertini1882]. One of them says that a general member has no singular points outside the common zeros of the system and the singular points of the ambient variety. Bertini himself worked in the full projective space over $\mathbb{C}$. Steven Kleiman tells the history of the two theorems and compares their proofs [@kleiman1997]. In 1974 he proved the theorem on general translates of @exr:tspc-kleiman [@kleiman1974].

Oscar Zariski clarified in 1947 what a simple point of a variety over an arbitrary field is [@zariski1947]. Over a field that is not perfect, the condition on the local ring and the condition on the derivatives differ. Over our field $k$ they agree, by @thm:tspc-cotangent.

## Where it goes

Chapter 6 studies plane curves. At a smooth point of a curve one local parameter $t$ is enough, and the local ring is a discrete valuation ring. Chapter 7 counts the common points of two curves, and a transversal point counts once. Chapter 8 uses the power series of @sec:tspc-parameters for the differentials on a curve, and Chapter 9 works with these differentials. Chapter 11 needs smooth cubic surfaces.

For schemes the tangent space of a fibre is the full kernel of the differential. The set $\operatorname{Sing} X$ is the start of the resolution of singularities. Hironaka proved in 1964 that it is possible in characteristic $0$ [@hironaka1964].

In Mathlib [@mathlib2026] the cotangent space of a local ring is `IsLocalRing.CotangentSpace`. A regular local ring is `IsRegularLocalRing`, and `IsRegularLocalRing.iff_finrank_cotangentSpace` compares the dimension of the ring with that of the cotangent space. Euler's identity is `MvPolynomial.IsHomogeneous.sum_X_mul_pderiv`.

## Other books

Shafarevich treats this chapter in Chapter II, Sections 1 to 3 and 6 [@shafarevich2013]. Reid gives a short account of tangent spaces in Section 6 [@reid1988]. Harris has many examples in Lectures 14 to 17, among them dual varieties, determinantal varieties and Bertini's theorem [@harris1992]. Hartshorne proves Bertini's theorem with the same count of pairs in Chapter II, Section 8, and generic smoothness in Chapter III, Section 10 [@hartshorne1977].
