---
title: Notes
---

## History

De Rham introduced currents to have one theory for forms and chains. His book of 1955 uses the distributions of Schwartz for the definition [@derham1955]. Whitney's book of 1957 has the flat norm for polyhedral chains [@whitney1957]. Federer and Fleming defined normal and integral currents in 1960 and used them for surfaces of least area [@federerfleming1960]. Ambrosio and Kirchheim gave a theory of currents in complete metric spaces in 2000, where there are no differential forms [@ambrosiokirchheim2000a].

## Where it goes

Chapter 9 proves the two theorems that make integral currents useful: the boundary theorem and the compactness theorem. Together with @eq:curr-lsc they give surfaces of least mass with a given boundary.

## Other books

[@federer1969] is the complete reference. [@simon1983a] has lecture notes with full proofs and allows general integer multiplicities from the start. [@krantzparks2008] goes slowly through currents, slicing and the deformation theorem. [@morgan2016] explains the ideas with many pictures.

Mathlib [@mathlib2026] has the exterior derivative `extDeriv`, which @exr:curr-lean uses, but it has no currents.
