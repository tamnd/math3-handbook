---
title: Change of parameters
---

A point of a surface lies in many coordinate neighbourhoods. A function on the surface should be smooth or not smooth whatever chart we use to look at it. This needs the change from one chart to another to be smooth. The inverse $\mathbf{x}^{-1}$ of a chart is defined only on a piece of $S$, so the chain rule of N2 does not apply to it directly. The trick is to extend $\mathbf{x}^{-1}$ to a smooth map on an open set of $\mathbb{R}^3$.

## A smooth extension of the inverse

::: lemma lem:rsf-smooth-inverse (The inverse of a chart extends)
Let $\mathbf{x} \colon U \to S$ be a parametrization of a regular surface $S$, let $\mathbf{q} \in U$ and $\mathbf{p} = \mathbf{x}(\mathbf{q})$. Then there are an open set $W$ of $\mathbb{R}^3$ with $\mathbf{p} \in W$ and $W \cap S \subseteq \mathbf{x}(U)$, and a smooth map $\mathbf{G} \colon W \to \mathbb{R}^2$, such that $\mathbf{G} = \mathbf{x}^{-1}$ on $W \cap S$.
:::

::: proof
Let $\mathbf{n} = \mathbf{x}_u(\mathbf{q}) \times \mathbf{x}_v(\mathbf{q})$, a fixed vector, and define
$$ \mathbf{F}(u, v, t) = \mathbf{x}(u, v) + t\,\mathbf{n} , \qquad (u, v) \in U , \ t \in \mathbb{R} . $$
The map $\mathbf{F}$ is smooth, and the columns of its Jacobian matrix at $(\mathbf{q}, 0)$ are $\mathbf{x}_u(\mathbf{q})$, $\mathbf{x}_v(\mathbf{q})$ and $\mathbf{n}$. The first two are independent and the third is orthogonal to both and not $\mathbf{0}$, so the matrix is invertible. By the inverse function theorem there are an open set $U_1 \subseteq U$ with $\mathbf{q} \in U_1$, an $\varepsilon > 0$ and an open set $W_1 \ni \mathbf{p}$ such that $\mathbf{F}$ is a diffeomorphism of $U_1 \times (-\varepsilon, \varepsilon)$ onto $W_1$.

By condition 2, $\mathbf{x}(U_1)$ is open in $S$, so $\mathbf{x}(U_1) = W_2 \cap S$ for an open set $W_2$. Let $W = W_1 \cap W_2$ and let $\mathbf{G}$ be the first two coordinates of $\mathbf{F}^{-1}$ on $W$. It is smooth. A point $\mathbf{p}' \in W \cap S$ lies in $\mathbf{x}(U_1)$, so $\mathbf{p}' = \mathbf{x}(\mathbf{q}')$ with $\mathbf{q}' \in U_1$. Then $\mathbf{F}(\mathbf{q}', 0) = \mathbf{p}'$ with $(\mathbf{q}', 0)$ in the domain of the diffeomorphism, so $\mathbf{F}^{-1}(\mathbf{p}') = (\mathbf{q}', 0)$ and $\mathbf{G}(\mathbf{p}') = \mathbf{q}' = \mathbf{x}^{-1}(\mathbf{p}')$.
:::

The proof used condition 2 in one place: to know that the points of $S$ near $\mathbf{p}$ come from parameters near $\mathbf{q}$. For the cylinder over a figure eight of @sec:rsf-definition this fails, and so does the lemma.

## The change of parameters is smooth

::: theorem thm:rsf-change-of-parameters (Change of parameters)
Let $\mathbf{x} \colon U \to S$ and $\mathbf{y} \colon V \to S$ be parametrizations of a regular surface $S$ with $O = \mathbf{x}(U) \cap \mathbf{y}(V)$ not empty. Then the [change of parameters]{.idx}
$$ \mathbf{h} = \mathbf{x}^{-1} \circ \mathbf{y} \colon \mathbf{y}^{-1}(O) \to \mathbf{x}^{-1}(O) $$
is a [[diffeomorphism|diffeomorphism]] between open sets of $\mathbb{R}^2$.
:::

::: proof
The set $O$ is open in $S$, and $\mathbf{y}$ and $\mathbf{x}$ are continuous, so $\mathbf{y}^{-1}(O)$ and $\mathbf{x}^{-1}(O)$ are open in $\mathbb{R}^2$. The map $\mathbf{h}$ is a bijection with inverse $\mathbf{y}^{-1} \circ \mathbf{x}$. Let $\mathbf{r} \in \mathbf{y}^{-1}(O)$ and $\mathbf{p} = \mathbf{y}(\mathbf{r})$. Take $W$ and $\mathbf{G}$ of @lem:rsf-smooth-inverse for $\mathbf{x}$ at $\mathbf{x}^{-1}(\mathbf{p})$. Since $\mathbf{y}$ is continuous, $\mathbf{y}(\mathbf{r}') \in W$ for $\mathbf{r}'$ near $\mathbf{r}$, and then $\mathbf{h}(\mathbf{r}') = \mathbf{G}(\mathbf{y}(\mathbf{r}'))$. This is a composition of smooth maps, so $\mathbf{h}$ is smooth near $\mathbf{r}$. The same argument with $\mathbf{x}$ and $\mathbf{y}$ exchanged shows that $\mathbf{h}^{-1}$ is smooth.
:::

@fig:rsf-change shows two charts of the sphere and the change of parameters between their domains. Since $\mathbf{y} = \mathbf{x} \circ \mathbf{h}$, the chain rule gives
$$ \mathbf{y}_{\bar u} = \frac{\partial u}{\partial \bar u}\,\mathbf{x}_u + \frac{\partial v}{\partial \bar u}\,\mathbf{x}_v , \qquad \mathbf{y}_{\bar v} = \frac{\partial u}{\partial \bar v}\,\mathbf{x}_u + \frac{\partial v}{\partial \bar v}\,\mathbf{x}_v , \qquad \mathbf{y}_{\bar u} \times \mathbf{y}_{\bar v} = \det(D\mathbf{h})\,\mathbf{x}_u \times \mathbf{x}_v , $$ {#eq:rsf-change-normal}
where $(u, v) = \mathbf{h}(\bar u, \bar v)$, as in @lem:surf-normal-reparametrization of N2.

::: figure fig:rsf-change {fig=g3-rsf-change width=1.0}
Two stereographic charts of the sphere, from the north pole (left domain) and from the south pole (right domain), and the sphere between them. Curves of the same colour have the same image: the circle of radius $\rho$ on the left and the circle of radius $1/\rho$ on the right. The images of the charts overlap in the sphere minus the two poles. The change of parameters maps the plane minus the origin onto itself by $\mathbf{h}(\bar u, \bar v) = (\bar u, \bar v)/(\bar u^2 + \bar v^2)$.
:::

The same lemma shows that condition 2 is automatic for a map into a surface that we already know.

::: proposition prop:rsf-injective-regular (A one to one regular map into a surface is a chart)
Let $S$ be a regular surface, $U \subseteq \mathbb{R}^2$ open and $\mathbf{x} \colon U \to \mathbb{R}^3$ smooth, one to one and with $d\mathbf{x}$ one to one everywhere. If $\mathbf{x}(U) \subseteq S$, then $\mathbf{x}(U)$ is open in $S$ and $\mathbf{x}$ is a parametrization of $S$.
:::

::: proof
Let $\mathbf{q} \in U$ and $\mathbf{p} = \mathbf{x}(\mathbf{q})$. Take a chart $\mathbf{y} \colon V \to S$ at $\mathbf{p}$ and $W$, $\mathbf{G}$ of @lem:rsf-smooth-inverse for it. Near $\mathbf{q}$ the map $\mathbf{k} = \mathbf{G} \circ \mathbf{x}$ is smooth and $\mathbf{y} \circ \mathbf{k} = \mathbf{x}$. By the chain rule $d\mathbf{x} = d\mathbf{y} \circ d\mathbf{k}$, and $d\mathbf{x}$ is one to one, so the $2 \times 2$ matrix $D\mathbf{k}(\mathbf{q})$ is invertible. By the inverse function theorem $\mathbf{k}$ maps an open set $U_1 \ni \mathbf{q}$ diffeomorphically onto an open set $V_1$.

Then $\mathbf{x}(U_1) = \mathbf{y}(V_1)$, which is open in $S$ because $\mathbf{y}$ is a homeomorphism onto an open set of $S$. So $\mathbf{x}(U)$ is a union of open sets of $S$, and it is open. On $\mathbf{x}(U_1)$ the inverse of $\mathbf{x}$ is $\mathbf{k}^{-1} \circ \mathbf{y}^{-1}$, since $\mathbf{x}$ is one to one. This is continuous, so $\mathbf{x}^{-1}$ is continuous near each point.
:::

## Smooth functions and maps

::: definition def:rsf-smooth-function (Smooth function on a surface)
Let $A$ be an open set of a regular surface $S$. A function $f \colon A \to \mathbb{R}$ is a **smooth function on the surface** when for each chart $\mathbf{x} \colon U \to S$ the function $f \circ \mathbf{x}$ is smooth on the open set $\mathbf{x}^{-1}(A)$.
:::

::: lean def:rsf-smooth-function
:::

By @thm:rsf-change-of-parameters it suffices to check one chart around each point: if $\mathbf{y}$ is another chart, then $f \circ \mathbf{y} = (f \circ \mathbf{x}) \circ \mathbf{h}$ near the point, a composition of smooth maps. If $f$ is the restriction to $A$ of a smooth function $\tilde f$ on an open set of $\mathbb{R}^3$, then $f \circ \mathbf{x} = \tilde f \circ \mathbf{x}$ is smooth. So the coordinate functions $x$, $y$, $z$, the height and the distance from a point outside $S$ are smooth functions on $S$. Conversely, @lem:rsf-smooth-inverse shows that a smooth $f$ is near each point the restriction of the smooth function $(f \circ \mathbf{x}) \circ \mathbf{G}$.

::: definition def:rsf-smooth-map (Smooth map between surfaces)
Let $S_1$ and $S_2$ be regular surfaces and $A$ open in $S_1$. A continuous map $\boldsymbol{\varphi} \colon A \to S_2$ is a **smooth map of surfaces** when for each chart $\mathbf{x}$ of $S_1$ and each chart $\mathbf{y}$ of $S_2$ the map $\mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$ is smooth where it is defined. It is a **surface diffeomorphism** when it is a bijection of $A$ onto an open set of $S_2$ and its inverse is smooth too.
:::

::: lean def:rsf-smooth-map
:::

The map $\mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$ is the [local representation]{.idx} of $\boldsymbol{\varphi}$. It is defined on an open set of $\mathbb{R}^2$, because $\boldsymbol{\varphi}$ is continuous. Again one pair of charts around each point suffices. As for functions, let $\boldsymbol{\Phi}$ be a smooth map of an open set of $\mathbb{R}^3$ into $\mathbb{R}^3$ that maps $S_1$ into $S_2$. Its restriction to $S_1$ is smooth, since near each point $\mathbf{y}^{-1} \circ \boldsymbol{\Phi} \circ \mathbf{x} = \mathbf{G} \circ \boldsymbol{\Phi} \circ \mathbf{x}$.

::: example ex:rsf-diffeomorphisms (Diffeomorphisms of surfaces)
A rotation $R$ of $\mathbb{R}^3$ maps $S^2$ onto itself, and so do the antipodal map $\mathbf{p} \mapsto -\mathbf{p}$ and every reflection. All are restrictions of linear maps whose inverses are linear, so they are diffeomorphisms of $S^2$. The linear map $(x, y, z) \mapsto (x/a, y/b, z/c)$ maps the ellipsoid of @ex:rsf-quadrics onto $S^2$, with the inverse $(x, y, z) \mapsto (ax, by, cz)$. So the ellipsoid and the sphere are diffeomorphic. A chart $\mathbf{x} \colon U \to S$ is itself a diffeomorphism of the plane surface $U \times \{0\}$ onto $\mathbf{x}(U)$, by @thm:rsf-change-of-parameters.
:::

::: check chk:rsf-change-of-parameters
1. Compute the change of parameters of @fig:rsf-change: show that $\pi_{-\mathbf{n}} \circ \pi_{\mathbf{n}}^{-1}(u, v) = (u, v)/(u^2 + v^2)$.
2. Let $f(x, y, z) = z$ on $S^2$. Write $f$ in the stereographic chart, and check that it is smooth.
3. Why does the definition of a smooth map ask for $\boldsymbol{\varphi}$ to be continuous?
:::
