---
title: "Link: Gauss-Bonnet"
---

This section is for readers of G3. The rest of the volume does not use it.

## The sign of the curvature {#sec:unfm-link-g3-gauss-bonnet link=G3}

G3 measures curvature on surfaces with a Riemannian metric. For the metric $\lambda^2 (dx^2 + dy^2)$ its Gauss curvature is @eq:unfm-curvature. This is the formula of @thm:egr-isothermal, where $\lambda$ stands for the square of our $\lambda$. The half-plane $H$ with $m_H$ is the hyperbolic plane of @def:ccs-hyperbolic-plane, and its curvature $-1$ in @prop:unfm-hyperbolic-metric is that of @thm:ccs-hyperbolic-curvature.

Let $X$ be a compact Riemann surface of genus $g$, and let $m$ be a conformal metric on $X$ with constant curvature $K$ and area $A > 0$. G3 states the global Gauss-Bonnet theorem (@thm:ggb-gauss-bonnet) for compact oriented surfaces in $\mathbb{R}^3$. As we said in Section 1.9, the same formula holds for a metric on an abstract compact oriented surface. For $m$ it gives
$$ K A = \int_X K \, dA = 2 \pi \chi(X) = 2 \pi (2 - 2g) . $$ {#eq:unfm-gauss-bonnet}
So the sign of $K$ is the sign of $\chi(X)$: positive for the sphere, $0$ for the tori, and negative for $g \geq 2$. This agrees with @thm:unfm-curvature-metric and @prop:unfm-list. For $K = -1$ we get $A = 2 \pi (2g - 2)$. So the area of the hyperbolic metric is known before we have a polygon for the group. For $y^2 = x^5 - 1$ it is $4 \pi$, and for the Klein quartic it is $8 \pi$.

For a surface that is not compact, @eq:unfm-gauss-bonnet can fail. The disc has $\chi = 1$ and the curvature $-1$, and the plane has $\chi = 1$ and the curvature $0$. Their areas are infinite.
