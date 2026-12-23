---
title: Notes
---

## History

Brouwer defined the degree of a continuous map between manifolds [@brouwer1911] and used it for his fixed point theorem. He also used it for the separation of $\mathbb{R}^n$ by a sphere [@brouwer1911c] and for the invariance of open sets [@brouwer1912]. Lefschetz defined the intersection of cycles on a manifold in 1926 [@lefschetz1926]. Borsuk proved @cor:mint-common-zero in 1933 [@borsuk1933] and wrote that Ulam had conjectured it. The same paper contains the theorem on closed sets of @exr:mint-lusternik, which often carries the names of Lusternik and Schnirelmann. Samelson's note [@samelson1969] shows in two pages that a hypersurface of $\mathbb{R}^n$ that is a closed subset is orientable, a case of @thm:mint-separation.

## Where it goes

Chapter 4 gives each crossing a sign if the manifolds are oriented. Then the number is an integer, and for the diagonal it is the Euler characteristic, not only its parity. Chapter 9 asks when two crossings of opposite signs can be removed by moving the submanifold itself.

G5 proves the theorem of Borsuk and Ulam from the cup product in @sec:cup-borsuk-ulam. The cup product is also the algebraic form of @def:mint-intersection-number: for closed submanifolds the number is a product of the Poincaré dual classes modulo $2$. Over $\mathbb{C}$ Bézout's theorem gives the exact number of points, with multiplicities. G7 proves it for plane curves (@thm:bzt-bezout).

Mathlib [@mathlib2026] has the lemma on odd degrees in a graph of @exr:mint-lean-parity, but no transversality, no degree of a smooth map and no theorem of Borsuk and Ulam.

## Other books

Guillemin and Pollack [@guillemin1974, Chapter 2] treat the same subject for submanifolds of $\mathbb{R}^K$, with many exercises. Milnor [@milnor1965, Section 4] has the degree modulo $2$ in a few pages. Bredon [@bredon1993, Chapter II] does smooth manifolds before homology and joins the two later. Matoušek [@matousek2003] shows what the theorem of Borsuk and Ulam does in combinatorics and geometry.
