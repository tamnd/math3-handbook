---
title: Exercises
---

::: exercise exr:frb-contact-forms {level=1}
Compute $\theta \wedge d\theta$ for $\theta = dz - x \, dy + y \, dx$ and for $\theta = dz - \frac{1}{2}(x \, dy - y \, dx)$. Which of them are contact forms? Show that the second does not change under the rotations about the $z$-axis.
:::

::: exercise exr:frb-sphere-rank {level=1}
Let $\mathcal{D}_p = p^\perp$ on $\mathbb{R}^n \setminus \{0\}$. Find its rank, and give a local frame near $(0, \dots, 0, 1)$ with @eq:frb-kernel-frame.
:::

::: exercise exr:frb-which-involutive {level=1}
Which of $\ker dz$, $\ker(dz + x \, dx)$ and $\ker(dz + x \, dy)$ on $\mathbb{R}^3$ are involutive? Find the integral surfaces of those that are.
:::

::: exercise exr:frb-graph-frame {level=2}
Let $h$ be smooth on $\mathbb{R}^2$, and let $\mathcal{D}$ be the plane field of the tangent planes of the surfaces $z = h(x, y) + c$.

1. Show that $X = \partial/\partial x + h_x \, \partial/\partial z$ and $Y = \partial/\partial y + h_y \, \partial/\partial z$ are a frame of $\mathcal{D}$ with $[X, Y] = 0$.
2. The frame $L_x, L_y$ of the planes $p^\perp$ near $(0, 0, 1)$ does not commute. Explain why its bracket still lies in the planes, with @thm:frb-integrable-involutive.
:::

::: exercise exr:frb-radial-planes {level=2}
1. Prove that the planes orthogonal to the radial field $x \, \partial/\partial x + y \, \partial/\partial y + z \, \partial/\partial z$ on $\mathbb{R}^3 \setminus \{0\}$ are involutive, with @prop:frb-form-criterion.
2. Are the planes orthogonal to $-y \, \partial/\partial x + x \, \partial/\partial y + \partial/\partial z$ on $\mathbb{R}^3$ involutive?
:::

::: exercise exr:frb-steering {level=2}
A car with a steering angle $\psi$ has the configurations $(x, y, \varphi, \psi)$ with $\lvert \psi \rvert < \pi/2$. For a wheelbase $\ell > 0$, its drive and steer fields are
$$ V = \cos\varphi \, \frac{\partial}{\partial x} + \sin\varphi \, \frac{\partial}{\partial y} + \frac{\tan\psi}{\ell} \frac{\partial}{\partial \varphi} , \qquad S = \frac{\partial}{\partial \psi} . $$
Compute $[V, S]$ and $[V, [V, S]]$, and show that $V$, $S$ and these two brackets span the tangent space at each point. What does @thm:frb-chow say?
:::

::: exercise exr:frb-compat-exp {level=2}
Show that $u_x = u$, $u_y = u$ satisfies @eq:frb-compatibility, and find the solution through $(0, 0, c)$ by the method of @prop:frb-total-equation. Is $u_x = u$, $u_y = 2u$ compatible?
:::

::: exercise exr:frb-rank-two {level=3}
Give a direct proof of @thm:frb-frobenius for an involutive plane field $\mathcal{D}$ near $0$ in $\mathbb{R}^3$.

1. Use @thm:vff-flow-box to get coordinates with a field $\partial/\partial y^1$ in $\mathcal{D}$, and a second field $Y = a \, \partial/\partial y^2 + b \, \partial/\partial y^3$ in $\mathcal{D}$ with $(a, b) \ne 0$.
2. Show that $[\partial/\partial y^1, Y]$ is a multiple of $Y$, and conclude that the line spanned by $(a, b)$ does not depend on $y^1$.
3. Straighten the field $a \, \partial/\partial y^2 + b \, \partial/\partial y^3$ at $y^1 = 0$ in the plane of $(y^2, y^3)$, and finish the proof.
:::

::: exercise exr:frb-two-forms {level=3}
Let $\theta^1$ and $\theta^2$ be $1$-forms on $M$ that are independent at each point, and let $\mathcal{D} = \ker\theta^1 \cap \ker\theta^2$. Prove that $\mathcal{D}$ is involutive if and only if $d\theta^a \wedge \theta^1 \wedge \theta^2 = 0$ for $a = 1, 2$. Show that this is @eq:frb-differential-ideal for two forms.
:::

::: exercise exr:frb-leaf-space {level=3}
Let $\mathcal{D}$ be the Kronecker distribution of @prop:frb-kronecker-leaves, and let $T^2/\mathcal{D}$ be the set of its leaves, with the quotient topology.

1. For rational $\alpha$, show that $T^2/\mathcal{D}$ is homeomorphic to a circle.
2. For irrational $\alpha$, show that the only open sets of $T^2/\mathcal{D}$ are the empty set and the whole space.
3. Show that for irrational $\alpha$ there is no smooth function on $T^2$ that is constant on each leaf, other than the constants.
:::

::: exercise exr:frb-frobenius1877 {level=4 source=frobenius1877}
Frobenius treated the problem of Pfaff: to write a $1$-form with as few functions as possible [@frobenius1877].

1. Show that if $\theta = g \, dh$ with $g \ne 0$, then $\theta \wedge d\theta = 0$.
2. Conversely, let $\theta$ have no zero and $\theta \wedge d\theta = 0$. Show that $\theta = g \, dh$ near each point, with a flat chart of $\ker\theta$.
3. Show that $dz - y \, dx$ is not of the form $g \, dh$ near any point, but that it is of the form $dh_1 - h_2 \, dh_3$.
:::

::: exercise exr:frb-deahna1840 {level=4 source=deahna1840}
Deahna gave the first proof that a Pfaffian equation with the right conditions has integral manifolds [@deahna1840]. In $\mathbb{R}^3$, the equation $a \, dx + b \, dy + c \, dz = 0$ was known to have integral surfaces when it has an integrating factor.

1. Show that $\theta \wedge d\theta = 0$ for $\theta = a \, dx + b \, dy + c \, dz$ says $F \cdot \operatorname{curl} F = 0$ with $F = (a, b, c)$.
2. Check this condition for $\theta = yz \, dx + 2xz \, dy + 3xy \, dz$, and find a function $\mu$ with $\mu\theta$ exact where $xyz \ne 0$. What are the integral surfaces?
3. Show that a $\theta$ with no zero and $\theta \wedge d\theta = 0$ has an integrating factor near each point, with @exr:frb-frobenius1877.
:::

::: exercise exr:frb-reeb1952 {level=4 source=reeb1952}
Reeb studied the leaves near a compact leaf [@reeb1952]. His stability theorem says that a compact leaf with finite fundamental group has a neighbourhood that is a union of compact leaves.

1. In the Reeb foliation of the solid torus, show that each interior leaf is the image of an injective immersion of the open disc whose closure contains the boundary torus.
2. Take the arc $x \in [0, 1]$, $y = 0$, $z = 0$, transverse to the leaves. Follow a leaf from the point $(x_0, 0, 0)$ once around the torus, and find where it next meets the arc.
3. Explain why the torus leaf does not contradict the stability theorem.
:::

::: exercise exr:frb-chow1939 {level=4 source=chow1939}
Chow proved @thm:frb-chow for systems of linear partial differential equations [@chow1939]. Prove it by hand for the contact planes.

1. Show that a curve tangent to $\ker(dz - y \, dx)$ from $(0, 0, 0)$ reaches each point $(a, b, c)$. Use a segment of the shadow from $(0, 0)$ to $(a, b)$ and a loop of the right area.
2. Show that for an involutive $\mathcal{D}$ the points reached from $p$ by curves tangent to $\mathcal{D}$ lie in the leaf through $p$.
3. On $\mathbb{R}^3$, find a distribution of rank $2$ that is neither involutive nor bracket generating at every point.
:::

::: exercise exr:frb-compute-surface {level=2 compute=true}
Use `SolveXY` and `SolveYX` of the package `examples/G4/frobenius`.

1. For $u_x = yu$, $u_y = xu$, $u(0, 0) = 1$, compare the two orders with $e^{ab}$ on a grid of points $(a, b)$ in $[-1, 1]^2$. How does the error change with the number of steps?
2. For the contact planes $z_x = y$, $z_y = 0$, tabulate the difference of the two orders at $(a, b)$, and compare it with $ab$.
3. For $u_x = u$, $u_y = x$, which is not compatible, compute the difference of the two orders at $(a, b)$ for small $a$ and $b$. Show that `SolveXY` minus `SolveYX` is $-ab$ times the defect $f_y + f_u g - g_x - g_u f$ at $0$, up to terms of higher order, and check the same rule in part 2.
:::

::: exercise exr:frb-lean {level=2 lean=true}
The Jacobi identity @eq:vff-jacobi, in the form $[U, [V, W]] = [[U, V], W] + [V, [U, W]]$, says that bracketing with $U$ is a derivation of the bracket. In Mathlib this is `VectorField.leibniz_identity_lieBracket`, for fields $E \to E$ on a normed space. Prove the statement below with it, in a file that opens the namespace `VectorField`.

```lean
example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {U V W : E → E} {x : E}
    (hU : ContDiffAt ℝ 2 U x) (hV : ContDiffAt ℝ 2 V x) (hW : ContDiffAt ℝ 2 W x) :
    lieBracket ℝ U (lieBracket ℝ V W) x =
      lieBracket ℝ (lieBracket ℝ U V) W x + lieBracket ℝ V (lieBracket ℝ U W) x := by
  sorry
```
:::

::: lean exr:frb-lean
:::
