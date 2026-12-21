---
title: Stable and unstable equilibria
---

An equilibrium is a solution that does not move. The question of this chapter is what happens to the solutions that start near it. Chapter 1 answered it for one equation by the sign of $f$ on the phase line (@thm:foe-phase-line), and Chapter 2 answered it for linear systems by the eigenvalues. This section states the definitions for a general system and shows by examples that the two natural properties, staying near and coming back, are different. In this chapter $\mathbf{f}$ is of class $C^1$ on an open set $W \subseteq \mathbb{R}^n$, and $\mathbf{p} \in W$ is an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ (@eq:exu-autonomous), so $\mathbf{f}(\mathbf{p}) = \mathbf{0}$. We write $\varphi_t$ for the flow (@def:exu-flow), $\lVert \cdot \rVert$ for the Euclidean norm, and $B_r = \{ \mathbf{x} : \lVert \mathbf{x} - \mathbf{p} \rVert < r \}$ for the open ball about $\mathbf{p}$.

## The definitions

::: definition def:lyap-stable (Stable equilibrium)
The point $\mathbf{p}$ is a **stable equilibrium** if for each $\varepsilon > 0$ there is a $\delta > 0$ such that every $\boldsymbol{\xi} \in B_\delta$ has a solution defined for all $t \ge 0$, with
$$ \lVert \varphi_t(\boldsymbol{\xi}) - \mathbf{p} \rVert < \varepsilon \qquad \text{for all } t \ge 0 . $$ {#eq:lyap-stable}
An equilibrium that is not stable is an **unstable equilibrium**.
:::

::: lean def:lyap-stable
:::

Some books say "stable in the sense of Lyapunov". The definition asks for each $\varepsilon$, small or large. It is enough to check it for small $\varepsilon$, since a $\delta$ that works for $\varepsilon$ also works for every larger one. Unstable means the negation: there is an $\varepsilon > 0$ such that every ball $B_\delta$ contains a point whose solution leaves $B_\varepsilon$ at some time $t \ge 0$, or ceases to exist. One solution that leaves is enough, even if all others stay.

::: definition def:lyap-asymptotic (Asymptotically stable equilibrium)
The point $\mathbf{p}$ is an **asymptotically stable equilibrium** if it is stable and there is an $\eta > 0$ such that $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$ as $t \to \infty$ for every $\boldsymbol{\xi} \in B_\eta$.
:::

::: lean def:lyap-asymptotic
:::

The second condition by itself says that $\mathbf{p}$ attracts the points near it. For a linear system $\mathbf{x}' = A\mathbf{x}$, A1 called the system stable when every solution tends to $\mathbf{0}$ (@def:stable). In the language of this chapter this says that $\mathbf{0}$ is an asymptotically stable equilibrium. By @cor:jor-stability it happens exactly when every eigenvalue of $A$ has a negative real part.

@fig:lyap-definitions shows the three cases. In each panel the dashed circle has the radius $\varepsilon$, and the shaded disk has the radius $\delta$.

::: figure fig:lyap-definitions {fig=n4-lyap-definitions width=1.0}
(a) The center $x_1' = x_2$, $x_2' = -4 x_1$: the orbits are the ellipses $4 x_1^2 + x_2^2 = c$, and a solution that starts in the disk of radius $\delta = \varepsilon/2$ stays in the disk of radius $\varepsilon$. (b) The stable focus $x_1' = -\frac14 x_1 + x_2$, $x_2' = -x_1 - \frac14 x_2$: the solution stays near $\mathbf{0}$ and tends to it. (c) The system of @ex:lyap-attract: every orbit except the origin tends to the equilibrium $(1, 0)$, but the orbit that starts slightly above it runs once around the circle.
:::

## Linear examples

::: example ex:lyap-linear-cases (Planar linear systems)
Let $\mathbf{x}' = A\mathbf{x}$ with a real $2 \times 2$ matrix $A$, as in @thm:lsys-classification.

1. If both eigenvalues have negative real parts (a stable node or focus), then $\mathbf{0}$ is asymptotically stable. The bound $\lVert e^{tA} \rVert \le M$ for $t \ge 0$ gives stability with $\delta = \varepsilon / M$.
2. If $A$ has the eigenvalues $\pm i\omega$ with $\omega > 0$ (a center), the orbits are ellipses about $\mathbf{0}$. The solutions are bounded by a constant times their starting size, so $\mathbf{0}$ is stable. No solution except $\mathbf{0}$ tends to $\mathbf{0}$, so it is not asymptotically stable.
3. If one eigenvalue $\lambda$ is real and positive, with the eigenvector $\mathbf{v}$, then $\varphi_t(s\mathbf{v}) = s e^{\lambda t} \mathbf{v}$ leaves every ball, however small $s \ne 0$ is. So $\mathbf{0}$ is unstable. This covers the saddle and the unstable node.
:::

For a nonlinear system Chapter 9 compares $\mathbf{f}$ near $\mathbf{p}$ with its linearization $A = D\mathbf{f}(\mathbf{p})$. Its theorem on attracting equilibria says that $\mathbf{p}$ is asymptotically stable when every eigenvalue of $A$ has a negative real part. When an eigenvalue has a positive real part, $\mathbf{p}$ is unstable. When the eigenvalues lie on the imaginary axis, the linearization does not decide. For example, $x' = -x^3$ and $x' = x^3$ have the same linearization $x' = 0$ at $0$. The phase line shows that $0$ is asymptotically stable for the first equation and unstable for the second. Lyapunov functions decide such cases in the plane and in $\mathbb{R}^n$, where no phase line exists.

## Attracting is not enough

In one dimension an equilibrium that attracts all points near it is stable. In the plane this fails.

::: example ex:lyap-attract (Attracting and not stable)
On $W = \mathbb{R}^2 \setminus \{\mathbf{0}\}$ take the system that reads in polar coordinates
$$ r' = r (1 - r) , \qquad \theta' = \sin^2 (\theta / 2) . $$ {#eq:lyap-attract}
In the coordinates $x_1 = r\cos\theta$, $x_2 = r\sin\theta$ it is $x_1' = (1 - r) x_1 - \frac12 (r - x_1) x_2 / r$, $x_2' = (1 - r) x_2 + \frac12 (r - x_1) x_1 / r$, since $\sin^2(\theta/2) = \frac12 (1 - \cos\theta)$. The right side is of class $C^1$ on $W$. Its only equilibrium is $\mathbf{p} = (1, 0)$, where $r = 1$ and $\theta = 0$.

Every solution tends to $\mathbf{p}$. The radius solves $r' = r(1 - r)$, so $r(t) \to 1$ for $r(0) > 0$. The angle has $\theta' \ge 0$, and the equilibria of the angle equation are the multiples of $2\pi$. If $\theta(0) \in (0, 2\pi)$, the angle increases to $2\pi$ by @thm:foe-phase-line, and if $\theta(0) = 0$, it stays $0$. In both cases $\varphi_t(\boldsymbol{\xi}) \to (1, 0)$.

But $\mathbf{p}$ is not stable. Take $\varepsilon = 1$ and any $\delta > 0$, and start at $r = 1$ with a small angle $\theta(0) \in (0, \delta)$. The solution stays on the unit circle, and its angle increases from $\theta(0)$ to $2\pi$. On the way it passes the angle $\pi$, the point $(-1, 0)$, at the distance $2$ from $\mathbf{p}$.
:::

Panel (c) of @fig:lyap-definitions shows this flow. In the definition of asymptotic stability both conditions are needed. Vinograd gave an example of the same kind on the whole plane, with the origin as its only equilibrium. Such examples are rare in applications, but they show that a proof of asymptotic stability must prove stability as well.

::: check chk:lyap-stability
1. Is $0$ a stable equilibrium of $x' = 0$? Is it asymptotically stable?
2. Show that $0$ is an unstable equilibrium of $x' = x^2$, although every solution that starts at a point $\xi < 0$ tends to $0$.
3. For which real $a$ is $\mathbf{0}$ a stable equilibrium of $x_1' = a x_1$, $x_2' = -x_2$? For which $a$ is it asymptotically stable?
:::
