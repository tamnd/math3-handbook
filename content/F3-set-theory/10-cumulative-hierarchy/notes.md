---
title: Notes
---

## History

Ernst Zermelo published the cumulative hierarchy in 1930, in a paper on the models of his axioms [@zermelo1930]. The paper takes in both replacement and foundation, and it studies the inaccessible cardinals as the heights of these models. Wacław Sierpiński and Alfred Tarski introduced the same cardinals in the same year. The name "von Neumann hierarchy" is common, but Zermelo's paper is the first publication of the hierarchy. Von Neumann proved in 1928 that definitions by transfinite recursion work in set theory, the tool that the stages need.

Azriel Lévy studied reflection principles in 1960, in a paper on axiom schemata of strong infinity [@levy1960]. Richard Montague studied reflection in 1961, in a paper on Fraenkel's axiom of replacement [@montague1961]. So the theorem of Section 10.6 is often called the Lévy-Montague reflection principle.

## Where it goes

The stages make it possible to talk about models of ZFC inside ZFC. F9 builds new models of ZFC by forcing, and it starts from models that are sets, as the stages $V_\kappa$ of Section 10.5 are. The inaccessible cardinals are the first of the large cardinals, which give a scale of axioms of strong infinity. The measurable cardinals of Chapter 9 are far above them. The reflection principle is the basis of many of these axioms. In Lean, the universes play the part of inaccessible cardinals, as Section 10.7 and Chapter 11 show.

## Other books

Jech [@jech2003] and Kunen [@kunen2011] treat the cumulative hierarchy, the rank, the inaccessible cardinals and the reflection principle.
