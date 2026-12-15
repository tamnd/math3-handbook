---
title: The space $\mathbb{R}^n$
---

A drone flies over a field. Its place is three numbers $(x, y, z)$, and the temperature at that place is one number $T(x, y, z)$. The rate of a chemical reaction depends on the temperature, the pressure and the amounts of four substances: six numbers in, one number out. Multivariable calculus studies such functions, whose input is a point of $\mathbb{R}^n$ and whose output is a number or a point of $\mathbb{R}^m$. To speak of limits, derivatives and integrals of such functions, we must first say when two points of $\mathbb{R}^n$ are close. N1 did this on the line with $|x - y|$. In $\mathbb{R}^n$ there are several natural ways, and @fig:rn-unit-balls shows three of them.

::: figure fig:rn-unit-balls {fig=n2-unit-balls width=0.95}
The points at distance at most 1 from the origin of the plane, for three ways to measure: (a) the sum $|x| + |y|$, (b) the Euclidean length $\sqrt{x^2 + y^2}$, (c) the maximum $\max(|x|, |y|)$. The three sets differ, but each one lies inside a scaled copy of each other one. So the three ways agree on which points are close, and they give the same limits.
:::

This chapter sets up $\mathbb{R}^n$ as the space of the rest of the volume. It recalls points and vectors from A1, then the dot product, the Euclidean norm and the distance, with the inequalities of Cauchy-Schwarz and of the triangle. It then compares the Euclidean norm with the max norm and the 1-norm, and proves that all norms on $\mathbb{R}^n$ give the same notion of closeness. Linear maps get a size of their own, the operator norm, which bounds how much a map can stretch a vector; Chapter 4 uses it for the derivative, which is a linear map. The chapter ends with lines, planes and hyperplanes, the flat objects that later chapters use as tangent lines and tangent planes.

## Goals

After this chapter you can:

- compute the Euclidean norm, the max norm, the 1-norm and the distance of points of $\mathbb{R}^n$, and prove the Cauchy-Schwarz and the triangle inequalities;
- prove the inequalities between these norms, and explain why all norms on $\mathbb{R}^n$ give the same limits;
- compute or bound the operator norm of a linear map from its matrix, and use it to prove that linear maps are continuous;
- write lines, planes and hyperplanes with parametric and normal equations, and compute the distance from a point to a hyperplane.

## Prerequisites

From A1 you need vectors in $\mathbb{R}^n$ and their sums and multiples (@def:vector, @def:sum-and-multiple), and the dot product and the length (@def:dot-product, @def:length). You also need lines and planes (@def:line, @def:plane), linear maps and their matrices (@def:linear-map, @thm:matrix-of-map), and the spectral norm (@def:spectral-norm). From N1 you need the absolute value and the triangle inequality on the line (@def:reals-absolute-value, @thm:reals-triangle), the supremum (@def:reals-supremum), limits of sequences (@def:sequence-limit) and the Bolzano-Weierstrass theorem (@thm:bolzano-weierstrass).
