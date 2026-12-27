---
title: Gray's theorem
---

A symplectic form on a closed manifold cannot be deformed freely: by @thm:darb-moser-stability it stays the same, up to an isotopy, as long as its class does not change. A contact form is not closed, so it has no class. Do we get a stronger theorem? For the planes we do. For the forms we do not, since the Reeb flow can change.

## Planes that move

Let $J$ be an open interval that contains $[0, 1]$. A *smooth path of contact forms* on $N$ is a family $\alpha_t$, $t \in J$, of contact forms that is smooth in $t$ and the point together. The planes $\xi_t = \ker\alpha_t$ are then a smooth path of contact structures.

It does not matter whether we begin with forms or with planes. Let $\xi_t$ be hyperplanes that depend smoothly on $t$ and on the point, and let $\xi_0 = \ker\alpha$ for a contact form $\alpha$. Choose a Riemannian metric. The unit vector $\nu_t(x)$ orthogonal to $\xi_t$ is determined up to its sign. We choose the sign with $\alpha(\nu_0) > 0$ at $t = 0$, and then there is one continuous choice along $J$. It is smooth, and $\alpha_t = \langle\nu_t, \cdot\rangle$ is a smooth path with $\ker\alpha_t = \xi_t$. Here $\alpha_0$ is a positive multiple of $\alpha$.

::: theorem thm:cntc-gray (Gray's theorem) {lean="none: Mathlib has no flows of time-dependent vector fields on manifolds"}
Let $\alpha_t$, $t \in J$, be a smooth path of contact forms on a closed manifold $N$, with the planes $\xi_t$. Then there are diffeomorphisms $\psi_t$ of $N$, smooth in $t$, with $\psi_0 = \mathrm{id}$, and positive functions $f_t$ on $N$ such that
$$ \psi_t^*\alpha_t = f_t\,\alpha_0 , \qquad\text{so}\qquad d\psi_t(\xi_0) = \xi_t . $$ {#eq:cntc-gray}
:::

The proof is Moser's method with one change. This is the plan.

1. Look for $\psi_t$ as the flow of a field $X_t$ that depends on the time.
2. Differentiate @eq:cntc-gray. This gives an equation for $X_t$ and for the factor.
3. Choose $X_t$ inside $\xi_t$. Then the equation is linear, and it has one solution.
4. Integrate the field and the factor.

::: proof
*Step 1: the equation.* Suppose that $\psi_t$ is the flow of $X_t$, and write $\alpha_t'$ for the derivative in $t$. By @lem:darb-time-derivative
$$ \frac{d}{dt}\psi_t^*\alpha_t = \psi_t^*\big(\alpha_t' + L_{X_t}\alpha_t\big) . $$ {#eq:cntc-gray-derivative}
We want this to be a multiple of $\psi_t^*\alpha_t$. So we ask for a function $g_t$ with $\alpha_t' + L_{X_t}\alpha_t = g_t\alpha_t$.

*Step 2: the field.* We look for $X_t \in \xi_t$. Then $\alpha_t(X_t) = 0$, and Cartan's formula turns the equation into
$$ i_{X_t}d\alpha_t = g_t\,\alpha_t - \alpha_t' . $$ {#eq:cntc-gray-field}
Let $R_t$ be the Reeb field of $\alpha_t$. The left side is $0$ on $R_t$, so we must take $g_t = \alpha_t'(R_t)$. On $\xi_t$ the equation is $i_{X_t}d\alpha_t = -\alpha_t'$. Since $d\alpha_t$ is nondegenerate on $\xi_t$, there is exactly one $X_t \in \xi_t$ with this property. Then @eq:cntc-gray-field holds on $\xi_t$ and on $R_t$, so it holds. The fields $R_t$ and $X_t$ solve linear equations with smooth coefficients, so they are smooth in $t$ and in the point.

*Step 3: the flow.* Since $N$ is closed, the field $X_t$ has a flow $\psi_t$ for all $t \in J$, with $\psi_0 = \mathrm{id}$ (@sec:darb-moser). By @eq:cntc-gray-derivative
$$ \frac{d}{dt}\psi_t^*\alpha_t = (g_t \circ \psi_t)\,\psi_t^*\alpha_t . $$
At a fixed point this is a linear differential equation. So $\psi_t^*\alpha_t = f_t\alpha_0$ with $f_t = \exp\int_0^t g_s \circ \psi_s \, ds > 0$.
:::

The choice $X_t \in \xi_t$ is the step that has no counterpart in Chapter 2. In the method of Moser the new form must be equal to the old one. This leads to $i_{X_t}\omega_t = -\beta_t$ with $d\beta_t = \omega_t'$, and there the class of $\omega_t$ enters. Here a factor is free. It absorbs the part of $\alpha_t'$ in the direction of the Reeb field, and nothing is left that needs a condition.

Closedness of $N$ is used only for the flow. On an open manifold a solution curve may run off to infinity in a finite time, and the proof breaks down. If all $\alpha_t$ agree outside a compact set, then $X_t = 0$ there and the proof works.

::: example ex:cntc-gray-torus (A path on the torus)
On $T^3$ let $\alpha_t = \cos(2\pi z) \, dx + \sin(2\pi z) \, dy + t \, dz$. The forms $dz \wedge d\alpha_t$ and $d(dz)$ are $0$, so $\alpha_t \wedge d\alpha_t = \alpha_0 \wedge d\alpha_0$, and all $\alpha_t$ are contact forms. For $t \ne 0$ the planes are tilted against the axis of $z$. The Reeb field $R_t = \cos(2\pi z) \, \partial_x + \sin(2\pi z) \, \partial_y$ does not depend on $t$, and $\alpha_t' = dz$ is $0$ on it. So $g_t = 0$. The field of the proof is
$$ X_t = \frac{1}{2\pi}\big({-\sin(2\pi z)} \, \partial_x + \cos(2\pi z) \, \partial_y\big) . $$ {#eq:cntc-gray-torus}
It is constant along its own flow lines, so $\psi_t(x, y, z)$ adds $\frac{t}{2\pi}(-\sin 2\pi z, \cos 2\pi z)$ to $(x, y)$. Here $f_t = 1$, and $\psi_t^*\alpha_t = \alpha_0$. @fig:cntc-gray shows how the points move so that their planes fit.
:::

::: figure fig:cntc-gray {fig=g16-cntc-gray width=0.95}
The path of @ex:cntc-gray-torus. (a) Planes of $\xi_0$ along a line in the direction of $z$. They contain this direction. (b) The isotopy $\psi_t$ moves the line to a helix, and the planes of $\xi_t$ at the points of the helix are the images of the planes in (a). They contain the tangent of the helix.
:::

## Why the forms do not follow

Can we get rid of the factor $f_t$? A diffeomorphism with $\psi^*\alpha_1 = \alpha_0$ maps the Reeb field of $\alpha_0$ to that of $\alpha_1$. So it maps closed orbits to closed orbits with the same period. This gives invariants of the form that the planes do not see.

::: example ex:cntc-forms-differ (Forms with the same planes)
Let $\alpha$ be the restriction of $\frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$ to the unit sphere $S^3$. For $a, b > 0$ let $H_{a,b}(z) = \pi|z_1|^2/a + \pi|z_2|^2/b$. The map $\sigma(z) = H_{a,b}(z)^{-1/2}z$ takes $S^3$ along the rays to $\partial E(a, b)$. The form $\beta = i_Z\omega_0$ is $0$ on the radial direction and quadratic in $z$. So a factor $c$ in $z$ gives the factor $c^2$, also if $c$ is a function, and
$$ \sigma^*\beta = \frac{1}{H_{a,b}}\,\alpha . $$ {#eq:cntc-sphere-forms}
All these forms on $S^3$ have the same planes. Their Reeb flows are those of the ellipsoids. For $a = b$ all orbits are closed, and for irrational $a/b$ only two are (@prop:cntc-ellipsoid-orbits).

Now let $a = 1$ and $b_t = 1 + t(\sqrt2 - 1)$. This is a smooth path of contact forms with constant planes. Gray's theorem gives the trivial isotopy $\psi_t = \mathrm{id}$, and all changes are in $f_t$. But no diffeomorphism pulls the form at $t = 1$ back to the form at $t = 0$, not even up to a constant factor.
:::

So a small change of a contact form keeps the planes up to an isotopy and can change the Reeb flow completely. This is why a contact structure is studied by properties that all its forms share. The question of @sec:cntc-weinstein, whether there is a closed orbit, is of this kind.

::: check chk:cntc-gray
1. Verify that @eq:cntc-gray-torus satisfies @eq:cntc-gray-field.
2. The forms $\alpha_t = (1 + t)\alpha_0$ have constant planes. What are $X_t$, $g_t$ and $f_t$ in the proof?
3. Where does the proof use that each $\alpha_t$ is a contact form, and not only that $\alpha_0$ is one?
:::
