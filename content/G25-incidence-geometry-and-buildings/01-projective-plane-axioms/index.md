---
title: Axioms for projective planes
---

In a card game each card shows some pictures. Any two cards of the deck have exactly one picture in common, and the player who finds it first wins. How many cards can such a deck have? @fig:plax-deck shows a full answer for three pictures on a card. There are seven cards, and they are the seven lines of a projective plane.

::: figure fig:plax-deck {fig=g25-plax-deck width=0.95}
Left: seven cards with three pictures on each, where the pictures have the numbers 0 to 6. Any two cards share exactly one picture. Right: the same cards as the lines of a plane with seven points. The card 2, 3, 5 is the circle.
:::

G2 introduced the projective plane with three axioms and then worked with coordinates. This chapter stays with the axioms. It asks what they give without a field, a distance or a drawing. The answer has two sides. The axioms fix the numbers of points and lines, and they control the subplanes and the maps with many fixed points. But they do not give the figure of Desargues. We build one plane where the figure sometimes stays open, and one plane where it never closes.

## Goals

After this chapter you can:

- decide if a finite list of points and lines is a projective plane, from the list or from its incidence graph;
- prove that $v$ points that are not all on one line need at least $v$ lines, and find the cases with exactly $v$ lines;
- prove that Moulton's plane satisfies the axioms, and join two of its points by a line;
- build the free completion of a partial plane in stages, and prove that no figure of Desargues closes in it;
- bound the order of a subplane, and recognize a Baer subplane;
- find the centre and the axis of a collineation, and decide for a collineation of order two if it has them.

## Prerequisites

The chapter uses Chapter 8 of G2: the axioms of a [[projective-plane|projective plane]] (@def:rpp-projective-plane), the counts of points and lines (@thm:rpp-counts), the [[order-of-projective-plane|order]] (@def:rpp-order), [[projective-duality|duality]] (@thm:rpp-duality), and the extended plane of an affine plane (@thm:rpp-affine-completion). It uses the [[desargues-theorem|theorem of Desargues]] (@thm:rpp-desargues) as a statement that can fail. A [[collineation|collineation]] is defined in @def:pmap-collineation, and Moulton's plane in @ex:rpp-moulton-plane. From A5 it uses the fields $\mathbb{F}_q$, and from A3 it uses groups, the order of an element, commutators and normal subgroups. Words about graphs are defined here.
