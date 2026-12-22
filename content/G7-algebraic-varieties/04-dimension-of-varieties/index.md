---
title: Dimension
---

In linear algebra each new equation removes one dimension or none. Two linear equations in space usually leave a line. For polynomials of higher degree we expect the same. But look at the two equations $xz = 0$ and $yz = 0$. They are independent, and still a whole plane satisfies both of them (@fig:vdim-opening). So counting equations is not enough. What is the dimension of a set of solutions, and how far can it be from the number that we expect?

::: figure fig:vdim-opening {fig=g7-vdim-opening width=0.62}
The common zeros of $xz$ and $yz$ in space: the plane $z = 0$ and the line $x = y = 0$. Two equations have cut out a part of dimension $2$ and a part of dimension $1$.
:::

This chapter gives every variety a dimension. The definition uses no coordinates: it counts how many irreducible closed sets fit strictly inside each other. The theorem that makes it computable says that this number is a transcendence degree, the number of independent functions on the variety. So we can find the dimension from the function field.

Two more ways follow. One goes through equations. Take a single equation that does not hold on the whole of an irreducible variety. Then every component of its zero set has dimension one less, or there are no zeros at all. With $m$ equations each component loses at most $m$. The other goes through maps. If a variety is spread over another one by a map, its dimension is the dimension of the base plus the dimension of a general fibre. With this theorem we can compute the dimension of a set of matrices without solving one equation. In Chapter 10 it will show that every cubic surface contains a line.

## Goals

After this chapter you can:

- find the dimension of a variety from chains, from its function field, from its equations and from a map;
- decide whether a morphism is finite, and project a projective variety onto a projective space by a finite map;
- estimate the dimension of an intersection, and show that two projective varieties must meet;
- use the theorem on the dimension of fibres, and use it to prove that a variety is irreducible;
- find the dimension of the variety of matrices of rank at most $r$;
- replace a variety by a hypersurface with the same function field;
- show that the twisted cubic is cut out by two surfaces, while its ideal needs three generators;
- guess a dimension from the number of points over finite fields, and say which theorem supports the guess.

## Prerequisites

From this book you need the first three chapters.

- Chapter 1: irreducible varieties and components, coordinate rings, products.
- Chapter 2: projective varieties, the affine cone, the projective Nullstellensatz, the twisted cubic.
- Chapter 3: morphisms, the closed image of a projective variety, the function field.

From A5 you need the [[transcendence-degree|transcendence degree]] (Chapter 11), and [[separable-extension|separable extensions]] with the [[primitive-element-theorem|primitive element theorem]] (Chapter 4). From A7 you need the [[krull-dimension|Krull dimension]] (Chapter 1), [[integral-element|integral elements]] and [[finite-algebra|finite algebras]] (Chapter 5), [[noether-normalization|Noether normalization]] (Chapter 6) and [[krull-principal-ideal-theorem|Krull's principal ideal theorem]] (Chapter 7).
