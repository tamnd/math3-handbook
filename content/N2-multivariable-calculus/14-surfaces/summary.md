---
title: Summary
---

- A parametrized surface is a map $\mathbf{r}(u, v)$ of class $C^1$ from a region $D$ of the plane to $\mathbb{R}^3$ (@def:parametrized-surface). Graphs, spheres, cylinders, cones, tori and surfaces of revolution all have such parametrizations.
- The normal vector of a patch is $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$ (@def:normal-vector). The patch is regular if it is one to one and has $\mathbf{N} \ne \mathbf{0}$ inside $D$ (@def:regular-surface-patch), and then $\mathbf{N}$ is orthogonal to the tangent plane spanned by $\mathbf{r}_u$ and $\mathbf{r}_v$. A graph has $\mathbf{N} = (-f_x, -f_y, 1)$, and the sphere of radius $a$ has $\mathbf{N} = a \sin\varphi \, \mathbf{r}$.
- The area of a surface is $\iint_D \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA$, the integral of the area element $dS$ (@def:surface-area). The sphere has the area $4\pi a^2$, a graph has the area $\iint_D \sqrt{1 + f_x^2 + f_y^2} \, dA$, and a torus has the area $4\pi^2 a R$ (@prop:sphere-area, @prop:graph-surface-area).
- Inscribed polyhedra do not define the area: the Schwarz lanterns in a cylinder have areas that tend to each number $\ge 2\pi$, or to $\infty$, because their faces need not approach the tangent planes (@prop:schwarz-lantern).
- The surface integral of a function is $\iint_S f \, dS = \iint_D f(\mathbf{r}) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA$ (@def:surface-integral-scalar). It gives masses, averages and centres of mass of shells.
- An orientation is a continuous choice of a unit normal $\mathbf{n}$ (@def:orientation-surface). Spheres, tori and graphs are orientable, and the Möbius band is not (@prop:mobius-not-orientable).
- The flux of $\mathbf{F}$ through an oriented surface is $\iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \mathbf{F}(\mathbf{r}) \cdot (\mathbf{r}_u \times \mathbf{r}_v) \, dA = \iint_S \mathbf{F} \cdot \mathbf{n} \, dS$ (@def:flux-integral). The inverse square field has the flux $4\pi$ out of each sphere around the origin.
- Under a change of parameters $\boldsymbol{\phi}$ the normal is multiplied by $\det D\boldsymbol{\phi}$ (@lem:surf-normal-reparametrization). So area and surface integrals do not depend on the patch, and the flux depends only on the orientation (@thm:surface-area-reparametrization, @thm:flux-reparametrization).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $dS$ | the area element of a surface, the length of $\mathbf{r}_u \times \mathbf{r}_v$ times $du \, dv$ | @sec:surf-area |
| $d\mathbf{S}$ | the vector area element of an oriented surface, $(\mathbf{r}_u \times \mathbf{r}_v) \, du \, dv$, equal to $\mathbf{n} \, dS$ | @sec:surf-flux |
