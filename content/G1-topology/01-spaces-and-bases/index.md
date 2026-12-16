---
title: Topological spaces and bases
---

In N3 a set of a metric space is open when each of its points is the centre of a ball inside the set. These open sets obey three rules: the empty set and the whole space are open, each union of open sets is open, and each finite intersection of open sets is open (@thm:mtop-open-set-algebra). Many results of N3, Chapter 2 use these rules and never the distance.

::: figure fig:tsp-opening {fig=g1-tsp-opening width=0.8}
The topologies on three points, up to a change of names of the points. The grey shape is the whole space, and each coloured outline is an open set other than the empty set and the whole space. Under each drawing is the number of topologies of that shape. The nine numbers add up to 29.
:::

This chapter takes the three rules as axioms. A topology on a set is a family of subsets that obeys them, and its members are the open sets. Some topologies come from no metric. On a finite set the topologies can be listed and counted, as in @fig:tsp-opening. The chapter defines closed sets, closures, neighbourhoods and limits of sequences in this setting, and shows how a small family of sets, a basis or a subbasis, fixes a topology.

## Goals

After this chapter you can:

- check the axioms of a topology, and work with the discrete, indiscrete, cofinite, cocountable and order topologies;
- find the closure, the interior, the boundary and the limit points of a set;
- describe a topology by its closed sets, its closure operator, its neighbourhoods or a basis;
- compare two topologies by their bases;
- give a space in which sequences do not find the closure of a set;
- count the topologies on a small finite set by computer.

## Prerequisites

From N3, Chapter 2 you need the open and closed sets of a metric space, limit points, interior, closure and boundary, and limits of sequences (@def:mtop-open-set, @thm:mtop-open-set-algebra, @def:mtop-closed-set, @def:mtop-limit-point, @def:mtop-closure, @thm:mtop-closure-limits, @def:mtop-limit, @thm:mtop-closed-sequential). From F1 you need complements and the laws of De Morgan, countable sets and total orders (@def:complement, @prop:sets-de-morgan-families, @def:countable, @def:total-order). @sec:tsp-subbases uses the ordinals of F3, Chapter 3 (@def:wo-ordinal, @def:wo-successor, @def:wo-limit).
