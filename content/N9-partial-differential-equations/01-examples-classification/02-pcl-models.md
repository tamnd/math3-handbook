---
title: The model equations
---

Four equations stand at the center of this volume. Each comes from the same two steps: a balance law, and a law for the flux.

## The balance law

A quantity is spread through an open set $U \subseteq \mathbb{R}^3$ with the density $u(x, t)$, an amount per unit volume. The flux $\mathbf{F}(x, t)$ is a vector field: per unit of time, the amount $\mathbf{F} \cdot \nu$ goes through a unit of area with the unit normal $\nu$. A source makes the amount $f(x, t)$ per unit of volume and time. The balance law says that in each closed box $Q \subseteq U$ the amount changes only by the flow through $\partial Q$ and by the source:
$$ \frac{d}{dt} \int_Q u \, dx = - \int_{\partial Q} \mathbf{F} \cdot \nu \, dS + \int_Q f \, dx . $$ {#eq:pcl-balance}
Here $\nu$ is the outward normal, so $\mathbf{F} \cdot \nu > 0$ means a loss. @fig:pcl-balance shows the terms.

::: figure fig:pcl-balance {fig=n9-pcl-balance width=0.7}
The balance in a box from $x$ to $x + h$, for a flux $F$ in the direction of the $x$-axis. The amount $F(x)$ goes in on the left, $F(x + h)$ goes out on the right, and the source adds $f$.
:::

::: proposition prop:pcl-balance (The differential form of a balance law)
Let $J$ be an open interval. Let $u$ and $u_t$ be continuous on $U \times J$, let $f$ be continuous, and let $\mathbf{F}(\cdot, t)$ be of class $C^1$ on $U$ with $\operatorname{div} \mathbf{F}$ continuous on $U \times J$. Then @eq:pcl-balance holds for all closed boxes $Q \subseteq U$ and all $t \in J$ if and only if
$$ u_t + \operatorname{div} \mathbf{F} = f \qquad \text{on } U \times J . $$ {#eq:pcl-balance-pde}
:::

::: proof
Fix a box $Q$ and $t \in J$. On $Q \times [t - \eta, t + \eta] \subseteq U \times J$ the function $u_t$ is continuous on a compact set, so it is bounded and uniformly continuous. By the mean value theorem the difference quotients of $u$ in $t$ tend to $u_t$ uniformly on $Q$. So $\frac{d}{dt} \int_Q u \, dx = \int_Q u_t \, dx$. By @thm:gauss-general, $\int_{\partial Q} \mathbf{F} \cdot \nu \, dS = \int_Q \operatorname{div} \mathbf{F} \, dx$. So @eq:pcl-balance is the statement $\int_Q (u_t + \operatorname{div} \mathbf{F} - f) \, dx = 0$. If @eq:pcl-balance-pde holds, this is true. Conversely, the integrand is continuous and its integral is $0$ over each box, so it is $0$ by @lem:sg-zero-integral.
:::

Both facts from N2 hold in each dimension $n$, and Chapter 3 states the divergence theorem in $\mathbb{R}^n$. For $n = 1$ a box is an interval, and the proposition uses only $\int_a^b F_x \, dx = F(b) - F(a)$. With $f = 0$ the equation @eq:pcl-balance-pde is the [[continuity-equation]]. It has two unknowns, $u$ and $\mathbf{F}$. A second law must give the flux.

## Four laws for the flux

Transport comes first. A fluid carries the quantity with the constant velocity $b \in \mathbb{R}^n$. Then $\mathbf{F} = u b$, and
$$ u_t + b \cdot \nabla u = 0 . $$ {#eq:pcl-transport}
For $g \in C^1(\mathbb{R}^n)$ the function $u(x, t) = g(x - bt)$ solves it, by the chain rule. The shape moves with the velocity $b$ and does not change.

For heat, let $T(x, t)$ be a temperature. The heat per unit volume is $\kappa T$, with a constant $\kappa > 0$ of the material. Fourier's law says that heat flows from hot to cold in proportion to the slope of the temperature: $\mathbf{F} = -\lambda \nabla T$, with $\lambda > 0$ constant [@fourier1822]. Since $\operatorname{div} \nabla T = \Delta T$, the balance law gives $\kappa T_t = \lambda \Delta T$. With $k = \lambda/\kappa$ and $u = T$ this is the [[heat-equation]]
$$ u_t = k \, \Delta u . $$ {#eq:pcl-heat}

Waves need two derivatives in time. A string has the mass $\rho$ per unit length and the tension $\tau$, both constant, and $u(x, t)$ is its small displacement. The quantity in the balance is the momentum, with the density $\rho u_t$. The part of the string to the right of $x$ pulls the part to the left with the vertical force $\tau u_x(x, t)$, as long as the slope is small. So the flux of momentum to the right is $-\tau u_x$, and the balance law gives $\rho u_{tt} = \tau u_{xx}$. With $c = \sqrt{\tau/\rho}$ this is $u_{tt} = c^2 u_{xx}$. A membrane has the flux $-\tau \nabla u$, and in $n$ variables the wave equation is
$$ u_{tt} = c^2 \Delta u . $$ {#eq:pcl-wave}

The last equation describes equilibrium. A temperature that does not change with time satisfies the Laplace equation
$$ \Delta u = 0 , $$ {#eq:pcl-laplace}
and its solutions are the [[harmonic-function|harmonic functions]]. With a source $f$ that does not change with time the equation is $-\Delta u = f$, the Poisson equation, for $k = 1$.

These words from physics suggest the equations. No proof in this volume uses them.

::: example ex:pcl-models-check (Solutions of the model equations)
In the plane, $x^2 - y^2$ and $e^x \cos y$ are harmonic: the second derivatives are $2$ and $-2$, and $e^x \cos y$ and $-e^x \cos y$. For each $a \in \mathbb{R}$ the function $e^{-k a^2 t} \sin ax$ solves $u_t = k u_{xx}$, since both sides are $-k a^2 u$. The function $\sin(ax) \cos(act)$ solves $u_{tt} = c^2 u_{xx}$, since both sides are $-a^2 c^2 u$. So a sine goes to $0$ in the heat equation, and faster for larger $a$. In the wave equation it oscillates for all time.
:::

## A map of equations

Three more names occur often. Burgers' equation $u_t + u u_x = 0$ is a transport equation whose velocity is the unknown itself, and Chapter 10 shows that its solutions can break. The plate equation $u_{tt} + \Delta^2 u = 0$ has order $4$ and describes a stiff plate; $\Delta^2 u = \Delta(\Delta u)$. The Schrödinger equation $i u_t + \Delta u = 0$ has complex solutions, with $|u|^2$ the density of a probability.

::: figure fig:pcl-map {fig=n9-pcl-map width=0.95}
A map of the equations of this section. The columns give the type of the equation, from Section 1.3, and the rows give its order. The transport and Burgers equations have order $1$. The plate and Schrödinger equations are outside the three types.
:::

::: check chk:pcl-models
1. A river carries a salt with the velocity $b$, and the salt also spreads with the flux $-k \nabla u$. Which equation does the density $u$ satisfy?
2. For which numbers $a$ and $b$ does $e^{at} \sin bx$ solve $u_t = 3 u_{xx}$?
3. In the balance law, why does the term with $\mathbf{F} \cdot \nu$ have a minus sign?
:::
