---
title: The exponential map
---

Fix a point $p$ and send out all geodesics from $p$, each one for the time $1$. A longer start vector goes further. This gives a map from the tangent space to the manifold.

::: definition def:rgeo-exp (Exponential map)
Let $\mathcal{E} \subseteq TM$ be the set of all $v$ with $1 \in I_v$. The **Riemannian exponential map** is
$$ \exp \colon \mathcal{E} \to M, \qquad \exp(v) = \gamma_v(1) . $$ {#eq:rgeo-exp}
Its restriction to $\mathcal{E}_p = \mathcal{E} \cap T_pM$ is written $\exp_p$.
:::

By @thm:rgeo-geodesic-flow the set $\mathcal{E}$ is open in $TM$ and $\exp$ is smooth. By part 3 of the theorem $\exp_p(tv) = \gamma_v(t)$. So $\exp_p$ maps the ray through $v$ to the geodesic with the velocity $v$, and $\mathcal{E}_p$ is star-shaped: with $v$ it contains $tv$ for $0 \le t \le 1$. On $S^n$ @eq:rgeo-models gives
$$ \exp_p(v) = \cos |v| \, p + \frac{\sin |v|}{|v|} \, v \qquad (v \ne 0) . $$ {#eq:rgeo-exp-sphere}
The map wraps the disc $|v| \le \pi$ around the sphere and sends its whole boundary to $-p$. @fig:rgeo-exp shows a surface where the rays spread and bend.

::: figure fig:rgeo-exp {fig=g8-rgeo-exp width=1.0}
The exponential map at the point $p$ of the graph of $z = 1.2 \, e^{-(x^2 + y^2)}$ with $x = -1.6$, $y = 0$. (a) The plane $T_pM$ with $24$ rays of length $3.2$ and circles of radius $0.8$, $1.6$, $2.4$ and $3.2$. (b) The images of the rays and circles, seen from above. The dashed circle marks the bump. It bends the geodesics that pass near it, and behind it some of them cross.
:::

If $\varphi \colon M \to N$ is a local isometry and $v \in \mathcal{E}_p$, then $\varphi \circ \gamma_v$ is the geodesic with the velocity $d\varphi_p v$. So
$$ \varphi(\exp_p v) = \exp_{\varphi(p)}(d\varphi_p v) . $$ {#eq:rgeo-exp-isometry}

## Near the zero vectors

::: proposition prop:rgeo-exp-local (The derivative at zero)
1. The derivative of $\exp_p$ at $0$ is the identity of $T_pM$. So $\exp_p$ maps some ball around $0$ diffeomorphically onto an open set around $p$.
2. The map $F \colon \mathcal{E} \to M \times M$, $F(v) = (\pi(v), \exp v)$ with the projection $\pi \colon TM \to M$, has an invertible derivative at each zero vector.
:::

::: proof
The vector space $T_pM$ is its own tangent space at $0$. The derivative of $\exp_p$ in the direction $v$ is $\frac{d}{dt} \exp_p(tv)$ at $t = 0$, which is $\gamma_v'(0) = v$. The inverse function theorem gives the rest of 1.

For 2, use the coordinates $(x, y)$ of $TM$ from the proof of @thm:rgeo-geodesic-flow. At a zero vector $\exp(x, y)$ has the derivative $1$ in $x$, since $\exp(x, 0) = x$, and the derivative $1$ in $y$ by part 1. So the matrix of $dF$ has the blocks $1, 0$ in the first row and $1, 1$ in the second row. Its determinant is $1$.
:::

A set $U = \exp_p(B_r(0))$ is a normal ball of radius $r$ around $p$ if $\exp_p$ is a diffeomorphism from the open ball $B_r(0) \subset T_pM$ onto $U$, and $U$ is open. Part 1 gives a normal ball around each point. We need more: one radius that works for all points near $p$.

::: lemma lem:rgeo-uniformly-normal (Uniformly normal neighbourhoods)
Each neighbourhood of $p \in M$ contains an open set $W$ with $p \in W$ that has the following property for some $\varepsilon > 0$. For each $q \in W$, the set $\exp_q(B_\varepsilon(0))$ is a normal ball of radius $\varepsilon$ around $q$, and it contains $W$. The vector $v \in B_\varepsilon(0) \subset T_qM$ with $\exp_q(v) = q'$ depends smoothly on $(q, q') \in W \times W$.
:::

::: proof
By @prop:rgeo-exp-local the map $F$ is a diffeomorphism from an open set $\mathcal{V} \subseteq \mathcal{E}$ that contains the zero vector of $T_pM$ onto an open set around $(p, p)$. Near $p$ the metric is bounded below by a constant times the square of the coordinates. So for a small open $U' \ni p$ and a small $\varepsilon > 0$, the set $\mathcal{V}' = \{v \in TM : \pi(v) \in U', |v| < \varepsilon\}$ lies in $\mathcal{V}$. The set $F(\mathcal{V}')$ is open and contains $(p, p)$. So it contains $W \times W$ for an open $W \ni p$, as small as we like.

Let $q \in W$. On $B_\varepsilon(0) \subset T_qM$ we have $F = (q, \exp_q)$. So $\exp_q$ is injective there. Its derivative is injective too, because $dF$ is invertible, and so it is an isomorphism. Hence $\exp_q$ is a diffeomorphism from $B_\varepsilon(0)$ onto an open set. For $q' \in W$ the point $(q, q')$ lies in $F(\mathcal{V}')$, so $q' = \exp_q(v)$ for some $v \in B_\varepsilon(0)$. This $v$ is $F^{-1}(q, q')$, and $F^{-1}$ is smooth on $F(\mathcal{V}')$.
:::

## Normal coordinates

Choose an orthonormal basis $e_1, \dots, e_n$ of $T_pM$ and a normal ball $U$ around $p$. The **normal coordinates** at $p$ of the point $\exp_p(x^i e_i) \in U$ are the numbers $(x^1, \dots, x^n)$. Another basis gives the same coordinates up to an orthogonal matrix.

::: proposition prop:rgeo-normal-coordinates (The metric in normal coordinates)
In normal coordinates at $p$ the following holds.

1. The geodesics through $p$ are the lines $t \mapsto (tv^1, \dots, tv^n)$, as long as they stay in $U$.
2. $g_{ij}(0) = \delta_{ij}$, $\ \Gamma^k_{ij}(0) = 0$ and $\ \partial_k g_{ij}(0) = 0$.
:::

::: proof
The first part is $\gamma_v(t) = \exp_p(tv)$. At the point $p$ we have $\partial_i = e_i$ by @prop:rgeo-exp-local, so $g_{ij}(0) = \delta_{ij}$. Put the line $x = tv$ into @eq:rgeo-geodesic. Since $\ddot{x} = 0$, this gives $\Gamma^k_{ij}(tv) v^i v^j = 0$. At $t = 0$ it holds for all $v \in \mathbb{R}^n$. The coefficients are symmetric in $i$ and $j$, so all $\Gamma^k_{ij}(0)$ are $0$. Finally the connection is metric, so $\partial_k g_{ij} = \Gamma^l_{ki} g_{lj} + \Gamma^l_{kj} g_{il}$, which is $0$ at $0$.
:::

So $g_{ij}(x) = \delta_{ij} + O(|x|^2)$. Each metric looks like the Euclidean one up to the second order. In general no coordinates remove the second derivatives: they contain the curvature, as Chapter 4 shows. Tensor calculations at one point become short in normal coordinates, since there $\nabla$ is the plain derivative.

On the unit sphere the metric is $dr^2 + \sin^2 r \, d\theta^2$, with $r = |x|$. A unit vector at the distance $r$ has the coordinate length $1$ in the radial direction and $r/\sin r$ across it. @fig:rgeo-normal shows this.

::: figure fig:rgeo-normal {fig=g8-rgeo-normal width=1.0}
Normal coordinates at the point $p$ of the unit sphere. (a) The grid lines $x^1, x^2 = -1.2, -0.8, \dots, 1.2$ on the sphere. (b) The same grid in the plane, with the unit vectors of the metric at nine points, drawn at the scale $0.25$. At $p$ they form a circle. At the distance $1.2$ they form an ellipse with the half axes $1$ and $1.29$.
:::

## Isometries are rigid

::: theorem thm:rgeo-isometry-rigidity (Rigidity of isometries)
Let $M$ be connected, and let $\varphi, \psi \colon M \to N$ be local isometries. If $\varphi(p) = \psi(p)$ and $d\varphi_p = d\psi_p$ at one point $p$, then $\varphi = \psi$.
:::

::: proof
Let $A$ be the set of all $q \in M$ with $\varphi(q) = \psi(q)$ and $d\varphi_q = d\psi_q$. It contains $p$, and it is closed because $\varphi$, $\psi$ and their derivatives are continuous. Let $q \in A$, and let $U$ be a normal ball around $q$. By @eq:rgeo-exp-isometry the two maps agree at each point $\exp_q v$ of $U$. So their derivatives also agree on $U$, and $U \subseteq A$. Hence $A$ is open. Since $M$ is connected, $A = M$.
:::

So an isometry of a connected $n$-manifold is known from one point and one orthogonal matrix. The next result describes the fixed points of an isometry. An embedded submanifold $S \subseteq M$ is a **totally geodesic submanifold** if each geodesic of $M$ with $\gamma(0) \in S$ and $\gamma'(0) \in T_{\gamma(0)}S$ stays in $S$ for small $|t|$.

Then the geodesics of $S$, with the induced metric, are geodesics of $M$. In fact, let $\gamma$ be such a geodesic of $M$ that stays in $S$ for small $|t|$. By @prop:lcc-submanifold its derivative $D_t \gamma'$ in $S$ is the tangential part of $0$. So $\gamma$ is a geodesic of $S$, and by uniqueness it is the only one with this start.

::: proposition prop:rgeo-fixed-set (Fixed points of an isometry)
Let $\varphi$ be an isometry of $M$, and let $F$ be a connected component of the set of its fixed points. Then $F$ is a closed embedded submanifold and totally geodesic, and $T_pF = \{v \in T_pM : d\varphi_p v = v\}$ for $p \in F$.
:::

::: proof
Let $p$ be a fixed point, $V = \{v \in T_pM : d\varphi_p v = v\}$, and let $U = \exp_p(B_r(0))$ be a normal ball. For $|v| < r$ we have $\varphi(\exp_p v) = \exp_p(d\varphi_p v)$ and $|d\varphi_p v| = |v| < r$. Since $\exp_p$ is injective on $B_r(0)$, the point $\exp_p v$ is fixed exactly if $v \in V$. So in normal coordinates the fixed points in $U$ form a piece of the linear subspace $V$.

Hence the set of fixed points is, near each of its points $p$, an embedded submanifold with the tangent space $V$ at $p$. Its components are open in it, and the dimension is constant on each component. So each component $F$ is an embedded submanifold. It is closed in the set of all fixed points, which is closed in $M$. If $v \in T_pF = V$, then $\varphi \circ \gamma_v$ and $\gamma_v$ have the same start and are equal. So $\gamma_v$ consists of fixed points, and it stays in the component $F$ for all times in $I_v$.
:::

Different components can have different dimensions, and $F$ can be a point. In @exr:rgeo-point-symmetry the components are a point and a $\mathbb{CP}^{n-1}$ in $\mathbb{CP}^n$.

For example, a linear subspace of $\mathbb{R}^{n+1}$ of dimension $k + 1$ cuts $S^n$ in a totally geodesic $S^k$. This is the set of fixed points of the reflection that is $1$ on the subspace and $-1$ on its complement.

::: check chk:rgeo-exp
1. Where is the derivative of $\exp_p$ on $S^2$ not invertible, for $|v| \le \pi$?
2. Let $\varphi$ be an isometry of a connected $M$ with $\varphi(p) = p$ and $d\varphi_p = -1$. Show that $\varphi \circ \varphi = 1$.
3. Can a circle of latitude of $S^2$, not the equator, be a component of the fixed points of an isometry?
:::
