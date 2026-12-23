---
title: Angular momentum and central forces
---

The sun pulls a planet along the line between them. Such a force cannot turn the planet about the center, and a new constant follows: the angular momentum. It keeps the motion in a plane and gives Kepler's second law. Then the energy reduces the motion to one degree of freedom [@arnold1989, §§7-8].

## Angular momentum and central fields

::: definition def:nwtn-angular-momentum (Angular momentum)
The **angular momentum** about the origin of a point of mass $m$ at $\mathbf{x}$ is $\mathbf{M} = m \, \mathbf{x} \times \mathbf{x}'$, with the [[cross-product|cross product]] of @def:cross-product. The torque of a force $\mathbf{F}$ at $\mathbf{x}$ is $\mathbf{x} \times \mathbf{F}$.
:::

::: lean def:nwtn-angular-momentum
:::

Each entry of $\mathbf{x} \times \mathbf{x}'$ is a sum of products, so the product rule holds. If $m\mathbf{x}'' = \mathbf{F}$, then, since $\mathbf{x}' \times \mathbf{x}' = \mathbf{0}$ by @prop:cross-rules,
$$ \mathbf{M}' = m \, \mathbf{x}' \times \mathbf{x}' + m \, \mathbf{x} \times \mathbf{x}'' = \mathbf{x} \times \mathbf{F} . $$ {#eq:nwtn-torque}

::: definition def:nwtn-central-force (Central force)
A **central force** is a field $\mathbf{F}(\mathbf{x}) = f(\lvert \mathbf{x} \rvert) \, \mathbf{x}/\lvert \mathbf{x} \rvert$ on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, with $f$ of class $C^1$ on $(0, \infty)$.
:::

::: lean def:nwtn-central-force
:::

A central force is conservative: with $U(r) = -\int_1^r f(s) \, ds$ and $r = \lvert \mathbf{x} \rvert$, $-\nabla U(r) = -U'(r) \, \mathbf{x}/r = \mathbf{F}$. Conversely, each potential energy $U(\lvert \mathbf{x} \rvert)$ of class $C^2$ gives a central force with $f = -U'$.

::: proposition prop:nwtn-central-planar (Motion in a central field is planar)
Let a point move in a central field. Then:

1. its angular momentum $\mathbf{M}$ is constant;
2. if $\mathbf{M} \ne \mathbf{0}$, the motion lies in the plane through $\mathbf{0}$ orthogonal to $\mathbf{M}$;
3. if $\mathbf{M} = \mathbf{0}$, the motion lies on a line through $\mathbf{0}$.
:::

::: proof
1. The force is $c\mathbf{x}$ with $c = f(r)/r$, and $\mathbf{x} \times (c\mathbf{x}) = c(\mathbf{x} \times \mathbf{x}) = \mathbf{0}$. So $\mathbf{M}' = \mathbf{0}$ by @eq:nwtn-torque.

2. By @prop:cross-orthogonal, $\mathbf{x} \cdot (\mathbf{x} \times \mathbf{x}') = 0$, so $\mathbf{x}(t) \cdot \mathbf{M} = 0$ at each time.

3. This part is @exr:nwtn-central-planar.
:::

::: lean prop:nwtn-central-planar
:::

@exr:nwtn-lean-torque checks the step $\mathbf{x} \times (c\mathbf{x}) = \mathbf{0}$ in Lean. From here on let $\mathbf{M} = M\mathbf{e}_3$ with $M > 0$. The motion lies in the plane $x_3 = 0$, and $\mathbf{x} \ne \mathbf{0}$, since $\mathbf{x} \times \mathbf{x}' \ne \mathbf{0}$. So there are polar coordinates $r(t) > 0$ and $\theta(t)$ of class $C^2$ with $\mathbf{x} = r\mathbf{e}_r$, where $\mathbf{e}_r = (\cos\theta, \sin\theta, 0)$ and $\mathbf{e}_\theta = (-\sin\theta, \cos\theta, 0)$. Then
$$ \mathbf{x}' = r' \mathbf{e}_r + r\theta' \mathbf{e}_\theta , \qquad \mathbf{x}'' = (r'' - r\theta'^2) \mathbf{e}_r + (2r'\theta' + r\theta'') \mathbf{e}_\theta , $$ {#eq:nwtn-polar-velocity}
and $\mathbf{x} \times \mathbf{x}' = r^2\theta' \mathbf{e}_3$. So
$$ M = m r^2 \theta' . $$ {#eq:nwtn-m-polar}
The angle increases, and it turns fast where $r$ is small.

## Kepler's second law

The angle $\theta$ increases, so $r$ is a function of $\theta$. Between the times $t_0 < t_1$, if the angle grows by at most $2\pi$, the segment from $\mathbf{0}$ to $\mathbf{x}$ sweeps a region whose area is, by @thm:polar-integral with $f = 1$,
$$ S = \int_{\theta(t_0)}^{\theta(t_1)} \frac12 r^2 \, d\theta = \int_{t_0}^{t_1} \frac12 r^2 \theta' \, dt . $$

::: corollary cor:nwtn-areal (Kepler's second law)
In a central field the segment from the center to the point sweeps equal areas in equal times, at the rate $S' = M/(2m)$.
:::

::: proof
By @eq:nwtn-m-polar, $\frac12 r^2 \theta' = M/(2m)$ is constant. A time in which the angle grows by more than $2\pi$ is a sum of shorter times.
:::

::: lean cor:nwtn-areal
:::

The law holds in every central field. @fig:nwtn-areal shows it on the running orbit of @fig:nwtn-opening, with $m = 1$, $\mathbf{M} = \mathbf{x}_0 \times \mathbf{v}_0 = (0, 0, 1.2)$ and the rate $0.6$.

::: figure fig:nwtn-areal {fig=c8-nwtn-areal width=0.8}
Kepler's second law on the running orbit. Each shaded sector is swept in the time $T/12$, where $T = 14.993321$ is the period. Near the focus the sectors are short and wide, far from it long and thin. All six have the area $MT/24 = 0.749666$ to $10^{-6}$.
:::

## The effective potential

::: definition def:nwtn-effective-potential (Effective potential)
For a point of mass $m$ in the central field with the potential energy $U(r)$ and the angular momentum $M > 0$, the **effective potential** is $U_{\mathrm{eff}}(r) = U(r) + M^2/(2mr^2)$.
:::

::: lean def:nwtn-effective-potential
:::

The new term is the kinetic energy $\frac12 m r^2\theta'^2$ of the turning, written by @eq:nwtn-m-polar as a function of $r$.

::: proposition prop:nwtn-effective-potential (Reduction to one degree of freedom)
The distance $r(t)$ obeys
$$ m r'' = -U_{\mathrm{eff}}'(r) , $$ {#eq:nwtn-radial}
the energy is $E = \frac12 m r'^2 + U_{\mathrm{eff}}(r)$, and the angle follows from $\theta' = M/(mr^2)$. The motion stays where $U_{\mathrm{eff}}(r) \le E$.
:::

::: proof
By @eq:nwtn-polar-velocity, the $\mathbf{e}_r$ part of $m\mathbf{x}'' = -U'(r)\mathbf{e}_r$ reads $m(r'' - r\theta'^2) = -U'(r)$. By @eq:nwtn-m-polar, $m r\theta'^2 = M^2/(mr^3)$, so $m r'' = -U'(r) + M^2/(mr^3) = -U_{\mathrm{eff}}'(r)$. Also $\lvert \mathbf{x}' \rvert^2 = r'^2 + r^2\theta'^2$, so $E = \frac12 m r'^2 + M^2/(2mr^2) + U(r)$.
:::

::: lean prop:nwtn-effective-potential
:::

So @sec:nwtn-one-degree applies to $r$. If $U_{\mathrm{eff}} = E$ at $r_{\min} < r_{\max}$, $U_{\mathrm{eff}} < E$ between them, and $U_{\mathrm{eff}}'(r_{\min}) < 0 < U_{\mathrm{eff}}'(r_{\max})$, then by @prop:nwtn-period $r$ swings between the turning points $r_{\min}$ and $r_{\max}$.

::: example ex:nwtn-running-effective (The running orbit)
The running orbit has $m = 1$, the force $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$, so $U = -1/r$, and $M = 1.2$. So $U_{\mathrm{eff}} = -1/r + 0.72/r^2$ and $E = 0.72 - 1 = -0.28$. The turning points solve $0.28 r^2 - r + 0.72 = 0$, so $r = (1 \pm 0.44)/0.56$: $r_{\min} = 1$ and $r_{\max} = 18/7 = 2.571429$. The minimum of $U_{\mathrm{eff}}$ is at $r = 1.44$, with the value $-0.347222$. @fig:nwtn-effective-potential shows the graph.
:::

::: figure fig:nwtn-effective-potential {fig=c8-nwtn-effective-potential width=0.85}
The effective potential $-1/r + 0.72/r^2$ of the running orbit (accent) above $U = -1/r$ (dashed). The level $E = -0.28$ meets it at the turning points $r = 1$ and $r = 2.571429$.
:::

::: example ex:nwtn-circular (A circular orbit)
A circular orbit of radius $r_0$ has $r$ constant, so $U_{\mathrm{eff}}'(r_0) = 0$. For $U = -k/r$ this means $k/r_0^2 = M^2/(m r_0^3)$. The speed $v = r_0\theta' = M/(m r_0)$ is then
$$ v = \sqrt{\frac{k}{m r_0}} = \sqrt{\frac{G m_0}{r_0}} $$
for a center of mass $m_0$, with $k = G m_0 m$. In the running units the circular speed at $r_0 = 1$ is $1$. The running orbit starts faster, so it climbs away from the center.
:::

::: pitfall pit:nwtn-m-zero (Zero angular momentum)
For $\mathbf{M} = \mathbf{0}$ the point moves on a line through the center. In an attracting field it may fall into the center, where the force is not defined, and then the solution ends. The polar coordinates of this section need $M > 0$.
:::

::: check chk:nwtn-central
1. A unit mass at $(2, 0, 0)$ has the velocity $(0, 0.5, 0.5)$. Find $\mathbf{M}$ and the plane of its motion in a central field.
2. How long does the running orbit take to sweep its whole ellipse, of the area $\pi ab$ with $a = 25/14$ and $b = 1.603567$?
3. For $U = -1/r$, $m = 1$ and $M = 1$, where is the minimum of $U_{\mathrm{eff}}$, and what is the energy of the circular orbit there?
:::
