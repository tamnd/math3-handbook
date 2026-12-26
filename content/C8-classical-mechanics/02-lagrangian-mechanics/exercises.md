---
title: Exercises
---

::: exercise exr:lagm-cart {level=1}
A cart of mass $m_0$ rolls on a horizontal rail without friction. A pendulum of length $\ell$ with a bob of mass $m$ hangs from it. Write $L$ in the position $x$ of the cart and the angle $q$, and Lagrange's equations. Which quantity is constant?
:::

::: exercise exr:lagm-torus {level=1}
Show that $(\theta_1, \theta_2) \mapsto (\mathbf{X}_1, \mathbf{X}_2)$ of @eq:lagm-pendulum-charts gives a bijection of the torus $S^1 \times S^1$ onto the configuration space of the double pendulum, smooth with a smooth inverse.
:::

::: exercise exr:lagm-parabola {level=1}
A bead of mass $m$ slides without friction on the wire $y = kx^2$ in a vertical plane, with $y$ up. Write $L$ in the coordinate $x$ and find the equation of motion.
:::

::: exercise exr:lagm-count {level=1}
Find the dimension of the configuration space and choose generalized coordinates.

1. A rod of fixed length in a plane.
2. A bead on a straight wire that turns in a horizontal plane at a given rate.
3. Three points in space joined by three rods.
:::

::: exercise exr:lagm-spherical {level=2}
For the spherical pendulum let $\kappa = \sin^2\theta\,\varphi'$, a constant by @eq:lagm-spherical, and let $\kappa \ne 0$. Show that $\theta'' = -V'(\theta)$ with $V(\theta) = \frac{\kappa^2}{2\sin^2\theta} - \frac{g}{\ell}\cos\theta$. Find the rate $\varphi'$ of the motion with a constant angle $\theta_0$. Why does this motion need $\theta_0 < \pi/2$?
:::

::: exercise exr:lagm-atwood {level=2}
Two masses $m_1$ and $m_2$ hang on the two ends of a string over a light pulley without friction. Find the acceleration from Lagrange's equation. Then use @prop:lagm-constraint-force to find the tension of the string.
:::

::: exercise exr:lagm-gauge {level=2}
Prove @prop:lagm-gauge.
:::

::: exercise exr:lagm-hoop {level=2}
Prove @prop:lagm-hoop. Use @thm:phpl-energy for the unstable equilibria and @thm:lyap-stability for the stable ones. Treat $\Omega^2 = g/R$ with care.
:::

::: exercise exr:lagm-lorentz {level=2}
Prove that @eq:lagm-charge-l has the Lagrange equations $m\mathbf{x}'' = e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$.
:::

::: exercise exr:lagm-leave-sphere {level=2}
A point starts near rest at the top of a smooth ball of radius $\ell$ and slides down. The ball can push but not pull. Use @eq:lagm-tension to find the angle from the top at which the point leaves the ball.
:::

::: exercise exr:lagm-coordinate-free {level=3}
Prove @thm:lagm-coordinate-free. Start with $\partial\tilde{v}^j/\partial v^i$ and $\frac{d}{dt}(\partial\tilde{q}^j/\partial q^i)$ for $\tilde{q} = \tau(q)$, $\tilde{v} = D\tau(q)v$.
:::

::: exercise exr:lagm-rolling-disk {level=3}
An upright disk of radius $r$ rolls on a plane without slipping. Its position is $(x, y, \varphi, \psi)$ in $M = \mathbb{R}^2 \times S^1 \times S^1$, with the point of contact $(x, y)$, the direction $\varphi$ of the rolling and the angle $\psi$ of the roll. So $x' = r\psi'\cos\varphi$ and $y' = r\psi'\sin\varphi$.

1. Write the allowed velocities as a distribution $\mathcal{D}$ of rank $2$, and use @thm:frb-frobenius to show that it is not integrable.
2. Show that a smooth function $f$ on $M$ that is constant along every allowed motion is constant. So no equation between positions follows from the rolling.
:::

::: exercise exr:lagm-foucault {level=3}
Derive @eq:lagm-foucault from @eq:lagm-frame-equation. Then solve it with $z = y_1 + iy_2$, and show that the plane of the swing turns at the rate $-\Omega\sin\beta$.
:::

::: exercise exr:lagm-time-energy {level=3}
Let $0 < \gamma < 2$ and $L = e^{\gamma t}\bigl( \frac12v^2 - \frac12q^2 \bigr)$ on $\mathbb{R}$. Find the equation of motion. Show that $E$ is not constant along any motion except $q = 0$. Then show that $E + \frac{\gamma}{2}e^{\gamma t}qq'$ is constant.
:::

::: exercise exr:lagm-lagrange1788 {level=4 source=lagrange1788}
In the Méchanique analitique Lagrange gets the dynamics of every system from one formula. In our notation it says
$$ \sum_{i=1}^N\bigl( m_i\mathbf{x}_i'' - \mathbf{F}_i \bigr) \cdot \delta\mathbf{x}_i = 0 $$
for all displacements $\delta\mathbf{x}_i$ that the constraints allow.

1. Show that this is @eq:lagm-dalembert.
2. Let $\delta$ be the derivative in $s$ at $s = 0$ of a family of curves $q(t, s)$, and let $\delta T$ and $\delta U$ be the changes of $T$ and $U$. Prove
$$ \sum_i m_i\mathbf{x}_i'' \cdot \delta\mathbf{x}_i = \frac{d}{dt}\Bigl( \sum_i m_i\mathbf{x}_i' \cdot \delta\mathbf{x}_i \Bigr) - \delta T . $$
3. Express both sides in generalized coordinates, and get Lagrange's equations.
:::

::: exercise exr:lagm-cycloid {level=4 source=huygens1673}
Huygens showed that a bob on a cycloid swings in the same time for each amplitude. Let a point slide without friction on $x = a(s + \sin s)$, $y = a(1 - \cos s)$, $-\pi < s < \pi$, with $y$ up.

1. Write $L$. Use the arc length $\sigma = 4a\sin(s/2)$ as the coordinate, and find the period.
2. Hang a bob on a thread of length $4a$ from the cusp $(0, 4a)$, between two cheeks with the shape $\bigl( \pm a(u - \sin u), \, a(3 + \cos u) \bigr)$, $0 \le u \le \pi$. The thread wraps along a cheek and leaves it as a tangent. Show that the bob moves on the cycloid above.
:::

::: exercise exr:lagm-compute {level=2 compute=true}
Start two double pendulums at rest at $(\theta_1, \theta_2) = (2.5, 2)$ and $(2.5 + 10^{-8}, 2)$. Use `RK4` and `DoublePendulum` to find the first time at which the distance of their angles is more than $10^{-2}$, with the steps $0.01$, $0.005$ and $0.001$. Do the same for the starts $(1, 1)$ and $(1 + 10^{-8}, 1)$ up to $t = 40$.
:::

::: exercise exr:lagm-lean {level=2 lean=true}
Prove the conservation of energy for $x'' = -U'(x)$ in Lean. Useful facts are `HasDerivAt.add`, `HasDerivAt.pow` and `HasDerivAt.comp`.

```lean
example (U U' x v : ℝ → ℝ) (hU : ∀ q, HasDerivAt U (U' q) q)
    (hx : ∀ t, HasDerivAt x (v t) t) (hv : ∀ t, HasDerivAt v (-U' (x t)) t) (t : ℝ) :
    HasDerivAt (fun s => v s ^ 2 / 2 + U (x s)) 0 t := by
  sorry
```
:::

::: lean exr:lagm-lean
:::
