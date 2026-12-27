---
title: Between contact and symplectic
---

A contact manifold has odd dimension. Add one dimension, and it becomes a symplectic manifold. In the other direction, some hypersurfaces of a symplectic manifold carry a contact form, and its Reeb orbits are the characteristics. In this section $\dim N = 2n + 1$ and $\dim M = 2n + 2$.

## The symplectization

::: definition def:cntc-symplectization (Symplectization) {lean="none: Mathlib has no differential forms on manifolds"}
The **symplectization** of $N$ with the contact form $\alpha$ is the manifold $\mathbb{R} \times N$ with the form $\omega = d(e^s\alpha)$, where $s$ is the coordinate of $\mathbb{R}$.
:::

We write $\alpha$ also for its pullback to $\mathbb{R} \times N$. Then $\omega = e^s(ds \wedge \alpha + d\alpha)$. The form $(d\alpha)^{n+1}$ is $0$ for reasons of degree on $N$, so
$$ \omega^{n+1} = (n + 1)\,e^{(n+1)s}\,ds \wedge \alpha \wedge (d\alpha)^n . $$ {#eq:cntc-symplectization}
So $\omega$ is symplectic exactly if $\alpha$ is a contact form.

For $\alpha' = f\alpha$ with $f > 0$ the map $(s, x) \mapsto (s - \log f(x), x)$ pulls $e^s\alpha'$ back to $e^s\alpha$. So the symplectization does not change when we change the form by a positive factor. It belongs to the planes, with their positive side. The choice of a form is the choice of a hypersurface that is a graph over $N$ in this space.

For the unit sphere the symplectization is $\mathbb{C}^{n+1} \setminus \{0\}$ with $\omega_0$, by the map $(s, z) \mapsto e^{s/2}z$. For $S^*Q$ it is $T^*Q$ without the zero covectors, by $(s, p) \mapsto e^sp$, but with the form $d\lambda = -\omega$. The reason for this sign is that we chose $\lambda$ as contact form, so that the Reeb field is the geodesic field and not its negative.

## Hypersurfaces of contact type

The field $\partial_s$ on the symplectization satisfies $i_{\partial_s}\omega = e^s\alpha$. So $L_{\partial_s}\omega = d(e^s\alpha) = \omega$, and its flow multiplies $\omega$ by the factor $e^s$. We look for such fields on other symplectic manifolds.

::: definition def:cntc-contact-type (Contact type) {lean="none: Mathlib has no symplectic manifolds"}
A **Liouville vector field** on an open set of a symplectic manifold $(M, \omega)$ is a vector field $Z$ with $L_Z\omega = \omega$. A hypersurface $S \subset M$ is a **hypersurface of contact type** if there is a Liouville vector field near $S$ that is transversal to $S$ at each point.
:::

Since $\omega$ is closed, $L_Z\omega = d(i_Z\omega)$. So a Liouville field makes $\omega$ exact where it is defined, and each 1-form $\beta$ with $d\beta = \omega$ gives a Liouville field by $i_Z\omega = \beta$.

::: proposition prop:cntc-contact-type (The contact form of a hypersurface) {lean="none: Mathlib has no symplectic manifolds"}
Let $S$ be a hypersurface in $(M, \omega)$, let $Z$ be a Liouville vector field near $S$, and let $\alpha$ be the restriction of $i_Z\omega$ to $S$.

1. The form $\alpha$ is a contact form on $S$ if and only if $Z$ is transversal to $S$ at each point.
2. In this case the Reeb orbits of $\alpha$ are the characteristics of $S$. If $S$ is a regular level of a function $H$, then $R = -X_H/dH(Z)$ on $S$.
3. If $Z$ is transversal and $S$ is compact, there are $\varepsilon > 0$ and a diffeomorphism $\Psi$ from $(-\varepsilon, \varepsilon) \times S$ onto a neighborhood of $S$ with $\Psi(0, x) = x$ and $\Psi^*\omega = d(e^s\alpha)$.
:::

::: proof
*Part 1.* We have $d\alpha = \omega|_S$. Let $r$ span the line $\ell_x = (T_xS)^\omega$, which is the kernel of $\omega$ on $T_xS$. Then $\alpha(r) = \omega(Z, r)$ is $0$ exactly if $Z(x) \in \ell_x^\omega = T_xS$.

If $Z$ is transversal, then $\alpha(r) \ne 0$ at each point. So $\alpha \ne 0$, and $\ker\alpha$ is a complement of $\ell_x$ in $T_xS$. A vector $v \in \ker\alpha$ with $\omega(v, w) = 0$ for all $w \in \ker\alpha$ has $\omega(v, w) = 0$ for all $w \in T_xS$. So $v \in \ell_x \cap \ker\alpha = 0$, and $\alpha$ is a contact form by @lem:cntc-nondegenerate. Conversely, if $\alpha$ is a contact form, its Reeb field $R$ is in the kernel $\ell_x$ of $d\alpha$, and $\alpha(R) = 1 \ne 0$. So $Z(x) \notin T_xS$.

*Part 2.* The field $R$ spans $\ell_x$ at each $x$, so its orbits are the characteristics. If $S$ is a level of $H$, then $X_H$ also spans $\ell_x$ (@prop:hflw-characteristics). From $R = cX_H$ we get $1 = \omega(Z, cX_H) = -c\,dH(Z)$.

*Part 3.* Let $\beta = i_Z\omega$ and let $\psi_s$ be the flow of $Z$. Since $i_Zi_Z\omega = 0$, we have $L_Z\beta = i_Zd\beta = i_Z\omega = \beta$, and so $\psi_s^*\beta = e^s\beta$. For small $\varepsilon$ the map $\Psi(s, x) = \psi_s(x)$ is defined on $(-\varepsilon, \varepsilon) \times S$, because $S$ is compact. Its derivative at $(0, x)$ is an isomorphism, by transversality. It is injective for small $\varepsilon$. Otherwise there would be different pairs $(s_k, x_k)$ and $(s_k', x_k')$ with the same image and $s_k, s_k' \to 0$. For a subsequence $x_k \to x$, and then $x_k' \to x$ too. This contradicts the inverse function theorem at $(0, x)$. So for small $\varepsilon$ the map is a diffeomorphism onto an open set.

The form $\Psi^*\beta$ is $\beta(Z) = 0$ on $\partial_s$, and on $v \in T_xS$ it is $(\psi_s^*\beta)(v) = e^s\alpha(v)$. So $\Psi^*\beta = e^s\alpha$, and the derivative of this is the claim.
:::

So near a compact hypersurface of contact type the manifold looks like a piece of the symplectization. The hypersurfaces $\{s\} \times S$ have, for the forms $e^s\alpha$, the Reeb fields $e^{-s}R$. All of them have the same characteristics. This does not hold for the levels of an arbitrary function, where nearby levels can have different orbits.

On $\mathbb{C}^{n+1}$ the field $Z(z) = \frac12z$ is a Liouville field, and $i_Z\omega_0 = \frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$. A *star-shaped hypersurface* is a set $S = \{\rho(u)u : |u| = 1\}$ with a smooth function $\rho > 0$ on the unit sphere. The function $H(z) = |z|^2/\rho(z/|z|)^2$ is smooth for $z \ne 0$, and $S$ is its level $1$. It satisfies $H(cz) = c^2H(z)$ for $c > 0$, so
$$ dH(Z) = \frac12\,\frac{d}{dc}\Big|_{c=1}c^2H(z) = H(z) . $$ {#eq:cntc-euler}
So $Z$ is transversal to $S$, and $S$ has contact type. By part 2 the Reeb field is $R = -X_H$. @fig:cntc-liouville shows a star-shaped curve. A hypersurface of contact type need not be star-shaped, and there need not be a Liouville field on all of $M$. @exr:cntc-no-contact-type has a closed hypersurface that does not have contact type for any choice of $Z$.

::: figure fig:cntc-liouville {fig=g16-cntc-liouville width=0.95}
A star-shaped curve in the plane with the field $Z = \frac12z$ on it. (a) The field crosses the curve from the inside to the outside at each point. (b) The flow of $Z$ moves the curve, solid, to the curves $s = \pm 0.2$ and $s = \pm 0.4$, dashed. The areas inside grow by the factor $e^s$.
:::

## Periods are areas

Let $\gamma$ be a closed Reeb orbit with the period $T$. Since $\alpha(R) = 1$,
$$ \int_\gamma\alpha = T . $$ {#eq:cntc-period}
In $\mathbb{C}^{n+1}$ with $\alpha = i_Z\omega_0$ the integral is $\frac12\sum_j\oint(q_j \, dp_j - p_j \, dq_j)$. This is the sum of the areas that the projections of $\gamma$ to the coordinate planes enclose, where counterclockwise counts as positive. So the period of a Reeb orbit is an area. It does not depend on a function $H$, in contrast to the period of a Hamiltonian orbit.

Recall the ellipsoid $E(a, b) = \{\pi|z_1|^2/a + \pi|z_2|^2/b \le 1\}$ in $\mathbb{C}^2$ for $a, b > 0$. It meets the plane $z_2 = 0$ in a disc of area $a$, and $z_1 = 0$ in a disc of area $b$.

::: proposition prop:cntc-ellipsoid-orbits (Closed Reeb orbits of an ellipsoid) {lean="none: Mathlib has no flows of vector fields on hypersurfaces"}
Let $\alpha$ be the restriction of $\frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$ to $\partial E(a, b)$. Its Reeb flow is
$$ (z_1, z_2) \mapsto \big(e^{2\pi it/a}z_1, \, e^{2\pi it/b}z_2\big) . $$ {#eq:cntc-ellipsoid-flow}
If $a/b$ is irrational, there are exactly two closed orbits. They are the circles $z_2 = 0$ and $z_1 = 0$, with the periods $a$ and $b$. Each other orbit is dense in a torus on which $|z_1|$ and $|z_2|$ are constant.
:::

::: proof
The boundary is the level $1$ of $H = \pi|z_1|^2/a + \pi|z_2|^2/b$, and $dH(Z) = H = 1$ there. So $R = -X_H$. From $q_1' = 2\pi p_1/a$ and $p_1' = -2\pi q_1/a$ the field $X_H$ has the first component $-2\pi iz_1/a$, and the second is similar. This gives the flow.

Suppose that a point is back after the time $T > 0$. If $z_1 \ne 0$, then $T/a$ is an integer. If $z_2 \ne 0$, then $T/b$ is an integer. If both are not $0$, then $a/b$ is a quotient of integers. So for irrational $a/b$ the closed orbits lie in $z_2 = 0$ or in $z_1 = 0$. In $z_2 = 0$ there is one circle, $\pi|z_1|^2 = a$, with the least period $a$. In $z_1 = 0$ the circle has the least period $b$. On a torus where $|z_1|$ and $|z_2|$ are positive constants, the flow moves the two angles with the speeds $1/a$ and $1/b$. Its orbits are lines of irrational slope, and they are dense by @prop:sie-dense-line.
:::

The Reeb flow turns each $z_j$ counterclockwise, and the Hamiltonian flow of $H$ turns it clockwise. The periods agree with the areas of the two discs, as @eq:cntc-period demands. @fig:cntc-ellipsoid shows $\partial E(1, \sqrt2)$.

::: figure fig:cntc-ellipsoid {fig=g16-cntc-ellipsoid width=0.95}
The Reeb flow on $\partial E(1, \sqrt2)$. (a) A torus $|z_1| = c_1$, $|z_2| = c_2$ as a square with the angles $\theta_1$ and $\theta_2$ in turns. An orbit has the slope $1/\sqrt2$ and never closes. (b) The two closed orbits, drawn in the planes of $z_1$ and $z_2$. They bound discs of the areas $1$ and $\sqrt2$, and these are the periods.
:::

If $a/b = k/l$ is rational, with positive integers $k$ and $l$ without a common divisor, each orbit is closed. The time $la = kb$ is a period for all points. For $a = b = \pi$ this is the unit sphere of @ex:cntc-sphere.

## Circle bundles

On the unit sphere all Reeb orbits are closed with the same period, and the space of orbits is $\mathbb{C}P^n$, a symplectic manifold. This is a general fact. Let the circle $\mathbb{R}/\mathbb{Z}$ act freely on a manifold $P$ with the generating field $E$ and the quotient $\rho \colon P \to M$ (@thm:redu-quotient). A connection form $\alpha$ is an invariant 1-form with $\alpha(E) = 1$. Then $d\alpha$ is invariant too, and $i_Ed\alpha = L_E\alpha - d(\alpha(E)) = 0$. By @lem:redu-basic-forms there is a closed 2-form $\beta$ on $M$ with $d\alpha = \rho^*\beta$. This is the curvature form of @sec:redu-stages.

::: theorem thm:cntc-boothby-wang (Boothby and Wang) {lean="none: Mathlib has no principal bundles with a connection"}
1. A connection form $\alpha$ on $P$ is a contact form if and only if $\beta$ is symplectic. In this case the Reeb field is $E$, and each orbit is closed with the least period $1$.
2. Let $\alpha$ be a contact form on $P$ such that each orbit of the Reeb field is closed with the least period $1$. Then the Reeb flow is a free action of $\mathbb{R}/\mathbb{Z}$, and $\alpha$ is a connection form for it.
:::

::: proof
*Part 1.* We have $i_Ed\alpha = i_E\rho^*\beta = 0$, because $d\rho(E) = 0$. At each point $\ker\alpha$ is a complement of the line of $E$, which is the kernel of $d\rho$. So $d\rho$ maps $\ker\alpha_x$ isomorphically onto $T_{\rho(x)}M$, and it takes $d\alpha$ on $\ker\alpha_x$ to $\beta$. So $d\alpha$ is nondegenerate on $\ker\alpha$ at each point exactly if $\beta$ is nondegenerate at each point of $\rho(P) = M$. The first claim follows from @lem:cntc-nondegenerate. The field $E$ satisfies @eq:cntc-reeb, so it is the Reeb field. The action is free, so each orbit has the least period $1$.

*Part 2.* The flow $\varphi_t$ exists for all times, and $\varphi_1$ is the identity. So $\varphi_t$ depends only on $t$ modulo $1$, and it is an action of $\mathbb{R}/\mathbb{Z}$. If $\varphi_t(x) = x$, then $t$ is an integer, because the least period is $1$. So the action is free. Its generator is $R$. The form $\alpha$ is invariant by @lem:cntc-reeb, and $\alpha(R) = 1$.
:::

For the sphere $S^{2n+1}$ take the form $\frac1\pi\alpha$ of @ex:cntc-sphere. Its Reeb field is $2\pi iz$, with the action $z \mapsto e^{2\pi it}z$, and $\beta = \frac1\pi\omega_{\mathrm{FS}}$. The integral of $\beta$ over a line in $\mathbb{C}P^n$ is $1$. In @exr:redu-hopf-class the circle acts the other way, so the sign there is the opposite.

Which symplectic forms on a closed manifold $M$ arise as $\beta$? A necessary and sufficient condition is that the class of $\beta$ in $H^2(M; \mathbb{R})$ comes from a class in $H^2(M; \mathbb{Z})$. We state this without proof. If the class of $\omega$ is rational, a multiple of $\omega$ satisfies the condition. The theorem goes back to the paper of Boothby and Wang of 1958 [@boothbywang1958].

::: check chk:cntc-symplectization
1. Verify @eq:cntc-symplectization for $n = 1$.
2. What are the periods of the closed Reeb orbits on $\partial E(2, 3)$?
3. Let $S$ have contact type with $Z$. Does $S$ have contact type with $Z + X_K$ for a function $K$ on $M$?
4. Why is there no Liouville vector field on a closed symplectic manifold of positive dimension?
:::
