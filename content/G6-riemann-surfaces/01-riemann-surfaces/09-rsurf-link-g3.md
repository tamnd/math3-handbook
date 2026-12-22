---
title: "Link: isothermal coordinates"
---

G3 studies surfaces in $\mathbb{R}^3$ with their first fundamental form. This section shows that each connected oriented regular surface is a Riemann surface, and that the genus of G3 is the genus of Section 1.8. The later chapters do not depend on it.

## Isothermal coordinates {#sec:rsurf-link-g3-isothermal link=G3}

A parametrization $\mathbf{x}(u, v)$ of a regular surface $S$ has isothermal coordinates when $E = G$ and $F = 0$ (@def:ffm-isothermal). Then the first fundamental form is $\lambda (du^2 + dv^2)$ with $\lambda > 0$, so $\mathbf{x}$ preserves angles. By @thm:ffm-isothermal-existence each point of $S$ lies in the image of such a parametrization. G3 states this theorem without proof, and @thm:msf-isothermal proves it for minimal surfaces.

Let $S$ be oriented, and use only the isothermal parametrizations that agree with the orientation. Write $z = u + i v$, so that each inverse $\mathbf{x}^{-1}$ is a chart with values in $\mathbb{C}$. Let $\mathbf{x}$ and $\mathbf{y}$ be two of them, and $f = \mathbf{x}^{-1} \circ \mathbf{y}$ their transition map. Both pull back the first fundamental form to a positive multiple of $du^2 + dv^2$. So the derivative of $f$ at each point is a positive multiple of an orthogonal matrix. Its determinant is positive, so it is a rotation times a dilation, a matrix $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$. These are the Cauchy-Riemann equations, so $f$ is holomorphic. The isothermal charts that agree with the orientation form a holomorphic atlas on $S$. A connected oriented regular surface is Hausdorff with a countable base, as a subspace of $\mathbb{R}^3$, so it is a Riemann surface. Its complex structure depends only on the metric and the orientation: an isometry that keeps the orientation is a biholomorphic map.

For a minimal surface more is true. The coordinate functions of an isothermal parametrization are harmonic, so near each point they are the real parts of holomorphic functions. This is the Weierstrass representation of G3, Chapter 11. Conversely, Chapter 9 shows that each Riemann surface carries a metric compatible with its complex structure, of constant curvature.

## The genus of G3 {#sec:rsurf-link-g3-genus link=G3}

G3 defines the genus of a compact connected surface by its disjoint handles (@def:ggb-genus), and shows that a surface of genus $g$ has Euler characteristic $2 - 2g$ (@thm:ggb-classification). By @eq:rsurf-euler-genus the same number fixes the genus of Section 1.8. So for a compact connected oriented regular surface $S$, the genus of G3 is the genus $g(S)$ of the complex structure above, and the global Gauss-Bonnet theorem reads
$$ \iint_S K \, dA = 2 \pi (2 - 2 g(S)) , $$
by @thm:ggb-gauss-bonnet. That theorem is about surfaces in $\mathbb{R}^3$, but the same formula holds for a metric on an abstract compact oriented surface. So on a compact Riemann surface with a metric of constant curvature $K$, the genus fixes the sign of $K$: $K > 0$ for $g = 0$, $K = 0$ for $g = 1$ and $K < 0$ for $g \ge 2$. Chapter 10 uses the last case, with the hyperbolic plane.
