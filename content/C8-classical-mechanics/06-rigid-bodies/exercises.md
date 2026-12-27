---
title: Exercises
---

::: exercise exr:rigb-rod {level=1}
A thin rod of mass $m$ and length $l$ lies along $\mathbf{e}_3$ and has constant density. Compute its principal moments about one end by an integral. Compare them with those about the center and with @prop:rigb-parallel-axis.
:::

::: exercise exr:rigb-cube {level=1}
Compute the inertia tensor of a cube with the side $a$ and mass $m$ about a corner, with the axes along the edges. Show that the diagonal of the cube is a principal axis, and find the three principal moments.
:::

::: exercise exr:rigb-disk {level=1}
A thin disk of mass $m$ and radius $r$ lies in the plane $b_3 = 0$. Find its principal moments about the center. Then find the moments about a point of the rim, for the axis normal to the disk, for the tangent, and for the diameter through the point.
:::

::: exercise exr:rigb-wobble {level=1}
You throw a flat disk so that it spins about its axis with the rate $\Omega_3$, with a small error. Its axis then wobbles about $\mathbf{M}_s$. Use @prop:rigb-triangle and @ex:rigb-symmetric to compare the rate of the wobble with $\Omega_3$.
:::

::: exercise exr:rigb-konig {level=2}
A body without a fixed point has the positions $\mathbf{x}_i = \mathbf{y} + R\mathbf{b}_i$, where $\mathbf{y}$ is the center of mass and $\sum_i m_i\mathbf{b}_i = \mathbf{0}$. Show that in the gravity $-g\,\mathbf{e}_3$
$$ L = \tfrac12m\lvert\mathbf{y}'\rvert^2 - mg\,y_3 + \tfrac12\,\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega} . $$
Why does the thrown book turn as if there were no gravity?
:::

::: exercise exr:rigb-angular-velocity {level=2}
Prove @prop:rigb-angular-velocity. Prove also that a solution of $R' = R\hat{\boldsymbol{\Omega}}(t)$ with a continuous $\boldsymbol{\Omega}(t)$ and $R(0) \in SO(3)$ stays in $SO(3)$.
:::

::: exercise exr:rigb-triangle {level=2}
Prove @prop:rigb-triangle. Then show that each triple of positive numbers with the three inequalities is the triple of principal moments of some rigid body.
:::

::: exercise exr:rigb-integrals {level=2}
Prove @prop:rigb-integrals.
:::

::: exercise exr:rigb-stationary {level=2}
Prove @prop:rigb-stationary, for any principal moments $I_1, I_2, I_3 > 0$.
:::

::: exercise exr:rigb-precession {level=2}
Let $I_1 = I_2$, $\mathbf{M}_s \ne \mathbf{0}$, $\mathbf{m} = \mathbf{M}_s/\lvert\mathbf{M}_s\rvert$ and $\kappa = \frac{I_3 - I_1}{I_1}\Omega_3$. Show that the free body moves by
$$ R(t) = R\Bigl(\mathbf{m}, \frac{\lvert\mathbf{M}\rvert}{I_1}t\Bigr)\,R(0)\,R(\mathbf{e}_3, -\kappa t) . $$
Find the angle of the cone of the axis $R(t)\mathbf{e}_3$. When does the axis stand still?
:::

::: exercise exr:rigb-flip-time {level=2 compute=true}
Write a program for @alg:rigb-euler with $I = (1, 2, 3)$ and start at $\boldsymbol{\Omega}(0) = (10^{-3}, 1, 0)$. Find the first three times $t > 0$ at which $\Omega_2$ turns back, and compare them with @eq:rigb-flip-time. Then double $\boldsymbol{\Omega}(0)$. What happens to the times, and why?
:::

::: exercise exr:rigb-lean {level=2 lean=true}
In Mathlib a rotation is a matrix in `Matrix.specialOrthogonalGroup`. Prove the three facts below. The last one is the step in the proof of @prop:rigb-angular-velocity where $A$ stands for $R'$. Useful facts are `Matrix.mem_orthogonalGroup_iff'` and `Matrix.mem_specialOrthogonalGroup_iff`.

```lean
example (R : Matrix (Fin 3) (Fin 3) ℝ) (h : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) :
    R.transpose * R = 1 := by
  sorry

example (R : Matrix (Fin 3) (Fin 3) ℝ)
    (h : R ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ) : R.det = 1 := by
  sorry

example (R A : Matrix (Fin 3) (Fin 3) ℝ)
    (h : A.transpose * R + R.transpose * A = 0) :
    (R.transpose * A).transpose = -(R.transpose * A) := by
  sorry
```
:::

::: lean exr:rigb-lean
:::

::: exercise exr:rigb-torque {level=3}
Let forces $\mathbf{F}_i$ act on a rigid body with a fixed point and ideal constraints. Prove @eq:rigb-torque from @thm:lagm-dalembert. Derive Euler's equations of the free body again from the result.
:::

::: exercise exr:rigb-lagrange-so3 {level=3}
Derive Euler's equations from Lagrange's equations on $SO(3)$, without Noether's theorem.

1. Let $q(s, t)$ be a smooth family of curves in a chart and $V = \partial q/\partial s$ at $s = 0$. Show that $q(0, t)$ solves Lagrange's equations exactly when $\frac{d}{dt}\bigl(\frac{\partial L}{\partial v}V\bigr) = \frac{\partial L}{\partial s}$ at $s = 0$ for all families with this curve.
2. For a family $R(s, t)$ let $\hat{\boldsymbol{\Omega}} = R^{\mathsf T}\partial_tR$ and $\hat{\boldsymbol{\eta}} = R^{\mathsf T}\partial_sR$. Show that $\partial_s\boldsymbol{\Omega} = \partial_t\boldsymbol{\eta} + \boldsymbol{\Omega} \times \boldsymbol{\eta}$.
3. Conclude for $L = \frac12\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega}$.
:::

::: exercise exr:rigb-stability {level=3}
Prove more than @thm:rigb-stability says about the third axis.

1. Let $I_1 \le I_2 < I_3$. Show that $\Omega_1^2 + \Omega_2^2 \le C(\Omega_1(0)^2 + \Omega_2(0)^2)$ for all $t$, with a constant $C$ that depends only on the moments. Is the third axis stable?
2. Show that the angle between $R(t)\mathbf{e}_3$ and $\mathbf{M}_s$ stays small if it is small at $t = 0$.
3. Which stationary rotations are stable if $I_1 < I_2 = I_3$?
:::

::: exercise exr:rigb-sleeping-top {level=3}
Prove the instability in @prop:rigb-sleeping-top. Let $p^2 < 4I_1mgl$ with $p = I_3\Omega_3$. Start at rest in $\theta$ at a small $\theta(0) > 0$ with $M_3 = M_z = p$, and show that $\theta$ grows to a size that does not depend on $\theta(0)$.
:::

::: exercise exr:rigb-poinsot-cones {level=4 source=poinsot1834}
Develop the free motion from Poinsot's picture. Let $\delta$ be the distance of $\Pi$ from $\mathbf{0}$.

1. Show that the tangent plane of $\mathcal{E}$ at $\mathbf{w}$ has the distance $1/\lvert\mathbb{I}\mathbf{w}\rvert$ from $\mathbf{0}$. Show that the polhode lies on the cone $\sum_i I_i(1 - \delta^2I_i)w_i^2 = 0$.
2. Show that this cone rolls without slipping on a second cone, fixed in space.
3. For $I = (1, 2, 3)$ and the start $\boldsymbol{\Omega}(0) = (1, 1, 1)$ find the ring in $\Pi$ that holds the herpolhode.
:::

::: exercise exr:rigb-kovalevskaya {level=4 source=kowalevski1889}
Kovalevskaya's top has $I_1 = I_2 = 2I_3$ about the fixed point, and its center of mass lies in the plane of the equal moments: $\mathbf{c} = l\mathbf{e}_1$. Let $\mu = mgl/I_3$.

1. Write @eq:rigb-heavy for $z = \Omega_1 + i\Omega_2$, $\zeta = \gamma_1 + i\gamma_2$, $\Omega_3$ and $\gamma_3$.
2. Show that $\lvert z^2 - \mu\zeta\rvert^2 = (\Omega_1^2 - \Omega_2^2 - \mu\gamma_1)^2 + (2\Omega_1\Omega_2 - \mu\gamma_2)^2$ is constant.
3. Test this by a computation for $I = (2, 2, 1)$ and $\mu = 1$, and then for $I = (2, 2, 1.1)$ with the same $mgl = 1$ and the same function.
:::
