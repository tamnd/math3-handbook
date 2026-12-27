---
title: Exercises
---

::: exercise exr:nwtn-center-of-mass {level=1}
Three points of masses $1$, $2$ and $3$ start at $(0, 0, 0)$, $(3, 0, 0)$ and $(0, 2, 0)$ with the velocities $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$. They form a closed system, with forces in opposite pairs. Find their center of mass at each time $t$.
:::

::: exercise exr:nwtn-escape-speed {level=1}
Let $m = k = 1$. Find the escape speed at $r = 4$. A point starts at $r = 4$ with the speed $1$ in a direction off the line through the center. Find its speed far from the center.
:::

::: exercise exr:nwtn-circular-energy {level=1}
Show that a circular orbit of radius $r_0$ in the Kepler problem has $E = U/2 = -k/(2r_0)$, and that its kinetic energy is $-E$.
:::

::: exercise exr:nwtn-equal-masses {level=1}
Two points of mass $m$ attract each other with $U = -Gm^2/r$. They run on one circle of radius $R$ about their center of mass. Show that the period is $4\pi\sqrt{R^3/(Gm)}$.
:::

::: exercise exr:nwtn-central-planar {level=2}
Prove part 3 of @prop:nwtn-central-planar: if $\mathbf{M} = \mathbf{0}$, the motion lies on a line through $\mathbf{0}$.
:::

::: exercise exr:nwtn-third-law {level=2}
Prove $T = 2\pi\sqrt{ma^3/k}$ in @prop:nwtn-third-law from @cor:nwtn-areal and the area $\pi ab$ of the ellipse.
:::

::: exercise exr:nwtn-hyperbola {level=2}
In @fig:nwtn-conics the start with $v = 1.6$ gives a hyperbola. Find $E$, $e$, the speed $v_\infty$ far from the center and the impact parameter $M/v_\infty$. Show that the velocity turns by the angle $\chi$ with $\sin(\chi/2) = 1/e$, and compute $\chi$.
:::

::: exercise exr:nwtn-virial {level=2}
For a bounded Kepler orbit with $M > 0$, let $\langle f \rangle$ be the mean of $f$ over one period. Differentiate $m\,\mathbf{x} \cdot \mathbf{x}'$ to show $2\langle \frac12 m\lvert\mathbf{x}'\rvert^2 \rangle = -\langle U \rangle$. Find both means for the running orbit.
:::

::: exercise exr:nwtn-galilean-dimension {level=2}
Write $g(s, \mathbf{u}, \mathbf{b}, R)$ for the map @eq:nwtn-galilean. Find the parameters of $g(s, \mathbf{u}, \mathbf{b}, R) \circ g(s', \mathbf{u}', \mathbf{b}', R')$ and of $g(s, \mathbf{u}, \mathbf{b}, R)^{-1}$. With (G4, @prop:sie-orthogonal-group), show that the Galilean group is a manifold of dimension 10 on which the product and the inverse are smooth.
:::

::: exercise exr:nwtn-quartic {level=2}
A unit mass moves in $U(x) = x^4/4$ with $E = 1/4$. Show that its period is $4K(1/\sqrt2)$, the period of the pendulum of amplitude $\pi/2$ in @prop:nwtn-pendulum-period. Substitute $x = \cos\varphi$.
:::

::: exercise exr:nwtn-runge-lenz {level=3}
Prove part 1 of @thm:nwtn-runge-lenz. Use the rule $\mathbf{a} \times (\mathbf{b} \times \mathbf{c}) = \mathbf{b}(\mathbf{a} \cdot \mathbf{c}) - \mathbf{c}(\mathbf{a} \cdot \mathbf{b})$ of (A1, @exr:double-cross).
:::

::: exercise exr:nwtn-pendulum-elliptic {level=3}
Let $T(A) = 4K(\sin(A/2))$ as in @prop:nwtn-pendulum-period. Show that $T$ is increasing on $(0, \pi)$, that $T(A) > 2\pi$, that $T(A) \to \infty$ as $A \to \pi$, and that $T(A) = 2\pi(1 + A^2/16) + O(A^4)$.
:::

::: exercise exr:nwtn-rosette {level=3}
Let $U = -k/r + c/r^2$ with $k > 0$, and $M^2 + 2mc > 0$. Show that $u = 1/r$ solves $\ddot u + \gamma^2 u = mk/M^2$ with $\gamma^2 = 1 + 2mc/M^2$. Show that on a bounded orbit that is not a circle the nearest point turns by $2\pi/\gamma - 2\pi$ in each turn. For the field of @fig:nwtn-rosette, find $\gamma^2$, $r_{\max}$ and this angle.
:::

::: exercise exr:nwtn-kepler-contraction {level=3}
Let $0 \le e < 1$ and $\varphi(u) = \ell + e\sin u$. Show that $\lvert \varphi(u) - \varphi(v) \rvert \le e\lvert u - v \rvert$, and that $u_{j+1} = \varphi(u_j)$ converges to the solution $u^*$ of Kepler's equation from each $u_0$. For $u_0 = \ell$ show $\lvert u_j - u^* \rvert \le e^{j+1}$. How many steps does this bound need for $10^{-12}$ when $e = 0.44$?
:::

::: exercise exr:nwtn-bertrand {level=4 source=bertrand1873}
Prove @thm:nwtn-bertrand along the hints of [@arnold1989, §8]. Let $m = 1$ and $W(x) = x^2/2 + U(M/x)$.

1. Show that the angle from one nearest point to the next is $\Phi = 2\int_{x_1}^{x_2} dx/\sqrt{2(E - W(x))}$, where $W(x_1) = W(x_2) = E$.
2. Show that for orbits close to the circle of radius $r$ it tends to $\Phi_c = 2\pi\sqrt{U'/(3U' + rU'')}$.
3. When all bounded orbits with $M > 0$ close, take as given that not all are circles and $\Phi$ is the same for all. Show that $U = ar^\alpha$ with $\alpha > -2$, $\alpha \ne 0$, or $U = b\log r$, and $\Phi_c = 2\pi/\sqrt{\alpha + 2}$.
4. Show that $\Phi \to \pi$ as $E \to \infty$ for $\alpha > 0$, and $\Phi \to 2\pi/(2 + \alpha)$ as $E \to 0$ for $\alpha < 0$. Conclude.
:::

::: exercise exr:nwtn-newton-areas {level=4 source=newton1687}
Newton proved the law of areas with a polygon [@newton1687, Book I, Prop. 1]. A body moves uniformly for the time $h$, gets a kick toward the center $\mathbf{0}$, moves uniformly again, and so on: $\mathbf{x}_{j+1} = \mathbf{x}_j + h\mathbf{v}_j$ and $\mathbf{v}_j = \mathbf{v}_{j-1} + c_j\mathbf{x}_j$ with numbers $c_j$.

1. Show that $\mathbf{x}_j \times \mathbf{v}_j$ is the same for all $j$, so the triangles $\mathbf{0}\mathbf{x}_j\mathbf{x}_{j+1}$ have equal areas.
2. Give Newton's form of the argument with parallel lines and triangles of equal base and height.
3. Prove the converse in the smooth case, Book I, Prop. 2: if $\mathbf{M}$ is constant and $\mathbf{x} \ne \mathbf{0}$, the force is parallel to $\mathbf{x}$.
:::

::: exercise exr:nwtn-compute {level=2 compute=true}
With `OrbitElements` and `Step` of the package `kepler`, integrate the running orbit for ten periods with $h = T/1000$ and $h = T/4000$. Check $T = 14.993321$, and find the largest change of $\mathbf{A}$ and of $E$ and the distance from the start after ten periods. How do they scale with $h$?
:::

::: exercise exr:nwtn-lean-torque {level=2 lean=true}
In Mathlib, `crossProduct x y` is the cross product of `x y : Fin 3 → ℝ`, bilinear in `x` and `y`, and `cross_self` says `crossProduct x x = 0`. Prove the step $\mathbf{x} \times (c\mathbf{x}) = \mathbf{0}$ of @prop:nwtn-central-planar.

```lean
example (x : Fin 3 → ℝ) (c : ℝ) : crossProduct x (c • x) = 0 := by
  sorry
```
:::

::: lean exr:nwtn-lean-torque
:::
