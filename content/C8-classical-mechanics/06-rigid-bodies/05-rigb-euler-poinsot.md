---
title: The free body
---

The motion of a free body about a fixed point is called the **Euler-Poinsot motion**. Its two integrals show it almost without computing. In this section $\mathbb{I}$ is positive definite and the axes are principal axes.

## Polhodes

By @prop:rigb-integrals the vector $\mathbf{M}(t)$ stays on the sphere $\lvert\mathbf{M}\rvert = \text{const}$. It also stays on the ellipsoid $M_1^2/I_1 + M_2^2/I_2 + M_3^2/I_3 = 2E$. So it moves on the intersection.

::: definition def:rigb-polhode (Polhode)
A **polhode** is the curve in the body frame along which $\mathbf{M}(t)$ moves, for a solution of Euler's equations that is not constant. The curves of $\boldsymbol{\Omega} = \mathbb{I}^{-1}\mathbf{M}$ have the same name.
:::

::: lean def:rigb-polhode
:::

Let $I_1 < I_2 < I_3$ and $\mathbf{M} \ne \mathbf{0}$. On the sphere, $2E$ lies between $\lvert\mathbf{M}\rvert^2/I_3$, at $\pm\lvert\mathbf{M}\rvert\mathbf{e}_3$, and $\lvert\mathbf{M}\rvert^2/I_1$, at $\pm\lvert\mathbf{M}\rvert\mathbf{e}_1$. @fig:rigb-polhodes shows the curves. Those with $2E > \lvert\mathbf{M}\rvert^2/I_2$ go around the first axis, and those with $2E < \lvert\mathbf{M}\rvert^2/I_2$ go around the third axis. For $2E = \lvert\mathbf{M}\rvert^2/I_2$, subtract $\lvert\mathbf{M}\rvert^2/I_2$ from $2E$:
$$ \Bigl(\frac1{I_1} - \frac1{I_2}\Bigr)M_1^2 = \Bigl(\frac1{I_2} - \frac1{I_3}\Bigr)M_3^2 . $$ {#eq:rigb-separatrix}
These are two planes through the second axis. They cut the sphere in two great circles, which meet at $\pm\lvert\mathbf{M}\rvert\mathbf{e}_2$. The four arcs between the two points are the [[separatrix|separatrices]].

::: figure fig:rigb-polhodes {fig=c8-rigb-polhodes width=0.7}
The polhodes of the body $I = (1, 2, 3)$ on the sphere $\lvert\mathbf{M}\rvert = 1$. The curves around the first and the third axis are closed. The four thick arcs are the separatrices of @eq:rigb-separatrix, and they lead from one end of the middle axis to the other.
:::

## Stationary rotations

::: proposition prop:rigb-stationary (Rotations about a fixed axis)
A solution of Euler's equations is constant exactly when $\boldsymbol{\Omega} = \mathbf{0}$ or $\boldsymbol{\Omega}$ lies on a principal axis. Then $R(t) = R(0)e^{t\hat{\boldsymbol{\Omega}}}$: the body turns with a constant rate about an axis that is fixed in space and in the body.
:::

::: lean prop:rigb-stationary
:::

The proof is @exr:rigb-stationary. If $I_1 < I_2 < I_3$, there are three axes. If two moments are equal, each nonzero vector in their plane is an eigenvector of $\mathbb{I}$, so each axis in the plane is a principal axis. The polhodes in @fig:rigb-polhodes suggest which axes are stable.

::: theorem thm:rigb-stability (Stable and unstable axes)
Let $I_1 < I_2 < I_3$ and $c \ne 0$. As equilibria of Euler's equations, $(c, 0, 0)$ and $(0, 0, c)$ are stable, and $(0, c, 0)$ is unstable.
:::

::: proof
First axis, $\mathbf{p} = (c, 0, 0)$. The function
$$ V = \bigl(\lvert\mathbf{M}\rvert^2 - 2I_1E\bigr) + (2E - I_1c^2)^2 , \qquad \lvert\mathbf{M}\rvert^2 - 2I_1E = I_2(I_2 - I_1)\Omega_2^2 + I_3(I_3 - I_1)\Omega_3^2 , $$
is constant on solutions, $V \ge 0$ and $V(\mathbf{p}) = 0$. If $V = 0$, then $\Omega_2 = \Omega_3 = 0$ and $\Omega_1^2 = c^2$. So $\mathbf{p}$ is the only zero of $V$ in the ball of radius $\lvert c\rvert$ about $\mathbf{p}$. Thus $V$ is a Lyapunov function (@def:lyap-function), and $\mathbf{p}$ is stable by @thm:lyap-stability. For the third axis use $2I_3E - \lvert\mathbf{M}\rvert^2$ in the same way.

Second axis, $\mathbf{p} = (0, c, 0)$. Let $c > 0$, and let $V = -\Omega_1\Omega_3$. By @eq:rigb-euler-components,
$$ V' = \Omega_2\Bigl(\frac{I_3 - I_2}{I_1}\,\Omega_3^2 + \frac{I_2 - I_1}{I_3}\,\Omega_1^2\Bigr) . $$ {#eq:rigb-chetaev}
Let $B$ be the ball of radius $c/2$ about $\mathbf{p}$ and $G$ the set of its points with $V > 0$. In $G$ we have $\Omega_2 > 0$ and $\Omega_1, \Omega_3 \ne 0$, so $V' > 0$. On the boundary of $G$ in $B$, $V = 0$. Points of $G$ are as near to $\mathbf{p}$ as we like. So $\mathbf{p}$ is unstable by Chetaev's theorem (@thm:lyap-chetaev). For $c < 0$ use $V = \Omega_1\Omega_3$.
:::

::: lean thm:rigb-stability
:::

How fast does an error grow? Near $(0, c, 0)$ put $\Omega_2 = c$ in the first and the third equation. The linear equations for $\Omega_1$ and $\Omega_3$ have the solutions $e^{\pm\sigma\lvert c\rvert t}$ with
$$ \sigma = \sqrt{\frac{(I_3 - I_2)(I_2 - I_1)}{I_1I_3}} . $$ {#eq:rigb-rate}
For $I = (1, 2, 3)$ this is $\sigma = 1/\sqrt3 = 0.57735$. In one turn, of duration $2\pi/\lvert c\rvert$, the growing part of an error gets multiplied by $e^{2\pi\sigma} \approx 38$. @fig:rigb-stability compares the three axes.

::: figure fig:rigb-stability {fig=c8-rigb-stability width=0.8}
The distance of $\boldsymbol{\Omega}(t)$ from the axis, for $I = (1, 2, 3)$ and an error of $10^{-3}$ at the start. Near the middle axis it soon grows in parallel to the line $10^{-3}e^{\sigma t}$ (dashed), until it is large. Near the other two axes it stays below $2 \cdot 10^{-3}$.
:::

::: pitfall pit:rigb-stable-meaning (Stable in the body, not in the group)
The theorem speaks about $\boldsymbol{\Omega}$ in the body. It does not say that $R(t)$ stays near the rotation it would have without the error. If the start is $(c + \varepsilon, 0, 0)$ with $c, \varepsilon > 0$, the body turns a little faster, and after the time $\pi/\varepsilon$ it is half a turn ahead. What stays small is the angle between the axis of the body and the fixed vector $\mathbf{M}_s$.
:::

::: example ex:rigb-equal-moments (Two equal moments)
Let $I_1 = I_2 < I_3$. The third axis is stable, with the same function $2I_3E - \lvert\mathbf{M}\rvert^2$. The rotation $(c, 0, 0)$ is not stable. By @ex:rigb-symmetric the solution from $(c, 0, \varepsilon)$ has $\Omega_1 = c\cos\kappa t$ with $\kappa = \frac{I_3 - I_1}{I_1}\varepsilon$. For each $\varepsilon \ne 0$ it reaches $\Omega_1 = -c$ at $t = \pi/\lvert\kappa\rvert$. It leaves slowly, but it leaves. So the smallest moment is not enough for stability: it must be smaller than both others.
:::

## Poinsot's picture

Poinsot described the motion in space without coordinates [@poinsot1834]. At the time $t$ the inertia ellipsoid $\mathcal{E} = \{\mathbf{w} : \mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1\}$ of the body occupies the set $R(t)\mathcal{E}$.

::: proposition prop:rigb-poinsot (The ellipsoid rolls on a plane)
Let the free body move with $E > 0$. The plane
$$ \Pi = \{\mathbf{x} : \mathbf{x} \cdot \mathbf{M}_s = \sqrt{2E}\} $$ {#eq:rigb-poinsot}
is fixed in space, at the distance $\sqrt{2E}/\lvert\mathbf{M}\rvert$ from $\mathbf{0}$. At each time $R(t)\mathcal{E}$ touches $\Pi$ at exactly one point, $\mathbf{x} = \boldsymbol{\Omega}_s/\sqrt{2E}$. The point of the body at $\mathbf{x}$ has the velocity $\mathbf{0}$. So the ellipsoid rolls on $\Pi$ without slipping, with its center at rest.
:::

::: proof
The plane is fixed since $\mathbf{M}_s$ and $E$ are constant. The body components of $\mathbf{x}$ are $\mathbf{w} = \boldsymbol{\Omega}/\sqrt{2E}$. We have $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 2E/2E = 1$, so $\mathbf{x} \in R\mathcal{E}$, and $\mathbf{x} \cdot \mathbf{M}_s = \boldsymbol{\Omega} \cdot \mathbf{M}/\sqrt{2E} = \sqrt{2E}$, so $\mathbf{x} \in \Pi$.

Let $\mathbf{y}$ be a point of $R\mathcal{E}$ with the body components $\mathbf{v}$. Then
$$ \mathbf{y} \cdot \mathbf{M}_s = \mathbf{v} \cdot \mathbb{I}\boldsymbol{\Omega} = \sqrt{2E}\;\mathbb{I}\mathbf{v} \cdot \mathbf{w} , \qquad 0 \le \mathbb{I}(\mathbf{v} - \mathbf{w}) \cdot (\mathbf{v} - \mathbf{w}) = 2 - 2\,\mathbb{I}\mathbf{v} \cdot \mathbf{w} . $$
So $\mathbf{y} \cdot \mathbf{M}_s \le \sqrt{2E}$, with equality only for $\mathbf{v} = \mathbf{w}$. The ellipsoid lies on one side of $\Pi$ and meets it only at $\mathbf{x}$. By @prop:rigb-velocities the body point at $\mathbf{x}$ has the velocity $\boldsymbol{\Omega}_s \times \mathbf{x} = \mathbf{0}$.
:::

::: lean prop:rigb-poinsot
:::

The point of contact draws a curve on the ellipsoid. This is the polhode of $\boldsymbol{\Omega}$, divided by $\sqrt{2E}$. On the plane it draws another curve, the herpolhode, as in @fig:rigb-poinsot. Except on a separatrix the polhode is closed. The herpolhode is in general not closed, and then the body does not return to its position.

::: figure fig:rigb-poinsot {fig=c8-rigb-poinsot width=0.8}
The inertia ellipsoid of the body $I = (1, 2, 3)$ rolls on the fixed plane $\Pi$. The dot is the point of contact, and the vector $\mathbf{M}_s$ is normal to the plane. The thick closed curve on the ellipsoid is the polhode. The curve in the plane is the herpolhode.
:::

::: check chk:rigb-euler-poinsot
1. A box has the sides $1$, $2$ and $3$. Which axis is unstable?
2. For $I = (1, 2, 3)$ and $\lvert\mathbf{M}\rvert = 1$, find the angle between the two planes of @eq:rigb-separatrix.
3. What does the ellipsoid in Poinsot's picture do for a stationary rotation?
:::
