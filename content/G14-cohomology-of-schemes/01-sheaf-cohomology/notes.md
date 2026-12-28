---
title: Notes
---

## History

Serre brought sheaf cohomology to algebraic varieties in 1955 [@serre1955]. The Zariski topology has no partitions of unity, so the methods of Leray and Cartan did not apply. He defined the groups by open covers, the method of Čech, and he had the long exact sequence only in the cases that he needed. For a coherent sheaf on a variety in projective space he proved $H^i = 0$ above the dimension (No. 52). Two years later Grothendieck defined $H^i(X, -)$ as a derived functor for every space [@grothendieck1957]. Section 3.6 of his paper has @thm:shfc-colimit and, as Theorem 3.6.5, @thm:shfc-vanishing. He calls a Noetherian space a Zariski space. A remark there says that the theorem generalizes one of Serre.

The flasque sheaves and the resolution @eq:shfc-godement come from Godement. Grothendieck thanks him for them, and Godement's book [@godement1958] gives the full theory. Leray's work on sheaves and on the spectral sequence of a map is described in the notes of A10 (Chapters 4 and 10).

## Where it goes

Chapter 2 proves that a quasi-coherent sheaf on an affine scheme has no higher cohomology, and it turns a cover by affine open sets into a complex that you can compute. Chapter 3 finds all groups $H^i(\mathbb{P}^n_A, \mathcal{O}(d))$. The sequence @eq:shfc-thickening-picard and the sheaves $R^if_\ast\mathcal{F}$ are tools for families of schemes.

In Mathlib [@mathlib2026] the group $H^i(X, \mathcal{F})$ is `CategoryTheory.Sheaf.H`, for sheaves of abelian groups on any site. The long exact sequence with its connecting map is `CategoryTheory.Sheaf.H.longSequence_exact`. The class of flasque sheaves is `TopCat.Sheaf.IsFlasque`. The category of modules on a scheme is `AlgebraicGeometry.Scheme.Modules`, with the direct image `AlgebraicGeometry.Scheme.Modules.pushforward`. We did not find @thm:shfc-compare, @thm:shfc-colimit for Noetherian spaces, or @thm:shfc-vanishing there.

## Other books

Hartshorne has most of this chapter in Sections III.1 and III.2, and higher direct images in Section III.8 [@hartshorne1977]. The Stacks project treats torsors and $H^1$ in Section 20.4, flasque sheaves in Section 20.12 and the vanishing theorem in Section 20.20 [@stacksproject2026].
