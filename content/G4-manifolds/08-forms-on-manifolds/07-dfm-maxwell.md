---
title: Maxwell's equations
---

An electric field $E$ and a magnetic field $B$ on space are two vector fields on $\mathbb{R}^3$ that change with the time $t$. Maxwell's four equations relate them, the charge density $\rho$ and the current density $J$. In vector calculus the four equations look different from each other. In the language of forms, $E$ and $B$ are one $2$-form on $\mathbb{R}^4$, and the four equations become two: $dF = 0$ and $d{\star}F = j$. @fig:dfm-maxwell shows the form as a table and its derivative.

We use units in which the speed of light and the constants of the vacuum are $1$. The coordinates of $\mathbb{R}^4$ are $(t, x, y, z)$, and $E \cdot dx$ stands for $E_x \, dx + E_y \, dy + E_z \, dz$.

::: figure fig:dfm-maxwell {fig=g4-dfm-maxwell width=1.0}
The electromagnetic field form. (a) The components $F_{\mu\nu} = F(e_\mu, e_\nu)$ of $F$ in @eq:dfm-maxwell-form as an antisymmetric $4 \times 4$ table in the order $(t, x, y, z)$. The row and the column of $t$ hold the electric field $E$, and the block of $x$, $y$, $z$ holds the magnetic field $B$. (b) The four components of the $3$-form $dF$. The coefficient of $dx \wedge dy \wedge dz$ is $\operatorname{div} B$, and the coefficients of $dy \wedge dz \wedge dt$, $dz \wedge dx \wedge dt$ and $dx \wedge dy \wedge dt$ are the components of $\operatorname{curl} E + \partial_t B$.
:::

## The field as a 2-form

In @sec:dfm-exterior-derivative a vector field $B$ on $\mathbb{R}^3$ gave the flux form $\Phi_B$, and a vector field $E$ gave the work form $\omega_E = E \cdot dx$. The flux of $B$ through a small surface and the work of $E$ along a small path are what instruments measure. On $\mathbb{R}^4$ the two combine into one form.

The **electromagnetic field form** of the fields $E$ and $B$ is the $2$-form on $\mathbb{R}^4$
$$ F = B_x \, dy \wedge dz + B_y \, dz \wedge dx + B_z \, dx \wedge dy + (E \cdot dx) \wedge dt . $$ {#eq:dfm-maxwell-form}
Its six components are the three of $B$ and the three of $E$, as in panel (a) of @fig:dfm-maxwell. The space $\Lambda^2((\mathbb{R}^4)^*)$ has the dimension $\binom{4}{2} = 6$ by @prop:dfm-wedge-basis, so each $2$-form on $\mathbb{R}^4$ is the field form of exactly one pair $(E, B)$. A change of the coordinates of space and time acts on $F$ by the pullback, and it mixes $E$ with $B$. A moving observer sees part of a pure electric field as a magnetic field.

::: proposition prop:dfm-maxwell (The homogeneous Maxwell equations)
Let $E$ and $B$ be smooth fields on an open set of $\mathbb{R}^4$, and let $F$ be their field form. Then
$$ dF = (\operatorname{div} B) \, dx \wedge dy \wedge dz + \sum_{\mathrm{cyc}} (\operatorname{curl} E + \partial_t B)_x \, dy \wedge dz \wedge dt , $$ {#eq:dfm-maxwell-df}
where the sum runs over the cyclic orders $(x, y, z)$, $(y, z, x)$ and $(z, x, y)$. So $dF = 0$ if and only if
$$ \operatorname{div} B = 0 , \qquad \operatorname{curl} E + \partial_t B = 0 . $$
:::

::: proof
In $d(B_x \, dy \wedge dz)$ only $\partial_x B_x \, dx$ and $\partial_t B_x \, dt$ survive from $dB_x$. The first gives $\partial_x B_x \, dx \wedge dy \wedge dz$. The second gives $\partial_t B_x \, dt \wedge dy \wedge dz = \partial_t B_x \, dy \wedge dz \wedge dt$, since moving $dt$ past two factors costs no sign. In $d(E_x \, dx \wedge dt)$ only $\partial_y E_x$ and $\partial_z E_x$ survive. They give $-\partial_y E_x \, dx \wedge dy \wedge dt$ and $\partial_z E_x \, dz \wedge dx \wedge dt$. The same holds in the cyclic orders. Collecting the coefficient of $dy \wedge dz \wedge dt$ gives $\partial_y E_z - \partial_z E_y + \partial_t B_x$, the $x$ component of $\operatorname{curl} E + \partial_t B$. The other coefficients follow in the same way. The four basis $3$-forms are independent, which gives the last claim.
:::

The first equation says that there are no magnetic charges. The second is Faraday's law: a magnetic field that changes in time drives an electric field around a loop. The proof is @eq:dfm-grad-curl-div in four dimensions.

## The star and the sources

The other two equations need the metric of space and time. The Minkowski metric $-dt^2 + dx^2 + dy^2 + dz^2$ has its own Hodge star, defined by $\alpha \wedge \star\beta = \langle \alpha, \beta \rangle \, \mathrm{vol}$ with $\mathrm{vol} = dt \wedge dx \wedge dy \wedge dz$ and $\langle dt, dt \rangle = -1$. The metric is not positive definite, so this extends @def:wedge-hodge-star of A2 for an inner product. On $2$-forms of $\mathbb{R}^4$ it is the linear map with
$$ {\star}(dy \wedge dz) = -\, dx \wedge dt , \qquad {\star}(dx \wedge dt) = dy \wedge dz , $$ {#eq:dfm-minkowski-star}
and the same in the cyclic orders. So ${\star}F$ is $F$ with $E$ replaced by $-B$ and $B$ by $E$, and ${\star}{\star}F = -F$. The charge and the current combine into the $3$-form
$$ j = \rho \, dx \wedge dy \wedge dz - (J_x \, dy \wedge dz + J_y \, dz \wedge dx + J_z \, dx \wedge dy) \wedge dt . $$
By @eq:dfm-maxwell-df with $E$ and $B$ replaced, $d{\star}F$ has the coefficient $\operatorname{div} E$ at $dx \wedge dy \wedge dz$, and the components of $\partial_t E - \operatorname{curl} B$ at the other three. So $d{\star}F = j$ is the pair
$$ \operatorname{div} E = \rho , \qquad \operatorname{curl} B - \partial_t E = J . $$
These are Gauss's law and the law of Ampère with Maxwell's correction. Since $d^2 = 0$, the equation $d{\star}F = j$ forces $dj = 0$. A short computation gives
$$ dj = -(\partial_t \rho + \operatorname{div} J) \, dx \wedge dy \wedge dz \wedge dt , $$ {#eq:dfm-charge}
so $dj = 0$ is the conservation of charge, $\partial_t \rho + \operatorname{div} J = 0$. The term $\partial_t E$, Maxwell's displacement current, makes the equations consistent with this law. He introduced it in 1861 and 1862, in Part III of "On Physical Lines of Force", from a mechanical model of the medium.

A static point charge $q$ at the origin has the field $E = q \, p / (4\pi r^3)$ and $B = 0$. At a fixed time, the part of ${\star}F$ on space is the flux form of $E$, which is $q \sigma / 4\pi$ with $\sigma$ the closed form of @prop:dfm-area-form-closed. Its integral over each sphere about the origin is $q$, by the area $4\pi$ of $S^2$.

## Potentials {#sec:dfm-maxwell-link-n2 link=N2}

On all of $\mathbb{R}^4$, which is star-shaped, the closed form $F$ is exact by @thm:poincare-lemma-forms. So $F = dA$ for a $1$-form $A$, the potential. Write $A = -\phi \, dt + A_x \, dx + A_y \, dy + A_z \, dz$, with a function $\phi$ and a field $\vec{A} = (A_x, A_y, A_z)$. Then
$$ dA = \Phi_{\operatorname{curl} \vec{A}} + \big( (-\nabla\phi - \partial_t \vec{A}) \cdot dx \big) \wedge dt , $$
so $B = \operatorname{curl} \vec{A}$ and $E = -\nabla\phi - \partial_t \vec{A}$. These are the scalar and the [[vector-potential|vector potential]] of N2. The potential is not unique. For each function $f$ on $\mathbb{R}^4$, the potential $A + df$ gives the same field, since $d(df) = 0$. This change of $A$ is a gauge transformation. The package checks both $dF = 0$ for $F = dA$ and the gauge freedom in its $20$ trials.

On an open set that is not star-shaped, a closed $F$ need not have a potential. A magnetic monopole of the strength $g$ at the origin would have $B = g \, p / r^3$ and $E = 0$. Then $F = g \sigma$ on $(\mathbb{R}^3 \setminus \{0\}) \times \mathbb{R}$, which is closed and not exact, by @sec:dfm-closed-exact. In physics such a field is described by two potentials, each defined off one half of the $z$-axis, glued on the overlap by a gauge transformation.

::: check chk:dfm-maxwell
1. Write the field form $F$ of the constant fields $E = (0, 0, 1)$ and $B = (0, 0, 2)$. Is $dF = 0$?
2. Find a potential $A$ for $F = 2 \, dx \wedge dy$, the constant magnetic field $B = (0, 0, 2)$.
3. Compute ${\star}{\star}(dx \wedge dt)$ from @eq:dfm-minkowski-star.
:::
