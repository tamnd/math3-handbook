---
title: Angular momentum and central forces
---

The sun pulls a planet toward the center of the sun, along the line between them. Such a force cannot turn the planet about the center, and a third constant of motion follows: the angular momentum. It keeps the motion in a plane and gives Kepler's second law. Then the energy reduces the motion to one degree of freedom [@arnold1989, §§6-8].

## Angular momentum

::: definition def:nwtn-angular-momentum (Angular momentum)
The **angular momentum** about the origin of a point of mass $m$ at $\mathbf{x}$ is
$$ \mathbf{M} = m \, \mathbf{x} \times \mathbf{x}' , $$
with the [[cross-product|cross product]] of @def:cross-product. The torque of a force $\mathbf{F}$ at $\mathbf{x}$ is $\mathbf{x} \times \mathbf{F}$. For a system of points, $\mathbf{M}$ is the sum of the angular momenta of the points.
:::

Along a motion of one point with $m\mathbf{x}'' = \mathbf{F}$, the product rule for the cross product gives
$$ \mathbf{M}' = m \, \mathbf{x}' \times \mathbf{x}' + m \, \mathbf{x} \times \mathbf{x}'' = \mathbf{x} \times \mathbf{F} , $$ {#eq:nwtn-torque}
since $\mathbf{u} \times \mathbf{u} = \mathbf{0}$ by @prop:cross-rules. The angular momentum changes at the rate of the torque. The product rule holds because each entry of $\mathbf{x} \times \mathbf{x}'$ is a sum of products of entries.

## Central fields

::: definition def:nwtn-central-force (Central force)
A **central force** is a field of force on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ of the form
$$ \mathbf{F}(\mathbf{x}) = f(\lvert \mathbf{x} \rvert) \, \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert} , $$
with $f \colon (0, \infty) \to \mathbb{R}$ of class $C^1$. It is attracting where $f < 0$ and repelling where $f > 0$.
:::

A central force is conservative. Let $U(r) = -\int_1^r f(s) \, ds$, and write $U(\mathbf{x})$ for $U(\lvert \mathbf{x} \rvert)$. The gradient of $r = \lvert \mathbf{x} \rvert$ is $\mathbf{x}/r$, so $-\nabla U(\mathbf{x}) = -U'(r) \, \mathbf{x}/r = \mathbf{F}(\mathbf{x})$. Conversely, a potential energy $U(\lvert \mathbf{x} \rvert)$ of class $C^2$ gives the central force with $f = -U'$. The Newton field $U = -k/r$ with $k > 0$ has $f(r) = -k/r^2$.

::: proposition prop:nwtn-central-planar (Motion in a central field is planar)
Let a point of mass $m$ move in a central field. Then:

1. its angular momentum $\mathbf{M}$ is constant;
2. if $\mathbf{M} \ne \mathbf{0}$, the motion lies in the plane through $\mathbf{0}$ orthogonal to $\mathbf{M}$;
3. if $\mathbf{M} = \mathbf{0}$, the motion lies on a line through $\mathbf{0}$.
:::

::: proof
1. The force is a multiple $c\mathbf{x}$ of $\mathbf{x}$ with $c = f(r)/r$. So the torque is $\mathbf{x} \times (c\mathbf{x}) = c(\mathbf{x} \times \mathbf{x}) = \mathbf{0}$ by @prop:cross-rules, and $\mathbf{M}' = \mathbf{0}$ by @eq:nwtn-torque.

2. By @prop:cross-orthogonal, $\mathbf{x} \cdot (\mathbf{x} \times \mathbf{x}') = 0$, so $\mathbf{x}(t) \cdot \mathbf{M} = 0$ at each time. The constant vector $\mathbf{M}$ is not $\mathbf{0}$, so $\mathbf{x}(t)$ lies in the plane $\{\mathbf{y} : \mathbf{y} \cdot \mathbf{M} = 0\}$.

3. This part is @exr:nwtn-central-planar.
:::

The Lean exercise @exr:nwtn-lean-torque checks the key step of part 1, $\mathbf{x} \times (c\mathbf{x}) = \mathbf{0}$, in Mathlib. From here on let $\mathbf{M} \ne \mathbf{0}$, and choose the coordinates so that $\mathbf{M} = M\mathbf{e}_3$ with $M = \lvert \mathbf{M} \rvert > 0$. The motion lies in the plane $x_3 = 0$, and $\mathbf{x}$ never vanishes, since $\mathbf{x} \times \mathbf{x}' \ne \mathbf{0}$. So there are polar coordinates $r(t) > 0$ and $\theta(t)$ of class $C^2$ with $\mathbf{x} = r(\cos\theta, \sin\theta, 0)$. Write $\mathbf{e}_r = (\cos\theta, \sin\theta, 0)$ and $\mathbf{e}_\theta = (-\sin\theta, \cos\theta, 0)$. Then
$$ \mathbf{x}' = r' \mathbf{e}_r + r\theta' \mathbf{e}_\theta , \qquad \mathbf{x}'' = (r'' - r\theta'^2) \mathbf{e}_r + (2r'\theta' + r\theta'') \mathbf{e}_\theta , $$ {#eq:nwtn-polar-velocity}
and $\mathbf{x} \times \mathbf{x}' = r^2\theta' \mathbf{e}_3$. So
$$ M = m r^2 \theta' . $$ {#eq:nwtn-m-polar}
The angle $\theta$ increases, at the rate $M/(mr^2)$. It turns fast where $r$ is small.

## Kepler's second law

Between the times $t_0 < t_1$ the segment from $\mathbf{0}$ to $\mathbf{x}(t)$ sweeps the region $\{ \rho \, \mathbf{e}_r : \theta(t_0) \le \theta \le \theta(t_1), \ 0 \le \rho \le r \}$. Here $r$ is a function of $\theta$, since $\theta$ is increasing. When the angle grows by at most $2\pi$, @thm:polar-integral with $f = 1$ gives the area of this region:
$$ S = \int_{\theta(t_0)}^{\theta(t_1)} \frac12 r^2 \, d\theta = \int_{t_0}^{t_1} \frac12 r^2 \theta' \, dt . $$

::: corollary cor:nwtn-areal (Kepler's second law)
In a central field the segment from the center to the point sweeps equal areas in equal times. The area grows at the constant rate $S' = M/(2m)$.
:::

::: proof
By @eq:nwtn-m-polar, $\frac12 r^2 \theta' = M/(2m)$ is constant. So $S = M(t_1 - t_0)/(2m)$ when the angle grows by at most $2\pi$, and a longer time is a sum of such pieces.
:::

The law holds in every central field, not only for the force $1/r^2$. @fig:nwtn-areal shows it on the running orbit of @fig:nwtn-opening, where $m = 1$ and $\mathbf{M} = m\,\mathbf{x}_0 \times \mathbf{v}_0 = (0, 0, 1.2)$. The areal velocity is $0.6$.

::: figure fig:nwtn-areal {fig=c8-nwtn-areal width=0.8}
Kepler's second law on the running orbit. Each shaded sector is swept in the time $T/12$, where $T = 14.993321$ is the period. Near the focus the sectors are short and wide, far from it long and thin. Simpson's rule gives the same area $MT/24 = 0.749666$ for all six to $10^{-6}$.
:::

## The effective potential

::: definition def:nwtn-effective-potential (Effective potential)
Let a point of mass $m$ move in the central field with the potential energy $U(r)$, with the angular momentum of length $M > 0$. Its **effective potential** is
$$ U_{\mathrm{eff}}(r) = U(r) + \frac{M^2}{2mr^2} , \qquad r > 0 . $$
:::

The new term is the kinetic energy of the turning, $\frac12 m r^2\theta'^2$, written by @eq:nwtn-m-polar as a function of $r$.

::: proposition prop:nwtn-effective-potential (Reduction to one degree of freedom)
In the situation of @def:nwtn-effective-potential, the distance $r(t)$ obeys
$$ m r'' = -U_{\mathrm{eff}}'(r) , $$ {#eq:nwtn-radial}
an equation with one degree of freedom, and the energy is
$$ E = \frac12 m r'^2 + U_{\mathrm{eff}}(r) . $$ {#eq:nwtn-radial-energy}
The angle then follows from $\theta' = M/(mr^2)$. The motion takes place where $U_{\mathrm{eff}}(r) \le E$.
:::

::: proof
By @eq:nwtn-polar-velocity, the $\mathbf{e}_r$ part of Newton's equation $m\mathbf{x}'' = -U'(r)\mathbf{e}_r$ reads $m(r'' - r\theta'^2) = -U'(r)$. By @eq:nwtn-m-polar, $m r\theta'^2 = M^2/(mr^3)$, which is $-\frac{d}{dr} \frac{M^2}{2mr^2}$. So $m r'' = -U'(r) + M^2/(mr^3) = -U_{\mathrm{eff}}'(r)$. Also by @eq:nwtn-polar-velocity, $\lvert \mathbf{x}' \rvert^2 = r'^2 + r^2\theta'^2$, so $E = \frac12 m r'^2 + \frac12 m r^2\theta'^2 + U(r)$, and the middle term is $M^2/(2mr^2)$. Since $\frac12 m r'^2 \ge 0$, we have $U_{\mathrm{eff}}(r) \le E$.
:::

So the methods of @sec:nwtn-one-degree apply to $r$. A bounded motion with $E$ above the minimum of $U_{\mathrm{eff}}$ swings between two turning points, the nearest distance $r_{\min}$ and the farthest $r_{\max}$, with $U_{\mathrm{eff}} = E$ at both.

::: example ex:nwtn-running-effective (The running orbit)
The running orbit has $m = 1$ and the force $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$, so $U = -1/r$. With $M = 1.2$,
$$ U_{\mathrm{eff}}(r) = -\frac1r + \frac{0.72}{r^2} , \qquad E = \frac12 \cdot 1.44 - 1 = -0.28 . $$
The turning points solve $0.28 r^2 - r + 0.72 = 0$, so $r = (1 \pm 0.44)/0.56$, that is $r_{\min} = 1$ and $r_{\max} = 18/7 = 2.571429$. The minimum of $U_{\mathrm{eff}}$ is where $1/r^2 = 1.44/r^3$, at $r = 1.44$, with the value $-0.347222$. @fig:nwtn-effective-potential shows the graph.
:::

::: figure fig:nwtn-effective-potential {fig=c8-nwtn-effective-potential width=0.85}
The effective potential $U_{\mathrm{eff}} = -1/r + 0.72/r^2$ (accent) of the running orbit, above the potential $U = -1/r$ (dashed). The level $E = -0.28$ meets $U_{\mathrm{eff}}$ at the turning points $r = 1$ and $r = 2.571429$, and the motion stays between them. The minimum is at $r = 1.44$.
:::

::: example ex:nwtn-circular (A circular orbit)
A circular orbit of radius $r_0$ is a motion with $r$ constant, so $r_0$ is a critical point of $U_{\mathrm{eff}}$. For $U = -k/r$ this means $k/r_0^2 = M^2/(m r_0^3)$, so $M^2 = k m r_0$. The speed is $v = r_0\theta' = M/(m r_0)$, and so
$$ v = \sqrt{\frac{k}{m r_0}} = \sqrt{\frac{G m_0}{r_0}} \quad \text{for } k = G m_0 m , $$
where $m_0$ is the mass of the attracting center. In the running units the circular speed at $r_0 = 1$ is $1$. The start of the running orbit has the speed $1.2 > 1$, so the point climbs away from the center first, as @fig:nwtn-effective-potential shows: $r_0 = 1$ lies left of the minimum, where $U_{\mathrm{eff}}$ falls.
:::

::: pitfall pit:nwtn-m-zero (Zero angular momentum)
For $\mathbf{M} = \mathbf{0}$ the effective potential is $U$ itself, and the point falls straight into the center, where the force $-k/r^2$ is not defined. The motion reaches $r = 0$ in a finite time and the solution of Newton's equations ends there. The polar coordinates of this section need $M > 0$.
:::

::: check chk:nwtn-central
1. A unit mass at $\mathbf{x} = (2, 0, 0)$ has the velocity $(0, 0.5, 0.5)$. Find $\mathbf{M}$ and the plane of its motion in a central field.
2. At what rate does the running orbit sweep area, and how long does it take to sweep the whole ellipse of area $\pi ab$ with $a = 25/14$, $b = 1.603567$?
3. For $U = -1/r$ and $M = 1$, $m = 1$, where is the minimum of $U_{\mathrm{eff}}$, and what is the energy of the circular orbit there?
:::
