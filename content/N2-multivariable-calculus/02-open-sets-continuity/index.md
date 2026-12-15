---
title: Open sets, limits and continuity
---

A weather map shows the air pressure as a function of two variables, the longitude and the latitude. A forecaster reads the map near a point: if the pressure at one city is high, the pressure at the cities around it is high too. This is continuity, and it needs a notion of "around a point" in the plane. On the line that notion is an interval $(a - r, a + r)$. In $\mathbb{R}^n$ it is a ball, the set of points at distance less than $r$ from the centre. @fig:top-open-closed shows a ball without its edge, a ball with its edge, and a set that is neither open nor closed.

::: figure fig:top-open-closed {fig=n2-open-closed width=0.95}
Three sets of the plane. (a) The open disc $x^2 + y^2 < 1$: its edge, drawn dashed, does not belong to it, and each of its points has a small disc around it inside the set. (b) The closed disc $x^2 + y^2 \le 1$, with its edge. (c) The disc with only the upper half of its edge: it is neither open nor closed.
:::

This chapter carries the topology of the line from N1 to $\mathbb{R}^n$. Balls give open and closed sets, and with them the interior, the closure and the boundary of a set. Sequences of points converge when each coordinate converges, so most theorems on sequences of N1 carry over coordinate by coordinate. The Bolzano-Weierstrass theorem holds in $\mathbb{R}^n$, and it gives the compact sets: by the Heine-Borel theorem, they are the closed and bounded sets. Limits and continuity of functions of several variables come next, with a warning: a function can have the limit 0 along each line through a point and still have no limit there. The two theorems of N1 on continuous functions on $[a, b]$ become theorems on compact sets: a continuous function has a maximum and is uniformly continuous there. The chapter ends with path-connected sets, where the intermediate value theorem holds.

## Goals

After this chapter you can:

- decide whether a set of $\mathbb{R}^n$ is open, closed, bounded or compact, and find its interior, closure and boundary;
- compute limits of sequences in $\mathbb{R}^n$ coordinate by coordinate;
- prove that a function of several variables is continuous, or that a limit does not exist, with two paths of approach;
- use the extreme value theorem on compact sets and the intermediate value theorem on path-connected sets.

## Prerequisites

From Chapter 1 you need the Euclidean norm and the distance (@def:euclidean-norm, @def:distance-rn), the bound of a coordinate by the norm (@eq:rn-coordinate-bound), and the equivalence of norms (@thm:norms-equivalent). From N1 you need limits of sequences (@def:sequence-limit), subsequences and the Bolzano-Weierstrass theorem (@def:subsequence, @thm:bolzano-weierstrass), nested intervals (@prop:reals-nested-intervals), and Cauchy sequences (@thm:cauchy-criterion). You also need continuity and the sequential criterion (@def:continuous-at, @thm:sequential-criterion), and the intermediate value, extreme value and Heine-Cantor theorems (@thm:intermediate-value, @thm:extreme-value, @thm:heine-cantor).
