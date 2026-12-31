---
title: "Lattices, closure and fixed points"
---

The subgroups of a group, the subspaces of a vector space, the closed sets of a space and the equivalence relations on a set are four families with one shape. Each is ordered by inclusion. Each pair of members has a least member above both and a greatest member below both. In three of the families, the least member above both is often not the union. This chapter makes that shape into the definition of a lattice. It then proves the theorem of Knaster and Tarski on fixed points, and it shows how closure rules and relations between two sets produce complete lattices. @fig:ltc-opening shows the four families.

::: figure fig:ltc-opening {fig=a14-ltc-opening width=0.83}
Four families, ordered by inclusion, with the least member at the bottom and the largest member at the top. Top row: the six subgroups of the symmetric group $S_3$, and the subspaces of the plane $\mathbb{R}^2$ with three of its infinitely many lines. Bottom row: the closed sets of a topology on $\{1, 2, 3\}$, and the five equivalence relations on $\{1, 2, 3\}$, each drawn as its partition into classes.
:::

## Goals

After this chapter you can:

- compute joins and meets in lattices of divisors, partitions, subgroups and closed sets, and prove that the order definition and the algebraic definition of a lattice agree;
- decide whether a lattice is complete, and find the joins and meets of a complete lattice of closed sets;
- prove the fixed point theorem of Knaster and Tarski, find least fixed points by iteration, and use the theorem to prove the theorem of Schröder and Bernstein;
- turn a closure operator into a closure system and back, and decide whether a closure operator is algebraic;
- find the compact elements of a complete lattice, and represent each algebraic lattice as a lattice of closed sets;
- compute the closed sets of a polarity, and build the Dedekind-MacNeille completion of a finite ordered set.

## Prerequisites

You need [[partial-order|partial orders]], upper bounds and [[least-upper-bound|least upper bounds]] (@def:partial-order, @def:least-upper-bound) from F1. You also need the [[power-set|power set]] (@def:power-set) from F1, with [[equivalence-relation|equivalence relations]] and [[partition|partitions]] (@thm:equivalence-partition). The examples use the [[subgroup-lattice|lattice of subgroups]] of a group (@def:cos-subgroup-lattice) from A3. They also use the closure in a topological space (@def:tsp-closure) from G1, and the [[supremum]] of a bounded set of real numbers from N1. @sec:ltc-knaster-tarski uses the [[fixed-point|fixed points]] of a map, and @exr:ltc-transfinite uses the [[ordinal|ordinals]] and [[transfinite-recursion|transfinite recursion]] of F3.
