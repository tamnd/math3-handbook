---
title: Notes
---

## History

Coherence comes from functions of several complex variables. Oka [@oka1950] and Cartan [@cartan1950] studied ideals and modules of holomorphic functions, and the passage from local relations to relations near each point. Cartan says that Oka wrote his paper in 1948 without knowing Cartan's paper of 1944. Cartan had read Oka's manuscript, and he gives a simpler proof of its theorem and then a second theorem. We do not prove their theorems. Serre brought coherent sheaves to algebraic varieties with the Zariski topology [@serre1955]. On an affine variety they are the finitely generated modules over the coordinate ring (No. 49, Theorem 1). His Theorem 1 in No. 55 is the origin of @thm:qcoh-serre, and No. 60 has the graded modules. Grothendieck used sheaves of modules on any space with a sheaf of rings as an abelian category [@grothendieck1957]. For the spectrum of any ring @thm:qcoh-affine is Theorem 1.4.1 of the Éléments [@grothendieck1960]. There Section 9.4 has the extension of quasi-coherent sheaves. An elementary proof of the theorem in @exr:qcoh-line-bundles-sum is due to Hazewinkel and Martin [@hazewinkelmartin1982].

## Where it goes

Chapter 9 studies the locally free sheaves of rank $1$ and the maps to projective space that they give. Chapter 10 makes the differentials into a quasi-coherent sheaf, and Chapter 11 asks when a sheaf is flat over the base. A10 has the cohomology of sheaves, which measures what the global sections lose.

In Mathlib [@mathlib2026] the sheaf of a module is `AlgebraicGeometry.tilde`, and `tilde.adjunction` is its adjunction with the global sections. The class `SheafOfModules.IsQuasicoherent` is @def:qcoh-quasi-coherent, and `isQuasicoherent_iff_isIso_fromTildeΓ` is part of @thm:qcoh-affine. The ideals of @thm:qcoh-closed are in `AlgebraicGeometry.Scheme.IdealSheafData`, as one ideal for each affine open set. We did not find @thm:qcoh-constant-rank or @thm:qcoh-serre there.

## Other books

Hartshorne has the main results in Chapter II, Section 5, with many of the local ones as exercises [@hartshorne1977]. Görtz and Wedhorn treat quasi-coherent sheaves in Chapter 7, relative spectra in Chapter 11 and projective schemes in Chapter 13 [@gortzwedhorn2010]. Vakil defines quasi-coherent sheaves by modules on affine open sets, and gives many examples [@vakil2025]. The Stacks project has the general statements for ringed spaces [@stacksproject2026].
