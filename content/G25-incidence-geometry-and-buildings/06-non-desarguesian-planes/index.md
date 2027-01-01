---
title: Non-Desarguesian planes
---

Take the nine elements of the field $\mathbb{F}_9$ and keep their sum. Change the product in one place: if $a$ is not a square, let $a \circ b = a b^3$. The new product still has a unit and inverses, and it still distributes from the left. The lines $y = m \circ x + b$ then give a projective plane with $91$ points. In @fig:ndpl-nine two triangles of this plane are in perspective from a point, and the three common points of their sides do not lie on one line.

::: figure fig:ndpl-nine {fig=g25-ndpl-nine width=0.9}
A figure of Desargues in the plane of order $9$ of Section 6.1. The triangles $A_0 A_1 A_2$ and $B_0 B_1 B_2$ are in perspective from $C = (0, 0)$. The sides meet in $X$, $Y$ and $Z$. The line $XZ$ is $y = i \circ x + 1$, and it misses $Y = (2 + i, 1)$. The drawing is a scheme: a line of this plane is a set of $10$ points, and the coordinates of all points are in Section 6.1.
:::

Chapter 2 proved that a plane in which this figure always closes is the plane over a division ring. This chapter looks at the other planes. They exist in abundance, and the first examples are finite. Each plane has coordinates in a weaker sense: a set $R$ with one operation $T$ of three variables, where the line $y = m x + b$ becomes $y = T(m, x, b)$. The laws that $T$ satisfies describe which central collineations the plane has.

We build four kinds of planes. Translation planes come from a product that distributes only from one side, or from a set of subspaces of a vector space. Hall's planes arise from a field plane when a regulus is turned over. Hughes's planes of order $q^2$ contain $\mathbf{P}^2(\mathbb{F}_q)$ as a Baer subplane, and they use the near-field in another way. The plane over the octonions has all elations, and still the theorem of Desargues fails in it. At the end a map sorts the planes by their central collineations.

## Goals

After this chapter you can:

- find the ternary operation $T$ of a plane from four points, and build a plane from each planar ternary ring;
- decide from the laws of a quasifield whether its plane has the translations, the shears, the homologies with the origin as centre, and the figure of Desargues;
- pass between translation planes and spreads of a vector space, and compute the kernel;
- turn over a regulus of the field spread and prove that the new plane of order $q^2$ is not Desarguesian for $q \ge 3$;
- construct Hughes's plane of order $9$ and find a figure of Desargues in it that does not close;
- multiply octonions, and prove that the plane over an alternative division ring has all elations;
- place a plane in the map of Lenz and Barlotti by its central collineations.

## Prerequisites

From Chapter 1 the chapter uses the axioms P1 to P3, central collineations (@def:plax-central, @thm:plax-axis-centre, @prop:plax-determined), subplanes and Baer subplanes (@def:plax-subplane, @def:plax-baer) and Moulton's plane (@thm:plax-moulton). From Chapter 2 it uses $(C, l)$-transitivity (@def:dsrg-transitive, @thm:dsrg-baer, @cor:dsrg-all), the [[kernel-of-translations|kernel of the translations]] (@lem:dsrg-translations, @def:dsrg-kernel, @lem:dsrg-kernel) and the coordinates of a Desarguesian plane (@thm:dsrg-coordinates, @thm:dsrg-desargues, @prop:dsrg-fano). From Chapter 3 it uses spreads (@def:vebl-spread, @ex:vebl-f4-spread). From Chapter 5 it uses Singer's theorem (@thm:fnpl-singer) and the numbers of fixed points and fixed lines (@cor:fnpl-orbits). From G2 it uses the completion of an affine plane (@thm:rpp-affine-completion). From A5 it uses the cyclic group $\mathbb{F}_q^\times$ and the subfields of a finite field (@prop:ffld-generators, @thm:ffld-subfields). From A6 it uses quaternion algebras (@def:csa-quaternion-algebra, @prop:csa-quaternion-norm) and Wedderburn's theorem on finite division rings (@thm:csa-little-wedderburn).
