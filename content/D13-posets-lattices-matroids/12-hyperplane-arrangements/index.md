---
title: "Hyperplane arrangements and the characteristic polynomial"
---

A finite set of hyperplanes in a vector space is a hyperplane arrangement. Its intersections, ordered by reverse inclusion, form a poset, and the Möbius function of this poset gives the characteristic polynomial of the arrangement. For hyperplanes through one point the poset is a geometric lattice, and the polynomial is that of Chapter 9. This chapter computes the polynomial in four ways: from the Möbius function, from a sum over subsets, by deletion and restriction, and by a count of points over finite fields. Graphs give the braid arrangement and the chromatic polynomial. Shifted copies of the braid hyperplanes give the Shi and Catalan arrangements, whose polynomials have integer roots. Supersolvable and free arrangements explain such roots. @fig:har-cuts shows the smallest example: three lines in the plane, and the posets of their intersections.

::: figure fig:har-cuts {fig=d13-har-cuts width=0.95}
Top row: three lines $a$, $b$, $c$ in the four positions of @sec:har-opening, from case 1 on the left to case 4 on the right. Bottom row: the plane, the lines and their points of intersection in each case. A segment joins two of them when the upper one lies inside the lower one and nothing lies between them.
:::

## Goals

After this chapter you can:

- decide whether an arrangement is central, essential or in general position, and find an essential form;
- draw the intersection poset of a small arrangement, and compute its characteristic polynomial from the Möbius function and from Whitney's sum over the central subsets;
- use deletion and restriction, and the cone over an arrangement, to compute characteristic polynomials;
- prove that the points of $\mathbb{F}_p^n$ off the hyperplanes number $\chi(\mathcal{A}, p)$ for all but finitely many primes, and use this to find $\chi$ by counting;
- identify the graphical arrangement of a graph with its bond lattice and its chromatic polynomial;
- count the points off the Shi and Catalan arrangements with seatings at a round table;
- factor $\chi$ with a modular chain, and state Terao's theorem on free arrangements.

## Prerequisites

From Chapter 9 you need geometric lattices and lattices of flats (@def:glt-geometric, @def:glt-lattice-of-flats, @thm:glt-correspondence, @prop:glt-intervals), the characteristic polynomial (@def:glt-characteristic), the bond lattice and the chromatic polynomial (@prop:glt-examples, @prop:glt-chromatic), and modular chains (@def:glt-supersolvable, @cor:glt-supersolvable, @prop:glt-chordal). From Chapter 8 you need vector matroids and cycle matroids (@prop:mtd-vectors, @prop:mtd-graphs, @eq:mtd-graph-rank). From D2 Chapter 9 you need the Möbius function, its recursion and inclusion and exclusion (@def:mob-mobius, @eq:mob-recursion, @prop:mob-inclusion-exclusion). From A1 you need rank, dimension and determinants over a field (@thm:rank-nullity, @thm:row-rank-column-rank, @cor:consistency, @thm:det-invertible, @thm:det-formula). @sec:har-supersolvable uses chordal graphs of D3 Chapter 5 (@def:vcol-chordal, @thm:vcol-chordal-peo).
