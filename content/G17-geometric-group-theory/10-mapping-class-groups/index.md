---
title: "Mapping class groups"
---

Cut a belt along its middle line, turn one of the two halves once around, and glue again. Each point of the two edges is back at its old place. But a line drawn across the belt now runs once around it (@fig:mcgs-opening). Can you undo this by sliding the points of the belt, while the edges stay fixed?

::: figure fig:mcgs-opening {fig=g17-mcgs-opening width=1.0}
An annulus with three segments from the inner to the outer circle, and their images under a twist. Whoever walks along a segment turns left when he meets the coloured middle circle, goes once around, and then goes on. The boundary points stay fixed.
:::

The answer is no, and the obstruction is an integer. If we ask the same question for a closed surface, the answer is a group: the homeomorphisms of the surface, where two of them count as equal if one can be moved into the other. This is the mapping class group. For the torus it is the group $\mathrm{SL}(2, \mathbb{Z})$. For larger genus it is not a group of integer matrices that we could write down, but its elements still can be studied by what they do to curves.

## Goals

After this chapter you can:

- count the crossings that two curves on a surface cannot avoid;
- describe a homeomorphism up to motion by its images of a few curves;
- compute with Dehn twists, as maps, as words and as matrices;
- prove that finitely many twists generate the group, and that for genus at least $3$ it has no abelian quotient;
- show that a graph of arcs is hyperbolic, with one explicit constant;
- decide by its trace what a mapping class of the torus does.

## Prerequisites

From Chapter 1 you need groups of integer matrices (@prop:wmet-integer-matrices), from Chapter 4 hyperbolic spaces (@def:hypg-hyperbolic), the ping-pong lemma (@lem:hypg-ping-pong) and @cor:hypg-no-plane, and from Chapter 6 the structure of $\mathrm{SL}(2, \mathbb{Z})$ (@thm:bsth-sl2). From G5 we use covering spaces (@thm:covr-lifting-criterion, @thm:covr-universal), the classification of compact surfaces (@thm:cw-classification) and first homology (@thm:shom-hurewicz).

Products of maps are read from right to left: $fg$ means first $g$, then $f$. All surfaces are oriented, and in the pictures the orientation is the usual one of the page, so that left and right make sense. Curves are tame: near each of its points a curve looks like a line in the plane, and near each crossing two curves look like two lines.
