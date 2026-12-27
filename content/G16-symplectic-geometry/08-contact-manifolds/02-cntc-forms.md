---
title: Contact forms and Reeb fields
---

G4 defines contact forms in dimension $3$ (@def:frb-contact-form). This section extends the definition to all odd dimensions. A contact form gives two things: a field of hyperplanes and a vector field that crosses them. The field of hyperplanes survives a change of the form by a factor, and the vector field does not.

## Contact forms

Let $\alpha$ be a 1-form on a manifold $N$ of dimension $2n + 1$, with $n \ge 0$. At a point where $\alpha \ne 0$, the kernel $\xi = \ker\alpha$ is a hyperplane in the tangent space, of dimension $2n$.

::: definition def:cntc-contact-form (Contact form, any odd dimension) {lean="none: Mathlib has no differential forms on manifolds"}
A *contact form* on $N$ is a 1-form $\alpha$ with $\alpha \wedge (d\alpha)^n \ne 0$ at each point. The field of hyperplanes $\xi = \ker\alpha$ is a *contact structure*, and $(N, \xi)$ is a *contact manifold*.
:::

For $n = 1$ this is the definition of G4. For $n = 0$ it says that $\alpha$ is nowhere zero on a curve, and then $\xi = 0$.

::: lemma lem:cntc-nondegenerate (The condition on the hyperplanes) {lean="none: Mathlib has no differential forms on manifolds"}
The form $\alpha$ is a contact form if and only if, at each point, $\alpha \ne 0$ and $d\alpha$ is nondegenerate on $\xi$.
:::

::: proof
Let $\alpha_x \ne 0$. Take $r$ with $\alpha_x(r) = 1$ and a basis $v_1, \dots, v_{2n}$ of $\xi_x$. In $\alpha \wedge (d\alpha)^n$ on $(r, v_1, \dots, v_{2n})$ all terms with a factor $\alpha(v_i)$ are $0$, so the value is $(d\alpha)^n(v_1, \dots, v_{2n})$. If $d\alpha$ is degenerate on $\xi_x$, we choose $v_1$ in its kernel, and the value is $0$. If it is nondegenerate, we choose a symplectic basis (@thm:form-symplectic-basis). Then $(d\alpha)^n$ is $n!$ times the product of the $2n$ dual covectors, up to a sign, and is not $0$.
:::

So each hyperplane $\xi_x$ is a symplectic vector space. The planes are as far from a foliation as possible. For a foliation $d\alpha$ is $0$ on the planes.

The first example is the *standard contact form* on $\mathbb{R}^{2n+1}$ with the coordinates $(q, p, z)$,
$$ \alpha_0 = dz - \sum_{i=1}^n p_i \, dq_i , \qquad d\alpha_0 = \sum_{i=1}^n dq_i \wedge dp_i = \omega_0 . $$ {#eq:cntc-standard}
The kernel is spanned by the vectors $\partial_{q_i} + p_i\partial_z$ and $\partial_{p_i}$, so it projects isomorphically onto the space of $(q, p)$, where $\omega_0$ is nondegenerate. @fig:cntc-planes shows the case $n = 1$.

::: figure fig:cntc-planes {fig=g16-cntc-planes width=0.9}
The planes of $dz - p\,dq$ at points of the plane $z = 0$. Each plane contains the direction of $p$. Its slope in the direction of $q$ is $p$, so the planes turn as $p$ grows. They do not change with $q$ and $z$.
:::

The same formula works on $T^*Q \times \mathbb{R}$ for each manifold $Q$ of dimension $n$. The form is $dz - \lambda$, where $\lambda$ is the canonical form of $T^*Q$. This space is called $J^1Q$, the space of 1-jets, because a function $f$ on $Q$ gives the points $(x, df_x, f(x))$: its first derivatives and its value.

If $f$ is a function without zeros, then $f\alpha$ has the same kernel as $\alpha$, and
$$ (f\alpha) \wedge \big(d(f\alpha)\big)^n = f^{n+1} \, \alpha \wedge (d\alpha)^n , $$ {#eq:cntc-rescale}
since the terms with $df \wedge \alpha$ vanish after the product with $\alpha$. So being a contact form is a property of $\xi$. Conversely, two 1-forms with the same kernel $\xi$ at each point differ by such a factor $f$.

In this chapter a contact structure is always the kernel of a form on the whole manifold. Books call such structures *coorientable*, since the form names a positive side of each hyperplane. The local condition does not force this. If we ignore which end of the skate is the front, the angle lives in $\mathbb{R}/\pi\mathbb{Z}$. The planes of @eq:cntc-skate-form still make sense there, but $\alpha$ changes its sign when $\theta$ grows by $\pi$. A form on the whole space would be $f\alpha$ with $f(\theta + \pi) = -f(\theta)$, so $f$ would have a zero.

The $(2n + 1)$-form in the definition orients $N$. We say so when an orientation matters.

## The Reeb field

::: definition def:cntc-reeb (Reeb vector field) {lean="none: Mathlib has no differential forms on manifolds"}
The **Reeb vector field** of a contact form $\alpha$ is the vector field $R$ with
$$ \alpha(R) = 1 , \qquad i_Rd\alpha = 0 . $$ {#eq:cntc-reeb}
:::

::: lemma lem:cntc-reeb (The Reeb field exists) {lean="none: Mathlib has no differential forms on manifolds"}
There is exactly one such field, and it is smooth. Its flow keeps $\alpha$.
:::

::: proof
At each point consider the linear map $v \mapsto d\alpha(v, \cdot) + \alpha(v)\,\alpha$ from the tangent space to its dual. If the image of $v$ is $0$, its value on $v$ gives $\alpha(v)^2 = 0$. So $v \in \xi$ and $d\alpha(v, \cdot) = 0$, and $v = 0$ by @lem:cntc-nondegenerate. So the map is an isomorphism. A vector with @eq:cntc-reeb is mapped to $\alpha$, so there is at most one.

Let $R$ be the preimage of $\alpha$. It depends smoothly on the point. The value on $R$ gives $\alpha(R)^2 = \alpha(R)$. If $\alpha(R)$ were $0$, then $R \in \xi$ and $d\alpha(R, \cdot) = \alpha$ would vanish on $\xi$. So $R$ would be $0$, against $\alpha \ne 0$. So $\alpha(R) = 1$, and $d\alpha(R, \cdot) = \alpha - \alpha = 0$. By Cartan's formula (@thm:dfm-cartan) $L_R\alpha = d(\alpha(R)) + i_Rd\alpha = 0$.
:::

The Reeb field of $\alpha_0$ is $\partial_z$. That of the skate form is the unit vector to the right of the blade, $\sin\theta \, \partial_x - \cos\theta \, \partial_y$. For a constant $c \ne 0$ the Reeb field of $c\alpha$ is $\frac1cR$. For a function $f$ the condition $i_Rd(f\alpha) = 0$ involves $df$, and the new Reeb field has in general another direction. @sec:cntc-darboux gives the formula.

::: example ex:cntc-sphere (The unit sphere)
On $\mathbb{C}^{n+1}$ let $\alpha_z(v) = \frac12\langle iz, v\rangle$. In coordinates this is $\frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$, so $d\alpha = \omega_0$. Restrict it to the unit sphere $S^{2n+1}$. The kernel $\xi_z$ is the set of all $v$ orthogonal to $z$ and to $iz$. It is a complex subspace, and $\omega_0(v, iv) = |v|^2$ is positive for $v \ne 0$ in it. So $d\alpha$ is nondegenerate on $\xi_z$, and $\alpha$ is a contact form.

The field $R(z) = 2iz$ is tangent to the sphere. We have $\alpha(R) = |iz|^2 = 1$, and $\omega_0(2iz, v) = \langle -2z, v\rangle = 0$ for each tangent vector $v$. So $R$ is the Reeb field, and its flow is $z \mapsto e^{2it}z$. Each orbit is closed with the period $\pi$, the area of the unit disc.
:::

::: example ex:cntc-torus (Turning planes on the torus)
On $T^3 = \mathbb{R}^3/\mathbb{Z}^3$ take, for each integer $k \ge 1$,
$$ \alpha_k = \cos(2\pi kz) \, dx + \sin(2\pi kz) \, dy , \qquad \alpha_k \wedge d\alpha_k = -2\pi k \, dx \wedge dy \wedge dz . $$ {#eq:cntc-torus}
So $\alpha_k$ is a contact form, and it orients $T^3$ opposite to $dx \wedge dy \wedge dz$. The planes contain $\partial_z$. They turn $k$ times when $z$ runs once around the circle, as in @fig:cntc-torus. The Reeb field is $\cos(2\pi kz) \, \partial_x + \sin(2\pi kz) \, \partial_y$. It is tangent to each torus $z = c$, and constant there. If the slope is rational, the orbits on this torus are closed. If it is irrational, each orbit is dense in the torus (@prop:sie-dense-line). Both kinds of tori exist for each $k$.
:::

::: figure fig:cntc-torus {fig=g16-cntc-torus width=0.95}
The planes on $T^3$ along the circle of $z$, seen from the direction of $z$, so that each plane is a line. The arrow at each point is the Reeb field. (a) $k = 1$: one full turn. (b) $k = 2$: two full turns.
:::

## The geodesic flow

Let $Q$ be a manifold with a [[riemannian-metric|Riemannian metric]]. In coordinates $\lvert p\rvert^2 = \sum_{i,j} g^{ij}(x)\,p_i\,p_j$ is the square of the length of a covector. The covectors of length $1$ form the *unit cotangent bundle* $S^*Q$ in $T^*Q$. It is the level $H = \frac12$ of $H = \frac12\lvert p\rvert^2$. A point of $S^*Q$ is a point of $Q$ with a direction.

::: proposition prop:cntc-geodesic (The geodesic flow is a Reeb flow) {lean="none: Mathlib has no cotangent bundles with their canonical form"}
Let $\dim Q \ge 1$. The restriction $\alpha$ of $\lambda$ to $S^*Q$ is a contact form. Its Reeb field is the restriction of $X_H$.
:::

::: proof
Let $r = \sum_i p_i\partial_{p_i}$ be the radial field in the fibers. Since $H$ is quadratic in $p$, $dH(r) = 2H = 1$ on $S^*Q$. So $S^*Q$ is a regular level, and $X_H$ is tangent to it. In coordinates $X_H$ has the $q$-components $\partial H/\partial p_i$, and therefore
$$ \lambda(X_H) = \sum_i p_i\frac{\partial H}{\partial p_i} = 2H = 1 . $$ {#eq:cntc-lambda-xh}
We have $d\lambda = -\omega$, so $i_{X_H}d\lambda = -dH$, and this is $0$ on tangent vectors of $S^*Q$. So $X_H$ satisfies @eq:cntc-reeb.

It remains to show that $\alpha$ is a contact form. The form $\omega$ on the hyperplane $T_x(S^*Q)$ has the kernel $\ell_x$, a line, and $X_H(x)$ spans it (@prop:hflw-characteristics). By @eq:cntc-lambda-xh this line is not in $\ker\alpha$. So a vector in $\ker\alpha$ that is orthogonal to $\ker\alpha$ for $d\alpha$ is orthogonal to all of $T_x(S^*Q)$. It lies in $\ell_x \cap \ker\alpha = 0$. So $d\alpha$ is nondegenerate on $\ker\alpha$, and @lem:cntc-nondegenerate applies.
:::

The curves of $X_H$ project to the geodesics of $Q$ with the speed $1$ (@sec:darb-tubular). In C8 the same curves are the free motions, and they are stationary for the length (@prop:varp-free-motion). So the closed orbits of the Reeb field are the closed geodesics of $Q$ with a direction, and the period is the length.

For the flat torus $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ the unit covectors are $p = (\cos\varphi, \sin\varphi)$. So $S^*T^2 = T^2 \times S^1$, and
$$ \alpha = \cos\varphi \, dx + \sin\varphi \, dy . $$ {#eq:cntc-flat-torus}
With $\varphi = 2\pi z$ this is the form $\alpha_1$ of @ex:cntc-torus. The geodesics are straight lines. A line closes up exactly if its direction is that of an integer vector $(a, b) \ne 0$. For $a$ and $b$ without a common divisor the length is $\sqrt{a^2 + b^2}$.

::: check chk:cntc-forms
1. Show that $dz + p \, dq$ and $dz - p \, dq$ are contact forms on $\mathbb{R}^3$ that give opposite orientations.
2. Find the Reeb field of $e^z(dz - p \, dq)$. Where is it a multiple of $\partial_z$?
3. Which closed geodesics of the flat torus have length less than $2$?
4. Let $n \ge 1$. Why is there no contact form with $\alpha = dg$ for a function $g$?
:::
