---
title: Sectional curvature
---

A tensor with four arguments is hard to picture. We take one number for each plane.

::: definition def:rcur-sectional (Sectional curvature)
Let $\sigma \subseteq T_pM$ be a plane, that is, a subspace of dimension $2$, with the basis $u, v$. The **sectional curvature** of $\sigma$ is
$$ K(\sigma) = K(u, v) = \frac{\langle R(u, v) v, u \rangle}{|u|^2 |v|^2 - \langle u, v \rangle^2} . $$ {#eq:rcur-sectional}
:::

The denominator is the square of the area of the parallelogram of $u$ and $v$. If you change the basis of $\sigma$ by a matrix of determinant $d$, then the numerator and the denominator are both multiplied by $d^2$, because $R(u, v, z, w)$ is skew in $u, v$ and in $z, w$. So $K(\sigma)$ depends only on the plane.

For $n = 2$ there is one plane at each point, and $K$ is a function on $M$. We call it the Gauss curvature also when $M$ does not lie in $\mathbb{R}^3$. For a surface in $\mathbb{R}^3$ it is the [[gauss-curvature|Gauss curvature]] of G3, as we saw after @eq:rcur-chart. In an orthonormal frame @ex:lcc-warped-frame gives $K = -f''/f$ for the metric $dr^2 + f(r)^2 d\theta^2$.

::: example ex:rcur-spheroid (A spheroid)
Rotate the ellipse with the half axes $1$ and $c$ around the axis of length $c$. The point $(\sin\varphi \cos\theta, \sin\varphi \sin\theta, c \cos\varphi)$ gives the metric $w^2 d\varphi^2 + \sin^2\varphi \, d\theta^2$ with $w^2 = \cos^2\varphi + c^2 \sin^2\varphi$. The arc length $r$ of the profile has $dr = w \, d\varphi$. So with $f = \sin\varphi$
$$ \frac{df}{dr} = \frac{\cos\varphi}{w} , \qquad \frac{d^2 f}{dr^2} = -\frac{\sin\varphi}{w^4} \big( w^2 + (c^2 - 1) \cos^2\varphi \big) = -\frac{c^2 \sin\varphi}{w^4} , \qquad K = \frac{c^2}{w^4} . $$
At the poles $K = c^2$, and on the equator $K = 1/c^2$. For $c > 1$ the surface is long, and it is most curved at its two ends.
:::

## The planes determine the tensor

::: proposition prop:rcur-sectional-determines (Sectional curvature determines the tensor)
Let $R$ and $R'$ be in $\mathcal{R}(V)$. If $R(u, v, v, u) = R'(u, v, v, u)$ for all $u, v \in V$, then $R = R'$.
:::

::: proof
The difference $D = R - R'$ is in $\mathcal{R}(V)$, and $D(u, v, v, u) = 0$ for all $u, v$. Put $u + w$ for $u$. The mixed terms give $D(u, v, v, w) + D(w, v, v, u) = 0$. By the symmetries the two terms are equal: $D(w, v, v, u) = D(v, u, w, v) = D(u, v, v, w)$. So $D(u, v, v, w) = 0$. Now put $v + z$ for $v$. We get $D(u, v, z, w) = -D(u, z, v, w)$, so $D$ is skew in the second and third argument. It is skew in the first and second argument too. Hence it does not change under a cyclic change of the first three arguments, and the first Bianchi identity says $3D = 0$.
:::

So all planes at $p$ together know the whole tensor. In particular, we know the tensor if all planes have the same curvature.

::: corollary cor:rcur-constant (Constant curvature)
At a point $p$ all planes have the sectional curvature $k$ if and only if
$$ R(X, Y) Z = k \big( \langle Y, Z \rangle X - \langle X, Z \rangle Y \big) \qquad \text{for all } X, Y, Z \in T_pM . $$ {#eq:rcur-constant}
:::

::: proof
The right side of @eq:rcur-constant, paired with $W$, is a form in $\mathcal{R}(T_pM)$, and $K(\sigma) = k$ for it. By @prop:rcur-sectional-determines it is the only one.
:::

In a chart $R_{ijkl} = k \, (g_{il} g_{jk} - g_{ik} g_{jl})$. We say that $M$ has constant curvature $k$ if all planes at all points have $K(\sigma) = k$.

::: example ex:rcur-models (The three model spaces)
Let $\kappa$ be $1$, $0$ or $-1$, and take the metric $g = \big( 1 + \frac{\kappa}{4} |x|^2 \big)^{-2} \sum_i (dx^i)^2$. For $\kappa = 1$ it is the unit sphere $S^n$ in the chart of stereographic projection, and for $\kappa = -1$ it is $\mathbb{H}^n$ in the ball model of @prop:rmet-hyperbolic-models. In both cases we have put $\frac{x}{2}$ for the usual coordinates. Since $g_{ij} = \big( 1 - \frac{\kappa}{2} |x|^2 + \dots \big) \delta_{ij}$, at $x = 0$ the first derivatives vanish, and $\partial_k \partial_l g_{ij} = -\kappa \, \delta_{kl} \delta_{ij}$. By @eq:rcur-chart
$$ R_{ijkl} = \tfrac{\kappa}{2} \big( {-\delta_{ik} \delta_{jl}} - \delta_{jl} \delta_{ik} + \delta_{il} \delta_{jk} + \delta_{jk} \delta_{il} \big) = \kappa \, ( \delta_{il} \delta_{jk} - \delta_{ik} \delta_{jl} ) . $$
So all planes at this point have the curvature $\kappa$. By @prop:rmet-models-symmetric an isometry takes this point to any other. Hence $S^n$, $\mathbb{R}^n$ and $\mathbb{H}^n$ have the constant curvatures $1$, $0$ and $-1$.
:::

If you multiply $g$ by a constant $c^2$, then $\nabla$ and $R(X, Y)Z$ do not change, and $K$ is divided by $c^2$. So $S^n(r)$ has the curvature $1/r^2$.

## A product

::: example ex:rcur-two-spheres (Planes in a product of two spheres)
Let $M = S^2 \times S^2$ with the product metric, and write $u = u_1 + u_2$ for the parts of a vector in the two factors. By @exr:lcc-product the curvature tensor is the sum of the two tensors, so
$$ \langle R(u, v)v, u \rangle = |u_1 \wedge v_1|^2 + |u_2 \wedge v_2|^2 , \qquad |a \wedge b|^2 = |a|^2 |b|^2 - \langle a, b \rangle^2 . $$ {#eq:rcur-product}
For orthonormal $u, v$ this is $K(u, v)$. With $|u_1|^2 = a$ and $|v_1|^2 = b$ we get $0 \le K(u, v) \le ab + (1 - a)(1 - b) \le 1$. The value $1$ belongs to the two tangent planes of the factors. The value $0$ belongs to a plane with one direction from each factor. It is tangent to a flat torus, the product of two great circles.

To see the values between, let $(e_1, e_2)$ and $(f_1, f_2)$ be orthonormal bases in the two factors, and take the plane of $u = \cos\alpha \, e_1 + \sin\alpha \, f_1$ and $v = \cos\beta \, e_2 + \sin\beta \, f_2$. Then $K = \cos^2\alpha \cos^2\beta + \sin^2\alpha \sin^2\beta$ (@fig:rcur-planes).
:::

::: figure fig:rcur-planes {fig=g8-rcur-planes width=1.0}
The sectional curvature of the planes of $S^2 \times S^2$ in @ex:rcur-two-spheres. (a) Level lines of $K$ over the angles $\alpha$ and $\beta$. The value $1$ is at two opposite corners, and $0$ at the other two. (b) $K$ along the diagonal $\alpha = \beta$ and along $\alpha + \beta = 90^\circ$. All planes with $\alpha = 45^\circ$ have $K = \frac{1}{2}$.
:::

::: check chk:rcur-sectional
1. Compute $K$ for the metric $dr^2 + e^{2r} d\theta^2$.
2. What are the sectional curvatures of $S^2(r) \times \mathbb{R}$?
3. Find an orthonormal pair in $S^2 \times S^2$ with $K(u, v) = \frac{1}{4}$.
:::
