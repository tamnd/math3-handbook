---
title: Connectedness
---

The intermediate value theorem of N1 says that a continuous function on an interval takes each value between two of its values. Its proof used the completeness of $\mathbb{R}$, and it fails on a set with a gap, such as $[0, 1] \cup [2, 3]$. This chapter finds the property of the interval behind the theorem. A space is connected when it does not split into two disjoint nonempty open sets, as in @fig:mcon-opening.

::: figure fig:mcon-opening {fig=n3-mcon-opening width=1}
On the left, a connected set $A$ of the plane. On the right, a set $B$ of two pieces. The dashed discs $U$ and $V$ are open and disjoint, and each contains one piece, so they split $B$, and $B$ is not connected.
:::

The connected subsets of $\mathbb{R}$ are the intervals, and continuous maps send connected sets to connected sets. Together these two facts give the intermediate value theorem in each metric space. Each space falls apart into its largest connected pieces, the components. In $\mathbb{Q}$, in the Cantor set and in $\mathbb{Q}_p$ these pieces are single points.

A second form of the property asks that any two points be joined by a path, a continuous map from $[0, 1]$. This form is stronger, and the two forms agree for open sets of $\mathbb{R}^n$. The chapter ends with uses: connectedness tells apart spaces such as $\mathbb{R}$ and $\mathbb{R}^2$, or the letters T, O and X, which no homeomorphism can match.

## Goals

After this chapter you can:

- decide whether a set is connected, and find a separation of a set that is not;
- prove that the connected subsets of $\mathbb{R}$ are the intervals, and derive the intermediate value theorem from this;
- use images, unions with a common point and closures to show that sets are connected;
- find the components of a set, and the ε-components of a finite set with a program;
- tell connected sets from path-connected sets, with the topologist's sine curve as the example;
- use connectedness and cut points to show that two spaces are not homeomorphic.

## Prerequisites

From Chapter 2 you need open and closed sets, the closure, and the open sets of a subspace (@def:mtop-open-set, @def:mtop-closed-set, @def:mtop-closure, @thm:mtop-closure-limits, @prop:mtop-relatively-open). From Chapter 4 you need compact sets and the Cantor set (@def:cpt-compact, @thm:cpt-cantor-set). From Chapter 5 you need continuous maps and homeomorphisms (@def:mcont-continuous, @thm:mcont-open-preimage, @def:mcont-homeomorphism, @def:mcont-topological-property). From N1 you need the supremum, intervals and the intermediate value theorem (@def:reals-supremum, @def:reals-interval, @thm:intermediate-value).
