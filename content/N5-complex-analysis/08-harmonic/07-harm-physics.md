---
title: Physics in the plane
---

Harmonic functions describe states of balance. This section gives three models in the plane and shows how a holomorphic function describes a flow.

## Three models

The first model is steady temperature. Heat in a plate flows from hot to cold, with the flux $-k \nabla T$ for a temperature $T$. In a steady state, as much heat leaves each small disc as enters it. So the flux has [[divergence]] $0$, and $\Delta T = 0$. The edge temperatures fix $T$ inside, by @cor:harm-uniqueness.

The second model is electrostatics. In a region without charges the electric field is $E = -\nabla \varphi$ for a potential $\varphi$, and Gauss's law gives $\operatorname{div} E = 0$. So $\varphi$ is harmonic. A conductor is a set where $\varphi$ is constant.

The third model is ideal flow. A plane flow with velocity field $\mathbf{v}$ is incompressible when $\operatorname{div} \mathbf{v} = 0$, and irrotational when its curl $\partial_x v_2 - \partial_y v_1$ is $0$. On a simply connected region an irrotational field is a gradient, $\mathbf{v} = \nabla \varphi$, and then incompressibility says $\Delta \varphi = 0$.

## The complex potential

::: definition def:harm-complex-potential (Complex potential)
Let $\varphi$ be harmonic on a region $U$, and let $\psi$ be a harmonic conjugate of $\varphi$. The holomorphic function $\Phi = \varphi + i\psi$ is the **complex potential** of the flow with the velocity field $\nabla \varphi$. The function $\varphi$ is the velocity potential, and $\psi$ is the stream function.
:::

::: lean def:harm-complex-potential
:::

The velocity, as a complex number, is $v = \varphi_x + i\varphi_y$. The Cauchy-Riemann equations give $\Phi' = \varphi_x + i\psi_x = \varphi_x - i\varphi_y$. So
$$ v = \overline{\Phi'(z)} , \qquad |v| = |\Phi'(z)| . $$ {#eq:harm-velocity}
The particles of the fluid move along the level curves of $\psi$. Along a path $\gamma$ of a particle, $\frac{d}{ds} \psi(\gamma(s)) = \nabla \psi \cdot \nabla \varphi = 0$ by @sec:harm-conjugates. These level curves are the streamlines. Where $\Phi' = 0$ the fluid is at rest; these points are the stagnation points.

The simplest example is $\Phi(z) = Uz$ with $U > 0$. Its streamlines are the horizontal lines, and the flow has the constant velocity $U$ to the right. @exr:harm-source-vortex treats the flows with $\Phi = \log z$ and $\Phi = -i \log z$. They are a source at $0$ and a vortex about $0$.

## The flow around a disc

::: example ex:harm-flow-disc (A disc in a uniform stream)
Let $\Phi(z) = z + 1/z$ on $|z| > 1$. With $z = x + iy$,
$$ \psi(z) = \operatorname{Im} \Big( z + \frac{1}{z} \Big) = y - \frac{y}{x^2 + y^2} . $$
On the unit circle $\psi = 0$, so the circle is a streamline and no fluid crosses it. As $z \to \infty$, $\Phi'(z) = 1 - 1/z^2 \to 1$, and the flow tends to the uniform flow with velocity $1$. The stagnation points are $z = \pm 1$, where $\Phi' = 0$. At $z = \pm i$ the speed is $|1 - 1/i^2| = 2$, twice the speed far away.
:::

@fig:harm-flow shows the streamlines. The fluid parts at $-1$, speeds up over the top and the bottom of the disc, and joins again at $1$.

::: figure fig:harm-flow {fig=n5-harm-flow width=0.7}
The streamlines $\psi = c$ of the flow $\Phi(z) = z + 1/z$ around the unit disc, for $c = 0, \pm 0.25, \pm 0.5, \pm 1, \pm 1.5$. The streamline $\psi = 0$ consists of the real axis outside the disc and the unit circle. The stagnation points $\pm 1$ are marked. Near $\pm i$ the streamlines crowd together, where the speed is $2$.
:::

Chapter 9 maps the outside of the disc to the outside of other shapes with conformal maps. A harmonic function composed with a conformal map stays harmonic, and so this flow gives the flow around an airfoil.

## The half plane

The Dirichlet problem on the upper half plane $\mathbb{H} = \{ \operatorname{Im} z > 0 \}$ has its own kernel. For $y > 0$ put
$$ Q_y(x) = \frac{1}{\pi} \frac{y}{x^2 + y^2} = \frac{1}{\pi} \operatorname{Im} \frac{1}{x - iy} . $$ {#eq:harm-half-kernel}
@fig:harm-half-plane shows it.

::: figure fig:harm-half-plane {fig=n5-harm-half-plane width=0.6}
The Poisson kernel $Q_y(x) = \frac{1}{\pi} \frac{y}{x^2 + y^2}$ of the upper half plane for $-3 \le x \le 3$ and the heights $y = 0.25$, $0.5$ and $1$. The peaks are $1/(\pi y) \approx 1.27$, $0.64$ and $0.32$. Each curve has the integral $1$ over $\mathbb{R}$.
:::

::: proposition prop:harm-half-plane (Dirichlet problem in the half plane) {lean="none: the Poisson integral of the half plane is not in Mathlib; the proof is long"}
Let $g$ be continuous and bounded on $\mathbb{R}$. Then
$$ u(x + iy) = \int_{-\infty}^{\infty} Q_y(x - t) \, g(t) \, dt = \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{y \, g(t)}{(x - t)^2 + y^2} \, dt $$
is harmonic on $\mathbb{H}$, $|u| \le \sup |g|$, and $u(z) \to g(x_0)$ as $z \to x_0 \in \mathbb{R}$ from $\mathbb{H}$.
:::

::: proof
The kernel is positive, and $\int_{-\infty}^{\infty} Q_y(s) \, ds = \frac{1}{\pi} \big[ \arctan(s/y) \big]_{-\infty}^{\infty} = 1$. So the integral converges and $|u| \le \sup |g|$. For $\delta > 0$ the mass of $Q_y$ outside $[-\delta, \delta]$ is $1 - \frac{2}{\pi} \arctan(\delta/y)$, which tends to $0$ as $y \to 0$. With these two facts the proof of @thm:harm-dirichlet-disc gives the boundary values. For $z = x + iy$ we have $Q_y(x - t) = \frac{1}{\pi} \operatorname{Im} \frac{1}{t - z}$. So the integral over $[-n, n]$ is the imaginary part of a holomorphic function of $z$ (@prop:cif-integral-holomorphic), and it is harmonic. The tails tend to $0$ locally uniformly on $\mathbb{H}$, and a locally uniform limit of harmonic functions is harmonic (@thm:harm-mean-value-converse).
:::

The solution is not unique: $u + cy$ has the same boundary values for each $c$. But it is the only bounded solution (@exr:harm-unbounded). In probability, $Q_y$ is the density of the Cauchy distribution with the scale $y$.

::: check chk:harm-physics
1. Find the stagnation points and the speed at $z = 2$ for the flow $\Phi(z) = z + 1/z$.
2. Which flow has the complex potential $\Phi(z) = z^2$ on the first quadrant? Describe its streamlines.
3. Use @prop:harm-half-plane to find the bounded harmonic function on $\mathbb{H}$ with boundary values $1$ on $(0, \infty)$ and $0$ on $(-\infty, 0)$. The data has a jump at $0$, but the formula still works away from $0$.
:::
