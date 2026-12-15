---
title: Continuous maps between metric spaces
---

In N1, a function $f$ on a set of real numbers is continuous at $x$ when $f(x')$ is close to $f(x)$ for all $x'$ close to $x$. The words close to need only a distance, so the same definition works for a map between any two metric spaces. This chapter makes that step. A map is continuous at $x$ when each ball about $f(x)$ contains the image of some ball about $x$, as in @fig:mcont-opening.

::: figure fig:mcont-opening {fig=n3-mcont-opening width=1}
A map $f$ from a metric space $X$ to a metric space $Y$, continuous at the point $x$. The dashed circle bounds the ball of radius $\varepsilon$ about $f(x)$. The shaded disc on the left is the ball of radius $\delta$ about $x$, and its image, the shaded oval on the right, lies inside the ball about $f(x)$.
:::

The new examples are maps on spaces of functions. Evaluation at a point and the integral are maps from $C[a, b]$ to $\mathbb{R}$, and whether they are continuous depends on the metric on $C[a, b]$. The chapter then shows that continuity depends only on the open sets. This leads to the maps that match the open sets of two spaces, the homeomorphisms, and to the properties that they keep.

On compact spaces, continuous maps behave as on the closed interval $[a, b]$ of N1. They send compact sets to compact sets, real functions take a largest and a least value, and continuity is uniform. The chapter measures uniform continuity with the modulus of continuity, and treats the Lipschitz and the Hölder maps, for which it is a power of the step. It ends with a function that is $0$ on one closed set and $1$ on another, built from the distances to the two sets.

## Goals

After this chapter you can:

- prove that a map between metric spaces is continuous, with balls, with sequences, or with the preimages of open sets;
- decide whether two metric spaces are homeomorphic in simple cases, and tell the topological properties from the others;
- prove that a continuous map sends compact sets to compact sets, and use this for maxima, minima and inverse maps;
- prove the theorem of Heine and Cantor on a compact metric space, and decide whether a map is Lipschitz or Hölder continuous;
- compute the modulus of continuity of a function, by hand or from samples;
- build a continuous function that separates two disjoint closed sets.

## Prerequisites

From Chapter 1 you need metric spaces, balls, the distance to a set, the space $C[a, b]$ with its two metrics, and the product metrics (@def:ms-metric-space, @def:ms-ball, @def:ms-distance-to-set, @prop:ms-distance-to-set-lipschitz, @prop:ms-l1-distance, @def:ms-product-metric). From Chapter 2 you need open and closed sets, limits, the closure, equivalent metrics and subspaces (@def:mtop-open-set, @def:mtop-closed-set, @def:mtop-limit, @thm:mtop-closed-sequential, @def:mtop-closure, @def:mtop-equivalent-metrics, @prop:mtop-relatively-open). From Chapter 4 you need compact sets, sequential compactness and the Lebesgue number (@def:cpt-compact, @thm:cpt-sequential-equivalence, @prop:cpt-closed-bounded, @prop:cpt-closed-subset, @thm:cpt-lebesgue-number). From N1 you need continuity and uniform continuity of real functions, the extreme value theorem and the intermediate value theorem (@def:continuous-at, @def:uniformly-continuous, @thm:extreme-value, @thm:heine-cantor, @thm:intermediate-value).
