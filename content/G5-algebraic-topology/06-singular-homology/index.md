---
title: Simplicial and singular homology
---

Draw a small circle on a torus. It cuts out a disc, so it is the boundary of a piece of the surface. Now draw the circle that goes once round the tube (@fig:shom-opening). It cuts out nothing: the torus stays connected when we cut along it. Homology turns this difference into algebra. A closed curve is a cycle, the edge of a piece of surface is a boundary, and the homology group is the group of cycles modulo the boundaries.

::: figure fig:shom-opening {fig=g5-shom-opening width=0.8}
Two closed curves on the torus. The curve $z_1$ is the edge of the shaded disc, so it is a boundary. The curve $z_2$ goes once round the tube. It is the edge of no piece of the surface, and it gives a class of order infinity in $H_1(T^2) \cong \mathbb{Z}^2$.
:::

The fundamental group of Chapter 2 measures loops up to deformation, and its groups are often not abelian and hard to compute. Homology adds chains instead of composing loops. Its groups are abelian, they exist in each dimension, and for a finite complex they come from integer matrices by the Smith normal form. The price is that homology sees less: Section 6.6 shows that $H_1$ is the abelianization of $\pi_1$.

Section 6.1 counts vertices, edges and faces and asks which closed curves bound. Section 6.2 defines chain complexes, chain maps and chain homotopies, and computes homology from matrices. Section 6.3 cuts spaces into simplices and computes the homology of the torus, $\mathbb{R}P^2$ and the Klein bottle. Section 6.4 defines singular homology for each space. Section 6.5 proves that homotopic maps induce the same map on homology. Section 6.6 compares $H_1$ with $\pi_1$. Section 6.7 compares simplicial and singular homology and defines the Betti numbers.

## Goals

After this chapter you can:

- compute the homology of a chain complex of finitely generated free abelian groups from the Smith normal forms of its boundary matrices, by hand and with the Go package `homology`;
- prove that chain maps induce maps on homology, and that chain homotopic maps induce the same map;
- write a Delta complex for the torus, $\mathbb{R}P^2$, the Klein bottle and other spaces glued from simplices, and compute its simplicial homology;
- state the definition of singular homology, and compute $H_0$ and the homology of a point;
- use homotopy invariance to compute the homology of contractible spaces and of spaces homotopy equivalent to them;
- find $H_1$ of a path connected space from its fundamental group by the Hurewicz theorem;
- read the Betti numbers and the torsion of a space, and relate them to the Euler characteristic.

## Prerequisites

From Chapter 5 you need CW complexes (@def:cw-complex), the presentation of the group of a CW complex (@prop:cw-presentation), the Klein bottle as $\mathbb{R}P^2 \# \mathbb{R}P^2$ (@prop:cw-klein-rp2) and the triangulated torus of @fig:cw-triangulation. From Chapter 4 you need the groups of the projective spaces and the lens spaces (@cor:covr-rpn, @prop:covr-lens). From Chapter 3 you need the groups of the surfaces and their abelianizations (@prop:svk-surfaces, @cor:svk-abelianization-distinguishes). From Chapter 2 you need paths, path homotopy and the laws for paths (@def:fgrp-path-homotopy, @prop:fgrp-path-laws), and the group of the circle (@thm:fgrp-circle). From Chapter 1 you need homotopy equivalences and contractible spaces (@def:htpy-equivalence, @def:htpy-contractible) and maps into convex sets (@prop:htpy-convex). From A3 you need free abelian groups and their subgroups (@def:fab-rank, @thm:fab-subgroup-free), the Smith form of an integer matrix (@thm:fab-smith) and the abelianization (@prop:hom-abelianization). A4 gives the Smith normal form over each principal ideal domain (@thm:snf-smith), and A2 gives exact sequences (@def:quo-exact-sequence).
