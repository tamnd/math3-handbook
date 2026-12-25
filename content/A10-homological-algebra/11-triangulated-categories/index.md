---
title: Triangulated categories
---

What remains of kernels and exact sequences when homotopic morphisms are equal? Even a mono can stop being mono (@fig:tria-opening).

::: figure fig:tria-opening {fig=a10-tria-opening width=0.9}
The projection $\pi$ from the cone of $2\colon \mathbb{Z} \to \mathbb{Z}$, and its double. Left: no integer $s$ satisfies $2s = 1$, so $\pi$ is not $0$ in the homotopy category. Right: $s = 1$ satisfies $2s = 2$, so $2\pi = 0$ there.
:::

Kernels are lost, but triangles are left. This chapter takes them as axioms, and builds the quotients that Chapter 12 needs for the derived category.

## Goals

After this chapter you can:

- state the four axioms, and check them for the homotopy category with explicit formulas;
- use the long exact sequences of a triangle, and find its third object up to isomorphism;
- write the octahedron of two composable morphisms;
- compute with roofs, and decide when a roof is zero;
- form the quotient of a triangulated category by a subcategory, and say which objects become zero;
- explain why a cone is not a functor, and use a telescope in the place of a colimit.

## Prerequisites

You need the cone and its rotation from Chapter 2 (@def:lexh-cone, @thm:lexh-rotation), and the homotopy category from Chapter 1. From F6 we use additive categories (@def:abc-additive), adjoint functors and the Yoneda lemma. Two arguments use @cor:resl-complex-projective and @thm:drvf-lim.
