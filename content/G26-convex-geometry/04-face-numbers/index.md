---
title: Face lattices and face numbers
---

A cube has $8$ vertices, $12$ edges and $6$ square faces, and $8 - 12 + 6 = 2$. This chapter asks what such counts can be. The faces of a polytope, ordered by inclusion, form a finite lattice. Each interval in it is again the lattice of a polytope, and polarity turns it upside down. These facts make induction on the dimension possible.

The first main tool is a shelling. A line through a polytope, followed out to infinity and back from the other side, meets the planes of the facets in an order. Bruggesser and Mani showed that this order builds the boundary one facet at a time. Each new facet meets the earlier ones in a piece that is built in the same way, one dimension lower. Euler's relation $\sum_i (-1)^i f_i = 1 - (-1)^d$ follows by induction, and it is the only linear relation that holds for all polytopes of a dimension.

The second tool is a general linear function on a simple polytope. Count at each vertex the edges that go down. The numbers $h_i$ of vertices with $i$ edges down do not depend on the function, and $h_i = h_{d-i}$. With these numbers we prove McMullen's upper bound theorem: among the polytopes of dimension $d$ with $n$ vertices, the cyclic polytope has the most faces of each dimension.

In dimension $3$ we find all triples $(V, E, F)$ of polytopes. The chapter ends with the graph of a polytope: Balinski's theorem on its connectivity, and Kalai's proof that the graph of a simple polytope determines all its faces.

::: figure fig:fltc-region {fig=g26-fltc-region width=0.8}
The pairs $(V, F)$ of numbers of vertices and facets of polytopes of dimension $3$, for $V, F \le 12$. A dot marks a pair that occurs. The dots fill the region between the lines $F = 2V - 4$ and $V = 2F - 4$, and $E = V + F - 2$ at each dot.
:::

## Goals

After this chapter you can:

- find the face lattice and the f-vector of a small polytope, and use intervals and polarity to study it;
- order the facets of a polytope by a line shelling, and prove Euler's relation by induction;
- compute the h-vector of a simple or a simplicial polytope from a linear function, and use the Dehn-Sommerville relations;
- decide which triples $(V, E, F)$ belong to polytopes of dimension $3$;
- find the facets of a cyclic polytope with Gale's condition, and compute its f-vector;
- state and prove the upper bound theorem, and state the g-theorem;
- prove Balinski's theorem, and reconstruct a simple polytope from its graph.

## Prerequisites

From Chapter 1 of this book you need affine hulls and dimension (@def:cvxh-affine-hull), the relative interior (@def:cvxh-relative-interior, @prop:cvxh-relative-interior) and convex combinations (@prop:cvxh-combinations). From Chapter 2 you need the support function and the faces $F(K, u)$ (@def:cbod-support-function).

From Chapter 3 you need the main theorem (@thm:pltp-main), faces and their rows (@def:pltp-face, @lem:pltp-normal-cone, @prop:pltp-faces) and facets (@thm:pltp-facets). You also need the polar polytope and its faces (@thm:pltp-polar, @prop:pltp-polar-faces), simple and simplicial polytopes (@def:pltp-simple, @prop:pltp-simple-simplicial), ridges (@prop:pltp-ridge), the permutahedron (@prop:pltp-permutahedron) and the facets of the cross-polytope (@exr:pltp-cross-facets).

From A1 you need the rank of a matrix (@def:rank) and the Vandermonde matrix (@prop:lsq-vandermonde). From F1 you need induction and the binomial coefficients (@def:binomial-coefficient, @thm:binomial-theorem).
