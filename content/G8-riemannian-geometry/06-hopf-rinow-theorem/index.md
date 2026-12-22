---
title: The Hopf-Rinow theorem
---

Remove the origin from the plane, and walk from $(-1, 0)$ to $(1, 0)$. You can come as close to the length $2$ as you like, but no path has the length $2$. @fig:hori-opening shows some paths. On the whole plane, on a sphere and on a flat torus each two points have a shortest path between them.

::: figure fig:hori-opening {fig=g8-hori-opening width=0.85}
Four curves from $p = (-1, 0)$ to $q = (1, 0)$ in the plane without the origin. They go through $(0, h)$ with $h = 1$, $0.5$, $0.25$ and $0.1$, and their lengths are $2.828$, $2.236$, $2.062$ and $2.010$. The infimum of the lengths is $2$, but the segment of length $2$ goes through the missing point.
:::

What is wrong with the punctured plane? Some geodesics stop after a finite time. Some Cauchy sequences have no limit. Some closed and bounded sets are not compact. The theorem of Hopf and Rinow says that these three faults are one fault. Without it, each two points of a connected manifold have a shortest geodesic.

Sections 6.1 and 6.2 give the example and the definition, and Section 6.3 proves the theorem. Section 6.4 shows which manifolds are complete, and makes a metric complete by a factor. Section 6.5 proves a form of the theorem for metric spaces. The other sections use the theorem: for coverings (6.6), for rays and closed geodesics (6.7), and for maps that keep distances (6.8). At the end a program finds shortest loops (6.9).

## Goals

After this chapter you can:

- decide whether a Riemannian manifold is complete;
- prove the theorem of Hopf and Rinow from the lemma of Gauss;
- find a complete metric and a bounded metric in each conformal class;
- prove the theorem for length spaces by midpoints;
- prove that a local isometry from a complete manifold to a connected one is a covering map;
- find rays, and closed geodesics as shortest loops;
- prove that a map that is onto and keeps distances is an isometry;
- shorten a loop by a program, and say what the result proves.

## Prerequisites

Chapter 3 of this book: the [[riemannian-exponential-map|exponential map]], the lemma of Gauss, short geodesics and uniformly normal neighbourhoods. Chapter 1: the distance, quotients, and left-invariant metrics. From G4: partitions of unity and the embedding of a compact manifold in $\mathbb{R}^N$. From G5: coverings and the lifting of paths. From G1: compact metric spaces and Ascoli's theorem.
