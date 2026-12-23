---
title: Forces that depend on the velocity
---

The Coriolis force came from a term of $L$ that is linear in $\mathbf{v}$. The force of a magnetic field also depends on the velocity and does no work. It comes from a linear term too.

## The Lagrangian of a charge

A point with the charge $e$ in an electric field $\mathbf{E}(\mathbf{x}, t)$ and a magnetic field $\mathbf{B}(\mathbf{x}, t)$ feels the Lorentz force $e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$. We write the bold $\mathbf{E}$ for the field and $E$ for the energy. The fields come from an electric potential $\phi(\mathbf{x}, t)$ and a [[vector-potential|vector potential]] $\mathbf{A}(\mathbf{x}, t)$:
$$ \mathbf{E} = -\nabla\phi - \frac{\partial\mathbf{A}}{\partial t} , \qquad \mathbf{B} = \operatorname{curl}\mathbf{A} . $$ {#eq:lagm-potentials}

::: proposition prop:lagm-lorentz (The Lorentz force)
The Lagrangian
$$ L(\mathbf{x}, \mathbf{v}, t) = \tfrac12 m\lvert\mathbf{v}\rvert^2 + e\,\mathbf{A}(\mathbf{x}, t) \cdot \mathbf{v} - e\,\phi(\mathbf{x}, t) $$ {#eq:lagm-charge-l}
has the Lagrange equations $m\mathbf{x}'' = e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$. Its energy function is $E = \frac12 m\lvert\mathbf{v}\rvert^2 + e\phi$.
:::

::: lean prop:lagm-lorentz
:::

You prove the first part in @exr:lagm-lorentz. For the second, $\mathbf{v} \cdot \partial L/\partial\mathbf{v} = m\lvert\mathbf{v}\rvert^2 + e\,\mathbf{A} \cdot \mathbf{v}$, and subtracting $L$ leaves $\frac12 m\lvert\mathbf{v}\rvert^2 + e\phi$. The vector potential is absent, since the magnetic force does no work. So if $\mathbf{A}$ and $\phi$ do not depend on $t$, the energy is constant by @thm:lagm-energy.

Compare @eq:lagm-charge-l with @eq:lagm-frame-l. The linear term $m(\boldsymbol{\Omega} \times \mathbf{y}) \cdot \mathbf{v}$ is that of a constant field with $e\mathbf{B} = 2m\boldsymbol{\Omega}$. So the Coriolis force acts like a magnetic force.

::: pitfall pit:lagm-canonical-momentum (The derivative in $v$ is not $mv$)
Here $\partial L/\partial\mathbf{v} = m\mathbf{v} + e\mathbf{A}$, and not $m\mathbf{v}$. The derivatives $p_i = \partial L/\partial v^i$ become the coordinates of Chapter 7. They depend on the choice of $\mathbf{A}$, and $m\mathbf{v}$ does not.
:::

## Different functions, the same motions

The vector potential of a field is not unique: $\mathbf{A} + \nabla\chi$ has the same curl for every smooth $\chi$ (@prop:curl-grad-zero). The next statement shows that such a choice does not change the motions.

::: proposition prop:lagm-gauge (Adding a time derivative)
Let $f$ be a smooth function on $Q \times J$, and let
$$ \tilde{L}(q, v, t) = L(q, v, t) + \frac{\partial f}{\partial t}(q, t) + \sum_{i=1}^n\frac{\partial f}{\partial q^i}(q, t)\,v^i . $$ {#eq:lagm-gauge}
Then $L$ and $\tilde{L}$ have the same Lagrange equations.
:::

::: lean prop:lagm-gauge
:::

Along a curve the added term is $\frac{d}{dt}f(q(t), t)$. The proof is @exr:lagm-gauge. With $f = e\chi(\mathbf{x}, t)$, the change turns the potentials $(\mathbf{A}, \phi)$ of @eq:lagm-charge-l into $(\mathbf{A} + \nabla\chi, \phi - \partial\chi/\partial t)$, and by @eq:lagm-potentials the fields stay the same. The example $L = q^2v$ of @pit:lagm-partial is the case $f = q^3/3$ added to $L = 0$.

## Constant fields

::: example ex:lagm-magnetic (Circles in a magnetic field)
Let $\mathbf{B} = (0, 0, B)$ be constant with $eB > 0$, and $\mathbf{E} = \mathbf{0}$. Take $\mathbf{A} = \frac12\mathbf{B} \times \mathbf{x} = \frac{B}{2}(-y, x, 0)$ and $\phi = 0$. Then $\operatorname{curl}\mathbf{A} = (0, 0, B)$ and
$$ L = \tfrac12 m(x'^2 + y'^2 + z'^2) + \tfrac12 eB(xy' - yx') . $$
Lagrange's equation for $x$ is $\frac{d}{dt}(mx' - \frac12 eBy) = \frac12 eBy'$. With the ones for $y$ and $z$,
$$ x'' = \frac{eB}{m}y' , \qquad y'' = -\frac{eB}{m}x' , \qquad z'' = 0 . $$ {#eq:lagm-magnetic}
Let $c = eB/m$ and $w = x' + iy'$. Then $w' = -icw$, so $w(t) = w(0)e^{-ict}$. The velocity in the plane turns clockwise at the constant rate $c$, and its length $s$ is constant. So the point runs on a circle of radius $s/c = ms/(eB)$ with the frequency
$$ c = \frac{eB}{m} , $$ {#eq:lagm-cyclotron}
and moves along $z$ with constant speed. The frequency does not depend on the speed: a faster charge runs on a larger circle in the same time.
:::

::: example ex:lagm-drift (Drift in crossed fields)
Add the constant electric field $\mathbf{E} = (0, E_0, 0)$, with $\phi = -E_0y$. The equations are $x'' = cy'$ and $y'' = cE_0/B - cx'$. Let $u = E_0/B$. In the coordinate $\xi = x - ut$ they become $\xi'' = cy'$ and $y'' = -c\xi'$, the equations without the electric field. So the motion is a circle plus a drift with the velocity $u$ along $x$, at a right angle to both fields. From rest at the origin,
$$ x = u\Bigl( t - \frac{\sin ct}{c} \Bigr) , \qquad y = \frac{u}{c}(1 - \cos ct) , $$ {#eq:lagm-drift}
a [[cycloid|cycloid]] of a wheel of radius $u/c$ (@thm:pmc-cycloid). The charge does not run away along $\mathbf{E}$. @fig:lagm-magnetic shows both cases. The Go tests find the frequency $c$ and the drift $u$ to $10^{-9}$.
:::

::: figure fig:lagm-magnetic {fig=c8-lagm-magnetic width=1.0}
A charge with $eB/m = 1$; the magnetic field points out of the page. (a) Three starts at the origin with the speeds $0.5$, $1$ and $1.5$ to the right. All three circles take the time $2\pi$. (b) Crossed fields with the drift $E_0/B = 0.3$ to the right. The charge starts at rest (lower curve) and with the velocity $(0.9, 0)$ (upper curve, moved up).
:::

::: check chk:lagm-magnetic
1. A charge with $eB/m = 2$ starts with the velocity $(3, 0, 1)$. Describe its path.
2. Show that $\mathbf{A}_1 = (-By, 0, 0)$ has the same curl as the $\mathbf{A}$ of @ex:lagm-magnetic, and find $\chi$ with $\mathbf{A}_1 = \mathbf{A} + \nabla\chi$.
3. For which initial velocity does the charge of @ex:lagm-drift move on a straight line?
:::
