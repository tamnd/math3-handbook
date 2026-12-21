---
title: Gradient and Hamiltonian systems
---

For most systems a Lyapunov function is hard to find. Two large classes of systems come with one. In a gradient system the field points down the slope of a function $V$, so $V$ decreases along every solution. In a Hamiltonian system the field runs along the level sets of a function $H$, so $H$ stays constant. The pendulum belongs to the second class, and friction moves it towards the first.

## Gradient systems

::: definition def:lyap-gradient-system (Gradient system)
Let $V \colon W \to \mathbb{R}$ be of class $C^2$ on an open set $W \subseteq \mathbb{R}^n$. The system
$$ \mathbf{x}' = -\nabla V(\mathbf{x}) $$ {#eq:lyap-gradient}
is the **gradient system** of $V$.
:::

::: lean def:lyap-gradient-system
:::

The field $-\nabla V$ is of class $C^1$, so solutions exist and are unique. The equilibria are the critical points of $V$, where the [[gradient|gradient]] vanishes. By @eq:lyap-vdot,
$$ \dot V = \nabla V \cdot (-\nabla V) = -\lVert \nabla V \rVert^2 , $$ {#eq:lyap-gradient-vdot}
and this is negative at every point that is not an equilibrium. At a regular point the field is orthogonal to the level set of $V$ through the point, and it points to lower values.

::: proposition prop:lyap-gradient (Properties of a gradient system)
Let $\mathbf{x}' = -\nabla V(\mathbf{x})$ be a gradient system on $W$.

1. Along each solution that is not an equilibrium, $V$ is strictly decreasing. In particular, the system has no periodic solution other than the equilibria.
2. If $\mathbf{p}$ is a strict local minimum of $V$ and no other critical point of $V$ lies near $\mathbf{p}$, then $\mathbf{p}$ is asymptotically stable.
3. If a solution stays in a compact subset of $W$ for all $t \ge 0$, then each of its limit points is an equilibrium.
:::

::: proof
1. A solution through a point with $\nabla V \ne \mathbf{0}$ never reaches an equilibrium, by uniqueness. So @eq:lyap-gradient-vdot is negative at every time, and $V(\mathbf{x}(t))$ is strictly decreasing. A periodic solution with the period $T > 0$ would have $V(\mathbf{x}(T)) = V(\mathbf{x}(0))$.

2. Choose a ball $B_r$ about $\mathbf{p}$ in $W$ on which $V(\mathbf{x}) > V(\mathbf{p})$ for $\mathbf{x} \ne \mathbf{p}$ and $\nabla V(\mathbf{x}) \ne \mathbf{0}$ for $\mathbf{x} \ne \mathbf{p}$. Then $V - V(\mathbf{p})$ is a strict Lyapunov function at $\mathbf{p}$ on $B_r$, by @eq:lyap-gradient-vdot. Apply @thm:lyap-asymptotic.

3. Let $\mathbf{x}(t)$ stay in the compact set $K$. As in the proof of @thm:lyap-lasalle, $V(\mathbf{x}(t))$ decreases to a limit $L$, $V = L$ on $\omega(\boldsymbol{\xi})$, and $\dot V = 0$ at each point of $\omega(\boldsymbol{\xi})$, since $\omega(\boldsymbol{\xi})$ is invariant (@lem:lyap-limit-set). By @eq:lyap-gradient-vdot, $\nabla V = \mathbf{0}$ there.
:::

::: lean prop:lyap-gradient
:::

The linearization at an equilibrium $\mathbf{p}$ is $A = -D^2 V(\mathbf{p})$, minus the [[hessian-matrix|Hessian]] of $V$. It is symmetric (@prop:hessian-symmetric), so its eigenvalues are real. Thus a gradient system has no spirals and no centers near an equilibrium where the Hessian is invertible. When the Hessian is positive definite, $\mathbf{p}$ is a strict local minimum (@thm:second-derivative-test-rn), and all eigenvalues of $A$ are negative.

::: example ex:lyap-gradient-two-wells (Two wells)
Take $V = x_1^4 - 2 x_1^2 + x_2^2$ on $\mathbb{R}^2$. The gradient system is
$$ x_1' = 4 x_1 - 4 x_1^3 , \qquad x_2' = -2 x_2 . $$
The critical points are $\mathbf{0}$ and $(\pm 1, 0)$. At $(\pm 1, 0)$ the Hessian is $\operatorname{diag}(8, 2)$, so these points are strict minima with $V = -1$, and they are asymptotically stable. At $\mathbf{0}$ the Hessian is $\operatorname{diag}(-4, 2)$, and the linearization $\operatorname{diag}(4, -2)$ is a saddle.

Here the two equations are not coupled, and we can find the basins exactly. The phase line of $x_1' = 4 x_1 (1 - x_1^2)$ (@thm:foe-phase-line) shows that $x_1(t) \to 1$ when $x_1(0) > 0$ and $x_1(t) \to -1$ when $x_1(0) < 0$. Also $x_2(t) = x_2(0) e^{-2t} \to 0$. So the basin of $(1, 0)$ is the half plane $x_1 > 0$, and the basin of $(-1, 0)$ is the half plane $x_1 < 0$. The solutions on the $x_2$ axis tend to the saddle. @fig:lyap-gradient shows the orbits.
:::

::: figure fig:lyap-gradient {fig=n4-lyap-gradient width=1.0}
The gradient system of $V = x_1^4 - 2 x_1^2 + x_2^2$. The level curves of $V$ are drawn for $V = -0.75, -0.4, 0, 0.6, 1.6$, and the curve $V = 0$ is a figure eight through the saddle at $\mathbf{0}$. The orbits (accent) cross the level curves at right angles and run down to the minimum on their side. The $x_2$ axis separates the two basins.
:::

## Hamiltonian systems

Let $n = 2m$, and write $\mathbf{x} = (\mathbf{u}, \mathbf{v})$ with $\mathbf{u}, \mathbf{v} \in \mathbb{R}^m$. In mechanics $\mathbf{u}$ holds the positions and $\mathbf{v}$ the momenta. Let
$$ J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix} , $$
with the $m \times m$ blocks $0$ and $I$. Then $J^{\mathsf T} = -J$.

::: definition def:lyap-hamiltonian (Hamiltonian system)
Let $H \colon W \to \mathbb{R}$ be of class $C^2$ on an open set $W \subseteq \mathbb{R}^{2m}$. The system
$$ \mathbf{x}' = J \nabla H(\mathbf{x}) , \qquad \text{that is,} \qquad \mathbf{u}' = \frac{\partial H}{\partial \mathbf{v}} , \quad \mathbf{v}' = -\frac{\partial H}{\partial \mathbf{u}} , $$ {#eq:lyap-hamiltonian}
is the **Hamiltonian system** of $H$. The function $H$ is its Hamiltonian.
:::

::: lean def:lyap-hamiltonian
:::

The pendulum $x_1' = x_2$, $x_2' = -\sin x_1$ is the Hamiltonian system of the energy $H = \frac12 x_2^2 + 1 - \cos x_1$, with $m = 1$. In the plane, $J \nabla H$ is the gradient turned by a right angle, so the field is tangent to the level curves of $H$.

::: proposition prop:lyap-hamiltonian (Properties of a Hamiltonian system)
Let $\mathbf{x}' = J \nabla H(\mathbf{x})$ be a Hamiltonian system on $W$.

1. $H$ is a [[first-integral|first integral]]: it is constant along every solution.
2. If $\mathbf{p}$ is a strict local minimum or a strict local maximum of $H$, then $\mathbf{p}$ is an equilibrium, and it is stable but not asymptotically stable.
:::

::: proof
1. By @eq:lyap-vdot, $\dot H = \nabla H \cdot J \nabla H = \nabla H^{\mathsf T} J \nabla H$. This number equals its transpose $\nabla H^{\mathsf T} J^{\mathsf T} \nabla H = -\dot H$, so $\dot H = 0$.

2. At a local extremum $\nabla H(\mathbf{p}) = \mathbf{0}$, so $\mathbf{p}$ is an equilibrium. Let $\mathbf{p}$ be a strict local minimum. On a ball $B_r$ about $\mathbf{p}$ the function $H - H(\mathbf{p})$ is positive except at $\mathbf{p}$, and its derivative along solutions is $0$. So it is a Lyapunov function, and $\mathbf{p}$ is stable by @thm:lyap-stability. For a strict maximum use $H(\mathbf{p}) - H$, which is also constant along solutions.

Suppose $\mathbf{p}$ were asymptotically stable, with every solution from $B_\eta$ tending to $\mathbf{p}$. For $\boldsymbol{\xi} \in B_\eta$, $H(\boldsymbol{\xi}) = H(\varphi_t(\boldsymbol{\xi})) \to H(\mathbf{p})$, so $H(\boldsymbol{\xi}) = H(\mathbf{p})$. For $\boldsymbol{\xi} \ne \mathbf{p}$ close to $\mathbf{p}$ this contradicts the strict extremum.
:::

::: lean prop:lyap-hamiltonian
:::

The proposition says more than the linearization. At an equilibrium the linearization is $A = J \, D^2 H(\mathbf{p})$. For $m = 1$ its trace is $0$, so its eigenvalues are $\pm \lambda$ with $\lambda$ real or purely imaginary. When the Hessian is definite they are purely imaginary, and the linearization does not decide (Section 10.1). The divergence of $J \nabla H$ is also $0$, so by @thm:dep-liouville every time-$t$ map has a derivative with the determinant $1$: the flow preserves area.

::: example ex:lyap-double-well (A particle in a double well)
Take $H = \frac12 x_2^2 + \frac14 x_1^4 - \frac12 x_1^2$. The Hamiltonian system is
$$ x_1' = x_2 , \qquad x_2' = x_1 - x_1^3 . $$
It describes a particle in the potential $\frac14 x_1^4 - \frac12 x_1^2$, which has two wells at $x_1 = \pm 1$. The equilibria are $\mathbf{0}$ and $(\pm 1, 0)$. At $(\pm 1, 0)$ the Hessian of $H$ is $\operatorname{diag}(2, 1)$, so these points are strict minima with $H = -\frac14$. By @prop:lyap-hamiltonian they are stable and not asymptotically stable. Their linearizations have the eigenvalues $\pm i\sqrt2$.

At $\mathbf{0}$ the linearization is $x_1' = x_2$, $x_2' = x_1$, with the eigenvalues $\pm 1$, so $\mathbf{0}$ is unstable. Each orbit lies in a level set of $H$. For $-\frac14 < c < 0$ the level set $H = c$ consists of two closed curves, one in each well, and for $c > 0$ it is one closed curve around both wells. The field does not vanish on these curves, so each of them is a periodic orbit. @fig:lyap-hamiltonian shows them. Compare @fig:lyap-gradient: the gradient system of the same kind of function has its orbits across the level curves, and the Hamiltonian system has them along the curves.
:::

::: figure fig:lyap-hamiltonian {fig=n4-lyap-hamiltonian width=1.0}
The Hamiltonian system of $H = \frac12 x_2^2 + \frac14 x_1^4 - \frac12 x_1^2$. The orbits are the level curves $H = -0.2$ and $-0.1$ inside the two wells and $H = 0.15$ and $0.6$ around both. They run clockwise. The figure eight $H = 0$ (accent) consists of the saddle at $\mathbf{0}$ and two orbits that tend to it as $t \to \infty$ and as $t \to -\infty$.
:::

Friction turns a Hamiltonian system into a system with a decreasing $H$. For the damped pendulum of @ex:lyap-damped-pendulum, $\dot H = -b x_2^2$, and the stable equilibrium becomes asymptotically stable.

::: pitfall pit:lyap-euler-energy (A numerical method can change the stability)
A computed orbit of a Hamiltonian system need not keep $H$ constant. For $x_1' = x_2$, $x_2' = -x_1$, one step of Euler's method with the step $h$ maps $(x_1, x_2)$ to $(x_1 + h x_2, x_2 - h x_1)$. A short computation gives $(x_1 + h x_2)^2 + (x_2 - h x_1)^2 = (1 + h^2)(x_1^2 + x_2^2)$. So the computed points spiral outwards, and the stable center looks unstable. The classical Runge-Kutta method (@alg:foe-rk4) changes $H$ much less, but it does not keep it exactly either. Check the value of $H$ along a computed orbit before you trust a picture of it.
:::

::: check chk:lyap-gradient-hamiltonian
1. Is $x_1' = -2 x_1$, $x_2' = -4 x_2$ a gradient system? Is $x_1' = x_2$, $x_2' = -x_1$ one?
2. Find a Hamiltonian $H$ for $x_1' = x_2$, $x_2' = -x_1 + x_1^2$. Which equilibria are stable?
3. Can the linearization of a gradient system at an equilibrium have the eigenvalues $\pm i$?
:::
