---
title: Currents
---

This section fixes the signs and defines boundary and mass.

## Forms and signs

A form of degree $m$ on $U$ is $\omega = \sum_I \omega_I \, dx^I$ with smooth coefficients. $\mathcal{D}^m(U)$ is the space of the $m$-forms with compact support in $U$. We say that $\omega_j \to \omega$ in $\mathcal{D}^m(U)$ if all supports lie in one compact subset of $U$ and all derivatives of the coefficients converge uniformly. We write $\sup \lVert \omega \rVert$ for the maximum of the comass $\lVert \omega(x) \rVert$.

The signs are those of G4: $d(\alpha \wedge \beta) = d\alpha \wedge \beta + (-1)^k \alpha \wedge d\beta$ for a $k$-form $\alpha$, and the boundary has the outer normal first (@def:stk-boundary-orientation). In the plane the boundary of a disc runs counterclockwise.

In top degree the following form of these signs is useful. For a vector field $X$ let $\omega_X = \sum_i (-1)^{i-1} X_i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$. Then
$$ d\omega_X = \operatorname{div} X \, dx^1 \wedge \dots \wedge dx^n , \qquad \lVert \omega_X \rVert = |X| , \qquad \langle \omega_X, \tau \rangle = X \cdot \nu $$ {#eq:curr-field-form}
if $\nu$ is a unit vector and $\tau$ is the unit $(n-1)$-vector with $\nu \wedge \tau = e_1 \wedge \dots \wedge e_n$. The second equation holds because the comass of an $(n-1)$-covector is its Euclidean norm. For the third, $\omega_X(v_2, \dots, v_n) = \det(X, v_2, \dots, v_n)$. Every $(n-1)$-form is $\omega_X$ for one $X$.

::: definition def:curr-current (Current)
A **current** of dimension $m$ on $U$ is a linear functional $T \colon \mathcal{D}^m(U) \to \mathbb{R}$ with $T(\omega_j) \to T(\omega)$ whenever $\omega_j \to \omega$ in $\mathcal{D}^m(U)$. The space of these currents is $\mathcal{D}_m(U)$.

The *boundary* of $T$ is the current $\partial T \in \mathcal{D}_{m-1}(U)$ with $\partial T(\omega) = T(d\omega)$. For $m = 0$ we put $\partial T = 0$. The *support* $\operatorname{supp} T$ is the complement in $U$ of the largest open set $V$ with $T(\omega) = 0$ for all $\omega$ with support in $V$. We write $T_j \to T$ if $T_j(\omega) \to T(\omega)$ for each $\omega \in \mathcal{D}^m(U)$.
:::

For $m = 0$ a current is a distribution: the bound in @def:lcvx-distribution is equivalent to our condition on sequences. For $m > 0$ it is a tuple of $\binom{n}{m}$ distributions, one for each $dx^I$. The largest open set $V$ exists by partitions of unity. Since $dd = 0$ we have $\partial \partial T = 0$. If $T$ has compact support, then $T(\omega)$ is defined for every smooth form $\omega$ on $U$: multiply $\omega$ by a cutoff function that is $1$ near $\operatorname{supp} T$.

The first examples are oriented surfaces. Let $M \subset U$ be an oriented submanifold of dimension $m$ with boundary, closed as a subset of $U$. Then $[\![M]\!](\omega) = \int_M \omega$ is a current, and Stokes's theorem (@thm:stk-stokes) says
$$ \partial [\![M]\!] = [\![\partial M]\!] . $$ {#eq:curr-stokes}
The same formula holds for simplices and cubes with their oriented faces (round off the edges and pass to the limit). For a point, $[\![p]\!](f) = f(p)$. A segment $[\![p, q]\!]$ from $p$ to $q$ has the boundary $[\![q]\!] - [\![p]\!]$. A measurable set $E \subset U$ gives $[\![E]\!](g \, dx^1 \wedge \dots \wedge dx^n) = \int_E g \, dx$. For a function $u$ in $L^1_{\mathrm{loc}}(U)$ we define $[\![U]\!] \llcorner u$ by $\int_U g u \, dx$, and @eq:curr-field-form gives
$$ \partial \big( [\![U]\!] \llcorner u \big)(\omega_X) = \int_U u \operatorname{div} X \, dx . $$ {#eq:curr-top-boundary}
If $E$ has a smooth boundary with the outer normal $\nu_E$, this is $\int_{\partial E} X \cdot \nu_E \, d\mathcal{H}^{n-1}$ for $u = \mathbf{1}_E$. So $\partial [\![E]\!]$ is integration over $\partial E$ with the $\tau$ of @eq:curr-field-form for $\nu = \nu_E$. For an interval, $\partial [\![a, b]\!] = [\![b]\!] - [\![a]\!]$.

::: example ex:curr-triangles (Three triangles with a common edge)
For points $p, q, r$ let $[\![p, q, r]\!]$ be the triangle with the orientation $(q - p) \wedge (r - p)$. Then
$$ \partial [\![p, q, r]\!] = [\![q, r]\!] - [\![p, r]\!] + [\![p, q]\!] . $$
Let $r_1, r_2, r_3$ be three points in $\mathbb{R}^3$ around the line through $p$ and $q$, and add the three triangles $[\![p, q, r_i]\!]$. The edge $[\![p, q]\!]$ occurs three times. It has the multiplicity $3$ in the boundary, as in @fig:curr-boundary (b). If two triangles meet with opposite signs along the edge, as in (a), the edge disappears from the boundary.
:::

::: figure fig:curr-boundary {fig=n20-curr-boundary width=0.95}
(a) Two triangles $[\![p, q, r_1]\!]$ and $-[\![p, q, r_2]\!]$. The two orders on the common edge cancel, and the boundary is the curve around both. (b) Three triangles $[\![p, q, r_i]\!]$ with the same order on the common edge. The boundary contains this edge three times.
:::

## Mass

::: definition def:curr-mass (Mass)
The **mass of a current** $T \in \mathcal{D}_m(U)$ is
$$ \mathbf{M}(T) = \sup \{ T(\omega) : \omega \in \mathcal{D}^m(U), \ \sup \lVert \omega \rVert \le 1 \} . $$ {#eq:curr-mass}
For an open set $V \subset U$ let $\mathbf{M}_V(T)$ be the same supremum over forms with support in $V$. The current has *locally finite mass* if $\mathbf{M}_V(T) < \infty$ for each open $V$ with compact closure in $U$.
:::

Mass can only drop in a limit: if $T_j \to T$, then
$$ \mathbf{M}_V(T) \le \liminf_{j \to \infty} \mathbf{M}_V(T_j) , $$ {#eq:curr-lsc}
because $T(\omega) = \lim_j T_j(\omega) \le \liminf_j \mathbf{M}_V(T_j)$ for each $\omega$ in the supremum.

::: proposition prop:curr-finite-mass (Currents of finite mass are measures) {lean="none: Mathlib has no currents and no comass"}
Let $T \in \mathcal{D}_m(U)$ have locally finite mass. Then there are a Radon measure $\lVert T \rVert$ on $U$ and a Borel map $\vec{T} \colon U \to \Lambda_m \mathbb{R}^n$ with the mass norm $\lVert \vec{T}(x) \rVert = 1$ for $\lVert T \rVert$-almost every $x$, such that
$$ T(\omega) = \int_U \langle \omega, \vec{T} \rangle \, d\lVert T \rVert \qquad \text{for } \omega \in \mathcal{D}^m(U) . $$ {#eq:curr-representation}
The measure is unique, the map is unique almost everywhere, and $\lVert T \rVert(V) = \mathbf{M}_V(T)$ for each open $V \subset U$.
:::

::: proof
*Existence.* Let $V$ be open with compact closure in $U$. For $\omega$ with support in $V$ we have $|T(\omega)| \le \mathbf{M}_V(T) \sup \lVert \omega \rVert$. By mollification every continuous $m$-form with compact support in $V$ is a uniform limit of such $\omega$, with supports in one compact subset of $V$. So $T$ extends to all continuous $m$-forms with compact support in $U$, with the same bounds. By @thm:hcov-vector-riesz and @prop:hcov-polar there are a Radon measure $\mu$ and a Borel map $\sigma$ with Euclidean norm $|\sigma| = 1$ such that $T(\omega) = \int \langle \omega, \sigma \rangle \, d\mu$. The mass norm $\lVert \sigma \rVert$ lies between $1$ and a constant. Put $\lVert T \rVert = \lVert \sigma \rVert \mu$ and $\vec{T} = \sigma / \lVert \sigma \rVert$.

*Uniqueness.* The vector measure $\vec{T} \, \lVert T \rVert$ is unique by @thm:hcov-vector-riesz. Its density $\sigma$ against its total variation $\mu$ is unique almost everywhere, and $\lVert T \rVert$ and $\vec{T}$ follow from $\mu$ and $\sigma$ as above.

*The mass.* Since $\langle \omega, \vec{T} \rangle \le \lVert \omega \rVert$, we have $\mathbf{M}_V(T) \le \lVert T \rVert(V)$. For the other inequality let $\varepsilon > 0$ and $c < \lVert T \rVert(V)$. Let $\varphi_1, \varphi_2, \dots$ be dense in the set of the $m$-covectors of comass at most $1$. For almost every $x$ the supremum of $\langle \varphi_i, \vec{T}(x) \rangle$ over $i$ is $\lVert \vec{T}(x) \rVert = 1$. Let $A_i \subset V$ be the Borel set of the $x$ for which $i$ is the first index with $\langle \varphi_i, \vec{T}(x) \rangle > 1 - \varepsilon$. These sets are disjoint and cover almost all of $V$. So there are $N$ and compact sets $K_i \subset A_i$, for $i \le N$, with $\lVert T \rVert(K_1 \cup \dots \cup K_N) > c$. Let $K$ be their union. The $K_i$ have disjoint open neighborhoods $V_i \subset V$ with compact closures and $\lVert T \rVert \big( \bigcup_i V_i \setminus K \big) < \varepsilon$. Choose smooth functions $0 \le \chi_i \le 1$ with compact support in $V_i$ and $\chi_i = 1$ on $K_i$. The form $\omega = \sum_i \chi_i \varphi_i$ has comass at most $1$ at each point, and
$$ \mathbf{M}_V(T) \ge T(\omega) \ge (1 - \varepsilon) \lVert T \rVert(K) - \lVert T \rVert \Big( \bigcup_i V_i \setminus K \Big) > (1 - \varepsilon) c - \varepsilon . $$
Let $\varepsilon \to 0$ and $c \to \lVert T \rVert(V)$.
:::

Every such pair of a measure and a field gives a current, by @eq:curr-representation. For an oriented surface $M$ let $\tau(x) = u_1 \wedge \dots \wedge u_m$ for a positive orthonormal basis of $T_xM$. Then $[\![M]\!](\omega) = \int_M \langle \omega, \tau \rangle \, d\mathcal{H}^m$, and $\tau$ is simple with $\lVert \tau \rVert = 1$. So $\lVert [\![M]\!] \rVert = \mathcal{H}^m \llcorner M$, and the mass is the area. In the same way $\lVert [\![U]\!] \llcorner u \rVert$ is $|u|$ times Lebesgue measure.

## Restriction

The representation @eq:curr-representation makes sense for forms with bounded Borel coefficients. For a bounded Borel function $h$ let
$$ (T \llcorner h)(\omega) = \int_U h \, \langle \omega, \vec{T} \rangle \, d\lVert T \rVert , \qquad T \llcorner A = T \llcorner \mathbf{1}_A . $$
For a smooth form $\alpha$ of degree $k \le m$, let $(T \llcorner \alpha)(\omega) = T(\alpha \wedge \omega)$. This has the dimension $m - k$, and it is defined for every current. For a smooth function $h$ we have $h \, d\omega = d(h \omega) - dh \wedge \omega$, so
$$ \partial(T \llcorner h) = (\partial T) \llcorner h - T \llcorner dh . $$ {#eq:curr-product-rule}
By part 4 of @prop:curr-comass-rules, $\mathbf{M}(T \llcorner dh) \le \sup |dh| \, \mathbf{M}(T)$.

::: check chk:curr-currents
1. Which current on $\mathbb{R}$ is $\partial [\![0, 1]\!] \llcorner h$ for a smooth function $h$? Check @eq:curr-product-rule for $T = [\![0, 1]\!]$.
2. Let $T(\omega) = \omega_1(0)$ for $\omega = \omega_1 \, dx + \omega_2 \, dy$ on $\mathbb{R}^2$. Find $\mathbf{M}(T)$, $\lVert T \rVert$ and $\partial T$. Has $\partial T$ finite mass?
3. Why does the proof of the last claim of @prop:curr-finite-mass not take one form with $\langle \omega, \vec{T} \rangle = 1$?
:::
