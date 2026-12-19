---
title: Differential forms on manifolds
---

A $1$-form on a manifold is a covector field, as in Chapter 7. Panel (a) of @fig:dfm-opening draws the differential $df$ of a function on the plane as the stack of its level lines. The value $(df)_p(v)$ counts the lines that $v$ crosses. A $2$-form puts an alternating $2$-tensor on each tangent space. Panel (b) draws one on $S^2$ as a field of small squares, each with a sense of turning. This section makes the picture precise.

## The bundle of alternating tensors

Let $M$ be a smooth $n$-manifold. Chapter 7 built the bundle $T^kT^*M$ whose fibre at $p$ is $T^k(T_p^*M)$. Inside each fibre sit the alternating tensors, $\Lambda^k(T_p^*M)$. Let $\Lambda^kT^*M$ be the disjoint union of these spaces, with the projection to $M$.

Let $(U, (x^i))$ be a chart. At each $p \in U$ the covectors $dx^1|_p, \dots, dx^n|_p$ form the dual basis of the coordinate vectors (@eq:tgt-df-coordinates). So by @prop:dfm-wedge-basis the tensors $dx^I|_p$ form a basis of $\Lambda^k(T_p^*M)$, and each $\alpha \in \Lambda^k(T_p^*M)$ is $\sum_I \alpha_I \, dx^I|_p$, with
$$ \alpha_I = \alpha\Big( \frac{\partial}{\partial x^{i_1}}\Big|_p, \dots, \frac{\partial}{\partial x^{i_k}}\Big|_p \Big) . $$ {#eq:dfm-components}
In a second chart $(\tilde{x}^j)$, @eq:tgt-covector-change writes each $d\tilde{x}^j$ as a combination of the $dx^i$. Wedge $k$ of them and expand by @eq:dfm-wedge-det:
$$ d\tilde{x}^J = \sum_I \det\Big( \frac{\partial \tilde{x}^{j_a}}{\partial x^{i_b}} \Big)_{a, b = 1}^{k} \, dx^I . $$ {#eq:dfm-basis-change}
The coefficients are the $k \times k$ minors of the Jacobian matrix, smooth functions on the overlap. As in @sec:vbd-constructions, the frames $(dx^I)$ give $\Lambda^kT^*M$ the structure of a smooth vector bundle of rank $\binom{n}{k}$, with the minors as transition functions. It is a subbundle of $T^kT^*M$, and $\Lambda^1T^*M = T^*M$.

::: definition def:dfm-k-form (Differential form)
A **differential form on a manifold** $M$, of degree $k$ or a $k$-form, is a smooth section $\omega$ of $\Lambda^kT^*M$: an alternating $k$-tensor $\omega_p$ on $T_pM$ at each point $p$, smooth in $p$. A $0$-form is a smooth function. We write $\Omega^k(M)$ for the vector space of the $k$-forms on $M$.
:::

So a $k$-form is an alternating covariant tensor field of order $k$ (@def:tlie-tensor-field). In a chart it is
$$ \omega = \sum_{I} \omega_I \, dx^I = \sum_{i_1 < \dots < i_k} \omega_{i_1 \dots i_k} \, dx^{i_1} \wedge \dots \wedge dx^{i_k} , $$ {#eq:dfm-form-coordinates}
with the components @eq:dfm-components, and $\omega$ is smooth exactly when its components are smooth in each chart of an atlas. Since $\Lambda^k(T_p^*M) = 0$ for $k > n$, there are no nonzero forms of degree above $n$. The forms of degree $n$ are the top forms, and in a chart each one is $f \, dx^1 \wedge \dots \wedge dx^n$.

The operations of @sec:dfm-alternating work at each point. For $\alpha \in \Omega^k(M)$ and $\beta \in \Omega^l(M)$, the wedge $(\alpha \wedge \beta)_p = \alpha_p \wedge \beta_p$ is a $(k + l)$-form. Its components in a chart are sums of products of the components of $\alpha$ and $\beta$ by @eq:dfm-wedge, so it is smooth. For a function $f$, $f \wedge \beta = f \beta$. With the wedge, the sum $\Omega(M) = \bigoplus_k \Omega^k(M)$ is an algebra, and rules 1 to 3 hold in it. For a vector field $X$, the interior product $(i_X \omega)_p = i_{X_p} \omega_p$ is a $(k - 1)$-form, with $i_X(\omega)(X_2, \dots, X_k) = \omega(X, X_2, \dots, X_k)$.

## Forms on the sphere

The sphere has a $2$-form that measures area. For $p \in S^2$ and $v, w \in T_pS^2 = p^\perp$ put
$$ \omega_p(v, w) = \det(p, v, w) = p \cdot (v \times w) . $$ {#eq:dfm-area-form}
This is alternating and bilinear in $v$ and $w$. For an orthonormal pair $v$, $w$, the vector $v \times w$ is $\pm p$, so $\omega_p(v, w) = \pm 1$. The sign is $+$ when $(v, w)$ turns counterclockwise seen from outside, which is the sense of the squares of @fig:dfm-opening. So $\omega_p(v, w)$ is the area of the parallelogram of $v$ and $w$ with this sign. We call $\omega$ the area form of $S^2$. By @ex:dfm-oriented-plane with $\mathbf{n} = p$, $\omega$ is the restriction of the $2$-form
$$ \Phi = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy $$ {#eq:dfm-area-form-r3}
of $\mathbb{R}^3$ to the vectors tangent to $S^2$.

::: example ex:dfm-area-spherical (The area form in spherical coordinates)
Take the spherical coordinates $x = \sin\varphi \cos\theta$, $y = \sin\varphi \sin\theta$, $z = \cos\varphi$, with $0 < \varphi < \pi$ and $\theta$ in an interval of length $2\pi$. The coordinate vectors are
$$ \partial_\varphi = (\cos\varphi \cos\theta, \ \cos\varphi \sin\theta, \ -\sin\varphi) , \qquad \partial_\theta = (-\sin\varphi \sin\theta, \ \sin\varphi \cos\theta, \ 0) . $$
Their cross product is $\partial_\varphi \times \partial_\theta = \sin\varphi \, p$. So $\omega(\partial_\varphi, \partial_\theta) = \sin\varphi$ by @eq:dfm-area-form, and by @eq:dfm-components
$$ \omega = \sin\varphi \, d\varphi \wedge d\theta . $$ {#eq:dfm-area-spherical}
The component is positive, so the chart $(\varphi, \theta)$ turns the same way as the squares of @fig:dfm-opening. The cell $\pi/3 \le \varphi \le \pi/2$, $\pi/6 \le \theta \le \pi/3$ of @fig:dfm-area-form is a rectangle in the chart. Its area on the sphere is $\int_{\pi/6}^{\pi/3} \int_{\pi/3}^{\pi/2} \sin\varphi \, d\varphi \, d\theta = \frac{\pi}{6} \cdot \frac12 = \frac{\pi}{12}$, by the area of a surface in N2. Archimedes gives the same number: the band between the heights $0$ and $\frac12$ has the area $2\pi \cdot \frac12$, and the cell is the share $\frac{1}{12}$ of it.
:::

::: figure fig:dfm-area-form {fig=g4-dfm-area-form width=1.0}
The area form of $S^2$ in two charts. (a) The cell $\pi/3 \le \varphi \le \pi/2$, $\pi/6 \le \theta \le \pi/3$ on the sphere, from the equator up to the latitude $30^\circ$, with the coordinate vectors $\partial_\varphi$ and $\partial_\theta$ at a corner. (b) The cell in the chart $(\varphi, \theta)$, drawn with $\theta$ across and $\varphi$ up, a rectangle; its area is the integral of $\sin\varphi$ over it, $\pi/12 \approx 0.2618$. (c) The cell in the stereographic chart from the north pole, the part of the annulus $1 \le r \le \sqrt3$ between the angles $\pi/6$ and $\pi/3$; the integral of $4/(1 + u^2 + v^2)^2$ over it is again $\pi/12$.
:::

In the stereographic chart $(u, v) = \varphi_N(x, y, z)$ of @eq:smf-stereographic the same form is
$$ \omega = -\frac{4}{(1 + u^2 + v^2)^2} \, du \wedge dv , $$ {#eq:dfm-area-stereo}
which @ex:dfm-stereo-pullback proves. The density $4/(1 + u^2 + v^2)^2$ is large near the origin, the image of the south pole, and small far out, where the chart squeezes the region near the north pole. The sign is $-$: seen from outside the sphere, the chart turns clockwise.

## Forms on the torus

On the torus $T^2 = S^1 \times S^1$, two angle charts of @ex:smf-torus differ by a translation by multiples of $2\pi$. So the differentials $d\theta$ and $d\varphi$ of the two angles do not depend on the chart. They are two $1$-forms on all of $T^2$, though $\theta$ and $\varphi$ are not functions on $T^2$. Their wedge
$$ d\theta \wedge d\varphi $$
is a $2$-form on $T^2$ that is not $0$ at any point. Each $2$-form on $T^2$ is $f \, d\theta \wedge d\varphi$ for a smooth function $f$ on $T^2$, since $\Lambda^2$ of a $2$-dimensional space has dimension $1$. Each $1$-form is $a \, d\theta + b \, d\varphi$ with smooth functions $a$ and $b$. Panel (c) of @fig:dfm-opening draws $d\theta \wedge d\varphi$ on the square with its opposite sides glued: each small cell has the same area and the same sense of turning.

## Forms without an ambient space

A form lives on the tangent spaces, so it needs no space around the manifold. Two examples from Chapter 1 show this.

::: example ex:dfm-projective (Forms on the projective plane)
Let $\pi \colon S^2 \to \mathbb{R}P^2$ send $p$ to the line $[p]$ (@def:smf-real-projective-space), and let $a(p) = -p$ be the antipodal map. Near each point, $\pi$ is a diffeomorphism, and $\pi \circ a = \pi$. So a $k$-form on $\mathbb{R}P^2$ is the same as a $k$-form $\eta$ on $S^2$ that is the same at $p$ and at $-p$. Here the vector $v$ at $p$ matches $da_p(v) = -v$ at $-p$, so the condition reads $\eta_{-p}(-v_1, \dots, -v_k) = \eta_p(v_1, \dots, v_k)$.

The area form fails this test: $\omega_{-p}(-v, -w) = \det(-p, -v, -w) = -\omega_p(v, w)$. So $\omega$ does not come from a form on $\mathbb{R}P^2$. The form $z \, \omega$ passes, since the factor $z$ also changes sign. The $1$-form $x \, dy - y \, dx$ passes too: at $-p$ on $-v$ it gives $(-x)(-v^2) - (-y)(-v^1) = x v^2 - y v^1$. So $\mathbb{R}P^2$ carries the $2$-form of $z \, \omega$, which is $0$ on the image of the equator. Chapter 9 shows that each $2$-form on $\mathbb{R}P^2$ has a zero, since $\mathbb{R}P^2$ is not orientable.
:::

::: example ex:dfm-so3 (Forms on the rotation group)
The entries $R_{ij}$ of a rotation matrix are smooth functions on $SO(3)$ (@thm:smf-so3), so their differentials $dR_{ij}$ are $1$-forms on $SO(3)$. At the identity, the tangent space is the space of the antisymmetric matrices
$$ \hat{a} = \begin{pmatrix} 0 & -a_3 & a_2 \\ a_3 & 0 & -a_1 \\ -a_2 & a_1 & 0 \end{pmatrix} , \qquad a \in \mathbb{R}^3 , $$
and $dR_{ij}|_I(\hat{a}) = \hat{a}_{ij}$. So $dR_{32}$, $dR_{13}$ and $dR_{21}$ take the values $a_1$, $a_2$ and $a_3$ at $I$. They form the dual basis of $\hat{e}_1, \hat{e}_2, \hat{e}_3$, and the $3$-form $dR_{32} \wedge dR_{13} \wedge dR_{21}$ has the value $\det(a, b, c)$ on $(\hat{a}, \hat{b}, \hat{c})$ at $I$. It is not $0$ at $I$, so by continuity it is not $0$ near $I$. Chapter 12 moves this form from $I$ to every point by the left translations, and obtains a $3$-form on $SO(3)$ that is not $0$ anywhere.
:::

## The forms of N2 {#sec:dfm-forms-link-n2 link=N2}

N2 defined a [[differential-form|differential form]] of degree $k$ on an open set $U \subseteq \mathbb{R}^n$ as an expression $\sum_I a_I \, dx_I$ (@def:k-form), with the wedge product of @def:wedge-product. An open set is a manifold with one chart, the identity. In that chart, @eq:dfm-form-coordinates is the expression of N2, with $dx_i$ written $dx^i$. So the forms of N2 are the forms of @def:dfm-k-form on open sets of $\mathbb{R}^n$, and the [[wedge-product|wedge product]] of N2 is the wedge of this section. N2 read the symbols $dx_I$ as formal; here $dx^I|_p$ is an alternating tensor on $T_pU = \mathbb{R}^n$, its value on vectors a minor of their matrix. What is new on a manifold is the change of charts @eq:dfm-basis-change, which N2 met as the pullback by a change of variables.

::: check chk:dfm-forms
1. Write the $2$-form $dx \wedge dy$ on $\mathbb{R}^2$ in the polar coordinates $x = r \cos t$, $y = r \sin t$, by @eq:dfm-basis-change.
2. At the point $p = (0, 0, 1)$ of $S^2$, compute $\omega_p(e_1, e_2)$ and $\omega_p(e_2, e_1)$.
3. Does the $1$-form $z \, dz$ on $S^2$ come from a form on $\mathbb{R}P^2$?
:::
