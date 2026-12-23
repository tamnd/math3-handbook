---
title: Separated and proper morphisms, the valuative criteria
---

A point moves on a line. At each time $t \ne 0$ it is at the place $t$. Where is it at the time $t = 0$? On the affine line it is at the origin. Now make small changes to the line, and only at the place where the point arrives (@fig:vlc-opening). If the line has two origins, then there are two answers. If the origin is taken away, there is no answer. On the projective line there is one answer, and this does not change when the motion is $1/t$ and the point runs to infinity.

::: figure fig:vlc-opening {fig=g13-vlc-opening width=0.95}
The same moving point in three schemes. Left: on the line with two origins it has two limits. Middle: on the line without the origin it has no limit. Right: on the projective line, drawn as a circle, it has one limit.
:::

In topology you know the two properties behind this. In a [[hausdorff-space|Hausdorff space]] a sequence has at most one limit, and in a [[top-compact-space|compact]] metric space each sequence has a subsequence with a limit. For schemes these words do not help. The Zariski topology of a line is not Hausdorff, and every affine scheme is quasi-compact. So we need other definitions. A morphism is *separated* if a certain diagonal is closed. It is *proper* if it is separated and of finite type, and if it maps closed sets to closed sets after every change of the base.

These definitions are easy to use in proofs and hard to test. The main results of the chapter give a test with moving points. A morphism is separated when each moving point has at most one limit, and proper when each has exactly one. The role of the time $t$ is played by the valuation rings of A7. You learn both criteria with full proofs, and use them for curves, for projective space and for points with rational coordinates.

## Goals

After this chapter you can:

- decide from the affine pieces of a scheme whether it is separated;
- use separatedness for intersections of affine open sets, for graphs and for the equality of two morphisms;
- test whether the image of a quasi-compact morphism is closed;
- find a valuation ring for a given specialization of points;
- state and prove the two valuative criteria, and say where each hypothesis is used;
- prove that finite morphisms are proper, and that a proper scheme over a field has few regular functions;
- extend a rational map from a normal curve to a proper scheme;
- compute the limit of a point of $\mathbb{P}^n$ over $k((t))$, and its reduction modulo a prime number.

## Prerequisites

You need Chapters 3, 4 and 5 of this book: the points of projective space over a local ring (@thm:schm-local-points), fibre products, base change and closed subschemes. Chapter 5 gives morphisms of finite type and finite morphisms. From A7 you need [[valuation-ring|valuation rings]] and discrete valuation rings (Chapter 10), above all @thm:dede-existence. The varieties of G7 (Chapters 3 and 12) give the classical examples.
