---
title: The Lefschetz fixed point theorem
---

A map of a space to itself may move every point, or it may fix some. This chapter reads the answer from homology. The map $z \mapsto z^3$ of the circle fixes the two points $1$ and $-1$. Drawn on the square of angles, its graph crosses the diagonal twice (@fig:lef-opening), and the number $2$ is the size of the trace sum $1 - 3$ on homology.

::: figure fig:lef-opening {fig=g5-lef-opening width=0.55}
The map $z \mapsto z^3$ of the circle, drawn on angles: the point $e^{2 \pi i t}$ goes to $e^{2 \pi i \cdot 3t}$, so the graph is $3 t$ modulo $1$ for $0 \le t < 1$. It crosses the diagonal at $t = 0$ and $t = \frac{1}{2}$. The corners $(0, 0)$ and $(1, 1)$ are the same point of the torus of pairs.
:::

Section 12.1 counts the fixed points of some maps by hand. Section 12.2 defines the Lefschetz number $L(f)$ by traces on rational homology, and proves that the cells compute it. Section 12.3 replaces a map of simplicial complexes by a simplicial map. Section 12.4 proves the theorem: if $L(f) \neq 0$, then $f$ has a fixed point. Section 12.5 counts the fixed points of the linear maps of a torus, and Section 12.6 turns the theorem into statements on the Euler characteristic. Section 12.7 counts periodic points.

## Goals

After this chapter you can:

- compute the Lefschetz number of a map from its action on homology, or from a cellular chain map, by hand and with the Go package `lefschetz`;
- prove the Hopf trace formula and the simplicial approximation theorem;
- prove the Lefschetz fixed point theorem, and deduce from it the theorem of Brouwer and the fixed point property of $\mathbb{R}P^{2n}$ and $\mathbb{C}P^{2n}$;
- count the fixed points of a linear map of the torus $T^n$ by $|\det(I - A)|$;
- show that a flow on a space with $\chi \neq 0$ has a fixed point, and bound the free actions of finite groups on spheres.

## Prerequisites

From Chapter 8 you need degrees and local degrees (@def:cell-degree, @thm:cell-degree-properties, @lem:cell-local-sum), the antipodal map (@prop:cell-antipodal), cellular maps and their chain maps (@def:cell-cellular-map), and the Euler characteristic (@thm:cell-euler-invariance, @prop:cell-covering-euler). From Chapter 10 you need the rings of $\mathbb{C}P^n$ and $T^n$ (@thm:cup-projective, @prop:cup-tn), and from Chapter 9 the universal coefficient theorem (@thm:coh-uct-homology). From Chapter 7 you need barycentric subdivision (@def:exc-subdivision, @lem:exc-diameter), and from Chapter 6 simplicial complexes (@def:shom-simplicial-complex). From A1 you need the trace (@def:trace), from A3 the Smith normal form (@thm:fab-smith), and from N3 the Lebesgue number (@thm:cpt-lebesgue-number).
