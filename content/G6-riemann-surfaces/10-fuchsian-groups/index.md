---
title: Hyperbolic surfaces and Fuchsian groups
---

Almost every Riemann surface is a quotient of the disc by a group of automorphisms. This chapter studies these groups. A tiling of the disc by copies of one polygon (@fig:fuch-opening) shows a group: its elements move the tiles, and one tile with its sides glued is the surface. The angles of the tile give the area and the genus. The same methods apply to the modular group and its subgroups, whose quotients are the modular curves.

::: figure fig:fuch-opening {fig=g6-fuch-opening width=0.75}
The tiling of the disc by regular octagons with the angles $\frac{\pi}{4}$. All octagons are congruent in the hyperbolic metric. The shaded octagon with its sides glued is a surface of genus $2$.
:::

Section 10.1 computes areas of polygons and builds the octagon. Section 10.2 defines Fuchsian groups. Section 10.3 finds a tile for each group, and Section 10.4 a group for each polygon with the right angles. Section 10.5 computes the area of a tile and finds the least one. Section 10.6 makes the quotients into Riemann surfaces and computes the genus of modular curves. Section 10.7 asks how many surfaces of genus $g$ there are. Section 10.8 is a link to modular forms, and Section 10.9 to the tilings of G2.

## Goals

After this chapter you can:

- compute the area of a geodesic polygon from its angles;
- decide the type of an element of $\operatorname{PSL}(2, \mathbb{R})$ and explain what a discrete group is;
- find Dirichlet domains, and reduce a point to the modular domain by hand and with the Go package `fuchsian`;
- use Poincaré's theorem to show that a polygon with a side pairing is a tile;
- compute the area from the signature and prove Hurwitz's bound with it;
- compute the genus of a modular curve;
- describe the set of all tori, and count the parameters of surfaces of higher genus.

## Prerequisites

From this volume you need the hyperbolic metric and the list of quotients (@prop:unfm-hyperbolic-metric, @thm:unfm-quotients), the Riemann-Hurwitz formula (@thm:brc-riemann-hurwitz), the case list for Hurwitz's bound (@thm:brc-hurwitz-bound) and the Riemann-Roch theorem for large degree (@prop:rroc-large-degree). From N5 you need the types of Möbius maps (@thm:conf-types) and the $j$-invariant with its lattices (@def:ell-j-invariant, @prop:ell-similar-lattices). From G5 you need covering maps and lifts (@cor:covr-simply-connected-lift) and the surfaces glued from polygons (@prop:svk-surfaces, @thm:cw-classification). One exercise, @exr:fuch-klein-modular, also uses Chapter 8 (@prop:acrv-genus-three).
