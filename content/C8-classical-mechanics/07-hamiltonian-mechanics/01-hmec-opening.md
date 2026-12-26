---
title: From velocities to momenta
---

Lagrange's equations have the form $\frac{d}{dt}(\partial L/\partial v^i) = \partial L/\partial q^i$. The quantity whose rate is given on the left is not the velocity. It is the derivative of $L$ in the velocity, and @pit:lagm-canonical-momentum called it the canonical momentum.

## The momentum is a covector

Let $L$ be a [[lagrangian-function|Lagrangian]] on a manifold $Q$ of dimension $n$ (@def:lagm-lagrangian). On the tangent space $T_qQ$ the function $v \mapsto L(q, v)$ is a smooth function on a vector space. Its derivative at $v$ is a linear map $T_qQ \to \mathbb{R}$, that is, an element of the [[cotangent-bundle|cotangent space]] $T_q^*Q$ of @def:tgt-cotangent-space.

::: definition def:hmec-legendre-map (Legendre map) {lean="none: math3-lean has this definition for a configuration space that is an open set of a vector space, not yet for every manifold"}
The **Legendre map** of a Lagrangian $L$ on $Q$ is the map $\mathbb{F}L \colon TQ \to T^*Q$ with
$$ \mathbb{F}L(q, v)(w) = \frac{d}{ds}L(q, v + sw)\Big|_{s = 0} , \qquad v, w \in T_qQ . $$ {#eq:hmec-legendre-map}
The covector $p = \mathbb{F}L(q, v)$ is the **conjugate momentum** at $(q, v)$. In a natural chart its components are
$$ p_i = \frac{\partial L}{\partial v^i}(q, v) , \qquad i = 1, \dots, n . $$ {#eq:hmec-momentum}
If $L$ depends on $t$, there is one such map for each time.
:::

The definition uses only the vector space $T_qQ$, so it does not depend on a chart. The components show it too. Under a change of chart $\tilde{q} = \tau(q)$ the velocities change by $\tilde{v} = D\tau(q)v$. The chain rule gives $p = D\tau(q)^{\mathsf T}\tilde{p}$, which is the rule @eq:tgt-covector-change for covectors. A velocity and a momentum are not vectors of the same kind, and they can be compared only when $L$ is given.

::: example ex:hmec-polar-momentum (Momenta in polar coordinates)
For a free point of mass $m$ in the plane, $L = \frac12m(r'^2 + r^2\theta'^2)$. So $p_r = mr'$ and $p_\theta = mr^2\theta'$. The second one is the angular momentum of @eq:nwtn-m-polar. It is not the mass times a component of the velocity, and it has other units than $p_r$. The product $p_r \cdot r' + p_\theta \cdot \theta'$ has the units of an energy, as in every chart.
:::

## Regular and hyperregular Lagrangians

To use $(q, p)$ in place of $(q, v)$ we must be able to go back. In a natural chart let $W = (\partial^2L/\partial v^i\partial v^j)$ be the matrix of @prop:lagm-second-order-field. The derivative of $\mathbb{F}L$ in the coordinates $(q, v)$ and $(q, p)$ is
$$ \begin{pmatrix} I & 0 \\ * & W \end{pmatrix} , \qquad \text{with the determinant} \quad \det W . $$ {#eq:hmec-fl-derivative}

::: definition def:hmec-hyperregular (Regular and hyperregular Lagrangians) {lean="none: math3-lean has this definition for a configuration space that is an open set of a vector space, not yet for every manifold"}
A Lagrangian $L$ on $Q$ is called regular if $W$ is invertible at every point of $TQ$. It is a **hyperregular Lagrangian** if $\mathbb{F}L \colon TQ \to T^*Q$ is a diffeomorphism. If $L$ depends on $t$, this must hold at each time.
:::

By @eq:hmec-fl-derivative and the inverse function theorem (@thm:inverse-function), $L$ is regular exactly when $\mathbb{F}L$ is a [[local-diffeomorphism|local diffeomorphism]]. So a hyperregular $L$ is regular, but the converse is false.

::: example ex:hmec-three-lagrangians (Three Lagrangians on the line)
1. For $L = \frac12mv^2 - U(q)$ with $m > 0$ we have $p = mv$. This $L$ is hyperregular.
2. For $L = e^v$ we have $p = e^v$ and $W = e^v > 0$. This $L$ is regular. But only the momenta $p > 0$ occur, so $L$ is not hyperregular.
3. For $L = \frac14v^4$ we have $p = v^3$. The map is a bijection, but $W = 3v^2$ is $0$ at $v = 0$, and the inverse $v = p^{1/3}$ is not smooth there. So $L$ is not regular.
:::

For a system of mechanics the kinetic energy is a [[riemannian-metric|Riemannian metric]], and everything is well behaved.

::: proposition prop:hmec-natural-legendre (The Legendre map of a natural system) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $L = \frac12\langle v, v\rangle_q - U(q)$ be the Lagrangian of a [[natural-mechanical-system|natural mechanical system]]. Then $L$ is hyperregular, and
$$ \mathbb{F}L(q, v) = \langle v, \cdot\,\rangle_q . $$
In a natural chart $p = W(q)v$, where $W(q) = (g_{ij}(q))$ is the matrix of the metric. So $\mathbb{F}L$ is on each tangent space the linear isomorphism $T_qQ \to T_q^*Q$ that the metric gives.
:::

::: proof
We have $L(q, v + sw) = L(q, v) + s\langle v, w\rangle_q + \frac12s^2\langle w, w\rangle_q$. The derivative at $s = 0$ is $\langle v, w\rangle_q$. In a chart this is $\sum g_{ij}(q)v^iw^j$, so $p = W(q)v$ and the matrix of @def:hmec-hyperregular is $W(q)$. It is positive definite, so $v = W(q)^{-1}p$. Thus $\mathbb{F}L$ is a bijection, and its inverse has smooth components, since the entries of $W(q)^{-1}$ are smooth.
:::

@fig:hmec-legendre-map shows this map for a bead on an ellipse. The configuration space is a circle, and $TQ$ and $T^*Q$ are both cylinders. But a circle of constant velocity in $TQ$ is not a circle of constant momentum in $T^*Q$.

::: figure fig:hmec-legendre-map {fig=c8-hmec-legendre-map width=1.0}
The Legendre map of a free bead of mass $1$ on an ellipse, at the point $(1.3\cos q, 0.7\sin q)$. (a) The tangent bundle with the curves $v = 0$, $v = \pm\frac12$ and $v = \pm1$. (b) Their images in the cotangent bundle, with $p = (1.69\sin^2q + 0.49\cos^2q)\,v$. Each vertical line goes to the vertical line of the same $q$ by a linear map, and the factor depends on $q$.
:::

For the pendulum the factor is constant: $p = m\ell^2v$. This is why its two phase pictures look the same.

::: check chk:hmec-opening
1. Find the conjugate momentum for $L = \frac12m\ell^2v^2 + bv$ with a constant $b$. Is $L$ hyperregular?
2. A point moves with $L = -mc_0^2\sqrt{1 - v^2/c_0^2}$ for $\lvert v\rvert < c_0$. Show that $v \mapsto p$ is a bijection of $(-c_0, c_0)$ onto $\mathbb{R}$, and find $v$ from $p$.
3. In polar coordinates, express $p_r$ and $p_\theta$ by $x$, $y$, $p_x$ and $p_y$.
:::
