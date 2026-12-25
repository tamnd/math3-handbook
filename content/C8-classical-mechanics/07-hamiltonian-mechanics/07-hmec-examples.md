---
title: The examples in phase space
---

We now read the systems of the earlier chapters in the variables $(q, p)$. Each example uses the same steps: find $p$, solve for the velocities, write $H$, and look for coordinates that $H$ does not contain.

## The pendulum

By @ex:hmec-pendulum the levels of $H$ on the cylinder $T^*S^1$ are the orbits, because the levels have dimension $1$. Only the level with the saddle has more than one orbit in one piece. In the units of the example, $H = 1$ at the saddle $q = \pi$, $p = 0$. The separatrix is $\frac12p^2 = 1 + \cos q = 2\cos^2(q/2)$, that is, $p = \pm2\cos(q/2)$. The area inside is
$$ \int_{-\pi}^{\pi}4\cos\frac q2\,dq = 8\Bigl[ \sin\frac q2 \Bigr]_{-\pi}^{\pi} = 16 , $$ {#eq:hmec-sixteen}
in units of $m\ell^2\nu$. So a pendulum of mass $m$ and length $\ell$ has the separatrix area $16m\ell^2\nu$, an action. A region of states inside it can never fill a larger part of it, whatever its shape becomes.

## A central field and the Kepler problem

For a point of mass $m$ in the plane with the potential energy $U(r)$, @ex:hmec-polar-momentum and @eq:hmec-natural give
$$ H = \frac{p_r^2}{2m} + \frac{p_\theta^2}{2mr^2} + U(r) . $$ {#eq:hmec-central}
The angle $\theta$ does not occur, so $p_\theta$ is constant. For each value $M$ of $p_\theta$ the pair $(r, p_r)$ is a system with one degree of freedom and the Hamiltonian function $p_r^2/(2m) + U_M(r)$, where
$$ U_M(r) = \frac{M^2}{2mr^2} + U(r) $$
is the effective potential energy of @prop:nwtn-effective-potential. In $H$ we may put the constant $M$ for $p_\theta$. If we put $\theta' = M/(mr^2)$ into $L$, the term gets the wrong sign, as @pit:hmec-express explains.

::: example ex:hmec-kepler (The Kepler problem)
In space, $Q = \mathbb{R}^3$ without $0$, and with a constant $k > 0$
$$ H(x, p) = \frac{\lvert p\rvert^2}{2m} - \frac{k}{\lvert x\rvert} . $$ {#eq:hmec-kepler}
Hamilton's equations are $x' = p/m$ and $p' = -kx/\lvert x\rvert^3$. In the plane of the motion, the polar form is
$$ H = \frac{p_r^2}{2m} + \frac{p_\theta^2}{2mr^2} - \frac kr , \qquad r' = \frac{p_r}{m} , \quad \theta' = \frac{p_\theta}{mr^2} , \quad p_r' = \frac{p_\theta^2}{mr^3} - \frac{k}{r^2} , \quad p_\theta' = 0 . $$
The running orbit of Chapter 1 has $m = k = 1$. It starts at the distance $1$ with the speed $1.2$ at a right angle. So $p_r = 0$ and $p_\theta = 1.2$, and
$$ H = \frac{1.44}{2} - 1 = -0.28 . $$
At the largest distance $p_r = 0$ again, so $0.72/r^2 - 1/r = -0.28$. The solutions are $r = 1$ and $r = 18/7 = 2.571429$, as in Chapter 1.

The set $\{H < E\}$ is not bounded, even for $E < 0$: near $x = 0$ it contains arbitrarily large momenta. So @cor:hmec-recurrence-energy says nothing here. The motions with $E < 0$ and $p_\theta \ne 0$ still come back, because each of them is periodic.
:::

## A charge in a magnetic field

::: proposition prop:hmec-magnetic (The Hamiltonian function of a charge)
Let a point of mass $m$ and charge $e$ move in the fields with the potentials $\phi$ and $\mathbf{A}$ of @eq:lagm-potentials, which may depend on $t$.

1. The Lagrangian of @prop:lagm-lorentz is hyperregular, with $p = m\mathbf{v} + e\mathbf{A}$ and
    $$ H(t, x, p) = \frac{\lvert p - e\mathbf{A}(t, x)\rvert^2}{2m} + e\phi(t, x) . $$ {#eq:hmec-magnetic}
2. Let $\chi(t, x)$ be smooth. The potentials $\mathbf{A} + \nabla\chi$ and $\phi - \partial\chi/\partial t$ give the same fields. For each $t$ the map $(x, p) \mapsto (x, p + e\nabla\chi)$ keeps $\omega$, and it carries the motions for the first potentials to the motions for the second.
:::

::: proof
1. The Lagrangian is $L = \frac12m\lvert\mathbf{v}\rvert^2 + e\mathbf{A} \cdot \mathbf{v} - e\phi$. So $p = m\mathbf{v} + e\mathbf{A}$, which has the smooth inverse $\mathbf{v} = (p - e\mathbf{A})/m$ at each $t$. Then $H = p \cdot \mathbf{v} - L = m\lvert\mathbf{v}\rvert^2 + e\mathbf{A} \cdot \mathbf{v} - L = \frac12m\lvert\mathbf{v}\rvert^2 + e\phi$, which is @eq:hmec-magnetic.
2. The fields are the same because $\nabla \times \nabla\chi = 0$ and $-\nabla(-\partial\chi/\partial t) - \partial(\nabla\chi)/\partial t = 0$. The pullback of $\omega$ is
    $$ \sum_i dx^i \wedge \Bigl( dp_i + e\sum_j\frac{\partial^2\chi}{\partial x^i\partial x^j}\,dx^j \Bigr) = \omega , $$
    since the second derivatives are symmetric in $i$ and $j$ and the products $dx^i \wedge dx^j$ change sign. By @prop:lagm-lorentz the motions $x(t)$ are the solutions of an equation that contains only the fields. So both Lagrangians have the same motions $x(t)$. Along one of them the momenta are $m\mathbf{v} + e\mathbf{A}$ and $m\mathbf{v} + e\mathbf{A} + e\nabla\chi$.
:::

::: lean prop:hmec-magnetic
:::

So $m\mathbf{v}$ can be measured, and the canonical momentum $p$ depends on the choice of $\mathbf{A}$. A magnetic field does no work, and @eq:hmec-magnetic shows it: $H$ is the kinetic energy plus $e\phi$.

::: example ex:hmec-magnetic (Three curves for one motion)
Let $e = m = 1$, let the field be the constant $1$ in the direction of the third axis, and $\mathbf{A} = \frac12(-y, x, 0)$ as in @ex:lagm-magnetic. The charge with $x = 1 + \cos t$ and $y = -\sin t$ runs clockwise on a circle of radius $1$ about $(1, 0)$. Its velocity is $m\mathbf{v} = (y, 1 - x)$, which runs on the unit circle about $0$. Its canonical momentum is $p = \frac12(y, 2 - x)$. It runs on the circle about $(0, \frac12)$ with radius $\frac12$. With $\chi = \frac12xy$ the new potential is $(0, x, 0)$, and the new canonical momentum is $(y, 1)$. It runs back and forth on a segment. @fig:hmec-magnetic shows all of them. Here $\lvert p\rvert$ is not constant, but $\lvert p - e\mathbf{A}\rvert = 1$ is.
:::

::: figure fig:hmec-magnetic {fig=c8-hmec-magnetic panels=2 width=1.0}
A charge in a constant magnetic field that points to the reader. (a) The orbit in the plane of $x$ and $y$. (b) The curves of $m\mathbf{v}$ and of the canonical momentum $p$ in one plane of momenta. The curve of $p$ depends on the potential: it is the small circle for $\mathbf{A} = \frac12(-y, x)$ and the dashed segment for $\mathbf{A} = (0, x)$. The dots belong to one time.
:::

## The spherical pendulum

A point of mass $m$ on a sphere of radius $\ell$, with the angle $\theta$ from the lowest point and the angle $\varphi$ about the vertical axis, has $T = \frac12m\ell^2(\theta'^2 + \sin^2\theta\,\varphi'^2)$ (@ex:lagm-spherical-pendulum). So $p_\theta = m\ell^2\theta'$, $p_\varphi = m\ell^2\sin^2\theta\,\varphi'$ and
$$ H = \frac{p_\theta^2}{2m\ell^2} + \frac{p_\varphi^2}{2m\ell^2\sin^2\theta} - m\ell^2\nu^2\cos\theta , $$ {#eq:hmec-spherical}
where $\ell\nu^2$ is the acceleration of gravity. The angle $\varphi$ does not occur, so $p_\varphi$ is constant. It is the angular momentum about the vertical axis. For $p_\varphi \ne 0$ the motion stays away from the poles, since the second term of $H$ is bounded along it. The poles are points of $S^2$ like all others. Only the chart $(\theta, \varphi)$ fails there. The phase space $T^*S^2$ has dimension $4$, and its regions $\{H < E\}$ are bounded. So in each open set of such a region some states return, by the argument of @thm:hmec-poincare-recurrence with the volume of $T^*S^2$.

Chapter 8 of this volume studies functions such as $p_\theta$ and $p_\varphi$ that stay constant, and Chapter 10 uses the areas of the regions inside closed orbits as coordinates.

::: check chk:hmec-examples
1. A pendulum has the mass $1$ kg and the length $1$ m, and $\nu = 3.13$ per second. Find the area inside the separatrix with its unit.
2. Write $H$ for a free point of mass $m$ in space in spherical coordinates $r$, $\theta$, $\varphi$ with $\theta$ from the third axis.
3. Show that in @ex:hmec-magnetic with $\mathbf{A} = (0, x, 0)$ the momentum $p_y$ is constant. What does it say about the orbit?
:::
