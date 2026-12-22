---
title: Notes
---

## History

Lagrange and Gauss studied the smallest value of a quadratic form at integers. In 1831 Gauss reviewed a book of Seeber on forms in three variables. He proved with an algebraic identity that the product of the three diagonal coefficients of a reduced form is at most twice the determinant. This gives the sharp bound for lattices in space, the analogue of @exr:geon-dense. He also gave the forms a geometric meaning, as points at equal steps in space [@gauss1831a].

Hermite found bounds for forms in any number of variables. In a letter of 1857 he used them to show that the equations of a given degree and discriminant lead to only finitely many irrational numbers [@hermite1857]. His equations have coefficients in $\mathbb{Z}[i]$. The theorem of @sec:geon-hermite carries his name.

Minkowski replaced the forms by volumes. In 1891 he placed equal bodies around the points of a lattice, as in @sec:geon-opening, and he proved that the discriminant of every field $K \neq \mathbb{Q}$ has a prime factor. He notes that Kronecker had stated this, and that no proof had been published [@minkowski1891]. His book *Geometrie der Zahlen* contains the theorem on convex bodies, the theorem on linear forms and the application to discriminants [@minkowski1896]. In the preface he says that the proof for the ellipsoid uses only that its surface is nowhere concave and has a center.

Blichfeldt found the lemma that is now the usual first step [@blichfeldt1914]. He states it for the number of lattice points that a region covers after a suitable translation.

## Where it goes

Chapter 6 combines @thm:geon-small-element with the class group. Every class then contains an ideal of norm at most $M_K$, so the class group is finite. Chapter 7 uses boxes of a fixed volume that are long in one direction, as in @sec:geon-hermite, to find units. Chapter 10 meets the covolume $2^{-r_2}\sqrt{\lvert d_K \rvert}$ again in the residue of the zeta function of $K$, because it counts lattice points in a large body, as in @exr:geon-circle.

In Mathlib [@mathlib2026] a lattice is a discrete subgroup that spans, with the class `IsZLattice`. @lem:geon-blichfeldt is `MeasureTheory.exists_pair_mem_lattice_not_disjoint_vadd`, and @thm:geon-minkowski is `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`. Both use the Lebesgue measure. For number fields there are `NumberField.mixedEmbedding.covolume_integerLattice` and `NumberField.mixedEmbedding.covolume_idealLattice` for the two parts of @thm:geon-covolume, and `NumberField.exists_ne_zero_mem_ideal_of_norm_le_mul_sqrt_discr` for @thm:geon-small-element. The names `NumberField.abs_discr_gt_two` and `NumberField.finite_of_discr_bdd` stand for the two theorems on discriminants. The first says that $\lvert d_K \rvert > 2$ for $K \neq \mathbb{Q}$, which also follows from @eq:geon-lower.

## Other books

[@stewarttall2015] is an undergraduate text that goes from algebraic numbers to the class group, and applies it to Fermat's Last Theorem. [@marcus2018, Chapter 5] goes from the lattice of a number ring to the class group and the units. [@neukirch1999, Chapter I] uses the other normalization of the volume (@pit:geon-normalization).
