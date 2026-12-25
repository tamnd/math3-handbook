---
title: Notes
---

## History

Poincaré named the Fuchsian groups after Lazarus Fuchs, whose work on differential equations had led him to them. His long article of 1882 [@poincare1882] studies them as groups of motions of the hyperbolic plane and contains the theorem on polygons. Klein had met one such group before. His article on the transformation of order seven [@klein1879] draws the surface of genus $3$ with $168$ automorphisms from $336$ triangles. Fricke and Klein wrote a treatise of two volumes on the subject. The first one [@frickeklein1897] contains the geometry of the groups, canonical polygons and their parameters.

Siegel [@siegel1945] proved in 1945 that $\frac{\pi}{21}$ is the least area. He remarked that his computation is like the one for Hurwitz's bound, as in Section 10.5.

The count $3g - 3$ is due to Riemann. Teichmüller [@teichmuller1940] made it a theorem about a space of marked surfaces. The survey [@acampo2016] follows this history. The text of Fenchel and Nielsen [@fenchelnielsen2003] was cited for decades before it was printed in 2003.

## Where it goes

T7 studies modular forms of all weights and their Hecke operators, on the curves of Section 10.6. G31 replaces the half-plane by hyperbolic space of dimension $3$, where the discrete groups are the Kleinian groups. G15 studies complex manifolds of higher dimension.

Two proofs in this chapter are worth a remark. The proof of Poincaré's theorem glues copies of the polygon by an abstract group, so it gives the relations of the group at the same time. For polygons with vertices at infinity one needs one more condition, and we only stated that case. The proof that $j$ separates the orbits uses the differential equation of $\wp$ in place of a contour integral.

In Mathlib [@mathlib2026] we found the modular domain `ModularGroup.fd` with the theorem `ModularGroup.exists_smul_mem_fd`, the groups `CongruenceSubgroup.Gamma0` and `CongruenceSubgroup.Gamma`, a general notion of fundamental domain `MeasureTheory.IsFundamentalDomain`, and `ModularForm` and `CuspForm`. We did not find Dirichlet domains, Poincaré's polygon theorem, the area formula or the genus formula there.

## Other books

Katok [@katok1992] is a short course on Fuchsian groups, and Beardon [@beardon1983] is a longer one on discrete groups of Möbius maps. Diamond and Shurman [@diamond2005] treat modular curves and modular forms. The collection [@levy1999] is about the Klein quartic.
