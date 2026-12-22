---
title: Sheaves and locally ringed spaces
---

The line $y = 0$ touches the parabola $y = x^2$ at the origin, and the line $y = 1$ crosses it at two points. Move the second line down to the first one. The two points run together, and at the end there is one common point. This point does not tell you that the line is tangent. The equations do: they give the ring $k[x]/(x^2)$ for the first line and $k \times k$ for the second one, if $1 + 1 \ne 0$ in the field $k$. Both rings have dimension $2$ over $k$ (@fig:lrs-opening).

::: figure fig:lrs-opening {fig=g13-lrs-opening width=0.95}
The parabola $y = x^2$ with the lines $y = 0$ and $y = 1$, over a field $k$ in which $1 + 1 \ne 0$. Left: one point of contact and two points of intersection. Right: the ring $k[x]$ of the parabola and its two quotients, with a basis of each one over $k$.
:::

So we want a space with one point whose ring of functions is $k[x]/(x^2)$. The function $x$ on it has the value $0$ at the only point, and still it is not the function $0$. What is a space with functions, when a function is not determined by its values?

This chapter answers in two steps. A sheaf of rings gives a ring to each open set, and we learn to build such sheaves from small pieces. Then one condition gives back the values: each stalk must have exactly one maximal ideal. The result is a locally ringed space, and the schemes of Chapter 3 are of this kind.

## Goals

After this chapter you can:

- build a sheaf from its values on a basis of open sets, and glue sheaves along an open cover;
- find stalks and supports, and say what direct and inverse images do to an exact sequence;
- tell a morphism of locally ringed spaces from other morphisms of ringed spaces, and glue such spaces;
- use the value of a function, the open set $X_f$ and the idempotent functions;
- compute the sections of a sheaf on a finite space as the kernel of a matrix.

## Prerequisites

You need the [[sheaf|sheaves]] and [[stalk|stalks]] of F6, Chapter 12, which @sec:g13-recall lists with their labels, and the [[space-with-functions|spaces with functions]] of G7, Section 12.2. From A6 and A7 you need [[local-ring|local rings]], [[ring-localization|localization]] at a prime ideal and [[discrete-valuation-ring|discrete valuation rings]]. From G1 you need a [[topological-space|basis of a topology]] and [[top-connected-space|connected spaces]].
