---
title: "The fundamental group of the circle"
---

The circle type has one point and one loop. This chapter proves that its loops are the integers. Each loop goes some number of times around, and two loops with the same number are equal. The proof builds a family of types over the circle whose fiber is $\mathbb{Z}$, and lets the loop act on the fiber by the successor. A path then lifts to a walk on the integers, and the end of the walk is the winding number of the path. From this we get the homotopy groups of the circle, the maps of the circle to itself, and the loops of a bouquet of circles. @fig:scir-spiral shows the family as a spiral over the circle.

::: figure fig:scir-spiral {fig=f11-scir-spiral width=0.9}
The universal cover of the circle, drawn as a spiral. Over the point $\mathrm{base}$ the fiber is the column of integers. One trip around the circle moves a point of the fiber one floor up. A loop lifts to a path in the spiral, and the floor where the lift ends is the winding number of the loop.
:::

## Goals

After this chapter you can:

- define the homotopy groups of a pointed type, and compute them for a set and for a $1$-type;
- build the universal cover of the circle with univalence, and prove that its total space is contractible;
- prove that $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$ by the encode-decode method, and compute the winding number of a loop;
- compute the homotopy groups of the circle, and classify the maps of the circle to itself by their degree;
- describe the loops of a bouquet of circles by reduced words;
- compare the proof with the proof by covering spaces of Volume G5, and say what is still open.

## Prerequisites

You need Chapter 2: pointed types and loop spaces (@def:pths-pointed, @def:pths-loops), transport (@prop:pths-transport-laws, @thm:pths-transport-paths) and the [[encode-decode-method|encode-decode method]] (@def:pths-codes, @lem:pths-encode-decode). You need Chapter 3: equivalences on paths (@thm:eqvt-ap-equivalence) and the fundamental theorem of identity types (@thm:eqvt-fundamental-identity). You need Chapter 4: the [[univalence-axiom|univalence axiom]], transport along $\mathrm{ua}$ (@lem:uafe-transport-ua) and the successor equivalence (@ex:eqvt-successor). You need Chapter 5: sets and the theorem of Hedberg (@thm:ntyp-hedberg). You need Chapter 6: the [[circle-type|circle type]] and its maps out (@thm:hits-circle-universal), coequalizers (@prop:hits-coequalizer-universal), suspensions (@thm:hits-circle-suspension) and the families $P_{(X, e)}$ of the [[flattening-lemma|flattening lemma]] (@cor:hits-flattening-circle). You need Chapter 7: the truncations (@def:trnc-n, @thm:trnc-paths). From Volume G5 you need the fundamental group of the topological circle (@thm:fgrp-circle) for comparison, and no proof uses it.
