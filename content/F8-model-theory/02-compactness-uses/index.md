---
title: Compactness and its first uses
---

A map has infinitely many countries, and we want to color it with four colors such that neighbors get different colors. Replace each country by a point and join neighbors by a line. The result is an infinite graph, and @fig:cpct-opening shows a part of it. Each finite piece can be colored, and three pieces with their colorings stand on the right.

::: figure fig:cpct-opening {fig=f8-cpct-opening width=0.95}
Left: a part of an infinite graph in the plane, with three finite pieces. Right: the three pieces with a coloring for each. The numbers are the colors. The point $v$ lies in the first two pieces, and it has the color 1 in one coloring and the color 3 in the other. The picture leaves out the rest of the graph, and all other colorings of the pieces.
:::

The colorings do not fit together. At the point $v$ the first piece says 1 and the second says 3. A larger piece has colorings of its own, and none of them has to continue the ones that we have. So it is not enough to take the union of what we know about the pieces. Is there still one coloring of the whole graph?

There is, and no pattern in the graph is needed. We write the conditions on a coloring as first-order sentences, one small sentence for each condition. A finite set of these sentences speaks about a finite piece, so it has a model. By the compactness theorem all the sentences together have a model, and the coloring is read off from it.

This chapter uses the argument in each of its sections. The first three sections find objects: a coloring, a linear order, an order on a group. Sections 2.4 and 2.5 ask how the form of the axioms of a theory shows in the class of its models. Sections 2.6 and 2.7 join two theories, and they show that a hidden definition can be made explicit. Sections 2.8 and 2.9 find order in infinite sets and in infinite sequences. Chapter 11 builds models from the sequences of the last section.

## Goals

After this chapter you can:

- prove a statement about an infinite object from the same statement about its finite parts;
- recognize when such a proof fails, and say what it does not give;
- decide in examples if a group has an order that the multiplication keeps;
- decide if a theory has universal axioms, or axioms of the form "for all there is";
- amalgamate two elementary extensions of one structure, and find a common model of two theories;
- find an interpolant in an example, and show that a predicate has no definition;
- prove the theorem of Ramsey, and get its finite form by compactness;
- find an indiscernible sequence of each order type in an elementary extension.

## Prerequisites

From F2 you need the [[compactness-theorem|compactness theorem]] (@thm:lsk-compactness) and its form for consequences (@cor:lsk-compactness-consequence). From Chapter 1 you need new constants (@lem:mstr-new-constants), diagrams (@prop:mstr-diagram), the extension of partial elementary maps (@thm:mstr-extend-map) and unions of elementary chains (@thm:mstr-elementary-chain). Section 2.3 uses the structure of finitely generated abelian groups (@cor:fab-torsion-free) and presentations of groups (@def:pres-presentation). Section 2.4 uses the [[field-of-fractions|field of fractions]] (@def:idom-field-of-fractions). Section 2.8 starts from the theorem of Ramsey for pairs in F3 (@thm:club-ramsey).
