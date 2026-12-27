---
title: Morley rank and totally transcendental theories
---

Take the plane $\mathbb{C}^2$ and three definable subsets of it: a point, the curve $y = x^2$, and the plane itself. A point has dimension $0$, the curve has dimension $1$ and the plane has dimension $2$. The usual reason comes from algebra or from geometry. There is also a reason that only counts. The plane has infinitely many disjoint curves in it, and the curve has infinitely many disjoint points in it. @fig:morr-opening shows both.

::: figure fig:morr-opening {fig=f8-morr-opening width=0.95}
A point, a curve with some of its points, and a plane with some of the disjoint curves $y = x^2 + c$. The picture shows real points only. The sets of the text live in $\mathbb{C}^2$, and each family goes on without end.
:::

Morley turned this count into a definition that needs no algebra. A nonempty definable set has rank at least $0$. It has rank at least $\alpha + 1$ if it contains infinitely many disjoint definable sets of rank at least $\alpha$. The number that comes out is an ordinal, or there is no bound at all. In $\mathbb{C}^2$ it gives $0$, $1$ and $2$ for the three sets above.

This chapter builds the rank and uses it. A definable set with a rank splits into finitely many parts that cannot be split again, and their number is the degree. In a countable language every formula has a rank exactly when there are only countably many types over each countable set. The simplest infinite sets, those of rank $1$ and degree $1$, carry a dimension with bases, as vector spaces do. For groups and fields the rank is a strong condition. An infinite field with a rank is algebraically closed.

Section 10.1 counts disjoint parts in examples. Section 10.2 defines the rank, and Section 10.3 defines the degree and the rank of a type. Section 10.4 compares the rank with the number of types. Section 10.5 studies strongly minimal sets, and Section 10.6 builds bases in them. Section 10.7 proves that the rank of a tuple in a strongly minimal theory is its dimension. Section 10.8 turns to groups. Section 10.9 proves the theorem of Macintyre on fields.

## Goals

After this chapter you can:

1. compute the Morley rank and the Morley degree of a definable set in examples;
2. find the formula that fixes a type among the types of its rank;
3. decide if a theory is ω-stable, and prove that it is not by a tree of formulas;
4. show that a set is strongly minimal, and find bases and dimensions in it;
5. use the rank as a dimension, and compute it in families;
6. use descending chains, the connected component and the degree for groups and fields with a rank.

## Prerequisites

From Chapter 1 you need [[partial-elementary-map|partial elementary maps]] (@def:mstr-partial-elementary), the [[model-theoretic-algebraic-closure|algebraic closure in a structure]] (@def:mstr-closure) and its rules (@prop:mstr-closure-rules). From Chapter 5 you need the definable subsets of an algebraically closed field (@cor:acfm-line). From Chapter 7 you need types and how to realize them (@prop:mtyp-realize), and $\aleph_0$-saturated models (@def:mtyp-saturated, @lem:mtyp-extend-one). From F2 you need König's lemma (@thm:psc-konig). From F3 you need [[ordinal|ordinals]], and Zorn's lemma (@thm:cho-zorn). Section 10.9 uses the fundamental theorem of Galois theory (@thm:ftgt-fundamental) and Hilbert's Theorem 90 (@thm:kumm-hilbert90) from A5.
