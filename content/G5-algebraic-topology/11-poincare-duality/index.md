---
title: Poincaré duality
---

Cut the torus into $14$ triangles with $7$ vertices and $21$ edges. Put a new vertex in each triangle, join the new vertices of two triangles that share an edge, and look at the faces of the new graph. There is one hexagon round each old vertex (@fig:pdual-opening). The counts $7, 21, 14$ turn into $14, 21, 7$, and dimension $k$ turns into dimension $2 - k$. Poincaré saw in this exchange the reason why the Betti numbers of a closed orientable manifold read the same from both ends.

::: figure fig:pdual-opening {fig=g5-pdual-opening width=0.8}
The torus with $7$ vertices, drawn in the plane. Points with the same label are the same point of the torus. The dual graph has a vertex in each triangle and an edge across each edge. It cuts the torus into $7$ hexagons, one round each old vertex. The shaded hexagon is the dual cell of the vertex $0$.
:::

This chapter proves Poincaré duality for all closed manifolds, with singular homology in place of the dual cells. An orientation is a consistent choice of generators of the local homology groups, and it gives a fundamental class $[M] \in H_n(M)$. The cap product with $[M]$ maps $H^k(M)$ to $H_{n-k}(M)$, and the main theorem says that this map is an isomorphism.

Section 11.1 computes the dual cells of triangulated surfaces. Section 11.2 defines orientations, and Section 11.3 builds the fundamental class. Section 11.4 defines the cap product, and Section 11.5 proves the duality theorem by induction over open sets. Section 11.6 draws the consequences: the Betti numbers, the intersection form, the ring of $\mathbb{C}P^n$ and the Euler characteristic in odd dimensions. Section 11.7 links the theory to the smooth orientations and the de Rham cohomology of G4.

## Goals

After this chapter you can:

- build the dual cells of a triangulated surface and compare its boundary matrices with the transposed ones;
- define local orientations, orientations and the orientation double cover, and decide when a manifold is orientable;
- construct the fundamental class of a closed manifold and find it for a triangulated surface;
- compute cap products and use their boundary formula, their naturality and their relation to cup products;
- state and prove Poincaré duality for orientable manifolds, with compact supports in the noncompact case;
- use duality to compute Betti numbers, intersection forms, the ring of $\mathbb{C}P^n$ and the Euler characteristic of odd-dimensional manifolds.

## Prerequisites

You need topological manifolds and directed sets from G1 (@def:ury-manifold and [[directed-set|directed sets]]). From Chapter 4 you need the number of sheets of a covering (@prop:covr-sheets). From Chapters 6 to 8 you need simplicial and singular homology (@thm:shom-simplicial-singular), relative homology, excision and the Mayer-Vietoris sequence (@def:exc-relative, @thm:exc-excision, @thm:exc-mayer-vietoris), local homology (@def:exc-local-homology, @prop:exc-manifold-local) and cellular homology (@thm:cell-cellular-singular). From Chapter 9 you need cohomology and the universal coefficient theorem (@def:coh-cohomology, @thm:coh-uct), and from Chapter 10 the cup product (@def:cup-cup, @thm:cup-properties). From A2 you need [[bilinear-form|bilinear forms]] and their signature (@def:form-bilinear, @def:form-signature).
