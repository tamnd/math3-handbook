---
title: Charts and complex structures
---

A Riemann surface is a space that looks like an open set of $\mathbb{C}$ near each point, in such a way that the word "holomorphic" makes sense on it. G4 built smooth manifolds from charts whose transition maps are smooth. Here the transition maps are holomorphic, and the same arguments work.

## Charts and atlases

::: definition def:rsurf-complex-chart (Complex chart)
Let $X$ be a topological space. A **complex chart** on $X$ is a homeomorphism $\varphi \colon U \to V$ of an open set $U \subseteq X$ onto an open set $V \subseteq \mathbb{C}$. Two complex charts $\varphi_1 \colon U_1 \to V_1$ and $\varphi_2 \colon U_2 \to V_2$ are compatible if $U_1 \cap U_2$ is empty or the [[transition-map]]
$$ \varphi_{2} \circ \varphi_1^{-1} \colon \varphi_1(U_1 \cap U_2) \to \varphi_2(U_1 \cap U_2) $$ {#eq:rsurf-transition}
is holomorphic.
:::

::: lean def:rsurf-complex-chart
:::

The transition map is a bijection between open sets of $\mathbb{C}$. If it is holomorphic, it is univalent, so its inverse $\varphi_1 \circ \varphi_2^{-1}$ is holomorphic by @thm:argp-inverse. So compatibility is symmetric, and the transition maps of compatible charts are biholomorphic with nonzero derivative. @fig:rsurf-charts shows two compatible charts.

::: figure fig:rsurf-charts {fig=g6-rsurf-charts width=0.85}
Two charts $\varphi_1$ and $\varphi_2$ on a surface $X$, with overlapping domains $U_1$ and $U_2$. The overlap goes to the shaded sets $\varphi_1(U_1 \cap U_2)$ and $\varphi_2(U_1 \cap U_2)$ in two copies of $\mathbb{C}$, and the transition map $\varphi_2 \circ \varphi_1^{-1}$ joins them.
:::

::: definition def:rsurf-holomorphic-atlas (Holomorphic atlas and complex structure)
A **holomorphic atlas** on $X$ is a family of complex charts on $X$ whose domains cover $X$ and which are compatible in pairs. A holomorphic atlas is maximal when it is not contained in a larger holomorphic atlas. A **complex structure** on $X$ is a maximal holomorphic atlas.
:::

::: lean def:rsurf-holomorphic-atlas
:::

Each holomorphic atlas $\mathcal{A}$ lies in exactly one maximal atlas. It consists of all complex charts that are compatible with each chart of $\mathcal{A}$. Two atlases give the same complex structure exactly when their union is a holomorphic atlas. These are the statements of @thm:smf-maximal-atlas, and its proof carries over with "holomorphic" in place of "smooth". The only point to check is that the new charts are compatible with each other. Let $\psi_1$ and $\psi_2$ be compatible with all charts of $\mathcal{A}$, and let $x$ lie in both domains. Take a chart $\varphi$ of $\mathcal{A}$ at $x$. Near $\psi_1(x)$ we have $\psi_2 \circ \psi_1^{-1} = (\psi_2 \circ \varphi^{-1}) \circ (\varphi \circ \psi_1^{-1})$, a composite of holomorphic maps. Holomorphy is a local property, so $\psi_2 \circ \psi_1^{-1}$ is holomorphic.

So a complex structure is given in practice by one atlas, often with two or three charts, and we name the structure by that atlas. A chart of the structure is a local coordinate. A chart $\varphi$ with $\varphi(p) = 0$ is centred at $p$, and we often write $z$ for $\varphi$ and for its values.

## Riemann surfaces

::: definition def:rsurf-riemann-surface (Riemann surface)
A **Riemann surface** is a connected [[hausdorff-space]] $X$ with a countable base, together with a complex structure on $X$.
:::

::: lean def:rsurf-riemann-surface
:::

The plane $\mathbb{C}$ with the atlas $\{ \mathrm{id} \}$ is a Riemann surface. So is each connected open set of $\mathbb{C}$, with the one chart given by inclusion. The atlas $\{ \bar{z} \}$ on the set $\mathbb{C}$ gives a second complex structure, since $\bar{z}$ is not a holomorphic function of $z$. But the conjugation $z \mapsto \bar z$ carries one structure to the other, so the two surfaces are the same up to a renaming of points. Section 1.5 makes this precise.

The Hausdorff condition is not automatic. Take two copies of $\mathbb{C}$ and glue them by the identity on $\mathbb{C} \setminus \{ 0 \}$. The quotient has two origins with no disjoint neighbourhoods, and the two copies of $\mathbb{C}$ give a holomorphic atlas. Connectedness is a matter of convention. A space with a complex structure is a union of open connected components, each of them a Riemann surface if it is Hausdorff with a countable base.

::: proposition prop:rsurf-orientable (Riemann surfaces are orientable surfaces) {lean="none: Mathlib has orientations of vector spaces only, not of manifolds"}
Let $X$ be a Riemann surface. Read each complex chart as a map to $\mathbb{R}^2$. Then the charts of $X$ form a smooth atlas, so $X$ is a smooth $2$-manifold. Each transition map has a positive Jacobian determinant, so the atlas is an [[oriented-atlas]] and $X$ is orientable.
:::

::: proof
By the definition, $X$ is a topological $2$-manifold. A holomorphic function is smooth as a map of open sets of $\mathbb{R}^2$, so the charts are smoothly compatible and form a smooth atlas (@def:smf-atlas). Let $f = u + i v$ be a transition map. By the Cauchy-Riemann equations $u_x = v_y$ and $u_y = -v_x$, its Jacobian determinant is
$$ \det \begin{pmatrix} u_x & u_y \\ v_x & v_y \end{pmatrix} = u_x v_y - u_y v_x = u_x^2 + v_x^2 = |f'|^2 . $$ {#eq:rsurf-jacobian}
The transition maps have $f' \neq 0$, so this is positive. So the atlas is oriented (@def:stk-oriented-atlas), and it defines an orientation in the sense of @def:stk-orientation.
:::

We always give a Riemann surface the orientation of @prop:rsurf-orientable, in which each complex chart is positive. A smooth surface that is not orientable, such as the Möbius band or $\mathbb{R}P^2$, has no complex structure.

## The countable base

The countable base in @def:rsurf-riemann-surface is needed for partitions of unity in Part II. For Riemann surfaces it is not an extra condition. Radó proved in 1925 that each connected Hausdorff space with a complex structure has a countable base [@rado1925]. We do not prove it here, and @exr:rsurf-rado outlines a proof. The complex structure matters. The Prüfer surface is a connected Hausdorff smooth surface without a countable base, so by Radó's theorem it has no complex structure.

::: check chk:rsurf-charts
1. Show that the charts $z$ and $2z + 1$ on $\mathbb{C}$ are compatible, and that $z$ and $z|z|$ are not.
2. Let $f = u + iv$ with $f(z) = z^2$. Compute the Jacobian determinant of $(u, v)$ at $z = 1 + i$, and compare with $|f'(z)|^2$.
3. Why is a chart that is compatible with each chart of $\mathcal{A}$ compatible with each chart of the maximal atlas of $\mathcal{A}$?
:::
