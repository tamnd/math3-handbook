---
title: The local Gauss-Bonnet theorem
---

We now put the pieces together. Along the boundary of a simple region the geodesic curvature is the turning of the tangent against the frame plus the term $a u' + b v'$ (@eq:lgb-kappa-g). The turning adds up to $2\pi$ minus the exterior angles (@thm:lgb-turning-tangents-patch), and Green's theorem turns the integral of $a\,du + b\,dv$ into the integral of the Gauss curvature (@eq:lgb-frame-curvature).

## The theorem

::: theorem thm:lgb-gauss-bonnet (The local Gauss-Bonnet theorem)
Let $R$ be a simple region of an oriented surface $S$, and let $\boldsymbol{\alpha}$ be its positively oriented boundary, with the sides $\boldsymbol{\alpha}_i$ on $[s_{i-1}, s_i]$, the geodesic curvature $\kappa_g$ and the exterior angles $\theta_1, \dots, \theta_k$. Then
$$ \sum_{i=1}^{k} \int_{s_{i-1}}^{s_i} \kappa_g(s)\,ds + \iint_R K\,dA + \sum_{i=1}^{k} \theta_i = 2\pi . $$ {#eq:lgb-gauss-bonnet}
:::

::: proof
Let $\mathbf{x} \colon U \to S$ be the positive chart and $D \subseteq U$ the region of @def:lgb-simple-region, with $R = \mathbf{x}(D)$ and $\boldsymbol{\alpha}(s) = \mathbf{x}(u(s), v(s))$. On the side $i$ let $\varphi_i$ be an angle of $\boldsymbol{\alpha}_i'$ against $\mathbf{e}_1$. By @eq:lgb-kappa-g,
$$ \int_{s_{i-1}}^{s_i} \kappa_g\,ds = \varphi_i(s_i) - \varphi_i(s_{i-1}) + \int_{s_{i-1}}^{s_i} \Big( a\frac{du}{ds} + b\frac{dv}{ds} \Big) ds . $$
The sum of the last integrals over all sides is the line integral of the field $(a, b)$ along the closed curve $\boldsymbol{\beta} = (u, v)$, which runs counterclockwise around $D$. The functions $a$ and $b$ are smooth on $U$, which contains $D$, so Green's theorem (@thm:green-general) and @eq:lgb-frame-curvature give
$$ \oint_{\boldsymbol{\beta}} a\,du + b\,dv = \iint_D (b_u - a_v)\,du\,dv = -\iint_D K\sqrt{EG - F^2}\,du\,dv = -\iint_R K\,dA , $$
where the last step is the definition of the integral over a region of a surface (@def:ffm-area). So
$$ \sum_{i=1}^{k} \int_{s_{i-1}}^{s_i} \kappa_g\,ds = \sum_{i=1}^{k} \big( \varphi_i(s_i) - \varphi_i(s_{i-1}) \big) - \iint_R K\,dA , $$
and @thm:lgb-turning-tangents-patch replaces the first sum on the right by $2\pi - \sum \theta_i$.
:::

The statement @eq:lgb-gauss-bonnet is the **local Gauss-Bonnet theorem**. Each of its three terms depends only on the first fundamental form: the geodesic curvature (Chapter 8), the Gauss curvature (the Theorema Egregium) and the angles. So the theorem is intrinsic, and it holds without change for a piece of a surface bent without stretching. For a smooth boundary with no vertices it reads
$$ \oint \kappa_g\,ds + \iint_R K\,dA = 2\pi . $$
In the plane $K = 0$ and $\kappa_g$ is the signed curvature, and the theorem is the theorem of turning tangents with corners (@thm:gpc-hopf-piecewise) for curves of class $C^2$. On a surface the boundary of a region turns less than in the plane when $K > 0$ in the region, and more when $K < 0$. The Gauss curvature in the region makes up the difference.

Two things in the proof are worth a second look. The frame $\mathbf{e}_1$, $\mathbf{e}_2$ and the functions $a$ and $b$ depend on the chart, but they cancel: they appear in the first sum and in the line integral with opposite signs. And the turning number $2\pi$ comes from the plane, where the theorem of Hopf (@thm:gpc-hopf) gives it, carried to the surface by the deformation of @thm:lgb-turning-tangents-patch. The condition that $R$ lies in one chart is used twice: for the frame and for Green's theorem. Chapter 10 removes it.

## The hemisphere

::: proposition prop:lgb-hemisphere (The hemisphere) {lean="none: Lean checks only that the geodesic curvature of the equator is 0, not the region x(D), the turning of the tangent, the line integral or the integral of K over the hemisphere"}
Let $R$ be the upper half $z \ge 0$ of the unit sphere $S^2$ with the outward normal, and let $\mathbf{x}(u, v) = (2u, \ 2v, \ 1 - u^2 - v^2)/(1 + u^2 + v^2)$, the chart from the south pole of @prop:rsf-stereographic. Then $R$ is the simple region $\mathbf{x}(D)$ for the unit disc $D$, and along its boundary, the equator run counterclockwise seen from above:

1. the angle of the tangent against $\mathbf{e}_1$ turns by $2\pi$, and $\oint a\,du + b\,dv = -2\pi$;
2. the geodesic curvature is $0$, and $\iint_R K\,dA = 2\pi$.

So the three terms of @eq:lgb-gauss-bonnet are $0$, $2\pi$ and $0$.
:::

::: proof
The chart normal at $\mathbf{x}(0, 0) = (0, 0, 1)$ is $(0, 0, 1)$, the outward normal, so the chart is positive, as it is connected. The third coordinate is $\ge 0$ exactly when $u^2 + v^2 \le 1$, so $R = \mathbf{x}(D)$, and the unit circle maps onto the equator. By @eq:rsf-stereo-metric the chart is isothermal with $\lambda = 2/(1 + r^2)$, where $r^2 = u^2 + v^2$. So $\mathbf{e}_1 = \mathbf{x}_u/\lambda$ and $d\mathbf{x}$ is $\lambda$ times a rotation, which keeps the angles between vectors of the plane. The angle of the tangent against $\mathbf{e}_1$ is the angle of the tangent of the unit circle against $(1, 0)$, and it turns by $2\pi$.

By the remark before @eq:lgb-isothermal, $a\,du + b\,dv = -(\log\lambda)_v\,du + (\log\lambda)_u\,dv$. On the unit circle, with $u = \cos t$, $v = \sin t$, this is the derivative of $\log\lambda$ along the outward radius times $dt$. Since $\log\lambda = \log 2 - \log(1 + r^2)$, this derivative is $-2r/(1 + r^2) = -1$ at $r = 1$. So $\oint a\,du + b\,dv = -2\pi$.

By @eq:lgb-kappa-g the integral of $\kappa_g$ is $2\pi - 2\pi = 0$. The equator is a great circle, so it is a geodesic, and indeed $\kappa_g = 0$ at each point by the symmetry in the plane $z = 0$, which maps $R$ to the lower half and keeps the equator. On the unit sphere $K = 1$, and $\iint_R K\,dA$ is the area $2\pi$ of the hemisphere.
:::

The same computation works for each cap $z \ge \sin v_0$. Its boundary has the constant geodesic curvature $\tan v_0$ of @ex:lgb-latitude and the length $2\pi\cos v_0$, so $\oint \kappa_g\,ds = 2\pi\sin v_0$, and the cap has the area $2\pi(1 - \sin v_0)$. The sum is $2\pi$. @exr:lgb-latitude-region asks for the details. @fig:lgb-opening shows a region with three corners, and the next section treats such regions.

::: check chk:lgb-theorem
1. A simple region of the unit sphere has a smooth boundary with $\oint \kappa_g\,ds = \pi$. What is its area?
2. A disc of radius $r$ in the plane has a boundary with the constant curvature $1/r$. Check @eq:lgb-gauss-bonnet.
3. A simple region with a smooth boundary lies on a surface with $K \le 0$. Show that $\oint \kappa_g\,ds \ge 2\pi$.
:::
