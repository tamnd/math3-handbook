---
title: Solutions
---

## Check yourself

::: answer chk:scv-any-parameter
1. $\boldsymbol{\gamma}' = (-2\sin t, 2\cos t, 1)$, $\boldsymbol{\gamma}'' = (-2\cos t, -2\sin t, 0)$ and $\boldsymbol{\gamma}''' = (2\sin t, -2\cos t, 0)$. So $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (2\sin t, -2\cos t, 4)$, with $\lVert \cdot \rVert^2 = 20$, and the determinant is $4$. Then $\kappa = \sqrt{20}/5^{3/2} = 2/5$ and $\tau = 4/20 = 1/5$. @ex:cur-helix-frenet with $r = 2$ and $c = 1$ gives $r/(r^2 + c^2) = 2/5$ and $c/(r^2 + c^2) = 1/5$.
2. For $\boldsymbol{\delta}(t) = \boldsymbol{\gamma}(2t)$, $\boldsymbol{\delta}' = 2\boldsymbol{\gamma}'$ and $\boldsymbol{\delta}'' = 4\boldsymbol{\gamma}''$, so $\boldsymbol{\delta}' \times \boldsymbol{\delta}'' = 8\,\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$. The binormal is the same, and the factor $8$ cancels against $\lVert \boldsymbol{\delta}' \rVert^3 = 8\lVert \boldsymbol{\gamma}' \rVert^3$ in $\kappa$.
3. At $t = \pi/4$: $\boldsymbol{\gamma}' = (-\tfrac{\sqrt2}{2}, \tfrac{\sqrt2}{2}, -2)$, $\boldsymbol{\gamma}'' = (-\tfrac{\sqrt2}{2}, -\tfrac{\sqrt2}{2}, 0)$, $\boldsymbol{\gamma}''' = (\tfrac{\sqrt2}{2}, -\tfrac{\sqrt2}{2}, 8)$. The cross product is $(-\sqrt{2}, \sqrt{2}, 1)$, with the square norm $5$, and its dot product with $\boldsymbol{\gamma}'''$ is $-1 - 1 + 8 = 6$. So $\tau = 6/5$.
:::

::: answer chk:scv-canonical
1. At $t = 0$ the point is $(1, 0, 0)$, $\boldsymbol{\gamma}' = (0, 1, 1)$ and $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (0, -1, 1)$. The normal plane is $y + z = 0$, and the osculating plane is $z = y$.
2. By @eq:scv-canonical the $\mathbf{B}$ coordinate of $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)$ is $\kappa\tau s^3/6 + O(s^4)$. It is negative for small $s > 0$, so the point lies on the side into which $-\mathbf{B}$ points.
3. The distance to the tangent line is the length of the part orthogonal to $\mathbf{T}$, that is, of $(\kappa s^2/2 + O(s^3))\mathbf{N} + O(s^3)\mathbf{B}$. This length is $\kappa s^2/2 + O(s^3)$.
:::

::: answer chk:scv-rigid-motions
1. The first map has the matrix with the rows $(0, 1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, of determinant $-1$, so it is improper. The second is a rotation by $\pi$ about the $z$-axis, of determinant $1$, followed by a translation, so it is proper.
2. No. The map $M(\mathbf{x}) = \lVert \mathbf{x} \rVert\,\mathbf{e}_1$ keeps the norms, but $M(\mathbf{e}_1) = M(\mathbf{e}_2)$ while $\lVert \mathbf{e}_1 - \mathbf{e}_2 \rVert = \sqrt{2}$.
3. The curve is the image of the twisted cubic under the reflection $(x, y, z) \mapsto (-x, y, z)$, which is improper. By @prop:scv-invariance its torsion at $t = 0$ is $-3$, the negative of the value in @ex:scv-twisted-cubic.
:::

::: answer chk:scv-linear-ode
1. $y_0 = 1$, $y_1 = 1 + s^2$, $y_2 = 1 + s^2 + s^4/2$, $y_3 = 1 + s^2 + s^4/2 + s^6/6$. These are the partial sums of $e^{s^2}$, and $(e^{s^2})' = 2se^{s^2}$.
2. The function $\mathbf{0}$ is a solution, and by @thm:scv-linear-ode it is the only one.
3. $Z = X - Y$ solves $Z' = A(s)Z$ with $Z(s_1) = \mathbf{0}$. Apply part 2 with $s_0 = s_1$.
:::

::: answer chk:scv-fundamental
1. By @cor:scv-helix-unique, the curves with $\kappa = 2$ and $\tau = 0$ are the circles of radius $1/2$, run at unit speed. The curves with $\kappa = 1$ and $\tau = -1$ are the helices with $r = 1/2$ and $c = -1/2$, which turn to the left, up to a proper rigid motion.
2. It gives $F(F')^{\mathsf T} = FF^{\mathsf T}K^{\mathsf T} = -PK$. Without it the system is $P' = KP + PK^{\mathsf T}$, and $I$ solves it only if $K + K^{\mathsf T} = 0$.
3. The torsion jumps at $0$, so the theorem does not apply on $\mathbb{R}$. Apply it on $(-\infty, 0]$ and on $[0, \infty)$, with the same point and frame at $0$. For $s \le 0$ the curve runs around a unit circle. For $s \ge 0$ it leaves the plane of the circle along a helix with $r = c = 1/2$, tangent to the circle at the joint. The curve is of class $C^2$ but not $C^3$ at $0$.
:::

::: answer chk:scv-special
1. Then $\rho' = 0$. Where $\tau \ne 0$, @eq:scv-spherical gives $\rho\tau = 0$, which is false. So $\tau = 0$ everywhere, the curve lies in a plane, and it is a circle in that plane. Its radius $1/\kappa$ is at most $r$.
2. No. By @ex:scv-twisted-cubic, $\tau/\kappa$ is $3/2$ at $t = 0$ and $3 \cdot 14^{3/2}/(38\sqrt{19}) \approx 0.95$ at $t = 1$, so it is not constant (@thm:scv-lancret).
3. All centres of curvature are the centre of the circle, so the evolute is one point. This agrees with @prop:scv-evolute-centres, whose condition $\kappa' \ne 0$ fails.
:::

::: answer chk:scv-numeric
1. The computed $\mathbf{B}$, normalized, need not be orthogonal to $\mathbf{T}$ and $\mathbf{N}$. The vector $\mathbf{T} \times \mathbf{N}$ is a unit vector orthogonal to both, and it makes the frame proper.
2. Here $\omega = 1$ and $L = 10^6 \cdot 0.01 = 10^4$, so the drift is about $10^4 \cdot 10^{-10}/72 \approx 1.4 \times 10^{-8}$.
:::

## Solutions

::: solution exr:scv-three-curves
1. $\boldsymbol{\gamma}' = 3(1 - t^2, 2t, 1 + t^2)$ has the length $3\sqrt{2}(1 + t^2)$, and $\kappa = \tau = 1/(3(1 + t^2)^2)$.
2. $\boldsymbol{\gamma}' = (e^t, -e^{-t}, \sqrt{2})$ has the length $e^t + e^{-t} = 2\cosh t$, and $\kappa = \sqrt{2}/(4\cosh^2 t)$, $\tau = -\kappa$.
3. $\boldsymbol{\gamma}' = (\sinh t, \cosh t, 1)$ has the length $\sqrt{2}\cosh t$, and $\kappa = \tau = 1/(2\cosh^2 t)$.

In each case $\tau/\kappa = \pm 1$ is constant, so all three are generalized helices, with $\theta = \pi/4$ or $3\pi/4$. The axes are $(0, 0, 1)$, $(1, -1, 0)/\sqrt{2}$ and $(0, 1, 0)$: for example, in the third case $\mathbf{T} \cdot (0, 1, 0) = 1/\sqrt{2}$.
:::

::: solution exr:scv-twisted-cubic-planes
At $t = 1$ the point is $(1, 1, 1)$, $\boldsymbol{\gamma}' = (1, 2, 3)$ and $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (6, -6, 2)$. So $\mathbf{T} \parallel (1, 2, 3)$, $\mathbf{B} \parallel (3, -3, 1)$ and $\mathbf{N} \parallel \mathbf{B} \times \mathbf{T} \parallel (-11, -8, 9)$. The osculating plane is $3x - 3y + z = 1$, the normal plane is $x + 2y + 3z = 6$, and the rectifying plane is $11x + 8y - 9z = 10$.
:::

::: solution exr:scv-rigid-matrix
1. The matrix $Q$ with the columns $\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$ carries $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ to them. So $M(x, y, z) = (z + 1, \, x + 2, \, y + 3)$. The matrix $Q$ permutes the coordinates cyclically, and $\det Q = 1$.
2. Let $Q = F_2^{\mathsf T}F_1$. It is a product of orthogonal matrices, so it is orthogonal, and $\det Q = \det F_2 \det F_1 = 1$ since both frames are proper. The vector $F_1\mathbf{T}_1$ has the entries $\mathbf{T}_1 \cdot \mathbf{T}_1$, $\mathbf{N}_1 \cdot \mathbf{T}_1$, $\mathbf{B}_1 \cdot \mathbf{T}_1$, so it is $\mathbf{e}_1$, and $Q\mathbf{T}_1 = F_2^{\mathsf T}\mathbf{e}_1 = \mathbf{T}_2$. In the same way $Q\mathbf{N}_1 = \mathbf{N}_2$ and $Q\mathbf{B}_1 = \mathbf{B}_2$, and $M(\mathbf{p}_1) = \mathbf{p}_2$. By @prop:scv-rigid-form every rigid motion is $\mathbf{x} \mapsto Q'\mathbf{x} + \mathbf{b}$. The images of a basis fix $Q'$, and the image of $\mathbf{p}_1$ then fixes $\mathbf{b}$, so $M$ is unique.
:::

::: solution exr:scv-evolute-parabola
For $\boldsymbol{\gamma}(t) = (t, t^2/2)$, $\boldsymbol{\gamma}' = (1, t)$ and $\boldsymbol{\gamma}'' = (0, 1)$, so $\kappa = (1 + t^2)^{-3/2}$ and $\mathbf{N} = (-t, 1)/\sqrt{1 + t^2}$. Then
$$ \mathbf{e} = (t, t^2/2) + (1 + t^2)(-t, 1) = (-t^3, \, 1 + 3t^2/2) . $$
From $x = -t^3$, $t^2 = \lvert x \rvert^{2/3}$, so $y = 1 + \tfrac32\lvert x \rvert^{2/3}$. Since $\mathbf{e}' = (-3t^2, 3t)$, the evolute is not regular only at $t = 0$, where it has a cusp at $(0, 1)$. This is the centre of curvature of the vertex, where $\kappa' = 0$.
:::

::: solution exr:scv-planar-det
1. By @thm:scv-any-parameter the torsion is $0$ everywhere, and the frame is defined everywhere. By the Frenet equations in the parameter $t$, $\mathbf{B}' = -\tau v\mathbf{N} = \mathbf{0}$, so $\mathbf{B}$ is a constant vector $\mathbf{B}_0$. Then $(\boldsymbol{\gamma} \cdot \mathbf{B}_0)' = \boldsymbol{\gamma}' \cdot \mathbf{B}_0 = 0$, and $\boldsymbol{\gamma}$ lies in a plane orthogonal to $\mathbf{B}_0$.
2. All derivatives of $e^{-1/t^2}$ tend to $0$ as $t \to 0$, so $\boldsymbol{\gamma}$ is of class $C^\infty$ with $\boldsymbol{\gamma}^{(k)}(0) = \mathbf{0}$ for $k \ge 2$. Its first coordinate is $t$, so it is regular. For $t > 0$ the three derivatives lie in the plane $z = 0$, and for $t < 0$ in the plane $y = 0$, so the determinant is $0$ there. At $t = 0$ the second derivative is $\mathbf{0}$. The points $(1, e^{-1}, 0)$, $(2, e^{-1/4}, 0)$ and $\mathbf{0}$ span the plane $z = 0$, since $e^{-1/4} \ne 2e^{-1}$, and $(-1, 0, e^{-1})$ is not in it. The hypothesis of part 1 fails at $t = 0$, where $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = \mathbf{0}$.
:::

::: solution exr:scv-cone-helix
Here $\boldsymbol{\gamma}' = (\cos t - t\sin t, \, \sin t + t\cos t, \, 1)$ and $\lVert \boldsymbol{\gamma}' \rVert^2 = 2 + t^2$. The formulas of @thm:scv-any-parameter give
$$ \kappa = \frac{\sqrt{t^4 + 5t^2 + 8}}{(t^2 + 2)^{3/2}} , \qquad \tau = \frac{t^2 + 6}{t^4 + 5t^2 + 8} . $$
At $t = 0$, $\tau/\kappa = 3/4$, and at $t = 1$ it is $\tfrac12 \cdot 3^{3/2}/\sqrt{14} \approx 0.69$. By @thm:scv-lancret the curve is not a generalized helix.
:::

::: solution exr:scv-log-spiral
Write $\mathbf{T} = (\cos\theta, \sin\theta)$. Then $\mathbf{T}' = \theta'(-\sin\theta, \cos\theta)$, so a curve that turns to the left has $\kappa = \theta'$. With $\theta(1) = 0$ this gives $\theta = \ln s$. Integration gives
$$ \boldsymbol{\beta}(s) = \frac{s}{2}\big(\cos\ln s + \sin\ln s, \, \sin\ln s - \cos\ln s\big) = \frac{s}{\sqrt2}\big(\cos(\ln s - \tfrac{\pi}{4}), \, \sin(\ln s - \tfrac{\pi}{4})\big) , $$
and the derivative is $(\cos\ln s, \sin\ln s)$, with $\boldsymbol{\beta}(1) = \tfrac12(1, -1)$. In polar coordinates $r = s/\sqrt{2}$ and $\varphi = \ln s - \pi/4$, so $r = (e^{\pi/4}/\sqrt{2})\,e^{\varphi}$. By @thm:scv-fundamental with $\tau = 0$, this is the only such curve in the plane.
:::

::: solution exr:scv-sphere-curvature
Let $\mathbf{y} = \boldsymbol{\beta} - \mathbf{c}$. As in the proof of @thm:scv-spherical, $\mathbf{T} \cdot \mathbf{y} = 0$ and $\mathbf{N} \cdot \mathbf{y} = -\rho$. So $r^2 = \rho^2 + (\mathbf{B} \cdot \mathbf{y})^2 \ge \rho^2$, and $\kappa \ge 1/r$. If $\kappa = 1/r$ everywhere, then $\mathbf{B} \cdot \mathbf{y} = 0$ and $\mathbf{c} = \boldsymbol{\beta} + r\mathbf{N}$. Differentiating, $\mathbf{0} = \mathbf{T} + r(-\kappa\mathbf{T} + \tau\mathbf{B}) = r\tau\mathbf{B}$, so $\tau = 0$. The curve is a circle of radius $r$ in a plane through $\mathbf{c}$, a great circle. A great circle has $\kappa = 1/r$.
:::

::: solution exr:scv-exp-skew
The transpose of the series is the series of $K^{\mathsf T} = -K$, so $\exp(K)^{\mathsf T} = \exp(-K)$. Since $K$ and $-K$ commute, $\exp(K)\exp(-K) = \exp(0) = I$ (@exr:dyn-exp-sum). So $\exp(K)$ is orthogonal. The function $t \mapsto \det\exp(tK)$ is continuous on $[0, 1]$, takes the values $\pm 1$ and is $1$ at $t = 0$, so it is $1$ at $t = 1$. The series can be differentiated term by term, which gives $F' = K\exp((s - s_0)K)F_0 = KF$.

For constant $\kappa$ and $\tau$, let $\omega = \sqrt{\kappa^2 + \tau^2}$. Then $K^3 = -\omega^2 K$, and the series sums to
$$ \exp(uK) = I + \frac{\sin\omega u}{\omega}K + \frac{1 - \cos\omega u}{\omega^2}K^2 . $$
The first row of $K^2$ is $(-\kappa^2, 0, \kappa\tau)$. So the tangent of the helix is
$$ \mathbf{T}(s) = \mathbf{T}_0 + \frac{\kappa\sin\omega u}{\omega}\mathbf{N}_0 + \frac{1 - \cos\omega u}{\omega^2}(-\kappa^2\mathbf{T}_0 + \kappa\tau\mathbf{B}_0) , \qquad u = s - s_0 , $$
and the vector $\tau\mathbf{T} + \kappa\mathbf{B}$, the kernel of $K$, is constant: it is the direction of the axis.
:::

::: solution exr:scv-cylinder
Since $(\boldsymbol{\beta} \cdot \mathbf{u})' = \cos\theta$, $\boldsymbol{\beta} \cdot \mathbf{u} = s\cos\theta + c_0$. Then $\boldsymbol{\beta}_\perp' = \mathbf{T} - \cos\theta\,\mathbf{u}$, of length $\sqrt{1 - \cos^2\theta} = \sin\theta$, and $\boldsymbol{\beta}_\perp'' = \kappa\mathbf{N}$, since $\mathbf{N} \cdot \mathbf{u} = 0$. These two vectors are orthogonal, so the curvature of $\boldsymbol{\beta}_\perp$ is $\kappa\sin\theta/\sin^3\theta = \kappa/\sin^2\theta$. Now $\boldsymbol{\beta} = \boldsymbol{\beta}_\perp + (s\cos\theta + c_0)\mathbf{u}$ lies on the cylinder through the plane curve $\boldsymbol{\beta}_\perp$ with the direction $\mathbf{u}$. If $\kappa$ is constant, $\boldsymbol{\beta}_\perp$ has constant curvature, so it is a circle, and $\boldsymbol{\beta}$ is a circular helix.
:::

::: solution exr:scv-osculating-sphere
Let $\mathbf{y} = \boldsymbol{\beta} - \mathbf{c}$. Then $f' = 2\mathbf{T} \cdot \mathbf{y}$, $f'' = 2(\kappa\mathbf{N} \cdot \mathbf{y} + 1)$ and $f''' = 2(\kappa'\mathbf{N} \cdot \mathbf{y} - \kappa^2\mathbf{T} \cdot \mathbf{y} + \kappa\tau\mathbf{B} \cdot \mathbf{y})$. At $s_0$ the three are $0$ exactly when $\mathbf{T} \cdot \mathbf{y} = 0$, $\mathbf{N} \cdot \mathbf{y} = -\rho$ and $\mathbf{B} \cdot \mathbf{y} = \kappa'\rho/(\kappa\tau)$. With $\kappa' = -\rho'\kappa^2$, the last value is $-\rho'\sigma$. So $\mathbf{y} = -\rho\mathbf{N} - \rho'\sigma\mathbf{B}$, which is the claim.
:::

::: solution exr:scv-bertrand
1. Let $\bar{\boldsymbol{\beta}} = \boldsymbol{\beta} + a\mathbf{N}$ be a mate. As in the text, $a$ is constant and $\bar{\boldsymbol{\beta}}' = (1 - a\kappa)\mathbf{T} + a\tau\mathbf{B}$. So $\bar{\mathbf{T}}$ lies in the plane of $\mathbf{T}$ and $\mathbf{B}$, and $\bar{\mathbf{T}}'$ is parallel to $\bar{\mathbf{N}} = \pm\mathbf{N}$. Then $(\mathbf{T} \cdot \bar{\mathbf{T}})' = \kappa\mathbf{N} \cdot \bar{\mathbf{T}} + \mathbf{T} \cdot \bar{\mathbf{T}}' = 0$. So $\bar{\mathbf{T}} = \cos\varphi\,\mathbf{T} + \sin\varphi\,\mathbf{B}$ with a constant $\varphi$, and $(1 - a\kappa)\sin\varphi = a\tau\cos\varphi$. If $\sin\varphi = 0$, then $a\tau = 0$, which is false. So $a\kappa + b\tau = 1$ with $b = a\cot\varphi$. Conversely, let $a\kappa + b\tau = 1$ and $\bar{\boldsymbol{\beta}} = \boldsymbol{\beta} + a\mathbf{N}$. Then $\bar{\boldsymbol{\beta}}' = \tau(b\mathbf{T} + a\mathbf{B})$, so $\bar{\mathbf{T}} = \pm(b\mathbf{T} + a\mathbf{B})/\sqrt{a^2 + b^2}$, and $\bar{\mathbf{T}}'$ is a multiple of $(b\kappa - a\tau)\mathbf{N}$. Where $b\kappa \ne a\tau$, $\bar\kappa > 0$ and $\bar{\mathbf{N}} = \pm\mathbf{N}$.
2. For a helix $\kappa$ and $\tau$ are constant. Each $a \ne 0$ gives $b = (1 - a\kappa)/\tau$, and $b\kappa \ne a\tau$ unless $a = \kappa/(\kappa^2 + \tau^2) = r$. For $a = r$ the curve $\boldsymbol{\beta} + r\mathbf{N}$ is the axis of the helix, a line. Every other $a \ne 0$ gives a mate, a coaxial helix.
:::

::: solution exr:scv-unique-direct
By the Frenet equations for both curves,
$$ f' = \kappa\mathbf{N}_1 \cdot \mathbf{T}_2 + \kappa\mathbf{T}_1 \cdot \mathbf{N}_2 + (-\kappa\mathbf{T}_1 + \tau\mathbf{B}_1) \cdot \mathbf{N}_2 + \mathbf{N}_1 \cdot (-\kappa\mathbf{T}_2 + \tau\mathbf{B}_2) - \tau\mathbf{N}_1 \cdot \mathbf{B}_2 - \tau\mathbf{B}_1 \cdot \mathbf{N}_2 , $$
and the terms cancel in pairs. So $f = f(s_0) = 3$. Each of the three dot products of unit vectors is at most $1$, so each is $1$, and $\mathbf{T}_1 = \mathbf{T}_2$, $\mathbf{N}_1 = \mathbf{N}_2$, $\mathbf{B}_1 = \mathbf{B}_2$. Then $\boldsymbol{\beta}_1' = \boldsymbol{\beta}_2'$, and the curves agree at $s_0$, so they are equal.
:::

::: solution exr:scv-rebuild-compute
At $t = 0$ the point is $(1, 0, 0)$ and the frame is $\mathbf{T} = (0, 1, 1)/\sqrt2$, $\mathbf{N} = (1, 0, 0)$, $\mathbf{B} = (0, 1, -1)/\sqrt2$. The end $s = 5$ is $t = \operatorname{arsinh}(5/\sqrt2)$, the point $(3.674235, 3.535534, 1.975437)$. The test `TestRebuildCatenaryHelix` gives these errors at the end.

| $n$ | $h$ | error |
| --- | --- | --- |
| $25$ | $0.2$ | $4.84 \times 10^{-6}$ |
| $50$ | $0.1$ | $3.16 \times 10^{-7}$ |
| $100$ | $0.05$ | $2.02 \times 10^{-8}$ |

The ratios are $15.3$ and $15.7$, close to $2^4$, so the method has the order $4$.
:::

::: solution exr:scv-lean
The first two parts are the orthogonality of @prop:cross-orthogonal, which Mathlib states as `dot_self_cross` and `dot_cross_self`. The third part uses `cross_dot_cross`, the identity $(\mathbf{a} \times \mathbf{b}) \cdot (\mathbf{c} \times \mathbf{d}) = (\mathbf{a} \cdot \mathbf{c})(\mathbf{b} \cdot \mathbf{d}) - (\mathbf{a} \cdot \mathbf{d})(\mathbf{b} \cdot \mathbf{c})$:

```lean
open Matrix

example (T N : Fin 3 → ℝ) (hT : T ⬝ᵥ T = 1) (hN : N ⬝ᵥ N = 1) (hTN : T ⬝ᵥ N = 0) :
    (T ×₃ N) ⬝ᵥ T = 0 ∧ (T ×₃ N) ⬝ᵥ N = 0 ∧ (T ×₃ N) ⬝ᵥ (T ×₃ N) = 1 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [dotProduct_comm]
    exact dot_self_cross T N
  · rw [dotProduct_comm]
    exact dot_cross_self T N
  · rw [cross_dot_cross, hT, hN, dotProduct_comm N T, hTN]
    ring
```

With $\mathbf{a} = \mathbf{c} = \mathbf{T}$ and $\mathbf{b} = \mathbf{d} = \mathbf{N}$ it is part 2 of @prop:cross-orthogonal: $\lVert \mathbf{T} \times \mathbf{N} \rVert^2 = 1 \cdot 1 - 0^2 = 1$.
:::

::: solution exr:scv-frenet-paper
Frenet writes $a, b, c$ for the cosines of the tangent, $\lambda, \mu, \nu$ for those of the principal normal and $\alpha, \beta, \gamma$ for those of the axis of the osculating plane, our binormal. His $\omega$ and $u$ are the angles between neighbouring tangents and between neighbouring osculating planes. He finds $d\lambda = \alpha u - a\omega$, and the same with $\mu, b, \beta$ and $\nu, c, \gamma$. With $\omega = ds/\rho$ and $u = ds/r$, where $\rho$ and $r$ are the radii of the first and the second curvature, this is $\mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B}$. He adds that $d\lambda^2 + d\mu^2 + d\nu^2 = \omega^2 + u^2$, which Lancret had found in another way. In our notation it says $\lVert \mathbf{N}' \rVert^2 = \kappa^2 + \tau^2$. The paper also finds the centre and the radius of the osculating sphere, as in @exr:scv-osculating-sphere.
:::

::: solution exr:scv-serret-paper
Serret writes $d\varepsilon$ and $d\eta$ for the angles of contingence and of torsion, and $\rho = ds/d\varepsilon$, $r = ds/d\eta$ for the radii of curvature and of torsion. He finds $d\cos\alpha = \cos\xi\,ds/\rho$, $d\cos\lambda = \cos\xi\,ds/r$ and $d\cos\xi = -(\cos\alpha\,d\varepsilon + \cos\lambda\,d\eta)$, with the same formulas for the other two axes. So $\mathbf{T}' = \mathbf{N}/\rho$, $\mathbf{B}' = \mathbf{N}/r$ and $\mathbf{N}' = -\mathbf{T}/\rho - \mathbf{B}/r$. These are the Frenet equations with $\tau = -1/r$: his torsion has the opposite sign to ours. He also proves that $d\cos\lambda/d\cos\alpha = \rho/r$ for every fixed line, the ratio of the first curvature to the second. He says that some of the results were in a letter to Liouville, written about two years before. Liouville printed it in his notes to the fifth edition of Monge's *Application de l'Analyse à la Géométrie*.
:::

::: solution exr:scv-bertrand-paper
The surfaces whose generators are the principal normals of infinitely many curves are the helicoids with a director plane. Such a surface is swept by a line that meets an axis at a right angle while it turns and rises uniformly. Their curves are the helices with that axis and pitch, as in part 2 of @exr:scv-bertrand. Bertrand finds that a curve has a mate exactly when a linear relation with constant coefficients holds between $1/\rho$ and $1/R$, his two curvatures, and $a$ is the constant distance between the mates. This is $a\kappa + b\tau = 1$. When his constant is $0$ the relation becomes $\rho = a$: the curves of constant curvature have mates, and the mate is the curve of their centres of curvature. He credits this case to Bouquet. He also shows that the principal normals of a curve never form a surface of the second degree.
:::
