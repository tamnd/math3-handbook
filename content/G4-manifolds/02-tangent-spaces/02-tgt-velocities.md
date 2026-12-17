---
title: Tangent vectors as velocities
---

Before we define tangent vectors on a manifold, we look at a case where we already know the answer. The sphere $S^2$ sits in $\mathbb{R}^3$, and N2 defined its tangent space through the velocities of curves. This section computes that space, and then asks what a tangent vector does that can be said without $\mathbb{R}^3$.

## The velocities of curves on the sphere

N2 calls a vector $\mathbf{v} \in \mathbb{R}^3$ tangent to $S^2$ at $\mathbf{p}$ when it is the velocity $\boldsymbol{\gamma}'(0)$ of a curve $\boldsymbol{\gamma}$ in $S^2$ with $\boldsymbol{\gamma}(0) = \mathbf{p}$. These vectors form the [[tangent-space-level-set|tangent space]] $T_{\mathbf{p}}S^2$ of the level set (@def:tangent-space-level-set).

::: example ex:tgt-sphere-velocities (The tangent plane of the sphere)
Let $\mathbf{p} \in S^2$. Then $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp = \{ \mathbf{v} \in \mathbb{R}^3 : \mathbf{p} \cdot \mathbf{v} = 0 \}$.

First, each velocity is orthogonal to $\mathbf{p}$. If $\boldsymbol{\gamma}$ is a curve in $S^2$, then $\boldsymbol{\gamma}(t) \cdot \boldsymbol{\gamma}(t) = 1$ for all $t$. The derivative at $0$ gives $2\boldsymbol{\gamma}(0) \cdot \boldsymbol{\gamma}'(0) = 0$, so $\mathbf{p} \cdot \boldsymbol{\gamma}'(0) = 0$.

Second, each $\mathbf{v} \perp \mathbf{p}$ is a velocity. For $\mathbf{v} = \mathbf{0}$ take the constant curve. For $\mathbf{v} \ne \mathbf{0}$, the great circle
$$ \boldsymbol{\gamma}(t) = \cos(t \lVert \mathbf{v} \rVert) \, \mathbf{p} + \sin(t \lVert \mathbf{v} \rVert) \, \frac{\mathbf{v}}{\lVert \mathbf{v} \rVert} $$ {#eq:tgt-great-circle}
lies in $S^2$, since $\mathbf{p}$ and $\mathbf{v}/\lVert \mathbf{v} \rVert$ are orthonormal. It has $\boldsymbol{\gamma}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}'(0) = \lVert \mathbf{v} \rVert \, \mathbf{v}/\lVert \mathbf{v} \rVert = \mathbf{v}$.
:::

So the tangent space of $S^2$ at $\mathbf{p}$ is a plane through $\mathbf{0}$, and its translate $\mathbf{p} + \mathbf{p}^\perp$ touches the sphere at $\mathbf{p}$. @fig:tgt-velocities shows three curves through one point and their velocities. Many curves have the same velocity: a great circle, a small circle and a wiggly curve may all leave $\mathbf{p}$ with the same $\mathbf{v}$. The tangent vector keeps only the first order behaviour of the curve.

::: figure fig:tgt-velocities {fig=g4-tgt-velocities width=0.9}
Three curves through a point $\mathbf{p}$ of $S^2$: a great circle, a circle of latitude and a third curve that winds about. Their velocities at $\mathbf{p}$ lie in the plane $\mathbf{p}^\perp$, drawn at $\mathbf{p}$. The great circle and the third curve leave $\mathbf{p}$ with the same velocity.
:::

The same proof works for $S^n \subseteq \mathbb{R}^{n+1}$. It is a case of @prop:tangent-space-kernel of N2: $S^n$ is the level set $g = 1$ of $g(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$, and $\ker Dg(\mathbf{p}) = \ker (2\mathbf{p}^{\mathsf T}) = \mathbf{p}^\perp$.

## What a velocity does to a function

A velocity can differentiate functions. Let $f$ be smooth on an open set of $\mathbb{R}^3$ that contains $S^2$, and let $\boldsymbol{\gamma}$ be a curve in $S^2$ with $\boldsymbol{\gamma}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}'(0) = \mathbf{v}$. By the chain rule,
$$ \frac{d}{dt} f\big( \boldsymbol{\gamma}(t) \big) \Big|_{t = 0} = \nabla f(\mathbf{p}) \cdot \mathbf{v} = D_{\mathbf{v}} f(\mathbf{p}) , $$ {#eq:tgt-velocity-derivative}
the [[directional-derivative|directional derivative]] of $f$ at $\mathbf{p}$ along $\mathbf{v}$ (@def:directional-derivative). The number depends only on $\mathbf{v}$, not on the curve. It also depends only on the values of $f$ on the sphere: two functions that agree on $S^2$ have the same derivative along each curve in $S^2$.

::: example ex:tgt-height-velocity (The height function along a curve)
Take $f(x, y, z) = z$ and the point $\mathbf{p} = (1, 0, 0)$ on the equator. For $\mathbf{v} = (0, a, b) \in \mathbf{p}^\perp$, @eq:tgt-velocity-derivative gives $D_{\mathbf{v}} f(\mathbf{p}) = b$. The function $g(x, y, z) = z + x^2 + y^2 + z^2 - 1$ agrees with $f$ on $S^2$, and $\nabla g(\mathbf{p}) \cdot \mathbf{v} = (2, 0, 1) \cdot (0, a, b) = b$ as well. But along $\mathbf{w} = (1, 0, 0)$, which is not tangent, $f$ and $g$ have the derivatives $0$ and $2$.
:::

So a tangent vector $\mathbf{v}$ at $\mathbf{p}$ gives a map $f \mapsto D_{\mathbf{v}} f(\mathbf{p})$ on the smooth functions on $S^2$. This map has two properties. It is linear in $f$. It obeys the product rule
$$ D_{\mathbf{v}}(fg)(\mathbf{p}) = f(\mathbf{p}) \, D_{\mathbf{v}} g(\mathbf{p}) + g(\mathbf{p}) \, D_{\mathbf{v}} f(\mathbf{p}) . $$ {#eq:tgt-product-rule}
And different vectors give different maps: the coordinate function $x^i$ restricted to $S^2$ has the derivative $v^i$ along $\mathbf{v}$, so the map recovers each coordinate of $\mathbf{v}$.

## The problem with the projective plane

Now try the same on $\mathbb{R}P^2$. Its points are lines through $\mathbf{0}$ in $\mathbb{R}^3$, and it is not given as a subset of any $\mathbb{R}^N$. A curve $\gamma \colon (-\delta, \delta) \to \mathbb{R}P^2$ has no derivative $\gamma'(0)$ as a vector, since there is no vector space to subtract its points in. We could pick a chart and use the velocity of $\varphi \circ \gamma$ in $\mathbb{R}^2$. But then the answer depends on the chart, and we must explain how it changes from chart to chart.

There are three ways out, and all three appear in the books.

1. *Velocities in charts.* A tangent vector is a class of curves through $p$ that have the same velocity in one chart, and so in all charts. This is the closest to the picture.
2. *Vectors in charts.* A tangent vector is a rule that gives a vector $\mathbf{v}_\varphi \in \mathbb{R}^n$ for each chart $\varphi$ at $p$, with $\mathbf{v}_\psi = D(\psi \circ \varphi^{-1})(\varphi(p)) \, \mathbf{v}_\varphi$. This is the definition of the physics books.
3. *Derivations.* A tangent vector is a linear map on the smooth functions that obeys the product rule @eq:tgt-product-rule at $p$. It uses only $C^\infty(M)$, with no charts and no curves.

We take the third way, as Chevalley did [@chevalley1946], because it needs no choices. @sec:tgt-derivations defines derivations and proves that they form a vector space of dimension $n$. @sec:tgt-differential then shows that the other two ways give the same space: each velocity of a curve is a derivation, and each derivation has a vector in each chart that changes by the rule of the second way. For $S^2$ we recover the plane $\mathbf{p}^\perp$.

::: check chk:tgt-velocities
1. Find the tangent space of the circle $x^2 + y^2 = 1$ at $(0, 1)$, and a curve with the velocity $(3, 0)$ there.
2. Compute $D_{\mathbf{v}} f(\mathbf{p})$ for $f(x, y, z) = xy$, $\mathbf{p} = (0, 0, 1)$ and $\mathbf{v} = (1, 2, 0)$. Is the answer the same for $f(x, y, z) = xyz$?
3. Let $\mathbf{p} \in S^2$ and let $\mathbf{v} \in \mathbf{p}^\perp$ be a unit vector. What is the second derivative of @eq:tgt-great-circle at $t = 0$?
:::
