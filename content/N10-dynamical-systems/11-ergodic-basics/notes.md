---
title: Notes
---

## History

Poincaré's memoir on the three body problem [@poincare1890] proved that almost every state of a system that keeps volume returns near itself, the first recurrence theorem. Bohl [@bohl1909], Sierpiński [@sierpinski1910] and Weyl proved independently, around 1910, that $n\alpha$ is evenly spread modulo $1$. Weyl's paper [@weyl1916] defined equidistribution, proved the criterion by exponential sums and treated polynomials. Birkhoff's book [@birkhoff1927] treats minimal sets and recurrent motions, which he had introduced in 1912, and the recurrence theorem of @sec:erg-recurrence.

Von Neumann proved the mean ergodic theorem [@vonneumann1932a] by the spectral theory of unitary operators. Birkhoff proved the pointwise theorem [@birkhoff1931] a few weeks later, and his paper appeared first. Krylov and Bogolyubov [@krylov1937] built invariant measures of a continuous map from limits of time averages. Oxtoby's survey [@oxtoby1952] studied uniquely ergodic maps and proved the equivalence with uniform convergence of @thm:erg-unique-uniform. Benford [@benford1938] counted first digits in twenty tables, from river areas to street addresses. Kac [@kac1947] proved his lemma on mean return times.

## Where it goes

Chapter 12 studies maps that keep area, for which the integral of area is invariant and Poincaré's recurrence applies. The ergodic theorems with their proofs, mixing and entropy of measures are the subject of P3 and N16. The Gauss map leads to the metric theory of continued fractions in T1.

## Other books

[@walters1982] is the standard first book; its Chapter 6 treats invariant measures of continuous maps, unique ergodicity and minimality. [@einsiedler2011] proves the ergodic theorems and studies the Gauss map and equidistribution with number theory in view. [@kuipers1974] is the reference on equidistribution and discrepancy. [@katok1995, Chapters 4 and 11] treats recurrence, equidistribution and circle homeomorphisms.

In Mathlib [@mathlib2026], `Function.birkhoffSum` and `Function.birkhoffAverage` are @def:erg-birkhoff-average, and `tendsto_birkhoffAverage_apply_sub_birkhoffAverage` is the estimate @eq:erg-shift behind @thm:erg-unique-uniform. `AddAction.IsMinimal` is @def:erg-minimal-set for the action of $\mathbb{Z}$. The Link section has `MeasureTheory.MeasurePreserving`, `Ergodic`, `AddCircle.ergodic_add_left` for the rotations, and Poincaré recurrence as `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem` and `MeasureTheory.Conservative.ae_mem_imp_frequently_image_mem`. @thm:erg-weyl and @thm:erg-krylov-bogolyubov are not yet in Mathlib.
