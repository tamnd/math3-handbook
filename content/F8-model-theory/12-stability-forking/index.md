---
title: Stability and forking
---

Write a table for the relation $a < b$ on the numbers $1$ to $5$, with a row for each $a$ and a column for each $b$. Put a $1$ where $a < b$ and a $0$ elsewhere. The ones form a staircase, and with more numbers the staircase gets longer. @fig:stbl-opening shows the table, and beside it the same relation as a graph between two rows of points.

::: figure fig:stbl-opening {fig=f8-stbl-opening width=0.95}
The relation $a < b$ on the numbers $1$ to $5$ as a table and as a graph with a row for $a$ and a row for $b$. The picture stops at $5$, and the relation on $\mathbb{N}$ does not stop.
:::

Now do the same in a plane over a field. Choose $n$ points for the rows and $n$ lines for the columns, and put a $1$ where the point lies on the line. The points and the lines are yours to choose. You can make a staircase with three rows and three columns. You can never make one with four rows and four columns. Section 12.1 proves this, and it proves a bound for each polynomial equation.

A formula whose staircases have a bound is called stable. A theory is stable if each of its formulas is. This one condition on tables has strong effects. Types become rare, because over a set $A$ a stable formula has at most $\lvert A \rvert$ of them if $A$ is infinite. Each type gets a definition, a formula that tells which conditions belong to it. And each type over a model extends to a larger set in one best way. From this comes a notion of independence that covers linear independence in vector spaces and algebraic independence in fields.

Section 12.1 collects examples with a bound. Sections 12.2 to 12.4 define stability and prove that several conditions are equivalent to it. Sections 12.5 to 12.7 extend types, define forking and build the notion of independence. Section 12.8 draws a map of the theories that are not stable. Section 12.9 uses the bound for finite graphs.

## Goals

After this chapter you can:

1. find staircases for a formula, or bound their length;
2. show that a theory is stable, by its formulas or by the number of its types;
3. write down the definition of a type over a model of a stable theory;
4. find heirs and coheirs of a type, and decide if a formula divides over a set;
5. compute with independence over a model, and compare it with the rank;
6. place a theory on the map by its order property, its independence property and its strict order property;
7. split a finite graph with a bound on its staircases into good sets.

## Prerequisites

From Chapter 1 you need [[definable-set|definable sets]] with parameters and elementary extensions (@thm:mstr-elementary-chain, @thm:mstr-downward). From Chapter 2 you need [[indiscernible-sequence|indiscernible sequences]] (@def:cpct-indiscernible, @thm:cpct-indiscernibles) and Ramsey's theorem (@thm:cpct-infinite-ramsey). From Chapter 7 you need [[complete-type|complete types]] (@def:mtyp-type, @prop:mtyp-realize) and, from Section 12.5 on, the [[big-model|big model]] (@def:mtyp-big-model, @thm:mtyp-automorphisms). From Chapter 10 you need the [[morley-rank|Morley rank]] and ω-stable theories (@prop:morr-type-formula, @thm:morr-totally-transcendental). Compactness is @thm:lsk-compactness from F2, and the rules for infinite cardinals come from F3 (@thm:crd-hessenberg, @prop:crd-power-laws).
