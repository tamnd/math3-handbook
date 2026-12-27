---
title: Notes
---

## History

Oka's proof appeared in 1950, in the seventh paper of a series. Its last page says that the manuscript was received on 15 October 1948 [@oka1950]. Cartan's paper follows it in the same volume. He writes that he posed two problems in 1944, that Oka solved the first one in 1948, and that he gives a simpler solution of it. The first problem is @thm:ochr-oka, and the second one is @thm:ochr-cartan. He adds that Oka seems to have a solution of the second one too [@cartan1950].

In 1955 Serre defined coherent sheaves of modules over any sheaf of rings and used them for algebraic varieties. His paper contains @thm:ochr-serre [@serre1955]. Grauert proved the theorem on direct images under proper maps in 1960, for complex spaces whose rings can have nilpotent elements [@grauert1960].

## Where it goes

Chapter 10 computes the cohomology of coherent sheaves and proves that on many domains it vanishes. It uses the resolutions of @sec:ochr-syzygies and the direct images of @sec:ochr-finite. Chapter 12 uses the ideal sheaves. G13 develops coherent sheaves for schemes. For Noetherian schemes the rings of functions on affine open sets are Noetherian, and the finiteness of this chapter is easier to get.

## Other books

Grauert and Remmert treat coherent sheaves and finite maps in the first chapters of their book [@grauertremmert1984]. Hörmander proves the theorem of Oka for submodules in his chapter on the local theory [@hormander1990]. Demailly's second chapter has the theorems of Oka and Cartan and complex spaces [@demailly2012].

## Lean

Mathlib has sheaves of modules over a sheaf of rings, with the predicates `SheafOfModules.IsFinitePresentation` and `SheafOfModules.IsQuasicoherent` [@mathlib2026]. Finitely generated modules are `Module.Finite`. We know no definition of coherent sheaves there in the sense of @def:ochr-coherent, and no form of Oka's theorem.
