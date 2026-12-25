---
title: The tangent plane and the differential
---

At each point a regular surface has a plane of tangent vectors. It is the set of velocities of the curves on the surface through the point. In a chart it is spanned by $\mathbf{x}_u$ and $\mathbf{x}_v$, and for a level set it is the plane orthogonal to the gradient. A smooth map between surfaces has a differential, a linear map between tangent planes, and the inverse function theorem holds for it.

## Tangent vectors

A [curve on a surface]{.idx} $S$ is a smooth map $\boldsymbol{\alpha} \colon (-\varepsilon, \varepsilon) \to \mathbb{R}^3$ with all its values in $S$.

::: definition def:rsf-tangent-plane (Tangent plane)
Let $S$ be a regular surface and $\mathbf{p} \in S$. A vector $\mathbf{w} \in \mathbb{R}^3$ is a [tangent vector]{.idx} of $S$ at $\mathbf{p}$ when $\mathbf{w} = \boldsymbol{\alpha}'(0)$ for a curve $\boldsymbol{\alpha}$ on $S$ with $\boldsymbol{\alpha}(0) = \mathbf{p}$. The set of tangent vectors at $\mathbf{p}$ is the **tangent plane** $T_{\mathbf{p}}S$.
:::

::: lean def:rsf-tangent-plane
:::

This is the [[tangent-space-level-set|tangent space]] of N2 (@def:tangent-space-level-set), with smooth curves in place of curves of class $C^1$. The next theorem shows that the name "plane" is right.

::: theorem thm:rsf-tangent-plane (The tangent plane in a chart) {lean="none: this library has only the inclusion of the image of the differential in the tangent plane, not the equality"}
Let $\mathbf{x} \colon U \to S$ be a parametrization with $\mathbf{x}(\mathbf{q}) = \mathbf{p}$. Then $T_{\mathbf{p}}S = d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2)$, the plane through $\mathbf{0}$ spanned by $\mathbf{x}_u(\mathbf{q})$ and $\mathbf{x}_v(\mathbf{q})$. It does not depend on the chart.
:::

::: proof
Let $(a, b) \in \mathbb{R}^2$. The curve $\boldsymbol{\alpha}(t) = \mathbf{x}(\mathbf{q} + t(a, b))$ is defined for small $t$, lies on $S$ and has $\boldsymbol{\alpha}'(0) = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ by the chain rule. So $d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2) \subseteq T_{\mathbf{p}}S$.

Conversely let $\boldsymbol{\alpha}$ be a curve on $S$ with $\boldsymbol{\alpha}(0) = \mathbf{p}$. Take $W$ and $\mathbf{G}$ of @lem:rsf-smooth-inverse. For small $t$ the point $\boldsymbol{\alpha}(t)$ lies in $W \cap S$, so $\boldsymbol{\beta}(t) = \mathbf{G}(\boldsymbol{\alpha}(t))$ is a smooth curve in $U$ with $\mathbf{x}(\boldsymbol{\beta}(t)) = \boldsymbol{\alpha}(t)$. If $\boldsymbol{\beta}(t) = (u(t), v(t))$, the chain rule gives
$$ \boldsymbol{\alpha}'(0) = u'(0)\,\mathbf{x}_u(\mathbf{q}) + v'(0)\,\mathbf{x}_v(\mathbf{q}) \in d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2) . $$ {#eq:rsf-velocity}
The definition of $T_{\mathbf{p}}S$ does not mention a chart, so the plane is the same for every chart.
:::

@fig:rsf-tangent-plane shows a curve on a surface and its velocity in the tangent plane. The curve $\boldsymbol{\beta} = (u(t), v(t))$ of the proof is the curve $\boldsymbol{\alpha}$ in coordinates, and @eq:rsf-velocity says that its velocity has the coordinates $(u'(0), v'(0))$ in the basis $\mathbf{x}_u$, $\mathbf{x}_v$ of $T_{\mathbf{p}}S$. The affine plane $\mathbf{p} + T_{\mathbf{p}}S$ is the plane that touches $S$ at $\mathbf{p}$. It is the [[tangent-plane|tangent plane]] of a graph in N2, and the plane of @def:surf-tangent-plane for a patch.

::: figure fig:rsf-tangent-plane {fig=g3-rsf-tangent-plane width=0.75}
The saddle $z = (x^2 - y^2)/2$ near a point $\mathbf{p}$, a curve $\boldsymbol{\alpha}$ on it through $\mathbf{p}$, the velocity $\boldsymbol{\alpha}'(0)$, and the tangent plane $\mathbf{p} + T_{\mathbf{p}}S$ with the vectors $\mathbf{x}_u$ and $\mathbf{x}_v$.
:::

::: corollary cor:rsf-level-tangent (The tangent plane of a level set)
Let $S = F^{-1}(c)$ as in @thm:rsf-level-set. Then $T_{\mathbf{p}}S = \nabla F(\mathbf{p})^{\perp}$ for each $\mathbf{p} \in S$.
:::

::: proof
For a curve $\boldsymbol{\alpha}$ on $S$ through $\mathbf{p}$, $F(\boldsymbol{\alpha}(t)) = c$ for all $t$, so $\nabla F(\mathbf{p}) \cdot \boldsymbol{\alpha}'(0) = 0$. So $T_{\mathbf{p}}S \subseteq \nabla F(\mathbf{p})^\perp$. Both are planes, since $\nabla F(\mathbf{p}) \ne \mathbf{0}$, so they are equal. This is also @prop:tangent-space-kernel.
:::

::: lean cor:rsf-level-tangent
:::

A unit vector orthogonal to $T_{\mathbf{p}}S$ is a [unit normal]{.idx} of $S$ at $\mathbf{p}$. There are two, and in a chart they are
$$ \pm \frac{\mathbf{x}_u \times \mathbf{x}_v}{\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert} . $$ {#eq:rsf-unit-normal}
For a level set they are $\pm \nabla F/\lVert \nabla F \rVert$. On the sphere $S^2$ the unit normals at $\mathbf{p}$ are $\pm\mathbf{p}$, since $\nabla(x^2 + y^2 + z^2) = 2\mathbf{p}$, and $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp$.

## The differential of a smooth map

::: definition def:rsf-differential (Differential)
Let $\boldsymbol{\varphi} \colon A \to S_2$ be a smooth map on an open set $A$ of a regular surface $S_1$, and let $\mathbf{p} \in A$. The **differential of the map** at $\mathbf{p}$ is the map $d\boldsymbol{\varphi}_{\mathbf{p}} \colon T_{\mathbf{p}}S_1 \to T_{\boldsymbol{\varphi}(\mathbf{p})}S_2$ with
$$ d\boldsymbol{\varphi}_{\mathbf{p}}(\boldsymbol{\alpha}'(0)) = (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0) $$
for each curve $\boldsymbol{\alpha}$ on $S_1$ with $\boldsymbol{\alpha}(0) = \mathbf{p}$.
:::

::: lean def:rsf-differential
:::

::: proposition prop:rsf-differential (The differential is linear)
The differential is well defined and linear. Let $\mathbf{x}$ be a chart at $\mathbf{p}$ and $\mathbf{y}$ a chart at $\boldsymbol{\varphi}(\mathbf{p})$, and let $\boldsymbol{\psi} = \mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$. Then in the bases $\mathbf{x}_u, \mathbf{x}_v$ and $\mathbf{y}_u, \mathbf{y}_v$ the matrix of $d\boldsymbol{\varphi}_{\mathbf{p}}$ is the Jacobian matrix $D\boldsymbol{\psi}$ at $\mathbf{x}^{-1}(\mathbf{p})$.
:::

::: proof
Write $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$ near $t = 0$, with $\boldsymbol{\beta}$ as in the proof of @thm:rsf-tangent-plane. Then $\boldsymbol{\varphi} \circ \boldsymbol{\alpha} = \mathbf{y} \circ \boldsymbol{\psi} \circ \boldsymbol{\beta}$, and the chain rule gives
$$ (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0) = d\mathbf{y}\big( D\boldsymbol{\psi}\,\boldsymbol{\beta}'(0) \big) . $$
The vector $\boldsymbol{\beta}'(0)$ is the coordinate vector of $\boldsymbol{\alpha}'(0)$ in the basis $\mathbf{x}_u, \mathbf{x}_v$, by @eq:rsf-velocity. So the right side depends only on $\boldsymbol{\alpha}'(0)$, and it is the linear map with the matrix $D\boldsymbol{\psi}$ applied to it.
:::

If $\boldsymbol{\varphi}$ is the restriction of a smooth map $\boldsymbol{\Phi}$ on an open set of $\mathbb{R}^3$, then $(\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0) = D\boldsymbol{\Phi}(\mathbf{p})\,\boldsymbol{\alpha}'(0)$. So $d\boldsymbol{\varphi}_{\mathbf{p}}$ is the restriction of the matrix $D\boldsymbol{\Phi}(\mathbf{p})$ to $T_{\mathbf{p}}S_1$. For a rotation $R$ of the sphere, $dR_{\mathbf{p}}$ is $R$ itself on $\mathbf{p}^\perp$, and it maps $\mathbf{p}^\perp$ onto $(R\mathbf{p})^\perp$. A smooth function $f$ on $S$ is a smooth map into the line, and $df_{\mathbf{p}} \colon T_{\mathbf{p}}S \to \mathbb{R}$ is a linear form. A chain rule holds: $d(\boldsymbol{\psi} \circ \boldsymbol{\varphi})_{\mathbf{p}} = d\boldsymbol{\psi}_{\boldsymbol{\varphi}(\mathbf{p})} \circ d\boldsymbol{\varphi}_{\mathbf{p}}$, since both sides send $\boldsymbol{\alpha}'(0)$ to $(\boldsymbol{\psi} \circ \boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0)$.

::: example ex:rsf-height (The height function on the sphere)
Let $h(x, y, z) = z$ on $S^2$. Then $dh_{\mathbf{p}}(\mathbf{w}) = w_3$, the third coordinate of $\mathbf{w} \in \mathbf{p}^\perp$. It is the zero map exactly when $\mathbf{p}^\perp$ is the plane $z = 0$, that is, at the poles $\pm\mathbf{n}$. These are the points where $h$ has its largest and smallest value. The same argument shows that a smooth function on a surface has $df_{\mathbf{p}} = 0$ at a point where it has a local extremum.
:::

## The inverse function theorem on surfaces

A smooth map $\boldsymbol{\varphi}$ is a local diffeomorphism at $\mathbf{p}$ when it maps an open set $A_1 \ni \mathbf{p}$ of $S_1$ diffeomorphically onto an open set of $S_2$. This carries the [[local-diffeomorphism|local diffeomorphisms]] of N2 from open sets of $\mathbb{R}^n$ to surfaces.

::: theorem thm:rsf-inverse-function (Inverse function theorem on surfaces)
Let $\boldsymbol{\varphi} \colon A \to S_2$ be smooth on an open set $A$ of $S_1$, and suppose that $d\boldsymbol{\varphi}_{\mathbf{p}}$ is an isomorphism. Then $\boldsymbol{\varphi}$ is a local diffeomorphism at $\mathbf{p}$.
:::

::: proof
In charts $\mathbf{x}$ at $\mathbf{p}$ and $\mathbf{y}$ at $\boldsymbol{\varphi}(\mathbf{p})$, the local representation $\boldsymbol{\psi}$ has an invertible Jacobian matrix at $\mathbf{q} = \mathbf{x}^{-1}(\mathbf{p})$, by @prop:rsf-differential. By the inverse function theorem of N2 it maps an open set $U_1 \ni \mathbf{q}$ diffeomorphically onto an open set $V_1$. Then $\boldsymbol{\varphi} = \mathbf{y} \circ \boldsymbol{\psi} \circ \mathbf{x}^{-1}$ maps the open set $\mathbf{x}(U_1)$ of $S_1$ onto the open set $\mathbf{y}(V_1)$ of $S_2$, and its inverse $\mathbf{x} \circ \boldsymbol{\psi}^{-1} \circ \mathbf{y}^{-1}$ is smooth, since its local representation is $\boldsymbol{\psi}^{-1}$.
:::

::: check chk:rsf-tangent-plane
1. Find $T_{\mathbf{p}}S$ for the hyperboloid $x^2 + y^2 - z^2 = 1$ at $\mathbf{p} = (1, 1, 1)$.
2. Let $\boldsymbol{\varphi}(\mathbf{p}) = -\mathbf{p}$ on $S^2$. What is $d\boldsymbol{\varphi}_{\mathbf{p}}$, and is $\boldsymbol{\varphi}$ a local diffeomorphism everywhere?
3. For the graph of $f$, show that $T_{\mathbf{p}}S$ is spanned by $(1, 0, f_x)$ and $(0, 1, f_y)$.
:::
