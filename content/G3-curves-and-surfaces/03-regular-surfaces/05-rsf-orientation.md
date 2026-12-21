---
title: Orientation
---

At each point of a regular surface there are two unit normals, by @eq:rsf-unit-normal. An orientation is a choice of one of them that changes continuously along the surface. In N2 an [[surface-orientation|orientation]] of a surface was a continuous unit normal at its smooth points (@def:orientation-surface). Here we define it for a regular surface, and we relate it to the charts of an atlas.

## Unit normal fields

::: definition def:rsf-unit-normal-field (Unit normal field)
Let $S$ be a regular surface and $A$ an open set of $S$. A **unit normal field** on $A$ is a continuous map $\mathbf{N} \colon A \to \mathbb{R}^3$ such that $\mathbf{N}(\mathbf{p})$ is a unit vector orthogonal to $T_{\mathbf{p}}S$ for each $\mathbf{p} \in A$.
:::

::: lean def:rsf-unit-normal-field
:::

::: definition def:rsf-orientable (Orientable surface)
A regular surface $S$ is **orientable** when there is a unit normal field on all of $S$. A choice of such a field is an [orientation]{.idx} of $S$, and a surface with an orientation is an [oriented surface]{.idx}.
:::

::: lean def:rsf-orientable
:::

Each chart $\mathbf{x} \colon U \to S$ gives a unit normal field on $\mathbf{x}(U)$,
$$ \mathbf{N}_{\mathbf{x}} = \frac{\mathbf{x}_u \times \mathbf{x}_v}{\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert} \circ \mathbf{x}^{-1} , $$ {#eq:rsf-chart-normal}
which is smooth, since $\mathbf{x}^{-1}$ is the restriction of the smooth map $\mathbf{G}$ of @lem:rsf-smooth-inverse. So each surface is orientable near each of its points, and the question is whether the local normals fit together. If $\mathbf{N}$ is a unit normal field on $\mathbf{x}(U)$ and $U$ is [[path-connected]], then the function $\mathbf{N} \cdot \mathbf{N}_{\mathbf{x}}$ is continuous with the values $\pm 1$ only. By @prop:path-connected-ivt it is constant, so $\mathbf{N} = \mathbf{N}_{\mathbf{x}}$ or $\mathbf{N} = -\mathbf{N}_{\mathbf{x}}$ on all of $\mathbf{x}(U)$. In particular, each unit normal field is smooth.

::: theorem thm:rsf-orientable-atlas (Orientation and atlases)
A regular surface $S$ is orientable if and only if it has an atlas in which each change of parameters between two charts has a positive Jacobian determinant wherever it is defined.
:::

::: proof
Suppose that the atlas has this property. On $\mathbf{x}(U)$ let $\mathbf{N} = \mathbf{N}_{\mathbf{x}}$. If $\mathbf{p}$ is also in $\mathbf{y}(V)$, then @eq:rsf-change-normal gives $\mathbf{y}_{\bar u} \times \mathbf{y}_{\bar v} = \det(D\mathbf{h})\,\mathbf{x}_u \times \mathbf{x}_v$ with $\det(D\mathbf{h}) > 0$, so $\mathbf{N}_{\mathbf{y}}(\mathbf{p}) = \mathbf{N}_{\mathbf{x}}(\mathbf{p})$. So $\mathbf{N}$ is well defined on $S$, and it is continuous, since near each point it is a chart normal.

Conversely let $\mathbf{N}$ be a unit normal field on $S$. Take all the charts $\mathbf{x} \colon U \to S$ whose domain $U$ is an open disc. These cover $S$, since the restriction of a chart to a small disc is a chart. A disc is path-connected, so $\mathbf{N} = \pm\mathbf{N}_{\mathbf{x}}$ on $\mathbf{x}(U)$. If the sign is $-$, change $\mathbf{x}(u, v)$ to $\mathbf{x}(v, u)$ on the reflected disc. This changes the sign of $\mathbf{x}_u \times \mathbf{x}_v$. Now $\mathbf{N}_{\mathbf{x}} = \mathbf{N}$ for each chart of the atlas, and @eq:rsf-change-normal shows that $\det(D\mathbf{h}) > 0$ for each change of parameters.
:::

A surface with one chart is orientable, for example a graph. So is a surface with two charts whose common part is path-connected. The Jacobian determinant of their change of parameters is continuous and not $0$, so it has one sign, and a swap of $u$ and $v$ in one chart makes it positive. @ex:rsf-sphere-orientation shows this for the sphere. Each level set is orientable as well.

::: proposition prop:rsf-level-orientable (Level sets are orientable)
Let $S = F^{-1}(c)$ with $c$ a regular value of a smooth function $F$ on an open set of $\mathbb{R}^3$. Then $\mathbf{N} = \nabla F / \lVert \nabla F \rVert$ is a unit normal field on $S$, so $S$ is orientable.
:::

::: proof
The map $\mathbf{N}$ is continuous, since $\nabla F$ is continuous and does not vanish on $S$. By @cor:rsf-level-tangent, $\mathbf{N}(\mathbf{p})$ is orthogonal to $T_{\mathbf{p}}S$.
:::

::: lean prop:rsf-level-orientable
:::

::: example ex:rsf-sphere-orientation (The two orientations of the sphere)
For $F = x^2 + y^2 + z^2$ the field of @prop:rsf-level-orientable is $\mathbf{N}(\mathbf{p}) = \mathbf{p}$, the [outward normal]{.idx}. The stereographic chart from the north pole, @eq:rsf-stereo-inverse, has the chart normal $-\mathbf{p}$, and the chart from the south pole has $+\mathbf{p}$. The atlas of these two charts does not have the property of @thm:rsf-orientable-atlas. Its change of parameters $\mathbf{h}(\bar u, \bar v) = (\bar u, \bar v)/(\bar u^2 + \bar v^2)$ is an inversion in the unit circle, and its Jacobian determinant is $-1/(\bar u^2 + \bar v^2)^2 < 0$. If we change $\bar v$ to $-\bar v$ in the second chart, the determinant becomes positive.
:::

## The Möbius band

Let $\mathbf{r}$ be the map of @eq:surf-mobius, defined for all real $u$ and for $|v| < \tfrac{1}{2}$, and let $M$ be its image, the open [[mobius-band|Möbius band]] without its edge. @fig:rsf-orientation compares it with the sphere. The map satisfies $\mathbf{r}(u + 2\pi, v) = \mathbf{r}(u, -v)$. Its restrictions
$$ \mathbf{x} = \mathbf{r}\big|_{(0, 2\pi) \times (-\frac12, \frac12)} , \qquad \mathbf{y} = \mathbf{r}\big|_{(-\pi, \pi) \times (-\frac12, \frac12)} $$
are one to one and regular, and they are charts of $M$. Together they cover $M$.

The common part $\mathbf{x}(U) \cap \mathbf{y}(V)$ has two pieces. On the piece where $0 < u < \pi$ the change of parameters is the identity, with the determinant $+1$. On the piece where $\pi < u < 2\pi$ in the chart $\mathbf{x}$, a point $\mathbf{r}(u, v)$ is $\mathbf{r}(u - 2\pi, -v)$ in the chart $\mathbf{y}$. So the change is $(u, v) \mapsto (u - 2\pi, -v)$, with the determinant $-1$. If we change the sign of $v$ in one chart, the two determinants change places, and the problem stays. This is the sign of @eq:rsf-change-normal that @prop:mobius-not-orientable found along the centre circle. That proposition shows that $M$ has no unit normal field, so by @thm:rsf-orientable-atlas no atlas of $M$ can do better.

::: figure fig:rsf-orientation {fig=g3-rsf-orientation width=1.0}
Left: the outward unit normal field on the sphere. Right: the Möbius band and the chart normal along its centre circle. After one turn the normal comes back to the starting point with the opposite direction.
:::

The open Möbius band is not a closed set of $\mathbb{R}^3$, and it is not compact. This is necessary. Each compact regular surface in $\mathbb{R}^3$ is orientable [@samelson1969]. So a compact surface without orientation, as the projective plane or the Klein bottle, is not a regular surface in $\mathbb{R}^3$. It can be immersed in $\mathbb{R}^3$, but then it intersects itself.

::: check chk:rsf-orientation
1. Give a unit normal field on the cylinder $x^2 + y^2 = 1$.
2. Show that the chart $\mathbf{x}(u, v) = (u, v, f(u, v))$ gives the upward normal.
3. Why does the proof of @thm:rsf-orientable-atlas use charts on discs, and not on all open sets?
:::
