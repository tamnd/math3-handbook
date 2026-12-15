---
title: Surfaces and surface integrals
---

A curve in space is the image of an interval under a map $\boldsymbol{\gamma}(t)$. A surface is the image of a region of the plane under a map $\mathbf{r}(u, v)$ with two parameters. The sphere of radius $a$ is the image of the rectangle $[0, \pi] \times [0, 2\pi]$ under spherical coordinates, and a cylinder is the image of a rectangle under cylindrical coordinates. The graph of a function $f(x, y)$ is the image of its domain under $(x, y) \mapsto (x, y, f(x, y))$.

In Chapter 3 we computed the length of a curve as $\int \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$: the velocity stretches a small piece $dt$ of the interval into a piece of length $\lVert \boldsymbol{\gamma}' \rVert \, dt$ of the curve. For a surface the two partial derivatives $\mathbf{r}_u$ and $\mathbf{r}_v$ play the part of the velocity. A small rectangle $du \, dv$ of the domain becomes a curved piece of the surface that is close to the parallelogram on $\mathbf{r}_u \, du$ and $\mathbf{r}_v \, dv$, as @fig:surf-area-element shows. By A1, the area of that parallelogram is the length of the cross product $\mathbf{r}_u \times \mathbf{r}_v$. So the area of the surface is
$$ \iint_D \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, du \, dv . $$

::: figure fig:surf-area-element {fig=n2-surface-area-element width=0.95}
The area element. On the left, a small rectangle of the sides $\Delta u$ and $\Delta v$ in the parameter domain. On the right, its image on the surface, a curved piece with the corner $\mathbf{r}(u_0, v_0)$, and the parallelogram on $\Delta u \, \mathbf{r}_u$ and $\Delta v \, \mathbf{r}_v$ in the tangent plane. The area of the parallelogram is $\lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, \Delta u \, \Delta v$.
:::

The cross product $\mathbf{r}_u \times \mathbf{r}_v$ is also orthogonal to the surface, and its direction gives the surface a side. With it we define the flux of a vector field through a surface: the amount of a fluid that crosses the surface in unit time. Flux needs a choice of side, and we see that some surfaces, such as the Möbius band, do not allow a continuous choice. At the end we show that area and flux do not depend on the parametrization, only on the surface and its side.

This chapter prepares Chapter 15. The theorem of Stokes turns the flux of a curl through a surface into a line integral around its edge. The theorem of Gauss turns the flux through a closed surface into a triple integral over the solid inside it.

## Goals

After this chapter you can:

- parametrize graphs, spheres, cylinders, cones, tori and surfaces of revolution, and decide whether a parametrization is regular;
- compute the normal vector $\mathbf{r}_u \times \mathbf{r}_v$ and the tangent plane of a parametrized surface;
- compute the area of a surface, and explain why inscribed polyhedra do not define it;
- compute surface integrals of functions, such as the mass and the centre of mass of a thin shell;
- orient a surface, compute the flux of a vector field through it, and explain why the Möbius band has no orientation;
- prove that area and flux do not depend on the parametrization.

## Prerequisites

From A1 you need the cross product, its length as the area of a parallelogram, and the triple product (@def:cross-product, @prop:cross-rules, @prop:cross-orthogonal, @prop:triple-product). From Chapter 3 you need parametrized curves and their length (@def:parametrized-curve, @thm:arc-length-integral). From Chapters 4 and 5 you need partial derivatives, functions of class $C^1$, the tangent plane of a graph, the chain rule and spherical coordinates (@def:partial-derivative, @def:class-c1-rn, @def:tangent-plane, @thm:chain-rule-rn, @def:spherical-map).

From Chapter 10 you need the integral over a region (@def:integral-over-region, @thm:fubini-region). From Chapter 11 you need the change of variables theorem and polar coordinates (@def:diffeomorphism, @thm:change-of-variables, @thm:polar-integral). From Chapter 12 you need vector fields (@def:vector-field).
