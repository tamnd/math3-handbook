---
title: Conserved quantities
---

The transport equation carries values: the number $u$ stays the same on the path of a particle. A density behaves differently. If the particles crowd together, the density goes up, although no particle is added. The quantity that stays constant is the total mass.

Let $\rho(x, t)$ be the density of a substance that moves with the velocity $b(x)$. The balance law of N2 gives the [[continuity-equation]]
$$ \rho_t + \operatorname{div}(\rho b) = 0 . $$ {#eq:pfo-continuity}
By the product rule it is $\rho_t + b \cdot \nabla \rho = -(\operatorname{div} b) \rho$. So it is a transport equation with a source, and the two equations agree if and only if $(\operatorname{div} b) \rho = 0$. Along the path of a particle, $z(t) = \rho(\varphi_t(\xi), t)$ satisfies
$$ z' = -(\operatorname{div} b)(\varphi_t(\xi)) \, z . $$ {#eq:pfo-density-ode}
A flow that spreads makes the density smaller.

[[liouville-formula|Liouville's formula]] gives the solution a geometric form. Let $J_t(\xi) = \det D\varphi_t(\xi)$ be the Jacobian determinant of the flow. It tells how much a small volume at $\xi$ has grown at the time $t$, and
$$ J_t(\xi) = \exp \int_0^t (\operatorname{div} b)(\varphi_s(\xi)) \, ds > 0 . $$ {#eq:pfo-jacobian}

::: proposition prop:pfo-continuity (The density carried by a flow) {lean="none: needs the Liouville formula for the Jacobian of a flow, which Mathlib does not have"}
Let $b \colon \mathbb{R}^n \to \mathbb{R}^n$ be of class $C^2$, let every maximal solution of $x' = b(x)$ exist for all time, and let $\rho_0 \in C^1(\mathbb{R}^n)$. Then @eq:pfo-continuity has exactly one solution $\rho$ of class $C^1$ on $\mathbb{R}^n \times [0, \infty)$ with $\rho(x, 0) = \rho_0(x)$, namely
$$ \rho(x, t) = \rho_0\big( \varphi_{-t}(x) \big) \, J_{-t}(x) , \qquad J_{-t}(x) = \det D\varphi_{-t}(x) . $$ {#eq:pfo-density}
If $A \subseteq \mathbb{R}^n$ is measurable and $\rho_0$ is integrable on $A$, then
$$ \int_{\varphi_t(A)} \rho(x, t) \, dx = \int_A \rho_0(\xi) \, d\xi \qquad (t \ge 0) . $$ {#eq:pfo-mass}
:::

::: proof
Uniqueness. Let $\rho$ be a solution. By @eq:pfo-density-ode and @eq:pfo-jacobian
$$ \rho(\varphi_t(\xi), t) = \rho_0(\xi) \exp \Big( -\int_0^t (\operatorname{div} b)(\varphi_s(\xi)) \, ds \Big) = \frac{\rho_0(\xi)}{J_t(\xi)} . $$ {#eq:pfo-density-along}
Since $\varphi_{-t} \circ \varphi_t$ is the identity, the chain rule gives $J_{-t}(\varphi_t(\xi)) J_t(\xi) = 1$. With $x = \varphi_t(\xi)$ this is @eq:pfo-density.

Existence. By @cor:dep-ck with $k = 2$ the map $(t, \xi) \mapsto \varphi_t(\xi)$ is of class $C^2$. So $J_{-t}(x)$, a polynomial in first derivatives, is of class $C^1$ in $(x, t)$, and the function @eq:pfo-density is of class $C^1$. It has the value $\rho_0$ at $t = 0$ and satisfies @eq:pfo-density-along. Differentiate @eq:pfo-density-along in $t$: at the point $(\varphi_t(\xi), t)$ we get $\rho_t + b \cdot \nabla \rho = -(\operatorname{div} b) \rho$. Every point with $t \ge 0$ has this form.

Mass. The map $\varphi_t$ is a $C^1$ diffeomorphism of $\mathbb{R}^n$ with $J_t > 0$. By @thm:cvar-change-of-variables and @eq:pfo-density-along,
$$ \int_{\varphi_t(A)} \rho(x, t) \, dx = \int_A \rho(\varphi_t(\xi), t) \, J_t(\xi) \, d\xi = \int_A \rho_0(\xi) \, d\xi . $$
:::

Why is $b$ of class $C^2$ here, and only $C^1$ in @thm:pfo-transport? The solution contains a derivative of the flow. If $b$ is only of class $C^1$, then $J_t$ is continuous but may have no derivative in $x$, and then $\rho$ need not be of class $C^1$. The formula @eq:pfo-mass still holds for the $\rho$ of @eq:pfo-density.

The set $A$ moves with the particles. So @eq:pfo-mass says that the mass of a cloud does not change while its shape does.

::: example ex:pfo-compress (A flow that compresses)
Let $n = 1$ and $b(x) = -x$. Every particle moves toward $0$, with $\varphi_t(\xi) = e^{-t}\xi$ and $J_t = e^{-t}$. So
$$ \rho(x, t) = e^{t} \rho_0(e^{t} x) . $$
The transport equation with the same $b$ has the solution $u(x, t) = g(e^t x)$, without the factor. In @fig:pfo-density the density starts as $\rho_0(x) = e^{-x^2}$. The cloud between $-1$ and $1$ shrinks to the interval from $-e^{-t}$ to $e^{-t}$, and its mass stays $\int_{-1}^{1} e^{-x^2} dx = 1.4936$.
:::

::: figure fig:pfo-density {fig=n9-pfo-density width=0.9}
The density $\rho = e^t \rho_0(e^t x)$ of @ex:pfo-compress at $t = 0$, $0.5$ and $1$. The shaded regions are the mass of the particles that start in $[-1, 1]$. Each region has the area $1.4936$.
:::

If $\operatorname{div} b = 0$, then $J_t = 1$: the flow keeps volumes (@prop:dep-volume), and the density and the value $u$ obey the same equation. Such a flow is called incompressible. The rotation with shear of @ex:pfo-shear is one. There every integral $\int h(u(x, t)) \, dx$ over $\mathbb{R}^n$ is constant in time, when it exists (@exr:pfo-square-integral).

::: check chk:pfo-continuity
1. Let $b(x) = x$ on $\mathbb{R}^3$. Compute $J_t$, and solve @eq:pfo-continuity.
2. Let $n = 1$ and let $\rho$ be a solution with $\rho_0 > 0$. Show that $\int_{\varphi_t(\xi_1)}^{\varphi_t(\xi_2)} \rho \, dx$ is constant from @eq:pfo-continuity and the derivative of an integral with moving ends.
3. Is the field $b(x) = (x_2, -\sin x_1)$ on $\mathbb{R}^2$ incompressible?
:::
