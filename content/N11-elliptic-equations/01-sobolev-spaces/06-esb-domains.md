---
title: Lipschitz domains
---

## Boundaries that are graphs

For everything that happens at the boundary we need a condition on $U$. A smooth boundary is more than we need: a cube and a cone should be allowed. The condition is that $U$ lies on one side of a graph, near each boundary point.

::: definition def:esb-lipschitz-domain (Lipschitz domain)
A bounded open set $U \subset \mathbb{R}^n$, $n \ge 2$, is a **Lipschitz domain** if each $x_0 \in \partial U$ has the following property. There are a ball $B = B_r(x_0)$, a rotation of the axes, and a Lipschitz function $\psi \colon \mathbb{R}^{n-1} \to \mathbb{R}$, such that in the new coordinates $y = (y', y_n)$
$$ U \cap B = \{ y \in B : y_n > \psi(y') \} . $$ {#eq:esb-graph}
We call $(B, \psi)$ a *chart*. For $n = 1$ a Lipschitz domain is a finite union of bounded open intervals at positive distances from each other. Then a chart at an end point is a half-line $y > \psi$ with a constant $\psi$ and $y = \pm x$. The proofs below hold with a sum over the end points in place of the integral over $\mathbb{R}^{n-1}$.
:::

In a chart $\partial U \cap B$ is the part of the graph of $\psi$ in $B$. We do not ask that $U$ is connected. Since $\partial U$ is compact, finitely many charts cover it.

::: example ex:esb-domains (Which sets are Lipschitz domains)
Each bounded open set with a boundary of class $C^1$ is a Lipschitz domain. So is each bounded convex open set $U$: if $B_\rho(z) \subset U$, turn the axes at $x_0 \in \partial U$ so that $e_n$ points from $x_0$ to $z$. A polygon without slits, with angles in $(0, 2\pi)$, is a Lipschitz domain: at a corner turn the axes so that $y_2$ runs along the bisector into $U$. An L-shaped room and an annulus are allowed.

Three sets are not. The slit disc of @pit:esb-boundary-smooth lies on both sides of its boundary. The set $0 < x < 1$, $0 < y < x^5$ has a cusp at $0$, and no turned axis points into it from all boundary points near $0$. Two open squares that touch at one corner are not on one side of a graph there (@fig:esb-lipschitz).
:::

::: figure fig:esb-lipschitz {fig=n11-esb-lipschitz width=0.95}
(a) A boundary with a corner as a graph over a turned axis, with one ball $B$. (b) A cusp, drawn as $0 < y < x^2$ to make it visible: near the tip a line from the lower side in any direction with a positive slope leaves the set after a short way. (c) A slit: the set lies on both sides of its boundary.
:::

A localization reduces each statement to one chart. Let $B_1, \dots, B_N$ be balls of charts that cover $\partial U$. As in the proof of @thm:esb-meyers-serrin there are $\zeta_0 \in C_c^\infty(U)$ and $\zeta_i \in C_c^\infty(B_i)$ for $i \ge 1$ with values in $[0, 1]$ and
$$ \zeta_0 + \zeta_1 + \dots + \zeta_N = 1 \qquad \text{near } \bar U . $$ {#eq:esb-partition}
Let $\Omega_i = \{ y_n > \psi_i(y') \}$ be the whole set above the graph. For $u \in W^{k,p}(U)$ the function $\zeta_i u$ is $0$ near the part of $\partial B_i$ in $U$. Extended by $0$ it is in $W^{k,p}(\Omega_i)$, with a norm of at most $C \lVert u \rVert_{W^{k,p}(U)}$. So we can work on $\Omega = \Omega_i$ and move freely in the direction $e_n$.

## The divergence theorem

N9 used the divergence theorem @eq:plp-divergence for smooth boundaries without proof. Now we prove more. For one chart let
$$ \nu = \frac{(\nabla \psi, -1)}{\sqrt{1 + |\nabla \psi|^2}} , \qquad dS = \sqrt{1 + |\nabla \psi(y')|^2} \, dy' $$ {#eq:esb-surface}
at the point $(y', \psi(y'))$. By Rademacher's theorem both exist for almost all $y'$. The vector $\nu$ is orthogonal to the graph, has length $1$ and points out of $U$.

::: lemma lem:esb-one-chart (One chart)
Let $\Omega = \{ y_n > \psi(y') \}$ with $\psi$ Lipschitz, and let $F \in C^1(\mathbb{R}^n; \mathbb{R}^n)$ have compact support. Then
$$ \int_\Omega \operatorname{div} F \, dy = \int_{\mathbb{R}^{n-1}} F(y', \psi(y')) \cdot (\nabla \psi(y'), -1) \, dy' . $$
:::

::: proof
We substitute $y_n = \psi(y') + s$ with $s > 0$, for fixed $y'$. For the last component
$$ \int_{\mathbb{R}^{n-1}} \int_0^\infty (\partial_n F_n)(y', \psi(y') + s) \, ds \, dy' = -\int_{\mathbb{R}^{n-1}} F_n(y', \psi(y')) \, dy' . $$
Let $i < n$ and fix $s > 0$. The function $G(y') = F_i(y', \psi(y') + s)$ is Lipschitz with compact support, so $\int \partial_i G \, dy' = 0$, by integration along lines. Where $\psi$ is differentiable, $\partial_i G = \partial_i F_i + \partial_n F_i \, \partial_i \psi$ at $(y', \psi(y') + s)$. Integrate over $s$ too:
$$ \int_\Omega \partial_i F_i \, dy = -\int_{\mathbb{R}^{n-1}} \partial_i \psi(y') \int_0^\infty (\partial_n F_i)(y', \psi(y') + s) \, ds \, dy' = \int_{\mathbb{R}^{n-1}} F_i(y', \psi(y')) \, \partial_i \psi(y') \, dy' . $$
The sum over all components is the claim.
:::

::: theorem thm:esb-divergence (Divergence theorem on Lipschitz domains)
Let $U$ be a Lipschitz domain. There are a finite Borel measure $S$ on $\partial U$ and a measurable field $\nu$ of unit vectors on $\partial U$, such that for all $F$ of class $C^1$ on $\bar U$
$$ \int_U \operatorname{div} F \, dx = \int_{\partial U} F \cdot \nu \, dS . $$ {#eq:esb-divergence}
In each chart they are given by @eq:esb-surface. The measure $S$ is unique, and $\nu$ is unique up to a set with $S$-measure $0$.
:::

::: proof
*Uniqueness.* Let $(S, \nu)$ and $(S', \nu')$ both satisfy @eq:esb-divergence. Then $\int F \cdot \nu \, dS = \int F \cdot \nu' \, dS'$ for all $F$ with polynomial components, and by the Stone-Weierstrass theorem (@thm:sw-stone-weierstrass) for all continuous $F$ on $\partial U$. Write $dS = s \, d\mu$ and $dS' = s' \, d\mu$ with $\mu = S + S'$. Then $s \nu = s' \nu'$ almost everywhere for $\mu$. Take the lengths: $s = s'$. So $S = S'$, and $\nu = \nu'$ almost everywhere.

*One measure from all charts.* Let two charts overlap in the open set $W = B \cap B'$. For $F$ of class $C^1$ with compact support in $W$, @lem:esb-one-chart gives $\int_U \operatorname{div} F \, dx$ as an integral over $\partial U \cap W$ in two ways. As in the first step, the two pairs $(S, \nu)$ agree on $\partial U \cap W$. So the formulas @eq:esb-surface define one measure and one field on $\partial U$.

*The formula.* Let $F$ be of class $C^1$ on $\bar U$. After multiplication by a cutoff function for $\bar U$, it is defined on $\mathbb{R}^n$. With @eq:esb-partition we have $F = \sum_{i \ge 0} \zeta_i F$ near $\bar U$. The field $\zeta_0 F$ has compact support in $U$, so the integral of its divergence is $0$. For $\zeta_i F$ with $i \ge 1$ use @lem:esb-one-chart in the chart $B_i$. The sum is @eq:esb-divergence.
:::

So the surface measure does not depend on the charts, and for smooth boundaries it is the measure of N9. The space $L^p(\partial U)$ belongs to $S$. For $n = 1$ the measure counts the end points of the intervals, and $\nu = \pm 1$.

## Smooth up to the boundary

::: theorem thm:esb-density-boundary (Density up to the boundary)
Let $U$ be a Lipschitz domain and $1 \le p < \infty$. The restrictions to $U$ of functions in $C_c^\infty(\mathbb{R}^n)$ are dense in $W^{k,p}(U)$. If $u \in W^{k,p}(U)$ is also continuous on $\bar U$, then there are such functions that converge to $u$ in $W^{k,p}(U)$ and uniformly on $\bar U$.
:::

::: proof
The plan: in each chart shift the function a little out of $U$, so that there is room for a mollifier.

The function $\zeta_0 u$ is a limit of test functions (@prop:esb-local-approximation). Let $w = \zeta_i u$ on $\Omega = \Omega_i$, and let $L$ be the Lipschitz constant of $\psi$. For $t > 0$ the function $w_t(y) = w(y + t e_n)$ is defined on $\Omega_t = \Omega - t e_n$, which contains $\Omega$. Translations are continuous in $L^p$ (@prop:lsp-translation), so $w_t \to w$ in $W^{k,p}(\Omega)$ as $t \to 0$.

Let $y \in \Omega$ and $|z - y| < \varepsilon$ with $\varepsilon \le \frac{t}{1 + L}$. Then
$$ z_n + t > y_n - \varepsilon + t > \psi(y') + L \varepsilon \ge \psi(z') . $$
So $B_\varepsilon(y) \subset \Omega_t$ for all $y \in \Omega$. Set $w_t = 0$ outside $\Omega_t$. Then $w_t * \rho_\varepsilon$ is smooth on $\mathbb{R}^n$ with compact support. As in @lem:esb-mollify its derivatives at points of $\Omega$ are $(\partial^\alpha w_t) * \rho_\varepsilon$, and so it converges to $w_t$ in $W^{k,p}(\Omega)$ as $\varepsilon \to 0$.

Choose first $t$ and then $\varepsilon$. For small $t$ and $\varepsilon$ the function $w_t * \rho_\varepsilon$ has its support in $B_i$, where $\Omega_i$ and $U$ agree. The sum over $i$ approximates $\sum_{i \ge 0} \zeta_i u = u$.

If $u$ is continuous on $\bar U$, then $w$ is uniformly continuous on $\bar \Omega$. So $w_t \to w$ and $w_t * \rho_\varepsilon \to w_t$ uniformly on $\bar\Omega$, and $\zeta_0 u$ is a uniform limit too.
:::

## Extension

::: theorem thm:esb-extension (Extension)
Let $U$ be a Lipschitz domain and $1 \le p < \infty$. There is a bounded linear map $E \colon W^{1,p}(U) \to W^{1,p}(\mathbb{R}^n)$, an **extension operator**, with $Eu = u$ almost everywhere on $U$. All functions $Eu$ are $0$ outside one bounded set.
:::

::: proof
The plan: reflect in the graph, in each chart.

Let $\Omega = \{ y_n > \psi(y') \}$ and $\sigma(y) = (y', 2\psi(y') - y_n)$. This map is its own inverse, it is bi-Lipschitz on $\mathbb{R}^n$, and it maps the set below the graph to $\Omega$. For a function $w$ on $\Omega$ let $Rw = w$ on $\Omega$ and $Rw = w \circ \sigma$ below the graph.

First let $w$ be the restriction of a function in $C_c^\infty(\mathbb{R}^n)$. Then $Rw$ is continuous across the graph, and it is Lipschitz with compact support. By @prop:esb-lipschitz its classical gradient is its weak gradient. By @prop:esb-change below the graph
$$ \lVert Rw \rVert_{W^{1,p}(\mathbb{R}^n)} \le C \lVert w \rVert_{W^{1,p}(\Omega)} . $$ {#eq:esb-reflect}
Now let $w \in W^{1,p}(\Omega)$ be $0$ outside a bounded set. By the proof of @thm:esb-density-boundary $w$ is a limit of such restrictions, so @eq:esb-reflect holds for $w$ too.

Let $\chi_i \in C_c^\infty(B_i)$ be $1$ near the support of $\zeta_i$, and let $R_i$ be the reflection in the graph of $\psi_i$. We set
$$ Eu = \zeta_0 u + \sum_{i=1}^N \chi_i \, R_i(\zeta_i u) . $$
On $U$ the term with $i \ge 1$ is $\zeta_i u$, because $U$ and $\Omega_i$ agree in $B_i$. So $Eu = u$ on $U$. The map $E$ is linear, @lem:esb-leibniz and @eq:esb-reflect show that it is bounded, and the supports lie in the union of $\bar U$ and the balls $B_i$.
:::

@fig:esb-reflection shows the reflection. The operator does not depend on $p$.

::: figure fig:esb-reflection {fig=n11-esb-reflection width=0.9}
(a) The map $\sigma$ moves each point below the graph of $\psi$ to a point above it on the same vertical line, at the same height difference. (b) The values of $w$ and of its extension along one vertical line. The extension is continuous at the graph and has a corner there.
:::

::: example ex:esb-cusp (A cusp has no extension operator)
Let $U = \{ 0 < x < 1, \ 0 < y < x^5 \}$ in the plane and $u(x, y) = x^{-3/2}$. Then
$$ \int_U u^2 = \int_0^1 x^{-3} x^5 \, dx = \frac13 , \qquad \int_U |\nabla u|^2 = \frac94 \int_0^1 x^{-5} x^5 \, dx = \frac94 , \qquad \int_U u^4 = \int_0^1 x^{-6} x^5 \, dx = \infty . $$
So $u \in H^1(U)$ and $u \notin L^4(U)$. But every function in $H^1(\mathbb{R}^2)$ is in $L^4(\mathbb{R}^2)$. For a test function $v$ we have $v(x, y)^2 \le \int |\partial_2 (v^2)| \, dy = 2 \int |v \, \partial_2 v| \, dy$, and the same with $\partial_1$ and $dx$. The product of the two bounds, integrated over $\mathbb{R}^2$, is
$$ \int_{\mathbb{R}^2} v^4 \, dx \, dy \le 4 \int |v \, \partial_2 v| \, dx \, dy \int |v \, \partial_1 v| \, dx \, dy \le 4 \lVert v \rVert_{L^2}^2 \lVert \nabla v \rVert_{L^2}^2 , $$ {#eq:esb-ladyzhenskaya}
and by limits this holds for all $v \in H^1(\mathbb{R}^2)$. So no function in $H^1(\mathbb{R}^2)$ agrees with $u$ on $U$.
:::

::: check chk:esb-domains
1. Write the unit square $(0, 1)^2$ near the corner $0$ as a set above a graph. What is $\psi$?
2. Find the outward normal and $dS$ for $\psi(y') = m |y'|$ in the plane.
3. Let $w(y) = y_n$ on the half-space. What is $Rw$? Is it of class $C^1$?
:::
