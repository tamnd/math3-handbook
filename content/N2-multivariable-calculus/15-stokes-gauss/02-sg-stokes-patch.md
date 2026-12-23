---
title: Stokes's theorem for a patch
---

Let $R = [a, b] \times [c, d]$ be a rectangle in the $uv$-plane, and let $\mathbf{r}$ map $R$ into space. The positively oriented boundary $\partial R$ of @def:positively-oriented-boundary runs along the four sides of $R$ in turn. Its image is a closed curve in space,
$$ \mathbf{r}(\partial R) : \quad \text{the four curves } \mathbf{r}(u, c), \ \mathbf{r}(b, v), \ \mathbf{r}(u, d), \ \mathbf{r}(a, v) , $$
with $u$ increasing on the first, $v$ increasing on the second, $u$ decreasing on the third and $v$ decreasing on the fourth. We call it the [boundary curve]{.idx} of the patch. @fig:sg-stokes-patch shows a patch, its boundary curve and its normal $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$. If you walk along the boundary curve with your head in the direction of $\mathbf{N}$, the surface is on your left. This is the [right hand rule]{.idx}: when the fingers of your right hand curl along the boundary curve, the thumb points along $\mathbf{N}$.

::: figure fig:sg-stokes-patch {fig=n2-stokes-patch width=0.95}
(a) The rectangle $R = [0, 1] \times [0, 1]$ and its positively oriented boundary. (b) Its image under the patch $\mathbf{r}(u, v) = (u, v, 0.3 + 0.4 \sin(2.5u) \cos(2v))$, the boundary curve $\mathbf{r}(\partial R)$ with the arrows that come from $\partial R$, and the normal $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$ at the point $\mathbf{r}(0.5, 0.5)$. The orientations match by the right hand rule.
:::

## The theorem

::: lemma lem:sg-curl-antisymmetric (The curl and the derivative)
Let $\mathbf{F}$ be of class $C^1$ on an open set $U \subseteq \mathbb{R}^3$, let $J = D\mathbf{F}(\mathbf{x})$ be its Jacobian matrix at a point $\mathbf{x}$ of $U$, and let $\mathbf{c} = \operatorname{curl} \mathbf{F}(\mathbf{x})$. Then for all vectors $\mathbf{w}$, $\mathbf{v}$ and $\mathbf{u}$ of $\mathbb{R}^3$,
$$ (J - J^{\mathsf{T}}) \mathbf{w} = \mathbf{c} \times \mathbf{w} , \qquad \mathbf{v} \cdot J \mathbf{u} - \mathbf{u} \cdot J \mathbf{v} = \mathbf{c} \cdot (\mathbf{u} \times \mathbf{v}) . $$
:::

::: proof
The matrix $J$ has the entry $\partial F_i / \partial x_j$ in row $i$ and column $j$. The first coordinate of $(J - J^{\mathsf{T}}) \mathbf{w}$ is
$$ (P_y - Q_x) w_2 + (P_z - R_x) w_3 = c_2 w_3 - c_3 w_2 , $$
the first coordinate of $\mathbf{c} \times \mathbf{w}$. The other two coordinates are the same computation with the letters moved in a cycle. For the second formula, $\mathbf{v} \cdot J\mathbf{u} - \mathbf{u} \cdot J\mathbf{v} = \mathbf{v} \cdot J\mathbf{u} - \mathbf{v} \cdot J^{\mathsf{T}}\mathbf{u} = \mathbf{v} \cdot (\mathbf{c} \times \mathbf{u})$. By the rule of the triple product in A1 (@prop:triple-product) this is $\mathbf{c} \cdot (\mathbf{u} \times \mathbf{v})$.
:::

::: lean lem:sg-curl-antisymmetric
:::

::: theorem thm:stokes-patch (Stokes's theorem for a patch) {lean="none: the proof needs the line integral pulled back to the rectangle and the symmetry of the second derivatives of r, and it is long"}
Let $R = [a, b] \times [c, d]$, and let $\mathbf{r}$ be a map of class $C^2$ from an open set that contains $R$ to $\mathbb{R}^3$. Let $\mathbf{F}$ be a vector field of class $C^1$ on an open set $U$ that contains $\mathbf{r}(R)$. Then
$$ \oint_{\mathbf{r}(\partial R)} \mathbf{F} \cdot d\mathbf{r} = \iint_R \operatorname{curl} \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \big( \mathbf{r}_u \times \mathbf{r}_v \big) \, du \, dv . $$ {#eq:sg-stokes-patch}
If $\mathbf{r}$ is a regular surface patch on $R$ with the image $S$, the right side is the flux $\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S}$ of @def:flux-integral.
:::

The formula @eq:sg-stokes-patch is **Stokes's theorem**. The proof moves the line integral back to the rectangle, applies Green's theorem there, and computes the scalar curl that appears with the chain rule.

::: proof
Define two functions on an open set that contains $R$:
$$ p(u, v) = \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \mathbf{r}_u(u, v) , \qquad q(u, v) = \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \mathbf{r}_v(u, v) . $$
They are of class $C^1$, because $\mathbf{F}$ is of class $C^1$ and $\mathbf{r}$ is of class $C^2$.

First we move the line integral. Let $t \mapsto (u(t), v(t))$ run along one side of $\partial R$. Its image $t \mapsto \mathbf{r}(u(t), v(t))$ has the velocity $\mathbf{r}_u u' + \mathbf{r}_v v'$ by the chain rule (@thm:chain-rule-rn). So
$$ \mathbf{F}(\mathbf{r}) \cdot \frac{d}{dt} \mathbf{r}\big( u(t), v(t) \big) = p \, u' + q \, v' , $$
and the line integral of $\mathbf{F}$ along the image of the side equals the line integral of the plane field $(p, q)$ along the side. Adding the four sides gives
$$ \oint_{\mathbf{r}(\partial R)} \mathbf{F} \cdot d\mathbf{r} = \int_{\partial R} p \, du + q \, dv . $$

Next, Green's theorem for the rectangle (@thm:green-rectangle) turns this into $\iint_R (q_u - p_v) \, du \, dv$. We compute the integrand. Write $J = D\mathbf{F}(\mathbf{r}(u, v))$. By the chain rule and the product rule for the dot product,
$$ q_u = J\mathbf{r}_u \cdot \mathbf{r}_v + \mathbf{F}(\mathbf{r}) \cdot \mathbf{r}_{vu} , \qquad p_v = J\mathbf{r}_v \cdot \mathbf{r}_u + \mathbf{F}(\mathbf{r}) \cdot \mathbf{r}_{uv} . $$
The map $\mathbf{r}$ is of class $C^2$, so $\mathbf{r}_{uv} = \mathbf{r}_{vu}$ by Schwarz's theorem (@thm:schwarz), and the second terms cancel. By @lem:sg-curl-antisymmetric with $\mathbf{u} = \mathbf{r}_u$ and $\mathbf{v} = \mathbf{r}_v$,
$$ q_u - p_v = \mathbf{r}_v \cdot J\mathbf{r}_u - \mathbf{r}_u \cdot J\mathbf{r}_v = \operatorname{curl} \mathbf{F}(\mathbf{r}) \cdot (\mathbf{r}_u \times \mathbf{r}_v) . $$
This is the integrand of @eq:sg-stokes-patch. The last sentence of the theorem is @def:flux-integral with $D = R$.
:::

The theorem does not need $\mathbf{r}$ to be one to one, and it does not need $\mathbf{N} \ne \mathbf{0}$. This makes it useful for surfaces such as discs and hemispheres, whose natural maps on a rectangle are not one to one on the boundary. When a side of $R$ is mapped to a single point, its image contributes 0 to the line integral. When two sides are mapped onto the same curve in opposite directions, their contributions cancel. In both cases the boundary curve reduces to the edge that we see.

::: example ex:sg-stokes-paraboloid (A paraboloid)
Let $\mathbf{F} = (z, x, y)$, and let $S$ be the part of the paraboloid $z = 1 - x^2 - y^2$ above the $xy$-plane. Use the map $\mathbf{r}(s, \theta) = (s \cos\theta, \ s \sin\theta, \ 1 - s^2)$ on $R = [0, 1] \times [0, 2\pi]$. The side $s = 0$ goes to the top point $(0, 0, 1)$. The sides $\theta = 0$ and $\theta = 2\pi$ go to the same curve in opposite directions. The side $s = 1$ goes to the unit circle in the $xy$-plane, counterclockwise. So the line integral is the circulation around the unit circle. With $\mathbf{r} = (\cos\theta, \sin\theta, 0)$ we get $\mathbf{F} = (0, \cos\theta, \sin\theta)$ and
$$ \oint \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} (0, \cos\theta, \sin\theta) \cdot (-\sin\theta, \cos\theta, 0) \, d\theta = \int_0^{2\pi} \cos^2\theta \, d\theta = \pi . $$
On the other side, $\operatorname{curl} \mathbf{F} = (1 - 0, \ 1 - 0, \ 1 - 0) = (1, 1, 1)$, and
$$ \mathbf{r}_s \times \mathbf{r}_\theta = (\cos\theta, \sin\theta, -2s) \times (-s \sin\theta, s \cos\theta, 0) = (2s^2 \cos\theta, \ 2s^2 \sin\theta, \ s) . $$
The terms with $\cos\theta$ and $\sin\theta$ integrate to 0 over $[0, 2\pi]$, so the flux is $\int_0^{2\pi} \int_0^1 s \, ds \, d\theta = \pi$. The two sides agree. The normal has a positive third coordinate, so it points up, and the circle runs counterclockwise seen from above, as the right hand rule says.
:::

## The meaning of the curl

Now we can prove @eq:sg-curl-limit. Let $\mathbf{n}$ be a unit vector, and choose unit vectors $\mathbf{a}$ and $\mathbf{b}$ such that $\mathbf{a}$, $\mathbf{b}$, $\mathbf{n}$ are orthonormal and $\mathbf{a} \times \mathbf{b} = \mathbf{n}$. The disc $D_\rho$ of radius $\rho$ around $\mathbf{p}$ in the plane orthogonal to $\mathbf{n}$ is the image of $[0, \rho] \times [0, 2\pi]$ under
$$ \mathbf{r}(s, \theta) = \mathbf{p} + s \cos\theta \, \mathbf{a} + s \sin\theta \, \mathbf{b} . $$

::: proposition prop:sg-curl-circulation (The curl as a density of circulation) {lean="none: the proof needs Stokes's theorem for a patch, which this library has not stated yet"}
Let $\mathbf{F}$ be of class $C^1$ on an open set $U$ that contains the point $\mathbf{p}$, and let $\mathbf{n}$, $D_\rho$ and $\mathbf{r}$ be as above. Let $C_\rho$ be the boundary circle of $D_\rho$, run by $\theta \mapsto \mathbf{r}(\rho, \theta)$. Then @eq:sg-curl-limit holds.
:::

::: proof
Here $\mathbf{r}_s \times \mathbf{r}_\theta = (\cos\theta \, \mathbf{a} + \sin\theta \, \mathbf{b}) \times s(-\sin\theta \, \mathbf{a} + \cos\theta \, \mathbf{b}) = s (\cos^2\theta + \sin^2\theta) \, \mathbf{a} \times \mathbf{b} = s \, \mathbf{n}$. As in @ex:sg-stokes-paraboloid, the boundary curve of $\mathbf{r}$ reduces to $C_\rho$. So @thm:stokes-patch gives
$$ \oint_{C_\rho} \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} \int_0^\rho g\big( \mathbf{r}(s, \theta) \big) \, s \, ds \, d\theta , \qquad g = \mathbf{n} \cdot \operatorname{curl} \mathbf{F} . $$
Let $\varepsilon > 0$. The function $g$ is continuous, so $\lvert g(\mathbf{x}) - g(\mathbf{p}) \rvert < \varepsilon$ on $D_\rho$ when $\rho$ is small. The integral of $s$ over $[0, \rho] \times [0, 2\pi]$ is $\pi \rho^2$. So the right side differs from $\pi \rho^2 g(\mathbf{p})$ by at most $\pi \rho^2 \varepsilon$, and dividing by $\pi \rho^2$ gives the limit.
:::

::: check chk:sg-stokes-patch
1. Verify @thm:stokes-patch for $\mathbf{F} = (-y, x, 0)$ and the upper half of the unit sphere, with the map $\mathbf{r}(\varphi, \theta)$ of spherical coordinates on $[0, \pi/2] \times [0, 2\pi]$. Which sides of the rectangle contribute to the line integral?
2. Let $\mathbf{r}(u, v) = (v, u, 0)$ on $[0, 1]^2$. Compute $\mathbf{r}_u \times \mathbf{r}_v$ and the direction of the boundary curve. Check the right hand rule.
:::
