---
title: Exercises
---

::: exercise exr:symn-charge {level=1}
For the charge of @pit:symn-momentum with $z = 0$, use $p_y$ to show that $x'' = -\nu^2(x - x_0)$ with $\nu = eB/m$ and a constant $x_0$.
:::

::: exercise exr:symn-lifts {level=1}
Which maps are symmetries of $L = \frac12(x'^2 + y'^2) - x^2y^2$: the map $(x, y) \mapsto (y, x)$, the map $(-x, y)$, the rotation by $90$ degrees, the map $(2x, \frac12y)$? Does Noether's theorem give an integral?
:::

::: exercise exr:symn-screw-chart {level=1}
Write the $L$ of @ex:symn-screw in cylindrical coordinates $(r, \theta, z)$ with $U = f(r, \theta - z/\beta)$. Find the integral in these coordinates. Replace $\theta$ by $w = \theta - z/\beta$. Is $z$ cyclic in the chart $(r, w, z)$?
:::

::: exercise exr:symn-polar {level=1}
For $L = \frac12m(r'^2 + r^2\theta'^2) - U(r, \theta)$, when is $\theta$ cyclic? Find $dp_\theta/dt$ for the weight $U = mgr\sin\theta$ and read it as a torque.
:::

::: exercise exr:symn-cyclic {level=2}
Derive the first part of @prop:symn-cyclic from @thm:symn-noether.
:::

::: exercise exr:symn-clairaut {level=2}
A point moves freely on a surface of revolution. Let $r$ be its distance from the axis and $\alpha$ the angle between its velocity and the parallel circle. Show that $r\cos\alpha$ is constant. Show that a point that starts along a parallel of radius $r_0$ never comes nearer to the axis than $r_0$.
:::

::: exercise exr:symn-so2 {level=2}
Let $L = \frac12m\lvert\mathbf{v}\rvert^2 + \frac12eB(x_1v_2 - x_2v_1)$ on the plane. Show that $SO(2)$ keeps $L$ and find the momentum map. Is the angular momentum constant?
:::

::: exercise exr:symn-oscillator {level=2}
Use @prop:symn-similarity to find how the period of $x'' = -x^{2n-1}$, $n \ge 1$, depends on the amplitude. For which $n$ does it not depend on it?
:::

::: exercise exr:symn-virial {level=2}
Prove @prop:symn-virial.
:::

::: exercise exr:symn-spherical {level=2}
Derive @eq:symn-spherical-r. For $c \ne 0$ find the angle $\theta_0$ at which $U_{\mathrm{eff}}$ is least, and show that small oscillations of $\theta$ about it have the angular frequency $\nu$ with $\nu^2 = \frac g\ell(1 + 3\cos^2\theta_0)/\cos\theta_0$.
:::

::: exercise exr:symn-lean {level=2 lean=true}
Prove in Lean the Jacobi identity of the cross product, and the bracket formula behind @prop:symn-so3. Mathlib has `jacobi_cross`, `lie_lie` and the instance `Cross.lieRing`.

```lean
example (a b c : Fin 3 → ℝ) :
    crossProduct a (crossProduct b c) + crossProduct b (crossProduct c a)
      + crossProduct c (crossProduct a b) = 0 := by
  sorry

attribute [local instance] Cross.lieRing

example (a b c : Fin 3 → ℝ) :
    ⁅⁅a, b⁆, c⁆ = crossProduct a (crossProduct b c) - crossProduct b (crossProduct a c) := by
  sorry
```
:::

::: lean exr:symn-lean
:::

::: exercise exr:symn-three-bodies {level=2 compute=true}
Compute the motion of @ex:symn-three-bodies for $0 \le t \le 5$ with the Runge-Kutta method and the steps $h = 0.02$, $0.01$, $0.005$. Record the largest errors of $\mathbf{P}$, $\mathbf{K}$, $\mathbf{M}$ and $E$. Which of them fall like $h^4$?
:::

::: exercise exr:symn-noether {level=3}
Prove @prop:symn-up-to-derivative. Deduce that $I_X$ is constant along motions if $X$ keeps $L$. Then take $L = \frac12m\lvert\mathbf{v}\rvert^2 - mgz$ and $X = \mathbf{e}_3$, and find $f$ and the integral.
:::

::: exercise exr:symn-equivariance {level=3}
Write $\Phi_g(p) = g \cdot p$. Show that $\xi_Q(g \cdot p) = d(\Phi_g)_p\bigl( (\mathrm{Ad}_{g^{-1}}\xi)_Q(p) \bigr)$. Then prove @prop:symn-equivariance.
:::

::: exercise exr:symn-ten-integrals {level=3}
Prove @prop:symn-ten-integrals. For part 1, show first that $U(R\mathbf{x} + \mathbf{b}) - U(\mathbf{x})$ does not depend on $\mathbf{x}$.
:::

::: exercise exr:symn-boost {level=3}
Prove @prop:symn-boost.
:::

::: exercise exr:symn-noether1918 {level=4 source=noether1918}
Noether studied integrals that a group of transformations keeps. Her first theorem is about a group with $\rho$ parameters, and her second about a group that depends on $\rho$ arbitrary functions. Write $\mathcal{E}_i = \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i}$ along a curve.

1. Let the fields $X_1, \dots, X_\rho$ keep $L$. Show that along every smooth curve, motion or not, $\sum_i \mathcal{E}_iX_a^i$ is the derivative of a function of the state, for each $a$.
2. For $\hat{L}$ of @eq:symn-extended show that $\hat{L}(q, t, \kappa w, \kappa u) = \kappa\hat{L}(q, t, w, u)$ for $\kappa > 0$. Conclude that $\int\hat{L}\,d\tau$ does not change under any change of the parameter with a positive derivative.
3. Let $\hat{\mathcal{E}}_i$, $\hat{\mathcal{E}}_t$ belong to $\hat{L}$. Show that $\sum_i \hat{\mathcal{E}}_iw^i + \hat{\mathcal{E}}_tu = 0$ along every curve.
4. Show that the matrix of the second derivatives of $\hat{L}$ in $(w, u)$ is never invertible.
:::

::: exercise exr:symn-jacobi {level=4 source=jacobi1836}
Two bodies of masses $1 - \mu$ and $\mu$, $0 < \mu < 1$, move on circles about their center of mass, at the distance $1$ from each other and at the rate $1$, with $G = 1$. A third body, too light to act on them, moves in their plane. In the frame that turns with them they stay at $(-\mu, 0)$ and $(1 - \mu, 0)$. Let $r_1$ and $r_2$ be the distances of $\mathbf{y} = (y_1, y_2)$ from them, and
$$ V(\mathbf{y}) = -\frac{1 - \mu}{r_1} - \frac{\mu}{r_2} - \tfrac12\lvert\mathbf{y}\rvert^2 . $$

1. Show that $\frac12\lvert\mathbf{y}'\rvert^2 + V(\mathbf{y})$ is constant. (Many books use $-2$ times this number.)
2. Show that exactly two points of equilibrium have $y_2 \ne 0$, and that they have $r_1 = r_2 = 1$.
3. Show that exactly three have $y_2 = 0$, one in each interval that the two bodies leave on the line.
4. Compute all five and the values of $V$ for $\mu = 0.01$.
:::
