---
title: Frames, groups and operators
---

Christoffel symbols use a chart. On many manifolds an orthonormal frame is better, because its connection matrix is skew-symmetric and has fewer entries. This section also writes the Hessian, the divergence and the equation of Killing fields with $\nabla$.

## The first equation of Cartan

Let $e_1, \dots, e_n$ be an orthonormal frame on an open set $U$, and let $\theta^1, \dots, \theta^n$ be the dual frame of $1$-forms, so $\theta^i(e_j) = 1$ for $i = j$ and $0$ otherwise.

::: theorem thm:lcc-cartan-first (First structure equation)
The connection forms of the Levi-Civita connection in the frame $(e_i)$ are the only $1$-forms $\omega^i_j$ on $U$ with
$$ d\theta^i = -\omega^i_j \wedge \theta^j , \qquad \omega^i_j = -\omega^j_i . $$ {#eq:lcc-cartan-first}
:::

::: proof
Matrices $\omega$ of $1$-forms on $U$ correspond to connections on $TU$ by @eq:lcc-connection-forms. The connection is metric exactly if $\omega$ is skew-symmetric, by @prop:lcc-metric. For the torsion, @eq:lcc-local-formula gives $\theta^i(\nabla_X Y) = X(\theta^i(Y)) + \omega^i_j(X) \, \theta^j(Y)$. So
$$ \theta^i(T(X, Y)) = X(\theta^i(Y)) - Y(\theta^i(X)) - \theta^i([X, Y]) + (\omega^i_j \wedge \theta^j)(X, Y) = (d\theta^i + \omega^i_j \wedge \theta^j)(X, Y) $$
by @eq:dfm-invariant-formula. So @eq:lcc-cartan-first says that the connection is metric and has no torsion. By @thm:lcc-levi-civita there is exactly one such connection.
:::

In practice you compute $d\theta^i$ and guess skew forms that satisfy the equation. The theorem says that a correct guess is the answer.

::: example ex:lcc-warped-frame (Rotational metrics with a frame)
For $g = dr^2 + f(r)^2 d\theta^2$ take $\theta^1 = dr$ and $\theta^2 = f \, d\theta$. Then $d\theta^1 = 0$ and $d\theta^2 = f' \, dr \wedge d\theta$. The guess $\omega^2_1 = f' \, d\theta = -\omega^1_2$ works: $-\omega^2_1 \wedge \theta^1 = -f' \, d\theta \wedge dr = d\theta^2$, and $-\omega^1_2 \wedge \theta^2 = f' f \, d\theta \wedge d\theta = 0$. One form replaces the three symbols of @eq:lcc-warped-gamma. The curvature is
$$ \Omega^2_1 = d\omega^2_1 = f'' \, dr \wedge d\theta = \frac{f''}{f} \, \theta^1 \wedge \theta^2 . $$
For $f = \sin r$ the factor is $-1$, as in @eq:lcc-sphere-curvature. For $f = \sinh r$ it is $+1$, and for $f = r$ it is $0$.
:::

## Lie groups

::: proposition prop:lcc-biinvariant (Bi-invariant metrics)
Let $G$ be a Lie group with a bi-invariant metric. For left-invariant fields
$$ \nabla_X Y = \tfrac{1}{2} [X, Y] . $$ {#eq:lcc-biinvariant}
:::

::: proof
For left-invariant $X$, $Y$, $Z$ the function $\langle Y, Z \rangle$ is constant, so the first three terms of @eq:lcc-koszul vanish. Conjugation by $\exp(tZ)$ is an isometry that fixes the identity. Its derivative $\operatorname{Ad}(\exp tZ)$ keeps the inner product of the Lie algebra. The derivative of $\langle \operatorname{Ad}(\exp tZ) X, \operatorname{Ad}(\exp tZ) Y \rangle$ at $t = 0$ is
$$ \langle [Z, X], Y \rangle + \langle X, [Z, Y] \rangle = 0 . $$
So $\langle [Z, X], Y \rangle = \langle [Y, Z], X \rangle$, and the last two terms of @eq:lcc-koszul cancel.
:::

For left-invariant fields @eq:lcc-curvature and Jacobi's identity then give $R(X, Y) Z = -\frac{1}{4} [[X, Y], Z]$ (@exr:lcc-lie-group).

## The Hessian

Let $f$ be a smooth function on a Riemannian manifold. The gradient has $\langle \operatorname{grad} f, Y \rangle = Yf$ (@def:tlie-gradient). In $\mathbb{R}^n$ the matrix of second derivatives is the derivative of the gradient. This works on $M$ too.

::: definition def:lcc-hessian (Hessian)
The **Hessian on a Riemannian manifold** of a function $f$ is the bilinear form
$$ \operatorname{Hess} f(X, Y) = \langle \nabla_X \operatorname{grad} f, Y \rangle = X(Yf) - (\nabla_X Y) f . $$ {#eq:lcc-hessian}
:::

The two expressions agree because $\nabla$ is metric. The second one shows that the form is symmetric: the difference for $(X, Y)$ and $(Y, X)$ is $[X, Y] f - (\nabla_X Y - \nabla_Y X) f = -T(X, Y) f = 0$. In a chart
$$ \operatorname{Hess} f(\partial_i, \partial_j) = \partial_i \partial_j f - \Gamma^k_{ij} \, \partial_k f . $$ {#eq:lcc-hessian-chart}
At a critical point of $f$ the second term is $0$, and the Hessian does not depend on the metric.

::: figure fig:lcc-hessian {fig=g8-lcc-hessian width=1.0}
The height function on a torus that stands upright, with the circle radii $2$ and $1$. (a) The four critical points, at the heights $3$, $1$, $-1$ and $-3$. (b) The height near each critical point, as the graph of half the Hessian. Its eigenvalues are $-1$ and $-\frac{1}{3}$ at the top, $-1$ and $1$ at the two saddle points, and $1$ and $\frac{1}{3}$ at the bottom.
:::

## Divergence

::: proposition prop:lcc-divergence (Divergence)
Let $X$ be a vector field on a Riemannian manifold $M$.

1. If $M$ is oriented, then $\operatorname{div} X$ of @def:stk-divergence is the trace of the linear map $v \mapsto \nabla_v X$. In each chart, with $G = \det(g_{ij})$,
$$ \operatorname{tr} \nabla X = \frac{1}{\sqrt{G}} \, \partial_i \big( \sqrt{G} \, X^i \big) . $$ {#eq:lcc-divergence}
2. Take $\operatorname{div} X = \operatorname{tr} \nabla X$ as the definition on every $M$. If $X$ has compact support, then $\int_M \operatorname{div} X \, dV_g = 0$ for the density $dV_g$ of Section 1.8, whether $M$ is orientable or not.
:::

::: proof
For 1, @eq:lcc-nabla-chart gives $\operatorname{tr} \nabla X = \partial_i X^i + \Gamma^i_{ij} X^j$. In @eq:lcc-christoffel with $k = i$ two terms cancel, and $\Gamma^i_{ij} = \frac{1}{2} g^{il} \, \partial_j g_{il} = \frac{1}{2} \, \partial_j \log G$, by the derivative of a determinant. This is @eq:lcc-divergence. In an oriented chart $dV_g = \sqrt{G} \, dx^1 \wedge \dots \wedge dx^n$. By @thm:dfm-cartan $\mathcal{L}_X dV_g = d(\iota_X dV_g) = \partial_i(\sqrt{G} \, X^i) \, dx^1 \wedge \dots \wedge dx^n$, which is the same function times $dV_g$.

For 2, cover the support of $X$ by finitely many chart domains, and take functions $\chi_\alpha$ of a partition of unity with $\sum_\alpha \chi_\alpha = 1$ on the support (@thm:pou-partition-exists). Then $\operatorname{div} X = \sum_\alpha \operatorname{div}(\chi_\alpha X)$, and each field $\chi_\alpha X$ has compact support in one chart. There the density is $\sqrt{G} \, dx^1 \cdots dx^n$, so
$$ \int_M \operatorname{div}(\chi_\alpha X) \, dV_g = \int_{\mathbb{R}^n} \partial_i \big( \sqrt{G} \, \chi_\alpha X^i \big) \, dx^1 \cdots dx^n = 0 . $$
In the $i$-th term, integrate over $x^i$ first.
:::

So $\Delta f = \operatorname{div} \operatorname{grad} f$ is the trace of the Hessian, and $\int_M \Delta f \, dV_g = 0$ on each compact $M$.

## Killing fields

::: proposition prop:lcc-killing (The Killing equation)
A vector field $X$ is a Killing field exactly if $\nabla X$ is skew, that is,
$$ \langle \nabla_Y X, Z \rangle + \langle Y, \nabla_Z X \rangle = 0 \qquad \text{for all } Y, Z . $$ {#eq:lcc-killing}
:::

::: proof
By the product rule for $\mathcal{L}_X$ and then the metric rule for $\nabla$,
$$ (\mathcal{L}_X g)(Y, Z) = X \langle Y, Z \rangle - \langle [X, Y], Z \rangle - \langle Y, [X, Z] \rangle = \langle \nabla_X Y - [X, Y], Z \rangle + \langle Y, \nabla_X Z - [X, Z] \rangle . $$
There is no torsion, so this is the left side of @eq:lcc-killing. A Killing field is a field with $\mathcal{L}_X g = 0$ (@def:tlie-killing).
:::

A Killing field has the divergence $0$, since the trace of a skew map is $0$. In $\mathbb{R}^n$ the fields $X(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ of @prop:tlie-killing-plane have $\nabla X = A$, a skew-symmetric matrix.

::: check chk:lcc-frames
1. Find $\omega^2_1$ for the half-plane with $\theta^1 = dx/y$ and $\theta^2 = dy/y$.
2. Compute the Hessian of $f = r^2/2$ for the metric $dr^2 + r^2 d\theta^2$ from @eq:lcc-hessian-chart.
3. Why does a compact Riemannian manifold have no function with $\Delta f = 1$?
:::
