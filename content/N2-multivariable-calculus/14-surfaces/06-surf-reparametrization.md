---
title: Independence of the parametrization
---

A surface has many parametrizations. The upper half of the unit sphere is a piece of the spherical patch of @ex:surf-sphere, and it is also the graph of $\sqrt{1 - x^2 - y^2}$ over the unit disc. We defined the area, the surface integral and the flux with a patch, so we must show that the numbers belong to the surface and not to the patch. For curves this was @thm:line-integral-reparametrization. For surfaces the tool is the change of variables theorem of Chapter 11.

## Changing the parameters

Let $\mathbf{r}$ be a regular surface patch on $D$, defined on an open set $U \supseteq D$. Let $\tilde{U}$ be an open set, and let $\boldsymbol{\phi} \colon \tilde{U} \to U$ be a diffeomorphism (@def:diffeomorphism), a bijection of class $C^1$ whose inverse is also of class $C^1$. We write $\boldsymbol{\phi}(s, t) = (u(s, t), v(s, t))$. Let $\tilde{D} \subseteq \tilde{U}$ be a region with $\boldsymbol{\phi}(\tilde{D}) = D$. Then
$$ \tilde{\mathbf{r}} = \mathbf{r} \circ \boldsymbol{\phi} , \qquad \tilde{\mathbf{r}}(s, t) = \mathbf{r}\big( u(s, t), \ v(s, t) \big) , $$
is a parametrized surface on $\tilde{D}$ with the same image $S$. We call it a [reparametrization]{.idx} of $\mathbf{r}$.

::: lemma lem:surf-normal-reparametrization (The normal under a change of parameters)
In this situation,
$$ \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t = \det D\boldsymbol{\phi}(s, t) \; \big( \mathbf{r}_u \times \mathbf{r}_v \big)\big( \boldsymbol{\phi}(s, t) \big) . $$ {#eq:surf-normal-reparametrization}
:::

::: proof
By the chain rule (@thm:chain-rule-rn), with $\mathbf{r}_u$ and $\mathbf{r}_v$ evaluated at $\boldsymbol{\phi}(s, t)$,
$$ \tilde{\mathbf{r}}_s = u_s \, \mathbf{r}_u + v_s \, \mathbf{r}_v , \qquad \tilde{\mathbf{r}}_t = u_t \, \mathbf{r}_u + v_t \, \mathbf{r}_v . $$
The cross product is linear in each factor (@prop:cross-rules), so
$$ \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t = u_s u_t \, \mathbf{r}_u \times \mathbf{r}_u + u_s v_t \, \mathbf{r}_u \times \mathbf{r}_v + v_s u_t \, \mathbf{r}_v \times \mathbf{r}_u + v_s v_t \, \mathbf{r}_v \times \mathbf{r}_v . $$
The first and the last terms are $\mathbf{0}$, and $\mathbf{r}_v \times \mathbf{r}_u = -\mathbf{r}_u \times \mathbf{r}_v$. What remains is $(u_s v_t - v_s u_t) \, \mathbf{r}_u \times \mathbf{r}_v$, and $u_s v_t - v_s u_t$ is the determinant of the Jacobian matrix of $\boldsymbol{\phi}$.
:::

::: lean lem:surf-normal-reparametrization
:::

A diffeomorphism has $\det D\boldsymbol{\phi} \ne 0$ at each point, since $D\boldsymbol{\phi}$ has the inverse $D(\boldsymbol{\phi}^{-1})$ by the chain rule. So the lemma shows that $\tilde{\mathbf{r}}$ is again a regular surface patch, and that the normals of the two patches lie on the same line. They have the same direction where $\det D\boldsymbol{\phi} > 0$ and the opposite direction where $\det D\boldsymbol{\phi} < 0$.

## Area and surface integrals

::: theorem thm:surface-area-reparametrization (Area does not depend on the parametrization)
In the situation of the lemma, let $f$ be a continuous function on $S$. Then
$$ \iint_{\tilde{D}} f\big( \tilde{\mathbf{r}}(s, t) \big) \, \lVert \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t \rVert \, dA = \iint_D f\big( \mathbf{r}(u, v) \big) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA . $$
In particular, for $f = 1$, both patches give the same area.
:::

::: proof
Let $g(u, v) = f(\mathbf{r}(u, v)) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert$, a continuous function on $D$. By @eq:surf-normal-reparametrization, the integrand on the left is
$$ f\big( \mathbf{r}(\boldsymbol{\phi}(s, t)) \big) \, \big| \det D\boldsymbol{\phi}(s, t) \big| \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \big( \boldsymbol{\phi}(s, t) \big) = g\big( \boldsymbol{\phi}(s, t) \big) \, \big| \det D\boldsymbol{\phi}(s, t) \big| . $$
By the change of variables theorem (@thm:change-of-variables), its integral over $\tilde{D}$ is the integral of $g$ over $\boldsymbol{\phi}(\tilde{D}) = D$.
:::

::: lean thm:surface-area-reparametrization
:::

The area element transforms as $d\tilde{S} = dS$: the factor $|\det D\boldsymbol{\phi}|$ of the lemma is the same factor by which $\boldsymbol{\phi}$ stretches the area of the parameter domain, and the change of variables theorem removes it.

## Flux

For the flux the sign of the determinant stays, since the integrand contains $\tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t$ itself and not its length.

::: theorem thm:flux-reparametrization (Flux does not depend on the parametrization)
In the situation of the lemma, let $\mathbf{F}$ be a continuous vector field on an open set that contains $S$. Suppose that $\tilde{D}$ is path connected. Then $\det D\boldsymbol{\phi}$ has the same sign at all points of $\tilde{D}$, and
$$ \iint_{\tilde{D}} \mathbf{F}(\tilde{\mathbf{r}}) \cdot \big( \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t \big) \, dA = \pm \iint_D \mathbf{F}(\mathbf{r}) \cdot \big( \mathbf{r}_u \times \mathbf{r}_v \big) \, dA , $$
with the sign $+$ if $\det D\boldsymbol{\phi} > 0$ and the sign $-$ if $\det D\boldsymbol{\phi} < 0$.
:::

::: proof
The function $\det D\boldsymbol{\phi}$ is continuous and never 0 on the path connected set $\tilde{D}$, so it has one sign by the intermediate value theorem (@prop:path-connected-ivt). Let $\varepsilon = \pm 1$ be this sign, so that $\det D\boldsymbol{\phi} = \varepsilon \, |\det D\boldsymbol{\phi}|$. Let $g(u, v) = \mathbf{F}(\mathbf{r}(u, v)) \cdot (\mathbf{r}_u \times \mathbf{r}_v)$. By the lemma the integrand on the left is
$$ \det D\boldsymbol{\phi}(s, t) \; g\big( \boldsymbol{\phi}(s, t) \big) = \varepsilon \, g\big( \boldsymbol{\phi}(s, t) \big) \, \big| \det D\boldsymbol{\phi}(s, t) \big| , $$
and the change of variables theorem turns its integral into $\varepsilon \iint_D g \, dA$.
:::

::: lean thm:flux-reparametrization
:::

So the flux depends only on the surface and its orientation. Two patches that induce the same orientation, with $\det D\boldsymbol{\phi} > 0$, give the same flux. Two patches with opposite orientations give fluxes of opposite signs.

::: example ex:surf-swap-parameters (Swapping the parameters)
Let $\tilde{\mathbf{r}}(s, t) = \mathbf{r}(t, s)$, so that $\boldsymbol{\phi}(s, t) = (t, s)$ and $\det D\boldsymbol{\phi} = -1$. Then $\tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t = \mathbf{r}_v \times \mathbf{r}_u = -\mathbf{r}_u \times \mathbf{r}_v$. The order of the parameters fixes the orientation. The sphere with the parameters $(\theta, \varphi)$ instead of $(\varphi, \theta)$ has the inward normal, and it gives the flux $-4\pi a^3$ in @ex:surf-radial-flux.
:::

## Two patches with bad points

The theorems need a diffeomorphism on an open set, and the two patches of the half sphere are not related in this way. The change of parameters $(\varphi, \theta) \mapsto (\sin\varphi \cos\theta, \sin\varphi \sin\theta)$ from the spherical patch to the graph is polar coordinates with the radius $\sin\varphi$. It is not one to one on the side $\varphi = 0$, and its determinant $\sin\varphi \cos\varphi$ is 0 on the sides $\varphi = 0$ and $\varphi = \pi/2$. The change of variables theorem of Chapter 11 allows such bad points on a set of content zero, and so do the two theorems above, with the same proof. Here the graph patch also has a second problem.

::: example ex:surf-hemisphere-graph (The half sphere as a graph)
The upper half of the sphere of radius $a$ is the graph of $f(x, y) = \sqrt{a^2 - x^2 - y^2}$ over the disc of radius $a$. Then $f_x = -x/f$ and $f_y = -y/f$, so
$$ \sqrt{1 + f_x^2 + f_y^2} = \sqrt{\frac{f^2 + x^2 + y^2}{f^2}} = \frac{a}{\sqrt{a^2 - x^2 - y^2}} . $$
This function is not bounded near the circle $x^2 + y^2 = a^2$, where $f$ has no derivative, so the graph is not a patch over the closed disc. Over the smaller disc of radius $b < a$, polar coordinates give
$$ \int_0^{2\pi} \int_0^b \frac{a \, r}{\sqrt{a^2 - r^2}} \, dr \, d\theta = 2\pi a \big( a - \sqrt{a^2 - b^2} \big) . $$
As $b \to a$ this tends to $2\pi a^2$, the area of the half sphere by @prop:sphere-area. The graph gives the right area as a limit, an improper integral.
:::

## The tangent plane of a surface

We can now finish an argument of @sec:surf-normal. Let $\mathbf{p}$ be a smooth point of a surface $S$, and let $\mathbf{r}$ and $\tilde{\mathbf{r}}$ be two regular patches, each one to one on its domain, that cover all points of $S$ near $\mathbf{p}$. Near $\mathbf{p}$ the map $\boldsymbol{\phi} = \mathbf{r}^{-1} \circ \tilde{\mathbf{r}}$ changes the parameters of one patch into those of the other. The inverse function theorem of Chapter 8 (@thm:inverse-function) shows that $\boldsymbol{\phi}$ is a diffeomorphism between open sets around the parameters of $\mathbf{p}$; we do not give the details. Then @lem:surf-normal-reparametrization shows that the two normals at $\mathbf{p}$ are multiples of each other. So the two patches give the same tangent plane at $\mathbf{p}$, and the same pair $\pm \mathbf{n}$ of unit normals.

::: check chk:surf-reparametrization
1. Let $\mathbf{r}$ be the graph patch $(x, y, x^2 + y^2)$ on the unit disc, and let $\tilde{\mathbf{r}}(r, \theta) = \mathbf{r}(r\cos\theta, r\sin\theta)$ on $[0, 1] \times [0, 2\pi]$. Compute $\tilde{\mathbf{r}}_r \times \tilde{\mathbf{r}}_\theta$, and check @lem:surf-normal-reparametrization with $\det D\boldsymbol{\phi} = r$.
2. Does $\tilde{\mathbf{r}}$ induce the upward or the downward orientation of the paraboloid?
:::
