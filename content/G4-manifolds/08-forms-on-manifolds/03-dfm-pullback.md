---
title: Pullback
---

A smooth map carries points forward, and so it carries forms back: to evaluate the new form on vectors at $p$, push the vectors forward and evaluate the old form at $F(p)$. Chapter 7 did this for covector fields and for all covariant tensor fields (@eq:tlie-pullback-tensor). For forms, the pullback keeps the wedge, and on top forms it multiplies by a Jacobian determinant.

## A first example

Let $\eta$ be the restriction of $x \, dy$ to the unit circle $S^1$, and let $c(t) = (\cos t, \sin t)$ map $\mathbb{R}$ onto $S^1$. At the time $t$, the vector $\partial_t$ goes to $c'(t) = (-\sin t, \cos t)$, and $\eta$ takes the value $x \, dy(c'(t)) = \cos t \cdot \cos t$ on it. So the form on $\mathbb{R}$ that $\eta$ gives back is
$$ c^* \eta = \cos^2 t \, dt . $$
@fig:dfm-pullback draws $\eta$ as a band of variable width around the circle, and $c^*\eta$ as the graph of its coefficient. The integral of $\cos^2 t$ over one period is $\pi$. Chapter 9 calls this number the integral of $\eta$ over the circle.

::: figure fig:dfm-pullback {fig=g4-dfm-pullback width=1.0}
A $1$-form on $S^1$ and its pullback to $\mathbb{R}$. (a) The restriction $\eta$ of $x \, dy$ to the unit circle, drawn as a band outside the circle whose width at the angle $\theta$ is $0.5$ times the value of $\eta$ on the unit tangent, $\cos^2\theta$. The band is widest at $(\pm 1, 0)$ and has the width $0$ at $(0, \pm 1)$. (b) The pullback $c^* \eta = \cos^2 t \, dt$ by $c(t) = (\cos t, \sin t)$, as the graph of its coefficient over $[-\pi/2, 5\pi/2]$. The shaded part over one period $[0, 2\pi]$ has the area $\pi$.
:::

## The pullback and its rules

::: definition def:dfm-pullback (Pullback of a form)
Let $F \colon M \to N$ be a smooth map and $\omega \in \Omega^k(N)$. The **pullback of a form** $\omega$ by $F$ is the $k$-form $F^*\omega$ on $M$ with
$$ (F^*\omega)_p(v_1, \dots, v_k) = \omega_{F(p)}\big( dF_p(v_1), \dots, dF_p(v_k) \big) , \qquad v_1, \dots, v_k \in T_pM . $$ {#eq:dfm-pullback}
For a function, $F^* f = f \circ F$.
:::

This is the pullback of tensor fields @eq:tlie-pullback-tensor, applied to an alternating tensor field. A swap of $v_i$ and $v_j$ swaps $dF_p(v_i)$ and $dF_p(v_j)$, so $F^*\omega$ is alternating. Chapter 7 showed that it is smooth. The map $F$ need not be a diffeomorphism, nor between manifolds of one dimension: forms pull back by every smooth map. Vector fields do not.

The pullback obeys these rules, for $\alpha$, $\beta$ forms and $f$ a function on $N$, and $G \colon N \to P$ smooth.

1. $F^*$ is linear, and $F^*(f \alpha) = (f \circ F) \, F^*\alpha$.
2. $F^*(\alpha \wedge \beta) = F^*\alpha \wedge F^*\beta$.
3. $(G \circ F)^* = F^* \circ G^*$, and $\mathrm{id}^* = \mathrm{id}$.
4. $F^*(df) = d(f \circ F)$.

Rule 2 holds since @eq:dfm-wedge is built from the values of $\alpha$ and $\beta$ on the same vectors, and $F^*$ only changes the vectors. Rule 3 is the chain rule $d(G \circ F)_p = dG_{F(p)} \circ dF_p$. Rule 4 is @eq:tlie-pullback-rules. Together they compute pullbacks in coordinates. If $F$ has the components $y^i = F^i(x)$ in charts, then rules 1, 2 and 4 give
$$ F^*\Big( \sum_I \omega_I \, dy^{i_1} \wedge \dots \wedge dy^{i_k} \Big) = \sum_I (\omega_I \circ F) \, dF^{i_1} \wedge \dots \wedge dF^{i_k} , \qquad dF^i = \sum_j \frac{\partial F^i}{\partial x^j} \, dx^j . $$ {#eq:dfm-pullback-coordinates}
To pull back, substitute $y = F(x)$ and expand. This is the pullback of N2 (@def:pullback-form). For the curve $c$ above, $c^*(x \, dy) = \cos t \, d(\sin t) = \cos^2 t \, dt$, as we found. For polar coordinates $F(r, t) = (r \cos t, r \sin t)$,
$$ F^*(dx \wedge dy) = (\cos t \, dr - r \sin t \, dt) \wedge (\sin t \, dr + r \cos t \, dt) = r \, dr \wedge dt , $$
since $dr \wedge dr = dt \wedge dt = 0$ and $dt \wedge dr = -dr \wedge dt$.

The restriction of a form to a submanifold is a pullback. If $\iota \colon S \to M$ is the inclusion of an embedded submanifold, then $\iota^*\omega$ is $\omega$ evaluated on the vectors tangent to $S$. The area form of $S^2$ is $\iota^*\Phi$ for the form $\Phi$ of @eq:dfm-area-form-r3, and $\eta$ above is $\iota^*(x \, dy)$.

## Top forms and determinants

In the polar example the factor $r$ is the Jacobian determinant of $F$. This holds for every top form.

::: proposition prop:dfm-top-pullback (The pullback of a top form)
Let $F \colon M \to N$ be a smooth map of $n$-manifolds, with charts $(x^j)$ on $M$ and $(y^i)$ on $N$. Then
$$ F^*\big( g \, dy^1 \wedge \dots \wedge dy^n \big) = (g \circ F) \, \det\Big( \frac{\partial F^i}{\partial x^j} \Big) \, dx^1 \wedge \dots \wedge dx^n . $$ {#eq:dfm-top-pullback}
:::

::: proof
By rule 1 it suffices to take $g = 1$. By @prop:dfm-wedge-basis the top form $F^*(dy^1 \wedge \dots \wedge dy^n)$ is $h \, dx^1 \wedge \dots \wedge dx^n$, where $h$ is its value on $(\partial_1, \dots, \partial_n)$. By @eq:dfm-pullback and @eq:dfm-wedge-det this value is $\det\big( dy^i(dF(\partial_j)) \big) = \det\big( \partial F^i / \partial x^j \big)$.
:::

This is @eq:df-pullback-det of N2, now between charts of manifolds. With $F$ the identity of $M$ and two charts, it gives the change of the top basis form,
$$ d\tilde{x}^1 \wedge \dots \wedge d\tilde{x}^n = \det\Big( \frac{\partial \tilde{x}^i}{\partial x^j} \Big) \, dx^1 \wedge \dots \wedge dx^n , $$ {#eq:dfm-top-change}
the case $k = n$ of @eq:dfm-basis-change. Under a change of charts, the component of a top form is multiplied by a Jacobian determinant. A change of variables in an integral multiplies the integrand by its absolute value. This is the reason that Chapter 9 needs orientations to integrate forms.

::: example ex:dfm-stereo-pullback (The area form in the stereographic chart)
Let $\sigma = \varphi_N^{-1} \colon \mathbb{R}^2 \to S^2$ be the inverse of the stereographic chart, @eq:smf-stereo-inverse. We prove @eq:dfm-area-stereo, that is, $\sigma^*\omega = -4 (1 + u^2 + v^2)^{-2} \, du \wedge dv$. By @prop:dfm-wedge-basis, $\sigma^*\omega = h \, du \wedge dv$ with
$$ h = \omega(\sigma_u, \sigma_v) = \det(\sigma, \sigma_u, \sigma_v) , $$
where $\sigma_u$ and $\sigma_v$ are the partial derivatives of $\sigma$. Chapter 7 found the round metric in this chart, $4(du^2 + dv^2)/D^2$ with $D = 1 + u^2 + v^2$ (@prop:tlie-round-metric). So $\sigma_u$ and $\sigma_v$ are orthogonal, each of the length $2/D$. Their cross product is normal to the sphere at $\sigma$, of the length $4/D^2$, so $h = \pm 4/D^2$. The function $h$ is continuous on the connected plane and never $0$, so its sign is constant. At the origin, $\sigma = (0, 0, -1)$, $\sigma_u = (2, 0, 0)$ and $\sigma_v = (0, 2, 0)$, so $h = \det(-e_3, 2e_1, 2e_2) = -4$. Hence $h = -4/D^2$ everywhere.

Now compare with the spherical coordinates of @ex:dfm-area-spherical. A point with the coordinates $(\varphi, \theta)$ has the stereographic coordinates $u = \rho \cos\theta$, $v = \rho \sin\theta$ with $\rho = \sin\varphi / (1 - \cos\varphi) = \cot(\varphi/2)$. So $\rho$ runs from $\sqrt{3}$ at $\varphi = \pi/3$ to $1$ at $\varphi = \pi/2$, and the cell of @fig:dfm-area-form is the sector of panel (c). By the polar example, $du \wedge dv = \rho \, d\rho \wedge d\theta = \rho \rho'(\varphi) \, d\varphi \wedge d\theta$, with $\rho' = -1/(2\sin^2(\varphi/2))$. Since $1 + \rho^2 = 1/\sin^2(\varphi/2)$,
$$ -\frac{4}{(1 + \rho^2)^2} \, \rho \rho' = 4 \sin^4\frac{\varphi}{2} \cdot \frac{\cot(\varphi/2)}{2\sin^2(\varphi/2)} = 2 \sin\frac{\varphi}{2} \cos\frac{\varphi}{2} = \sin\varphi . $$
So @eq:dfm-area-stereo turns into @eq:dfm-area-spherical, as @eq:dfm-top-change says it must.
:::

## The Hopf map

A pullback can move a form to a manifold of a higher dimension. Let $h \colon S^3 \to S^2$ be the Hopf map of @eq:sie-hopf. We write $h$ here, since $H$ will be a Hamiltonian in @sec:dfm-symplectic. With $z_1 = x_1 + i y_1$ and $z_2 = x_2 + i y_2$, it is the restriction of the polynomial map
$$ h(x_1, y_1, x_2, y_2) = \big( 2(x_1 x_2 + y_1 y_2), \ 2(y_1 x_2 - x_1 y_2), \ x_1^2 + y_1^2 - x_2^2 - y_2^2 \big) . $$
Its fibres are the circles $\{ (\lambda z_1, \lambda z_2) : \lvert \lambda \rvert = 1 \}$ of @prop:sie-hopf-map, drawn in @fig:sie-hopf.

::: example ex:dfm-hopf-pullback (The Hopf pullback of the area form)
We claim that, on the tangent spaces of $S^3$,
$$ h^*\omega = -4 \, (dx_1 \wedge dy_1 + dx_2 \wedge dy_2) . $$ {#eq:dfm-hopf-pullback}
Take first the point $q = (1, 0, 0, 0)$. Then $h(q) = (0, 0, 1)$, where $\omega = dx \wedge dy$ on $T_{h(q)}S^2$, the $(x, y)$-plane. The tangent space $T_qS^3$ is spanned by $\partial_{y_1}$, $\partial_{x_2}$ and $\partial_{y_2}$. On it, the differentials of the first two components of $h$ are $2 \, dx_2$ and $-2 \, dy_2$. By rule 2, $h^*\omega = (2 \, dx_2) \wedge (-2 \, dy_2) = -4 \, dx_2 \wedge dy_2$ at $q$. The right side of @eq:dfm-hopf-pullback agrees, since $dx_1 = 0$ on $T_qS^3$.

For the other points, use symmetry. A unitary $2 \times 2$ matrix $A$ of determinant $1$ acts on $S^3 \subseteq \mathbb{C}^2$, and it keeps $dx_1 \wedge dy_1 + dx_2 \wedge dy_2$. There is a rotation $R_A$ of $\mathbb{R}^3$ with $h(Az) = R_A \, h(z)$, and a rotation keeps $\omega$, since $\det(Rp, Rv, Rw) = \det(p, v, w)$. These matrices move $q$ to every point of $S^3$, so @eq:dfm-hopf-pullback holds everywhere by rule 3. The package checks the claim at $20$ random points of $S^3$ with random tangent vectors, to $10^{-9}$.
:::

The fibre field $V = (-y_1, x_1, -y_2, x_2)$ is the velocity of the circle $\lambda = e^{it}$ in the fibre. It satisfies $i_V(h^*\omega) = 0$, since $dh(V) = 0$. So $h^*\omega$ is a $2$-form on a $3$-manifold that is $0$ along the fibres, and at each point of $S^3$ its kernel is the line spanned by $V$. @sec:dfm-closed-exact compares it with $\omega$: the form $h^*\omega$ is the derivative of a $1$-form on $S^3$, while $\omega$ is not one on $S^2$.

::: check chk:dfm-pullback
1. Compute $c^*(x \, dx + y \, dy)$ for $c(t) = (\cos t, \sin t)$, and explain the result with rule 4.
2. Let $F(u, v) = (u + v, uv)$. Compute $F^*(dx \wedge dy)$ by @eq:dfm-top-pullback. Where is it $0$?
3. Let $a(p) = -p$ on $S^2$. Use @eq:dfm-pullback to show that $a^*\omega = -\omega$.
:::
