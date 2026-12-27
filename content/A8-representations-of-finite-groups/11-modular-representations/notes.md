---
title: Notes
---

## History

Richard Brauer built modular representation theory from the 1930s on [@curtis1999]. With Cecil Nesbitt he wrote the paper "On the modular characters of groups" [@brauernesbitt1941], which studies the characters of this chapter. Curtis tells the story of Frobenius, Burnside, Schur and Brauer, with Brauer's modular theory [@curtis1999].

## Where it goes

A26 Representations of Finite Groups of Lie Type takes up blocks, defect groups and Brauer's main theorems.

In Mathlib [@mathlib2026], Maschke's theorem is `MonoidAlgebra.Submodule.exists_isCompl`, with the hypothesis `NeZero (Nat.card G : k)`, which is exactly what fails here. The identity $(x + y)^p = x^p + y^p$ is `add_pow_char`, and $p = 0$ in $\mathbb{Z}/p$ is `ZMod.natCast_self`. @prop:modr-cyclic-p, @thm:modr-number-simples, @thm:modr-cdc and @thm:modr-defect-zero are not yet in Mathlib.

## Other books

[@serre1977, Part III] proves @thm:modr-brauer-nesbitt, @thm:modr-cdc and the existence of lattices, with complete discrete valuation rings. [@webb2016] treats projective modules, Brauer characters, the matrices $D$ and $C$, and blocks, with many small examples. [@alperin1986] starts from the radical and goes to vertices, sources, the Green correspondence and defect groups.
