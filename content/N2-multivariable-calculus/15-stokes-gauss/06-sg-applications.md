---
title: Gauss's law and conservation laws
---

The theorem of Gauss turns a statement about each closed surface into a statement about each point. Physics uses it in both directions. In this section we derive three laws in this way: the law of Gauss for the electric field, the continuity equation for a fluid, and the heat equation.

We need one lemma, which says that a continuous function is determined by its integrals over small boxes.

::: lemma lem:sg-zero-integral (A function with zero integrals)
Let $g$ be continuous on an open set $U \subseteq \mathbb{R}^3$, and suppose that $\iiint_Q g \, dV = 0$ for each box $Q$ in $U$. Then $g = 0$ on $U$.
:::

::: proof
Suppose that $g(\mathbf{p}) > 0$ for a point $\mathbf{p}$ of $U$. By continuity there is a small cube $Q$ in $U$ around $\mathbf{p}$ on which $g > g(\mathbf{p})/2$. Then $\iiint_Q g \, dV \ge \frac{1}{2} g(\mathbf{p}) \operatorname{vol}(Q) > 0$, which is a contradiction. If $g(\mathbf{p}) < 0$, apply the same argument to $-g$.
:::

::: lean lem:sg-zero-integral
:::

## Gauss's law

We use units in which a point charge $q$ at the point $\mathbf{p}$ produces the electric field
$$ \mathbf{E}(\mathbf{x}) = q \, \frac{\mathbf{x} - \mathbf{p}}{\lVert \mathbf{x} - \mathbf{p} \rVert^3} , \quad \mathbf{x} \ne \mathbf{p} . $$
This is Coulomb's law. In SI units there is an extra constant factor. The field of several charges is the sum of their fields. @fig:sg-gauss-law shows a closed surface with one charge inside it and one charge outside.

::: figure fig:sg-gauss-law {fig=n2-gauss-law width=0.75}
A section through a closed surface $\partial W$, with a charge $q_1$ inside and a charge $q_2$ outside, and the field lines of each charge. Each field line of $q_1$ crosses $\partial W$ outward. Each field line of $q_2$ that meets $\partial W$ enters $W$ and leaves it again. The dashed circle is a small sphere around $q_1$, used in the proof of @prop:sg-gauss-law.
:::

::: proposition prop:sg-gauss-law (Gauss's law) {lean="none: the proof needs Gauss's theorem in general, which this library has not stated yet"}
Let $W$ be a solid as in @thm:gauss-general, let $\mathbf{p}_1, \dots, \mathbf{p}_k$ be points that are not on $\partial W$, with the charges $q_1, \dots, q_k$, and let $\mathbf{E}$ be their field. Then
$$ \iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi \sum_{\mathbf{p}_i \in W} q_i . $$ {#eq:sg-gauss-law}
:::

::: proof
Both sides are sums over the charges, so it is enough to prove the formula for one charge $q$ at a point $\mathbf{p}$. By @ex:sg-radial, moved to the point $\mathbf{p}$, the field has the divergence 0 at each point $\mathbf{x} \ne \mathbf{p}$.

If $\mathbf{p}$ is not in $W$, the field is of class $C^1$ on an open set that contains $W$, and @thm:gauss-general gives the flux 0. If $\mathbf{p}$ is in $W$, it lies inside $W$, since it is not on $\partial W$. Choose $\varepsilon > 0$ so small that the closed ball $B$ of radius $\varepsilon$ around $\mathbf{p}$ lies inside $W$. Let $W'$ be $W$ without the inside of $B$. Its boundary is $\partial W$ together with the sphere $\partial B$, and on $\partial B$ the outward normal of $W'$ points towards $\mathbf{p}$. The field is of class $C^1$ near $W'$, so the flux out of $W'$ is 0:
$$ \iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS - \iint_{\partial B} \mathbf{E} \cdot \frac{\mathbf{x} - \mathbf{p}}{\varepsilon} \, dS = 0 . $$
The second integral is the flux out of a sphere around the charge, which is $4\pi q$ by @ex:surf-inverse-square.
:::

This statement is **Gauss's law**. The flux depends only on the charges inside, and not on the shape of the surface or the positions of the charges. A charge outside contributes nothing, because each field line that enters the solid also leaves it.

Let the charge be spread with a continuous density $\rho$, in charge per unit volume. Gauss's law then reads $\iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi \iiint_W \rho \, dV$. If $\mathbf{E}$ is of class $C^1$, Gauss's theorem turns the left side into $\iiint_W \operatorname{div} \mathbf{E} \, dV$. This holds for each box $W$, so @lem:sg-zero-integral gives
$$ \operatorname{div} \mathbf{E} = 4\pi \rho . $$ {#eq:sg-gauss-law-local}
This is the form of the law at a point, the first of the equations of Maxwell. The same holds for gravity, with the mass density in place of $\rho$ and with a minus sign, because masses attract.

## The continuity equation

Let a fluid have the density $\rho(\mathbf{x}, t)$ and the velocity field $\mathbf{u}(\mathbf{x}, t)$ at the point $\mathbf{x}$ and the time $t$. The vector $\rho \mathbf{u}$ is the [mass flux]{.idx}: by @sec:surf-flux, the mass that crosses a small surface in unit time is $\rho \mathbf{u} \cdot \mathbf{n} \, dS$. @fig:sg-continuity-equation shows the balance for a small box.

::: figure fig:sg-continuity-equation {fig=n2-continuity-equation width=0.7}
The balance of mass for a small box with the sides $\Delta x$, $\Delta y$ and $\Delta z$, seen from above. The fluid enters through the left face with the mass flux $\rho u_1$ at $x$, and leaves through the right face with the mass flux $\rho u_1$ at $x + \Delta x$. The difference, times the area of the face, is close to $\partial(\rho u_1)/\partial x \, \Delta x \, \Delta y \, \Delta z$. The other two pairs of faces give the other two terms of the divergence.
:::

Fix a box $Q$. The mass of the fluid in $Q$ at the time $t$ is $M(t) = \iiint_Q \rho \, dV$. Mass is neither created nor destroyed, so $M$ decreases at the rate at which mass leaves through $\partial Q$:
$$ M'(t) = -\iint_{\partial Q} \rho \mathbf{u} \cdot \mathbf{n} \, dS = -\iiint_Q \operatorname{div}(\rho \mathbf{u}) \, dV , $$
by @thm:gauss-box. Let $\rho$ and $\mathbf{u}$ be of class $C^2$. Then we can differentiate under the integral sign: $M'(t) = \iiint_Q \partial \rho / \partial t \, dV$, by the proof of @lem:tech-differentiate-under, which works for a triple integral without change. So $\iiint_Q \big( \partial \rho / \partial t + \operatorname{div}(\rho \mathbf{u}) \big) dV = 0$ for each box $Q$, and @lem:sg-zero-integral gives the **continuity equation**
$$ \frac{\partial \rho}{\partial t} + \operatorname{div}(\rho \mathbf{u}) = 0 . $$ {#eq:sg-continuity}
If the fluid cannot be compressed, as water nearly cannot, then $\rho$ is constant, and the equation says $\operatorname{div} \mathbf{u} = 0$. The velocity field of such a fluid is divergence free, and the flux of $\mathbf{u}$ through each closed surface is 0: as much water enters each region as leaves it.

The same argument applies to each quantity that is conserved: mass, electric charge, energy. If $c$ is its density and $\mathbf{J}$ is its flux, then $\partial c / \partial t + \operatorname{div} \mathbf{J} = 0$. Such an equation is a [conservation law]{.idx}.

## The heat equation

Let $T(\mathbf{x}, t)$ be the temperature in a solid body. The heat energy per unit volume is $\kappa T$, where the constant $\kappa > 0$ is the heat capacity of the material per unit volume. Heat flows from hot to cold, and the law of Fourier says that its flux is $\mathbf{J} = -k \nabla T$, with a constant $k > 0$, the conductivity. The conservation law $\kappa \, \partial T / \partial t + \operatorname{div} \mathbf{J} = 0$ becomes
$$ \kappa \frac{\partial T}{\partial t} = k \operatorname{div} \nabla T = k \, \Delta T , $$ {#eq:sg-heat}
since $\operatorname{div} \nabla T = T_{xx} + T_{yy} + T_{zz}$ is the Laplacian of @def:harmonic. This is the **heat equation**. A temperature that does not change in time has $\Delta T = 0$: it is a harmonic function. Ostrogradsky found his form of Gauss's theorem while he worked on this equation, as the notes of this chapter tell.

::: check chk:sg-applications
1. A charge $q$ sits at the centre of the cube $[-1, 1]^3$. Use symmetry and Gauss's law to find the flux of its field through one face of the cube.
2. A fluid has the velocity $\mathbf{u} = (x, y, -2z)$. Is the flow compatible with a constant density?
:::
