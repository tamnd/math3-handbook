---
title: Cellular homology and the Euler characteristic
---

The icosahedron has $12$ vertices, $30$ edges and $20$ triangles, and $12 - 30 + 20 = 2$. The sphere can also be built from one point and one disc whose whole boundary is glued to the point, and $1 - 0 + 1 = 2$ (@fig:cell-opening). The two counts agree, and this chapter explains why. Each cell of a CW complex gives one generator of a chain complex. The homology of this small complex is the singular homology of the space, so the alternating count of cells depends only on the space.

::: figure fig:cell-opening {fig=g5-cell-opening width=0.8}
Two cell structures on the sphere. (a) The icosahedron, with $12$ vertices, $30$ edges and $20$ triangles; its radial projection onto the sphere is a CW complex. (b) One $0$-cell $v$ and one $2$-cell, a disc whose whole boundary goes to $v$. Both give the alternating count $2$, the alternating sum $1 - 0 + 1$ of the Betti numbers of $S^2$.
:::

Singular homology is defined for each space, but its chain groups are free on all maps $\Delta^n \to X$, far too many to compute with. Simplicial homology is finite, but a triangulation of $\mathbb{R}P^3$ or of a surface of genus $2$ needs many simplices. Cellular homology keeps the finiteness and drops the simplices. The projective space $\mathbb{R}P^n$ has one cell in each dimension, and its homology comes from $n$ integers $0$ and $2$.

The boundary of a cell is a map of a sphere, and the integers in the cellular boundary are degrees of maps $S^{k-1} \to S^{k-1}$. Section 8.1 compares the two cell structures of the sphere. Section 8.2 defines the degree with the generator of $H_n(S^n)$ from Chapter 7, and proves that the sphere $S^n$ has a tangent field with no zero only for $n$ odd. Section 8.3 builds the cellular chain complex, proves that its homology is singular homology, and computes its boundary by degrees. Section 8.4 computes the homology of the projective spaces, the lens spaces, the surfaces of the words of Chapter 3 and the products of spheres. Section 8.5 proves that the Euler characteristic of a finite CW complex is the alternating sum of its Betti numbers. Section 8.6 states the cellular approximation theorem, and Section 8.7 links the chapter with the Gauss-Bonnet theorem and the index of vector fields of G3.

## Goals

After this chapter you can:

- compute the degree of a map $S^n \to S^n$ from local degrees, and use it for reflections, the antipodal map and maps without fixed points;
- decide for which $n$ the sphere $S^n$ has a tangent field with no zero;
- build the cellular chain complex of a CW complex and compute its boundary from the degrees of the attaching maps;
- compute the homology of $\mathbb{R}P^n$, $\mathbb{C}P^n$, the lens spaces, the surfaces $M_g$ and $N_h$, $S^n \times S^m$ and the torus $T^n$, by hand and with the Go package `cellular`;
- prove that the Euler characteristic of a finite CW complex depends only on its homotopy type, and use it for polyhedra and covering spaces;
- state the cellular approximation theorem and use it to show that maps $S^k \to S^n$ with $k < n$ are homotopic to constant maps.

## Prerequisites

From Chapter 7 you need the long exact sequence of a pair and of a triple (@thm:exc-long-exact, @prop:exc-pair-sequence), excision and good pairs (@thm:exc-excision, @prop:exc-good-pair-quotient), the homology of spheres (@thm:exc-spheres) and the suspension (@prop:exc-suspension). From Chapter 6 you need the Smith normal form of a boundary matrix (@thm:shom-snf-homology), homotopy invariance (@thm:shom-homotopy-invariance), the Betti numbers (@def:shom-betti) and the Hurewicz theorem (@thm:shom-hurewicz). From Chapter 5 you need CW complexes and their characteristic maps (@def:cw-complex, @def:cw-characteristic-map), the cells of the projective spaces and the lens spaces (@prop:cw-projective, @prop:cw-lens). You also need the surface of a word (@prop:cw-word-surface) and compact sets in a complex (@thm:cw-compact-finite). From Chapters 2 and 4 you need the degree of a loop in the circle (@def:fgrp-loop-degree) and the lifting criterion (@thm:covr-lifting-criterion). From A2 you need rank and nullity in exact sequences (@cor:quo-alternating-sum), and from A3 the Schreier index formula (@prop:pres-schreier-index).
