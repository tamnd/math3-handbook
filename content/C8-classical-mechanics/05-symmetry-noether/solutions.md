---
title: Solutions
---

## Check yourself

::: answer chk:symn-opening
1. In the Cartesian chart only $z$. In cylindrical coordinates $L = \frac12m(r'^2 + r^2\theta'^2 + z'^2) - U(r^2)$, so $\theta$ and $z$ are cyclic.
2. The coordinate $q_2$ is cyclic, with $p_2 = (1 + q_1^2)v_2$. This is constant, but $v_2 = p_2/(1 + q_1^2)$ changes with $q_1$ unless $p_2 = 0$.
3. No, since $\partial L/\partial z = -mg \ne 0$. By @eq:symn-p-rate, $p_z = mz'$ falls at the constant rate $mg$.
:::

::: answer chk:symn-actions
1. $Dh = \begin{pmatrix} 1 & 2y \\ 0 & 1 \end{pmatrix}$. At $(0, 1)$ the image point is $(1, 1)$ and the image velocity is $(1 + 2, 1) = (3, 1)$.
2. $L(ax, av) = a^2L(x, v)$, so exactly for $a = 1$ and $a = -1$.
3. Here $X^1 = -y$ and $X^2 = x$. The first sum is $-y \cdot (-2xU') + x \cdot (-2yU') = 0$. In the second sum $\partial X^1/\partial y = -1$ and $\partial X^2/\partial x = 1$, so it is $-y'x' + x'y' = 0$.
:::

::: answer chk:symn-noether
1. The shifts $h_s(x, y) = (x + s, y + s)$ keep $x - y$ and the velocities. The generator is $(1, 1)$ and the integral is $x' + y'$.
2. The rotations about the axis keep the cone and the potential energy $mgz$. The integral is $M_z = mr^2\varphi'$, with the distance $r$ from the axis.
3. Then $\gamma_s = h_s \circ \gamma$, and the action does not depend on $s$. The integration by parts now has end terms: $0 = [I_X]_a^b - \int_a^b \sum_i \mathcal{E}_iX^i\,dt$. On a motion $\mathcal{E}_i = 0$, so $I_X$ has the same value at $a$ and $b$. This is another short proof.
:::

::: answer chk:symn-momentum-map
1. The Lie algebra is $\mathbb{R}^2$ with $\exp(s\xi) = s\xi$, so $\xi_Q = \xi$ and $\langle J, \xi\rangle = m\mathbf{v} \cdot \xi$. So $J = m\mathbf{v}$, the momentum.
2. By @eq:symn-so3 the new $\mathbf{M}$ is $R(0, 0, 2)$. The rotation maps $\mathbf{e}_2$ to $\mathbf{e}_3$ and $\mathbf{e}_3$ to $-\mathbf{e}_2$, so $\mathbf{M} = (0, -2, 0)$.
3. The rotations about the origin and the shift of time keep $L$. So $\mathbf{M}$ and $E$ are constant, four numbers. The shifts move the bodies away from the sun, so $\mathbf{P}$ and $\mathbf{K}$ change in general.
:::

::: answer chk:symn-time
1. $\hat{L} = \frac{mw^2}{2u} - U(q)u$ and $\partial\hat{L}/\partial u = -\frac{mw^2}{2u^2} - U = -\bigl( \frac12mv^2 + U \bigr)$ with $v = w/u$.
2. By @eq:lagm-frame-energy the energy function is $\frac12m\lvert\mathbf{y}'\rvert^2 + U$ minus the centrifugal part, and it is constant, since $L$ in the coordinate of the hoop does not depend on $t$. It is not $T + U$, since the centrifugal part of $T$ has the other sign. The motor does work on the bead.
3. $K = m(x_0 + v_0t) - tmv_0 = mx_0$.
:::

::: answer chk:symn-routh
1. $U_{\mathrm{eff}}' = \sin\theta - c^2\cos\theta/\sin^3\theta$, which is $0$ for $c^2 = \sin^4\theta/\cos\theta$. At $60$ degrees this is $\frac{9}{16} \cdot 2 = \frac98$, so $c = \pm\frac{3}{2\sqrt2}$. As $U_{\mathrm{eff}} \to \infty$ at both ends and this is its only critical point, it is the minimum.
2. $p_1 = v^1 + v^2 = c$ gives $\psi = c - v^2$. So $R = \frac12\psi^2 + \psi v^2 + (v^2)^2 - U - c\psi = \frac12(v^2)^2 + cv^2 - \frac12c^2 - U(q^2)$. The equation is $(q^2)'' = -U'(q^2)$. The linear term $cv^2$ is a time derivative and gives no force.
3. Here $p_1 = q^2$ does not contain $v^1$, so $\partial^2L/\partial(v^1)^2 = 0$ and $p_1 = c$ cannot be solved for $v^1$.
:::

::: answer chk:symn-similarity
1. $k = 4$, so the period gets the factor $4^{1 - 2} = \frac14$.
2. $\langle T\rangle/E = k/(k + 2) = \frac23$.
3. The sizes have the ratio $27^{2/3} = 9$. The energies have the ratio $9^{-1} = \frac19$, the larger orbit to the smaller.
:::

::: answer chk:symn-hidden
1. Yes, $\mathbf{M} \cdot \mathbf{w} = m\mathbf{v} \cdot (\mathbf{w} \times \mathbf{x})$. The field is $\mathbf{w} \times \mathbf{x}$, the generator of the rotations about $\mathbf{w}$.
2. Yes. The energy for each unit of mass is the same, so $a$ is the same. By @prop:nwtn-third-law the period depends only on $a$ and the mass of the planet.
3. $\lvert\mathbf{M}\rvert^2 = 1.44$ and $\lvert\mathbf{D}\rvert^2 = 0.44^2/0.56 = 0.345714$. The sum is $1.785714 = 1/0.56$, as @eq:symn-spheres says.
:::

## Exercises

::: solution exr:symn-charge
$p_y = my' + eBx$ is constant. Call it $eBx_0$, so $my' = -eB(x - x_0)$. Lagrange's equation for $x$ is $mx'' = eBy'$. Together $x'' = -(eB/m)^2(x - x_0)$. So $x$ swings about $x_0$, and $x_0$ is fixed by the constant $p_y$.
:::

::: solution exr:symn-lifts
All four maps keep $U = x^2y^2$. By @prop:symn-natural a symmetry must also be an isometry. The first three are linear and orthogonal, so they are symmetries. The fourth changes the length of $(1, 0)$, so it is not. The potential is not constant on any line or circle of the plane except on the axes, so no one-parameter group of isometries of the plane keeps it. Noether's theorem gives no integral from maps of $Q$. (The energy is still constant.)

In detail, a one-parameter group of isometries of the plane is trivial, or consists of shifts, or consists of rotations about a point. The orbits of the shifts are all lines of one direction, and those of the rotations are all circles about one point. On a line that is not an axis, $x^2y^2$ is a polynomial of degree $2$ or $4$ in the parameter, so it is not constant. It is not constant on a circle either, since no circle lies in the two axes or in a hyperbola $xy = c$.
:::

::: solution exr:symn-screw-chart
$L = \frac12m(r'^2 + r^2\theta'^2 + z'^2) - f(r, \theta - z/\beta)$. The maps are $(r, \theta + s, z + \beta s)$, with the generator $(0, 1, \beta)$, so $I = mr^2\theta' + \beta mz'$.

With $\theta' = w' + z'/\beta$,
$$ L = \tfrac12m\Bigl( r'^2 + r^2\bigl( w' + \tfrac1\beta z' \bigr)^2 + z'^2 \Bigr) - f(r, w) . $$
So $z$ is cyclic. Its momentum is $p_z = \frac{m}{\beta}r^2\theta' + mz' = I/\beta$, which is not the $mz'$ of the old chart. The symmetry shifts one coordinate in the new chart.
:::

::: solution exr:symn-polar
The angle is cyclic when $\partial U/\partial\theta = 0$, so when $U$ depends on $r$ only. For the weight $\frac{d}{dt}p_\theta = -\partial U/\partial\theta = -mgr\cos\theta = -mgx$. This is $xF_y - yF_x$ with $\mathbf{F} = (0, -mg)$, the torque of the weight about the origin.
:::

::: solution exr:symn-cyclic
Let $q^1$ be cyclic in a chart. The field $X = \partial/\partial q^1$ on the chart has the components $(1, 0, \dots, 0)$, which are constant. So the left side of @eq:symn-infinitesimal is $\partial L/\partial q^1 = 0$, and $X$ keeps $L$. By @thm:symn-noether, for the local flow $q^1 \mapsto q^1 + s$, the function $I_X = \partial L/\partial v^1 = p_1$ is constant along each motion in the chart.
:::

::: solution exr:symn-clairaut
Here $L = \frac12m\lvert v\rvert^2$ and the rotations about the axis are isometries of the surface. The integral is $mr^2\varphi'$, as in @ex:symn-shift-rotation. The part of the velocity along the parallel is $r\varphi'$, and it is $\lvert v\rvert\cos\alpha$. So $r\lvert v\rvert\cos\alpha$ is constant. By the energy $\lvert v\rvert$ is constant too, so $r\cos\alpha$ is constant.

A start along a parallel has $\cos\alpha = 1$ and $r = r_0$ (or $\cos\alpha = -1$, with the same argument). So $r\cos\alpha = r_0$ at all times, and $r = r_0/\cos\alpha \ge r_0$.
:::

::: solution exr:symn-so2
A rotation keeps $\lvert\mathbf{v}\rvert$ and the determinant $x_1v_2 - x_2v_1$, so it keeps $L$. With $\partial L/\partial\mathbf{v} = m\mathbf{v} + \frac12eB(-x_2, x_1)$ and $\xi_Q = \xi(-x_2, x_1)$,
$$ J = m(x_1v_2 - x_2v_1) + \tfrac12eB\lvert\mathbf{x}\rvert^2 . $$
$J$ is constant by @thm:symn-momentum-map. So the angular momentum $m(x_1v_2 - x_2v_1)$ changes when $\lvert\mathbf{x}\rvert$ changes. For $eB \ne 0$ it is constant only on circles about the origin and for the point at rest.
:::

::: solution exr:symn-oscillator
Here $U = x^{2n}/(2n)$ with $k = 2n$. For $A > 0$ let $x(t)$ be the motion that starts at rest at $x = 1$. It is periodic, since $U$ has its only critical point at $0$ and is even; call its period $T_1$. By @prop:symn-similarity with $c = A$, the motion $Ax(t/\lambda)$, $\lambda = A^{1 - n}$, starts at rest at $A$. So $T(A) = A^{1 - n}T_1$. It does not depend on $A$ exactly for $n = 1$. For $n = 2$ the period is proportional to $1/A$.
:::

::: solution exr:symn-virial
Differentiate @eq:symn-homogeneous in $c$ at $c = 1$. This is Euler's relation $\sum_i \mathbf{x}_i \cdot \partial U/\partial\mathbf{x}_i = kU$. Let $G = \sum_i m_i\mathbf{x}_i \cdot \mathbf{x}_i'$. Then
$$ G' = \sum_i m_i\lvert\mathbf{x}_i'\rvert^2 + \sum_i \mathbf{x}_i \cdot m_i\mathbf{x}_i'' = 2T - \sum_i \mathbf{x}_i \cdot \frac{\partial U}{\partial\mathbf{x}_i} = 2T - kU . $$
Integrate from $0$ to $\tau$ and divide by $\tau$:
$$ 2\langle T\rangle_\tau - k\langle U\rangle_\tau = \frac{G(\tau) - G(0)}{\tau} . $$
If $\lvert\mathbf{x}_i\rvert \le a$ and $\lvert\mathbf{x}_i'\rvert \le b$ for all $i$ and $t$, then $\lvert G\rvert \le mab$ with $m = \sum_i m_i$. So the right side is at most $C/\tau$ with $C = 2mab$, and it tends to $0$.

The energy $E = T + U$ is constant, so $\langle U\rangle_\tau = E - \langle T\rangle_\tau$. The left side is then $(k + 2)\langle T\rangle_\tau - kE$. For $k \ne -2$ we get $\langle T\rangle_\tau \to kE/(k + 2)$ and $\langle U\rangle_\tau \to E - kE/(k + 2) = 2E/(k + 2)$.
:::

::: solution exr:symn-spherical
In @eq:lagm-spherical-l put $\varphi' = \psi = c/(m\ell^2\sin^2\theta)$ and subtract $c\psi$:
$$ R = \tfrac12m\ell^2\theta'^2 + \frac{c^2}{2m\ell^2\sin^2\theta} + mg\ell\cos\theta - \frac{c^2}{m\ell^2\sin^2\theta} . $$
This is @eq:symn-spherical-r. Its potential has
$$ U_{\mathrm{eff}}'(\theta) = -\frac{c^2\cos\theta}{m\ell^2\sin^3\theta} + mg\ell\sin\theta . $$
It is $0$ exactly for $\cos\theta > 0$ and $\sin^4\theta/\cos\theta = c^2/(m^2g\ell^3)$. The left side grows from $0$ to $\infty$ on $(0, \pi/2)$, so there is exactly one such $\theta_0$. As $U_{\mathrm{eff}} \to \infty$ at $0$ and $\pi$, the least value is there.

The second derivative at $\theta_0$ is, with $c^2/(m\ell^2) = mg\ell\sin^4\theta_0/\cos\theta_0$,
$$ \frac{c^2}{m\ell^2}\Bigl( \frac{1}{\sin^2\theta_0} + \frac{3\cos^2\theta_0}{\sin^4\theta_0} \Bigr) + mg\ell\cos\theta_0 = mg\ell\,\frac{1 + 3\cos^2\theta_0}{\cos\theta_0} . $$
Near $\theta_0$ the equation $m\ell^2\theta'' = -U_{\mathrm{eff}}'(\theta)$ has the linear part $\theta'' = -\nu^2(\theta - \theta_0)$ with the given $\nu$. For small $\theta_0$ this is $\nu \approx 2\sqrt{g/\ell}$. A small motion is an ellipse, and the distance from its center swings twice in one turn.
:::

::: solution exr:symn-lean
Both statements are in Mathlib. The second one expands the bracket of a bracket, and then the bracket is the cross product by definition.

```lean
example (a b c : Fin 3 → ℝ) :
    crossProduct a (crossProduct b c) + crossProduct b (crossProduct c a)
      + crossProduct c (crossProduct a b) = 0 := by
  exact jacobi_cross a b c

attribute [local instance] Cross.lieRing

example (a b c : Fin 3 → ℝ) :
    ⁅⁅a, b⁆, c⁆ = crossProduct a (crossProduct b c) - crossProduct b (crossProduct a c) := by
  rw [lie_lie]
  rfl
```

The second line says $\widehat{\mathbf{a} \times \mathbf{b}} = \hat{\mathbf{a}}\hat{\mathbf{b}} - \hat{\mathbf{b}}\hat{\mathbf{a}}$, applied to $\mathbf{c}$.
:::

::: solution exr:symn-three-bodies
The test `TestThreeBodies` of the package `examples/C8/noether` computes these values.

| $h$ | error of $\mathbf{M}$ | error of $E$ |
| --- | --- | --- |
| $0.02$ | $8.83 \times 10^{-9}$ | $1.76 \times 10^{-8}$ |
| $0.01$ | $4.84 \times 10^{-10}$ | $1.21 \times 10^{-9}$ |
| $0.005$ | $2.86 \times 10^{-11}$ | $7.91 \times 10^{-11}$ |

The errors of $\mathbf{P}$ and $\mathbf{K}$ stay below $10^{-12}$ for each step, since these integrals are linear in the state. The other two fall by the factors $18.2$ and $16.9$ for $\mathbf{M}$, and $14.6$ and $15.3$ for $E$. This is close to $2^4 = 16$. Do not expect this factor on every interval. For $0 \le t \le 10$ the error of $\mathbf{M}$ falls by $28.3$ from the first step to the second, so there $h$ is not yet small enough to show the order.
:::

::: solution exr:symn-noether
Along a motion $\frac{d}{dt}\frac{\partial L}{\partial v^i} = \frac{\partial L}{\partial q^i}$. So the product rule and @eq:symn-quasi give
$$ \frac{d}{dt}\sum_i \frac{\partial L}{\partial v^i}X^i = \sum_i \Bigl( \frac{\partial L}{\partial q^i}X^i + \frac{\partial L}{\partial v^i}\frac{d}{dt}X^i \Bigr) = \frac{d}{dt}f(q(t), t) . $$
So $\sum_i \frac{\partial L}{\partial v^i}X^i - f$ has the derivative $0$ in each chart. By @eq:symn-fiber it does not depend on the chart, so it is constant along the whole motion.

If $X$ does not depend on $t$, then $\frac{d}{dt}X^i = \sum_j \frac{\partial X^i}{\partial q^j}(q^j)'$. If $X$ keeps $L$, @eq:symn-infinitesimal is @eq:symn-quasi with $f = 0$. So $I_X$ is constant.

For the weight and $X = \mathbf{e}_3$ the left side of @eq:symn-quasi is $\partial L/\partial z = -mg = \frac{d}{dt}(-mgt)$. So $f = -mgt$, and the integral is $mz' + mgt$. The shifts along $z$ do not keep $L$, but they change it by a time derivative.
:::

::: solution exr:symn-equivariance
For $\zeta \in \mathfrak{g}$ the curve $s \mapsto g\exp(s\zeta)g^{-1}$ is a one-parameter subgroup with the derivative $\mathrm{Ad}_g\zeta$ at $0$. By @thm:lgp-exponential it is $\exp(s\,\mathrm{Ad}_g\zeta)$. So
$$ \Phi_g(\exp(s\zeta) \cdot p) = g\exp(s\zeta)g^{-1} \cdot (g \cdot p) = \exp(s\,\mathrm{Ad}_g\zeta) \cdot (g \cdot p) . $$
The derivative at $s = 0$ is $d(\Phi_g)_p(\zeta_Q(p)) = (\mathrm{Ad}_g\zeta)_Q(g \cdot p)$. Put $\zeta = \mathrm{Ad}_{g^{-1}}\xi$. Since $\mathrm{Ad}_g\mathrm{Ad}_{g^{-1}}$ is the derivative of the identity, $\mathrm{Ad}_g\zeta = \xi$, and this is the first claim.

Because $\Phi_g$ is a symmetry and $d(\Phi_g)_p$ is linear,
$$ L\bigl( g \cdot p, d(\Phi_g)_p(v) + s\,d(\Phi_g)_p(w) \bigr) = L(p, v + sw) , \qquad v, w \in T_pQ . $$
The derivative at $s = 0$ is
$$ \Bigl\langle\frac{\partial L}{\partial v}(g \cdot (p, v)), d(\Phi_g)_p(w)\Bigr\rangle = \Bigl\langle\frac{\partial L}{\partial v}(p, v), w\Bigr\rangle . $$
Take $w = (\mathrm{Ad}_{g^{-1}}\xi)_Q(p)$. By the first claim the left side is $\langle\frac{\partial L}{\partial v}(g \cdot (p, v)), \xi_Q(g \cdot p)\rangle = \langle J(g \cdot (p, v)), \xi\rangle$. The right side is $\langle J(p, v), \mathrm{Ad}_{g^{-1}}\xi\rangle$.
:::

::: solution exr:symn-ten-integrals
Part 1. First, $Q$ is connected. Let $\mathbf{x}, \mathbf{y} \in Q$. For a pair $i < j$ let $\mathbf{d} = \mathbf{x}_i - \mathbf{x}_j \ne \mathbf{0}$. The segment from $\mathbf{x}$ to $\mathbf{z}$ has a collision of $i$ and $j$ only if $\mathbf{z}_i - \mathbf{z}_j$ lies on the ray $\{-s\mathbf{d} : s \ge 0\}$. The same holds for $\mathbf{y}$. The finitely many conditions "$\mathbf{z}_i - \mathbf{z}_j$ is on one of two rays" define closed sets with no interior points, and their union has none either. So we can choose $\mathbf{z}$ outside all of them, and the path from $\mathbf{x}$ to $\mathbf{z}$ to $\mathbf{y}$ stays in $Q$.

For $g = (R, \mathbf{b})$ write $g\mathbf{x} = (R\mathbf{x}_i + \mathbf{b})_i$. By @prop:nwtn-galilean-invariance, $\mathbf{F}_i(g\mathbf{x}) = R\mathbf{F}_i(\mathbf{x})$. So the function $U(g\mathbf{x})$ has the gradient $R^{\mathsf T}\frac{\partial U}{\partial\mathbf{x}_i}(g\mathbf{x}) = \frac{\partial U}{\partial\mathbf{x}_i}(\mathbf{x})$. As $Q$ is connected, $U(g\mathbf{x}) - U(\mathbf{x}) = c(g)$ is a constant. From $U(gg'\mathbf{x}) - U(\mathbf{x}) = [U(gg'\mathbf{x}) - U(g'\mathbf{x})] + [U(g'\mathbf{x}) - U(\mathbf{x})]$ we get $c(gg') = c(g) + c(g')$. So $c(g^{-1}) = -c(g)$ and $c(ghg^{-1}) = c(h)$.

For a shift $h = (I, \mathbf{b})$ choose a rotation $R$ by $180$ degrees about an axis orthogonal to $\mathbf{b}$. Then $RhR^{-1}$ is the shift by $R\mathbf{b} = -\mathbf{b}$, which is $h^{-1}$. So $c(h) = -c(h)$ and $c(h) = 0$. For a rotation $R$ take the powers $R^n$. Then $c(R^n) = nc(R)$. But $c$ is continuous on the compact group $SO(3)$, so it is bounded there, and $c(R) = 0$. Since $(R, \mathbf{b})$ is a rotation followed by a shift, $c = 0$.

Part 2. Let $U$ have the property. The shifts by $s\mathbf{b}$ and the rotations about each axis keep $Q$ and $L = T - U$. By @ex:symn-shift-rotation, $\mathbf{P} \cdot \mathbf{b}$ and $\mathbf{M} \cdot \mathbf{n}$ are constant for all $\mathbf{b}$ and $\mathbf{n}$. $L$ does not depend on $t$, so $E = T + U$ is constant by @thm:lagm-energy.

Part 3. We have $m\mathbf{X}' = \mathbf{P}$ and $\mathbf{P}' = \mathbf{0}$. So $\mathbf{K}' = \mathbf{P} - \mathbf{P} - t\mathbf{P}' = \mathbf{0}$, and the value at $t = 0$ is $m\mathbf{X}(0)$.
:::

::: solution exr:symn-boost
The new velocities are $\mathbf{x}_i' + s\mathbf{u}$. The potential energy does not change, since at each time all points shift by the same vector $st\mathbf{u}$. The kinetic energy changes by
$$ \sum_i m_i\bigl( s\,\mathbf{x}_i' \cdot \mathbf{u} + \tfrac12s^2\lvert\mathbf{u}\rvert^2 \bigr) = s\,m\mathbf{X}' \cdot \mathbf{u} + \tfrac12s^2m\lvert\mathbf{u}\rvert^2 , $$
which is the time derivative @eq:symn-boost.

Now take $X = (t\mathbf{u}, \dots, t\mathbf{u})$ in @prop:symn-up-to-derivative. The derivative of $U(\mathbf{x}_i + s\mathbf{u}) = U(\mathbf{x}_i)$ at $s = 0$ is $\sum_i \frac{\partial U}{\partial\mathbf{x}_i} \cdot \mathbf{u} = 0$. So the left side of @eq:symn-quasi is $\sum_i m_i\mathbf{x}_i' \cdot \mathbf{u} = \frac{d}{dt}(m\mathbf{X} \cdot \mathbf{u})$, and $f = m\mathbf{X} \cdot \mathbf{u}$. The integral is $\sum_i m_i\mathbf{x}_i' \cdot t\mathbf{u} - m\mathbf{X} \cdot \mathbf{u} = (t\mathbf{P} - m\mathbf{X}) \cdot \mathbf{u} = -\mathbf{K} \cdot \mathbf{u}$.
:::

::: solution exr:symn-noether1918
1. Each $X_a$ keeps $L$, so the bracket in @eq:symn-identity is $0$, and $\sum_i \mathcal{E}_iX_a^i = \frac{d}{dt}I_{X_a}$ along every curve. Noether calls such an expression a divergence. In one variable it is a derivative. On a motion the left side is $0$, and this is @thm:symn-noether.
2. $\hat{L}(q, t, \kappa w, \kappa u) = L(q, \frac{\kappa w}{\kappa u}, t)\kappa u = \kappa\hat{L}(q, t, w, u)$. Let $\tau = \phi(\sigma)$ with $\phi' > 0$. The velocities in $\sigma$ are $\phi'$ times those in $\tau$, so $\hat{L}$ gets the factor $\phi'(\sigma)$. Since $d\tau = \phi'(\sigma)\,d\sigma$, the two integrals are equal. This group depends on one arbitrary function $\phi$.
3. Let $\hat{E} = \sum_i w^i\frac{\partial\hat{L}}{\partial w^i} + u\frac{\partial\hat{L}}{\partial u} - \hat{L}$ be the energy function of $\hat{L}$. The derivative of part 2 in $\kappa$ at $\kappa = 1$ says $\hat{E} = 0$ at every state. On the other side, the product rule and the chain rule give along every curve
$$ \frac{d\hat{E}}{d\tau} = \sum_i w^i\hat{\mathcal{E}}_i + u\hat{\mathcal{E}}_t , $$
since $\hat{L}$ does not depend on $\tau$ and the terms with $dw^i/d\tau$ and $du/d\tau$ cancel. So the right side is $0$. The $n + 1$ equations of $\hat{L}$ satisfy one identity, and that is why the equation for $t$ adds nothing new.
4. Write $y = (w, u)$. The relation $\sum_j y^j\,\partial\hat{L}/\partial y^j = \hat{L}$ holds for all $y$ with $u > 0$. Its derivative in $y^i$ is $\sum_j y^j\,\partial^2\hat{L}/\partial y^i\partial y^j = 0$. So the matrix maps the vector $y \ne 0$ to $0$.
:::

::: solution exr:symn-jacobi
1. In the turning frame the forces of the two bodies come from the potential $-(1 - \mu)/r_1 - \mu/r_2$ for a unit mass, which does not depend on $t$. By @eq:lagm-frame-energy with $\Omega = 1$ and $y_3 = 0$ the energy function is $\frac12\lvert\mathbf{y}'\rvert^2 + V(\mathbf{y})$, and @thm:lagm-energy says that it is constant. By @eq:symn-turning it is $E - M_z$ in the frame at rest.
2. The equations in the frame are $\mathbf{y}'' + 2\mathbf{e}_3 \times \mathbf{y}' = -\nabla V$, so the points of equilibrium are the critical points of $V$. Let $S = (1 - \mu)/r_1^3 + \mu/r_2^3$. Then
$$ \frac{\partial V}{\partial y_2} = y_2(S - 1) , \qquad \frac{\partial V}{\partial y_1} = y_1(S - 1) + \mu(1 - \mu)\Bigl( \frac{1}{r_1^3} - \frac{1}{r_2^3} \Bigr) . $$
If $y_2 \ne 0$, the first gives $S = 1$, the second $r_1 = r_2$, and then $S = 1/r_1^3 = 1$ gives $r_1 = 1$. There are two such points, $(\frac12 - \mu, \pm\frac12\sqrt3)$. They form equilateral triangles with the two bodies.
3. On the line $y_2 = 0$ the first equation holds. The function $V(y_1, 0)$ has the second derivative
$$ -\frac{2(1 - \mu)}{r_1^3} - \frac{2\mu}{r_2^3} - 1 < 0 . $$
So $\partial V/\partial y_1$ decreases strictly on each of the three intervals. It tends to $+\infty$ at the left end of each interval and to $-\infty$ at the right end. So it has exactly one zero in each.
4. Bisection finds the zeros. `effectiveGradient` returns the two derivatives of $V$.

```go file=examples/C8/noether/noether.go region=equilibria
root := func(lo, hi float64) float64 { // V' falls from +inf to -inf
    for i := 0; i < 200; i++ {
        mid := (lo + hi) / 2
        if g, _ := effectiveGradient(mu, mid, 0); g > 0 {
            lo = mid
        } else {
            hi = mid
        }
    }
    return (lo + hi) / 2
}
h := math.Sqrt(3) / 2
return [5][2]float64{
    {root(-mu, 1-mu), 0}, {root(1-mu, 3), 0}, {root(-3, -mu), 0},
    {0.5 - mu, h}, {0.5 - mu, -h},
}
```

The zeros lie in $(-3, 3)$, since $\lvert\partial V/\partial y_1 + y_1\rvert \le 1$ where both $r_1 \ge 1$ and $r_2 \ge 1$. For $\mu = 0.01$:

| $y_1$ | $y_2$ | $V$ |
| --- | --- | --- |
| $0.848079$ | $0$ | $-1.583821$ |
| $1.146765$ | $0$ | $-1.577160$ |
| $-1.004167$ | $0$ | $-1.504999$ |
| $0.49$ | $\pm0.866025$ | $-1.495050$ |
:::
