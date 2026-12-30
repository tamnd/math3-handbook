---
title: Notes
---

## History

Hilbert's book of 1899 asks which theorems need which axioms. It builds coordinates in a plane from the theorem of Desargues, and it shows that they commute exactly when the theorem of Pappus holds [@hilbert1902]. The proof with groups of maps is younger. Artin made it the second chapter of his *Geometric Algebra* [@artin1957]. Our Section 2.4 follows the same path: first the translations, then the maps of the translations that keep directions.

Hessenberg proved in 1905 that the theorem of Pappus gives the theorem of Desargues [@hessenberg1905]. His paper calls the theorem of Pappus the theorem of Pascal. Bezem and Hendriks tell what came next [@bezemhendriks2008]. The proof had a gap: it fails when a vertex of one triangle is on a side of the other. New names for the points avoid these positions, except when one triangle is inscribed in the other, and that case needs its own argument. Cronheim closed the gap in 1953 [@cronheim1953]. Bezem and Hendriks checked a complete proof with the proof assistant Coq. Such a check is a good idea here, because the hard part of the proof is the list of the special positions. The program of this chapter follows our proof through all figures of the planes of orders $3$ and $4$, and through those with one fixed centre in the plane of order $5$.

Baer introduced the condition on one centre and one axis in 1942, and he proved @thm:dsrg-baer [@baer1942]. Wedderburn's theorem on finite division rings is from 1905 as well [@wedderburn1905].

## Where it goes

Chapter 3 shows that the theorem of Desargues holds in each projective space of dimension at least three. So only planes can fail to have coordinates in a division ring. Chapter 4 finds all collineations of $\mathbf{P}^2(D)$. Chapter 6 starts with any plane and gives it coordinates in a ternary ring. For translation planes it uses the kernel of @def:dsrg-kernel, and there $T$ can have a dimension larger than $2$.

Mathlib has division rings as `DivisionRing`, the points of a projective space as `Projectivization`, and the quaternions as `Quaternion` [@mathlib2026]. It has no theorem of Desargues for a plane given by axioms, and no groups of central collineations.

## Other books

Chapter II of Artin [@artin1957] gives the coordinates of an affine plane from its translations, with many remarks on what each axiom does. Hughes and Piper [@hughespiper1973] treat $(C, l)$-transitive planes and their coordinates at length. Beutelspacher and Rosenbaum [@beutelspacherrosenbaum1998] prove the theorems on coordinates in all dimensions at a slow pace. The notes of Cameron [@cameronpps] are shorter, and they are free to read.
