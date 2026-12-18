---
title: The first fundamental form of G3
---

G3 measured lengths, angles and areas on a surface in space with its first fundamental form, and it proved that the Gauss curvature depends only on this form. This section reads these results as statements about the induced metric of @sec:tlie-metrics.

## The first fundamental form is the induced metric {#sec:tlie-link-g3-form link=G3}

Let $S$ be a regular surface. G3 defined the [[first-fundamental-form|first fundamental form]] at $\mathbf{p}$ as the dot product of $\mathbb{R}^3$ on the tangent plane (@def:ffm-first-fundamental-form). This is the induced metric of @prop:tlie-induced-metric on $S$ as an embedded $2$-manifold. For a parametrization $\mathbf{x}$, the coefficients $E$, $F$ and $G$ are the components $g_{11}$, $g_{12}$ and $g_{22}$ of the metric $\mathbf{x}^* \bar{g}$ in the coordinates $(u, v)$, by @eq:tlie-induced-components. The classical notation $ds^2 = E \, du^2 + 2F \, du \, dv + G \, dv^2$ is @eq:tlie-metric-components with the symmetric products of @eq:tlie-symmetric-product. The coefficients of the sphere in @eq:ffm-sphere are the round metric $\cos^2\varphi \, d\theta^2 + d\varphi^2$ in the chart of longitude and latitude, and G3 already stated the stereographic form @eq:tlie-round-metric.

An [[isometry-of-surfaces|isometry of surfaces]] (@def:ffm-isometry) is a diffeomorphism whose differential keeps the dot product. This is an isometry of Riemannian manifolds in the sense of @def:tlie-isometry, for the two induced metrics. A [[local-isometry|local isometry]] (@def:ffm-local-isometry) is a smooth map $F$ with $F^* \bar{g}_{\bar S} = g_S$, which need not be one to one. @thm:ffm-isometry-criterion says that a map is a local isometry when two charts have the same $E$, $F$ and $G$. In the language of this chapter, the two charts pull back the two metrics to the same tensor field on $U$, by @eq:tlie-pullback-tensor.

## Curvature from the metric {#sec:tlie-link-g3-curvature link=G3}

The [[theorema-egregium|Theorema Egregium]] (@thm:egr-theorema-egregium) computes the [[gauss-curvature|Gauss curvature]] from $E$, $F$, $G$ and their derivatives. The formula does not use the surface in space. So it defines a function $K$ for every Riemannian metric on a $2$-manifold, and isometries keep this function. G3 took the first step with the [[abstract-surface-metric|abstract surface]] of @def:egr-abstract-metric, an open set of $\mathbb{R}^2$ with a metric. A Riemannian $2$-manifold is a space glued from such sets by changes of coordinates that keep the metric.

The flat torus of @ex:egr-flat-torus is the square $[0, 1]^2$ with opposite sides glued and the metric $du^2 + dv^2$. The flat torus of @eq:tlie-flat-torus is this torus scaled by the factor $2\pi$ in each direction. G3 showed that it is not isometric to a surface in $\mathbb{R}^3$. Here it is an embedded submanifold of $\mathbb{R}^4$ with the induced metric. The proof of @ex:tlie-killing-tori used the Theorema Egregium for the torus of revolution, and @exr:tlie-tori-not-isometric uses it to tell the two metrics apart.

G8 develops the curvature of a Riemannian manifold of any dimension, with geodesics, the Levi-Civita connection and the curvature tensor. The Gauss curvature of G3 is the case of dimension $2$.
