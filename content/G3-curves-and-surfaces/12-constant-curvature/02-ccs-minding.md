---
title: Minding's theorem
---

A local isometry keeps the Gauss curvature, by the Theorema Egregium (@thm:egr-theorema-egregium). The converse fails in general (@prop:egr-same-k-not-isometric), but it holds when the curvature is constant. Ferdinand Minding proved this in 1839 [@minding1839], and the result is **Minding's theorem**. We prove it with geodesic polar coordinates.

## The metric in polar coordinates

Let $p \in S$, and let $\varepsilon > 0$ be so small that $\exp_p$ is a diffeomorphism of the open disc $B_\varepsilon$ of radius $\varepsilon$ in $T_pS$ onto an open set of $S$ (@thm:geo-exp-diffeo). An orthonormal basis $\mathbf{e}_1, \mathbf{e}_2$ of $T_pS$ gives the geodesic polar coordinates of @def:geo-polar-coordinates,
$$ \mathbf{x}(\rho, \theta) = \exp_p(\rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2) , \qquad 0 < \rho < \varepsilon . $$
In them $E = 1$ and $F = 0$, and by @thm:geo-jacobi-polar the function $g = \sqrt{G}$ satisfies
$$ g_{\rho\rho} + K g = 0 , \qquad g \to 0 \ \text{ and } \ g_\rho \to 1 \ \text{ as } \rho \to 0 . $$ {#eq:ccs-jacobi}
When $K$ is constant, @eq:ccs-jacobi is a linear equation with constant coefficients for each fixed $\theta$. Its solutions on $(0, \varepsilon)$ are $A\,c(\rho) + B\,s(\rho)$, where $c$ and $s$ are the solutions with $c(0) = 1$, $c'(0) = 0$ and $s(0) = 0$, $s'(0) = 1$. The two limits give $A = 0$ and $B = 1$. So
$$ \sqrt{G} = \begin{cases} \sin(\sqrt{K}\rho)/\sqrt{K} , & K > 0 , \\ \rho , & K = 0 , \\ \sinh(\sqrt{-K}\rho)/\sqrt{-K} , & K < 0 . \end{cases} $$ {#eq:ccs-polar-metric}
The metric is the same for all surfaces with the same constant curvature. For $K = -1$ it is $d\rho^2 + \sinh^2\rho\,d\theta^2$.

## The theorem

::: theorem thm:ccs-minding (Minding)
Let $S$ and $\bar S$ be regular surfaces with the same constant Gauss curvature $K$. Let $p \in S$, $\bar p \in \bar S$, and let $L \colon T_pS \to T_{\bar p}\bar S$ be a linear isometry. Then there are neighbourhoods $V$ of $p$ and $\bar V$ of $\bar p$ and an isometry $\psi \colon V \to \bar V$ with $\psi(p) = \bar p$ and $d\psi_p = L$.
:::

::: proof
Choose $\varepsilon > 0$ so that $\exp_p$ and $\exp_{\bar p}$ are diffeomorphisms on the discs $B_\varepsilon$ of $T_pS$ and of $T_{\bar p}\bar S$. Let $V = \exp_p(B_\varepsilon)$, $\bar V = \exp_{\bar p}(B_\varepsilon)$ and
$$ \psi = \exp_{\bar p} \circ L \circ \exp_p^{-1} \colon V \to \bar V . $$
The map $L$ maps $B_\varepsilon$ onto $B_\varepsilon$, so $\psi$ is a diffeomorphism of $V$ onto $\bar V$ with $\psi(p) = \bar p$. The differential of $\exp_p$ at $\mathbf{0}$ is the identity, and so is that of $\exp_{\bar p}$. So $d\psi_p = L$, which keeps inner products.

Let $\mathbf{e}_1, \mathbf{e}_2$ be an orthonormal basis of $T_pS$, and let $\bar{\mathbf{e}}_i = L\mathbf{e}_i$, an orthonormal basis of $T_{\bar p}\bar S$. Let $\mathbf{x}$ and $\bar{\mathbf{x}}$ be the polar coordinates for these bases. Since $L$ is linear, it maps $\rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2$ to $\rho\cos\theta\,\bar{\mathbf{e}}_1 + \rho\sin\theta\,\bar{\mathbf{e}}_2$. So $\psi \circ \mathbf{x} = \bar{\mathbf{x}}$. Both charts have $E = 1$, $F = 0$ and the same $G$, given by @eq:ccs-polar-metric. On each set $0 < \theta - \theta_0 < 2\pi$ the polar coordinates are charts, so by @thm:ffm-isometry-criterion $\psi$ keeps the first fundamental form at each point of $V \setminus \{p\}$. At $p$ it keeps it too, since $d\psi_p = L$. So $\psi$ is an isometry.
:::

Take $\bar S = S$ and $\bar p = p$. Then $L$ can be any rotation of $T_pS$, and the theorem gives an isometry of a neighbourhood of $p$ that turns it about $p$. Take $\bar p \ne p$, and the theorem moves a small piece of $S$ to any other point. So on a surface with constant curvature a small figure can move about and turn without any change of its lengths or angles. Hermann von Helmholtz called this property *free mobility*, and it is the reason why the congruence of triangles works on these surfaces as in the plane. The converse holds too. If any two points of a connected surface have isometric neighbourhoods, then $K$ has the same value at any two points, by the Theorema Egregium, so $K$ is constant.

The theorem is local. The cylinder and the plane have $K = 0$, but the cylinder contains closed geodesics and the plane does not, so they are not isometric. The theorem gives the isometries of small pieces, and the next example writes some of them down.

::: example ex:ccs-spindle (Spindles and bulges are pieces of the sphere)
The spindle and the bulge of @sec:ccs-revolution have the chart @eq:ccs-chart with $E = 1$, $F = 0$ and $G = C^2\cos^2 s$. Let $\boldsymbol{\sigma}(s, \lambda) = (\cos s\cos\lambda, \ \cos s\sin\lambda, \ \sin s)$ be the unit sphere in latitude $s$ and longitude $\lambda$, with $E = 1$, $F = 0$ and $G = \cos^2 s$. The map $(s, \theta) \mapsto \boldsymbol{\sigma}(s, C\theta)$ has $d\lambda = C\,d\theta$, so it carries the metric $ds^2 + \cos^2 s\,d\lambda^2$ of the sphere to $ds^2 + C^2\cos^2 s\,d\theta^2$. So the map from the surface of revolution to the sphere that sends $\mathbf{x}(s, \theta)$ to $\boldsymbol{\sigma}(s, C\theta)$, for $\theta$ in an interval of length less than $2\pi$, is a local isometry. A spindle with $C < 1$ is a lune of the sphere with the angle $2\pi C$, bent so that its two edges meet. A bulge with $C > 1$ comes from the part of the band $\lvert \sin s \rvert \le 1/C$ over an interval of longitudes of length $2\pi C$, which goes more than once around the sphere.
:::

The same idea gives the cone from a sector of the plane, and @exr:ccs-minding-explicit writes the surfaces with $K = -1$ as pieces of the hyperbolic plane of the next section.

::: check chk:ccs-minding
1. Write the metric of the unit sphere in geodesic polar coordinates at the north pole, and check @eq:ccs-polar-metric.
2. Why does no piece of the sphere of radius $2$ have an isometry onto a piece of the unit sphere?
3. Let $S$ have $K = -1$. What is the length of the geodesic circle of radius $\rho$ about $p$, for small $\rho$?
:::
