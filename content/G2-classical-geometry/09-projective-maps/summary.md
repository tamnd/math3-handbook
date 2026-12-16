---
title: Summary
---

- A projective transformation is the map $[v] \mapsto [Av]$ of an invertible matrix (@def:pmap-projective-transformation). Two matrices give the same map exactly when one is a multiple of the other (@prop:pmap-pgl-kernel), so the maps form $\mathrm{PGL}_3(F)$ (@def:pmap-pgl). The affine maps are the projective maps that keep the line at infinity (@prop:pmap-affine-maps).
- Four points, no three on a line, form a frame, and there is exactly one projective map that sends one frame to another (@thm:pmap-frame). Over $\mathbb{R}$ every collineation is projective (@thm:pmap-fundamental). Over other fields a field automorphism can enter (@rem:pmap-semilinear).
- The cross ratio $(A, B; C, D)$ of four points of a line is kept by projective maps (@def:pmap-cross-ratio, @thm:pmap-cross-ratio-invariant). The $24$ orders give six values (@thm:pmap-six-values). The value $-1$ defines harmonic quadruples (@def:pmap-harmonic), which a complete quadrangle constructs (@prop:pmap-complete-quadrilateral).
- Perspectivities are projective (@prop:pmap-perspectivity-projective). Three points fix a projective map of lines (@thm:pmap-three-points), and every such map is a product of two or three perspectivities (@thm:pmap-perspectivity-product).
- A projective conic is the zero set of an invertible symmetric matrix (@def:pmap-projective-conic). All conics are projectively the same (@thm:pmap-conic-normal-form), and $[s : t] \mapsto [s^2 : st : t^2]$ parametrizes one (@prop:pmap-conic-parametrization). Two projective pencils draw a conic (@thm:pmap-steiner).
- The polar of $[p]$ is $[Sp]$, and on the conic it is the tangent line (@def:pmap-polar, @prop:pmap-polar-symmetry). Pascal's theorem holds for six points of a conic (@thm:pmap-pascal), and its dual is Brianchon's theorem (@thm:pmap-brianchon).
- @alg:pmap-four-points and @alg:pmap-cross-ratio compute over $\mathbb{F}_p$, and the tests check Pascal's theorem on every hexagon of the conic for $p = 7$ and $11$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{PGL}_n(F)$ | the projective linear group, $\mathrm{GL}_n(F)$ modulo scalars | @sec:pmap-transformations |
| $(A, B; C, D)$ | the cross ratio of four points of a line | @sec:pmap-cross-ratio |
| $\lvert x\, y \rvert$ | the determinant of two vectors of a plane in a basis | @sec:pmap-cross-ratio |
| $C_S$ | the conic $x^{\mathsf T} S x = 0$ | @sec:pmap-conics |
| $\operatorname{adj}(P)$ | the adjugate matrix, with $P \operatorname{adj}(P) = (\det P) I$ | @sec:pmap-compute |
