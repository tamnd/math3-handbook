---
title: Metrics and frames
---

Let $x = (x^1, \dots, x^n)$ be a chart on $U \subseteq M$, with the coordinate fields $\partial_i = \frac{\partial}{\partial x^i}$. On $U$ the metric is the symmetric, positive definite matrix $G = (g_{ij})$ with the smooth entries $g_{ij} = \langle \partial_i, \partial_j \rangle$. Then $g = \sum_{i, j} g_{ij} \, dx^i \, dx^j$ and $\langle X, Y \rangle = \sum_{i, j} g_{ij} X^i Y^j$. If $y$ is a second chart and $J$ is the matrix of the derivatives $\frac{\partial x^i}{\partial y^j}$, then $g$ has in the chart $y$ the matrix
$$ \tilde{G} = J^{\mathsf T} G J . $$ {#eq:rmet-change}
In polar coordinates of the plane this turns $dx^2 + dy^2$ into $dr^2 + r^2 d\theta^2$.

At each point the vectors $w$ with $|w| \le \rho$ form an ellipse, given in the chart by $w^{\mathsf T} G w \le \rho^2$. It is large where the chart shrinks the manifold. @fig:rmet-ellipses draws these ellipses for two metrics.

::: figure fig:rmet-ellipses {fig=g8-rmet-ellipses width=0.95}
The balls $|w| \le 0.2$ in the tangent spaces, drawn in two charts. Left: the unit sphere in longitude $u$ and latitude $v$, with $g = \cos^2 v \, du^2 + dv^2$. The half axis in the direction $u$ is $0.2000$, $0.2309$ and $0.4000$ at the latitudes $0$, $30$ and $60$ degrees. Right: the half-plane with $g = \frac{dx^2 + dy^2}{y^2}$, where the balls are discs of radius $0.2 y$.
:::

## Orthonormal frames

The coordinate fields are rarely orthonormal.

::: definition def:rmet-frame (Orthonormal frame field)
An **orthonormal frame field** on an open set $U \subseteq M$ is a family of smooth vector fields $E_1, \dots, E_n$ on $U$ such that $E_1(p), \dots, E_n(p)$ is an orthonormal basis of $T_pM$ for each $p \in U$.
:::

::: proposition prop:rmet-frames (Orthonormal frames exist locally)
Each point of $M$ has a neighbourhood with an orthonormal frame field. More exactly, let $X_1, \dots, X_n$ be smooth fields on $U$ that are a basis of $T_pM$ at each $p \in U$. Then there is exactly one orthonormal frame field $E_1, \dots, E_n$ on $U$ such that each $E_k$ is a combination of $X_1, \dots, X_k$ with a positive coefficient of $X_k$.
:::

::: proof
We use the process of Gram and Schmidt at each point. Put
$$ V_k = X_k - \sum_{i < k} \langle X_k, E_i \rangle E_i , \qquad E_k = \frac{V_k}{|V_k|} , \qquad k = 1, \dots, n . $$
If $E_1, \dots, E_{k-1}$ are smooth, then so is $V_k$. It is not $0$ at any point, since $X_k$ is not in the span of $X_1, \dots, X_{k-1}$. So $|V_k|$ is a smooth positive function, and $E_k$ is smooth. At each point $E_k$ is the unit vector in the span of $X_1, \dots, X_k$ that is orthogonal to $X_1, \dots, X_{k-1}$ and has a positive coefficient of $X_k$. This gives the uniqueness. For the first statement take coordinate fields.
:::

The dual coframe of $E_1, \dots, E_n$ is the family of covector fields $\omega^1, \dots, \omega^n$ with $\omega^i(E_j) = \delta^i_j$. In terms of it the metric has constant coefficients:
$$ g = \sum_i \omega^i \otimes \omega^i , \qquad X = \sum_i \langle X, E_i \rangle E_i , $$
as we see by inserting the $E_j$. Conversely, when $g$ is written as a sum of squares of $n$ covector fields, these fields form an orthonormal coframe.

::: example ex:rmet-polar-frame (A frame that is not a coordinate frame)
On the plane without $0$, $g = dr^2 + (r \, d\theta)^2$. So $\omega^1 = dr$, $\omega^2 = r \, d\theta$ is an orthonormal coframe, with the frame $E_1 = \partial_r$, $E_2 = \frac1r \partial_\theta$. If $E_1, E_2$ were the coordinate fields of a chart $(y^1, y^2)$, then $\omega^2 = dy^2$ would have $d\omega^2 = 0$. But $d(r \, d\theta) = dr \wedge d\theta \ne 0$.
:::

A chart with orthonormal coordinate fields exists only if the metric is flat, since then $g = \sum_i (dx^i)^2$.

## Vectors and covectors

The metric identifies $T_pM$ with $T_p^*M$: a vector $v$ gives the covector $v^\flat = \langle v, \cdot \rangle$, and a covector $\omega$ gives the vector $\omega^\sharp$ with $\langle \omega^\sharp, w \rangle = \omega(w)$. In a chart this is the multiplication by $G$ and by $G^{-1} = (g^{ij})$ (@eq:tlie-musical). In an orthonormal frame $E_i^\flat = \omega^i$, so $v$ and $v^\flat$ have the same components.

The gradient $\nabla f = (df)^\sharp$ (@def:tlie-gradient) is $\sum_i (E_i f) E_i$ in an orthonormal frame. In polar coordinates its part along the circles is $\frac1r \frac{\partial f}{\partial \theta} \, E_2 = \frac{1}{r^2} \frac{\partial f}{\partial \theta} \, \partial_\theta$, one field written in two frames.

::: pitfall
The numbers $X^i$ in a chart and the numbers $\langle X, E_i \rangle$ in an orthonormal frame are different components of one vector. The length is the root of the sum of their squares only for the second kind.
:::

## Local isometries

A local isometry $F \colon (M, g) \to (N, h)$ satisfies $F^*h = g$ (@def:tlie-isometry). Equivalently, $dF_p$ takes an orthonormal basis of $T_pM$ to one of $T_{F(p)}N$, for each $p$. For surfaces in $\mathbb{R}^3$ this is the definition of G3.

A local isometry keeps the length of each curve, so $d_h(F(p), F(q)) \le d_g(p, q)$. An isometry keeps the distance, since its inverse satisfies the same inequality. A local isometry may shorten distances: the map $t \mapsto (\cos t, \sin t)$ from $\mathbb{R}$ onto the unit circle takes $0$ and $2\pi$ to one point. A quantity that is computed from $g$ only, such as the Gauss curvature of a surface, is the same at $p$ and at $F(p)$.

::: check chk:rmet-frames
1. The metric on an open set of the plane is $dx^2 + 2x \, dx \, dy + (1 + x^2) \, dy^2$. Write it as a sum of two squares, and find an orthonormal frame.
2. Let $g = e^{2x}(dx^2 + dy^2)$. Compute $|\nabla x|$.
:::
