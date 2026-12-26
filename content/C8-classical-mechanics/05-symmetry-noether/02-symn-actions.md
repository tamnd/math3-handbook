---
title: Groups that act on Q
---

A symmetry of a square is a map of the square to itself. A symmetry of a mechanical system is a map of its configuration space that does not change the Lagrangian. But $L$ is a function on $TQ$. So we first let maps of $Q$ act on velocities [@arnold1989, §20; @marsdenratiu1999, Chapter 9].

## The tangent lift

::: definition def:symn-tangent-lift (Tangent lift)
Let $h \colon Q \to Q$ be a smooth map. Its **tangent lift** is the map
$$ Th \colon TQ \to TQ , \qquad Th(p, v) = \bigl( h(p), dh_p(v) \bigr) . $$ {#eq:symn-tangent-lift}
:::

::: lean def:symn-tangent-lift
:::

In a chart, $Th(q, v) = (h(q), Dh(q)v)$ with the Jacobian matrix $Dh$. The definition has a meaning for motions. If $\gamma$ is a curve in $Q$, then by the chain rule (@thm:tgt-chain-rule) the curve $h \circ \gamma$ has the velocity $dh_{\gamma(t)}(\gamma'(t))$. So the lift of $h \circ \gamma$ is $Th$ applied to the lift of $\gamma$. The chain rule also gives $T(h \circ k) = Th \circ Tk$. In @fig:symn-tangent-lift the map bends the grid, and it carries the velocity along with the curve.

::: figure fig:symn-tangent-lift {fig=c8-symn-tangent-lift width=0.95}
A map $h$ of the plane and its tangent lift. (a) A curve with its velocity $v$ at the point $p$, on a square grid. (b) The image of the curve and of the grid under $h$. The velocity of the new curve at $h(p)$ is $dh_p(v)$.
:::

For a shift $h(\mathbf{x}) = \mathbf{x} + \mathbf{b}$ the lift is $(\mathbf{x} + \mathbf{b}, \mathbf{v})$. For a rotation $h(\mathbf{x}) = R\mathbf{x}$ it is $(R\mathbf{x}, R\mathbf{v})$.

## Symmetries

::: definition def:symn-symmetry (Symmetry of a Lagrangian system)
A **symmetry of a Lagrangian system** $(Q, L)$ is a [[diffeomorphism|diffeomorphism]] $h \colon Q \to Q$ whose tangent lift keeps $L$:
$$ L\bigl( h(p), dh_p(v) \bigr) = L(p, v) \qquad \text{for all } (p, v) \in TQ . $$ {#eq:symn-symmetry}
If $L$ depends on $t$, this must hold at each time $t$, with the same map $h$.
:::

::: lean def:symn-symmetry
:::

The composition of two symmetries is a symmetry, and so is the inverse of a symmetry. So the symmetries form a group.

::: proposition prop:symn-maps-motions (A symmetry maps motions to motions)
Let $h$ be a symmetry of $(Q, L)$ and $\gamma$ a motion. Then $h \circ \gamma$ is a motion.
:::

::: proof
Let $(V, q)$ be a chart that $\gamma$ meets. Then $q \circ h^{-1}$ is a chart on $h(V)$. In these two charts $h$ has the coordinate form $q \mapsto q$, and its tangent lift has the form $(q, v) \mapsto (q, v)$ in the natural charts. By @eq:symn-symmetry, $L$ is the same function $L(q, v, t)$ in both. So the coordinates of $\gamma$ in the first chart and of $h \circ \gamma$ in the second chart are the same curve, and they satisfy the same equations. By @thm:lagm-coordinate-free, the equations then hold for $h \circ \gamma$ in every chart.
:::

::: lean prop:symn-maps-motions
:::

For the systems of mechanics the condition splits into two parts that you can check with your eyes.

::: proposition prop:symn-natural (Symmetries of a natural system)
Let $L(p, v) = \frac12\lvert v\rvert_g^2 - U(p)$ be a [[natural-mechanical-system|natural mechanical system]] (@def:lagm-natural-system). A diffeomorphism $h$ of $Q$ is a symmetry exactly when it is an isometry of the metric $g$ and $U \circ h = U$.
:::

::: proof
If $h$ is an isometry and keeps $U$, it keeps both terms of $L$. Conversely, put $v = 0$ in @eq:symn-symmetry. This gives $U(h(p)) = U(p)$. So $\lvert dh_p(v)\rvert_g = \lvert v\rvert_g$ for all $v$. By the identity $4\langle v, w\rangle = \lvert v + w\rvert^2 - \lvert v - w\rvert^2$, the map $dh_p$ also keeps all inner products.
:::

::: lean prop:symn-natural
:::

The masses are a part of the metric $g$. For points in space with $T = \frac12\sum_i m_i\lvert\mathbf{x}_i'\rvert^2$, the map that moves every point by the same shift $\mathbf{b}$ is an isometry. So is the map that turns every point by the same $R \in SO(3)$. If $U$ depends only on the distances between the points, both are symmetries.

## One-parameter groups

A single symmetry, such as a reflection, gives a new motion from an old one. It does not give an integral. For an integral we need a family of symmetries that starts at the identity.

A one-parameter group of maps of $Q$ is a [[smooth-group-action|smooth action]] of the group $(\mathbb{R}, +)$ on $Q$ (@def:lgp-smooth-action). We write it as maps $h_s$ with $h_0 = \mathrm{id}$ and $h_{s + r} = h_s \circ h_r$. Its infinitesimal generator is the vector field
$$ X(p) = \frac{d}{ds}\Big|_{s=0} h_s(p) , $$ {#eq:symn-generator}
and $h_s$ is the flow of $X$. If a Lie group $G$ acts on $Q$ and $\gamma$ is a one-parameter subgroup of $G$ (@def:lgp-one-parameter-subgroup), then $h_s(p) = \gamma(s) \cdot p$ is such a group of maps. Its generator is the field of @eq:lgp-generator. These are the examples that we use.

| Maps $h_s$ | Generator $X$ |
| --- | --- |
| shift, $\mathbf{x} \mapsto \mathbf{x} + s\mathbf{b}$ | $\mathbf{b}$ |
| rotation about the unit vector $\mathbf{n}$ by the angle $s$ | $\mathbf{n} \times \mathbf{x}$ |
| screw: rotation about $\mathbf{e}_3$ by $s$ and shift by $\beta s\mathbf{e}_3$ | $\mathbf{e}_3 \times \mathbf{x} + \beta\mathbf{e}_3$ |
| shift of one coordinate, $q^1 \mapsto q^1 + s$ | $\partial/\partial q^1$ |

Many fields have a flow that is defined only for short times, or only on a part of $Q$. For these we need the infinitesimal form of the condition. In a chart let $X = \sum_i X^i\,\partial/\partial q^i$.

::: lemma lem:symn-infinitesimal (The infinitesimal condition) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $h_s$ be the flow of $X$, defined for the points and times for which it exists. Then $L \circ Th_s = L$ wherever $h_s$ is defined, exactly when in each natural chart
$$ \sum_i X^i\frac{\partial L}{\partial q^i} + \sum_{i,j}\frac{\partial X^i}{\partial q^j}v^j\frac{\partial L}{\partial v^i} = 0 . $$ {#eq:symn-infinitesimal}
:::

::: proof
In the chart, $Th_s(q, v) = (h_s(q), Dh_s(q)v)$. The derivative at $s = 0$ has the components $X^i(q)$ and $\sum_j (\partial X^i/\partial q^j)v^j$, since the derivatives in $s$ and in $q$ can change places. So the left side of @eq:symn-infinitesimal is the derivative of $s \mapsto L(Th_s(q, v))$ at $s = 0$. If $L \circ Th_s = L$, it is $0$. Conversely, let it be $0$ at every point. Since $Th_{s + r} = Th_r \circ Th_s$, the derivative of $s \mapsto L(Th_s(q, v))$ at any $s$ is the left side of @eq:symn-infinitesimal at the point $Th_s(q, v)$. This is $0$, so $L(Th_s(q, v))$ does not depend on $s$.
:::

We say that the field $X$ keeps $L$ if @eq:symn-infinitesimal holds. For $X = \partial/\partial q^1$ the condition is $\partial L/\partial q^1 = 0$. So a coordinate is cyclic exactly when the shifts of this coordinate keep $L$. For free motion on a [[riemannian-metric|Riemannian manifold]], $L = \frac12\lvert v\rvert_g^2$, the fields that keep $L$ are the Killing fields of G4 (@def:tlie-killing), since their flows are isometries.

::: pitfall pit:symn-equations (A symmetry of the equations is not enough)
For the oscillator $L = \frac12x'^2 - \frac12x^2$ on the line, the maps $h_s(x) = e^sx$ take motions to motions, since the equation $x'' = -x$ is linear. But $L \circ Th_s = e^{2s}L$. These maps are not symmetries of the system, and they do not give an integral. We return to such maps in @sec:symn-similarity.
:::

::: check chk:symn-actions
1. Find the tangent lift of $h(x, y) = (x + y^2, y)$ at the point $(0, 1)$ and the velocity $(1, 1)$.
2. For which numbers $a$ is $h(x) = ax$ a symmetry of $L = \frac12x'^2 - \frac12x^2$ on the line?
3. Use @eq:symn-infinitesimal to show that $X = -y\,\partial/\partial x + x\,\partial/\partial y$ keeps $L = \frac12(x'^2 + y'^2) - U(x^2 + y^2)$.
:::
