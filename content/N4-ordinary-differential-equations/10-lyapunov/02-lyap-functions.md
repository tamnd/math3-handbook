---
title: Lyapunov functions
---

The pendulum @eq:exu-pendulum, $x_1' = x_2$, $x_2' = -\sin x_1$, has no solution in elementary functions. Still, we can see that its lowest position is stable. The energy $E(\mathbf{x}) = \frac12 x_2^2 + 1 - \cos x_1$ is constant along each solution, since
$$ \frac{d}{dt} E(\mathbf{x}(t)) = x_2 x_2' + \sin x_1 \, x_1' = -x_2 \sin x_1 + x_2 \sin x_1 = 0 . $$
Near the origin $E$ is positive except at $\mathbf{0}$, and its small level curves are closed curves around $\mathbf{0}$. A solution that starts on a small level curve stays on it, so it stays near $\mathbf{0}$. Lyapunov's idea is to keep this argument and to drop the physics. Any function with a strict minimum at the equilibrium that does not increase along the solutions does the same work, and we need no formula for the solutions.

## The derivative along solutions

Let $U \subseteq W$ be open, and let $V \colon U \to \mathbb{R}$ be of class $C^1$. The derivative of $V$ along the solutions of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ is the function
$$ \dot V(\mathbf{x}) = \nabla V(\mathbf{x}) \cdot \mathbf{f}(\mathbf{x}) , \qquad \mathbf{x} \in U . $$ {#eq:lyap-vdot}
For a solution $\mathbf{x}(t)$ that stays in $U$, the chain rule of N2 gives
$$ \frac{d}{dt} V(\mathbf{x}(t)) = \nabla V(\mathbf{x}(t)) \cdot \mathbf{x}'(t) = \dot V(\mathbf{x}(t)) . $$ {#eq:lyap-chain}
The right side of @eq:lyap-vdot needs only $V$ and $\mathbf{f}$, not the solutions. If $\dot V \le 0$ on $U$, then $V$ does not increase along a solution as long as the solution stays in $U$. A first integral (@def:exu-first-integral) is the case $\dot V = 0$.

::: example ex:lyap-find-quadratic (A quadratic function with unknown coefficients)
Take the system
$$ x_1' = -x_1 - 2 x_1 x_2 , \qquad x_2' = -x_2 + x_1^2 . $$ {#eq:lyap-level-system}
Its only equilibrium near $\mathbf{0}$ is $\mathbf{0}$. Try $V = a x_1^2 + b x_2^2$ with $a, b > 0$. Then
$$ \dot V = 2 a x_1 (-x_1 - 2 x_1 x_2) + 2 b x_2 (-x_2 + x_1^2) = -2 a x_1^2 - 2 b x_2^2 + (2b - 4a) x_1^2 x_2 . $$
The term of degree $3$ can take both signs, so we choose $b = 2a$ to remove it. With $a = 1$ we get $V = x_1^2 + 2 x_2^2$ and $\dot V = -2 x_1^2 - 4 x_2^2 = -2V$. By @eq:lyap-chain, $V(\mathbf{x}(t)) = V(\boldsymbol{\xi}) e^{-2t}$ along each solution.
:::

@fig:lyap-level-sets shows what $\dot V < 0$ means in a picture. The level curves of $V$ are ellipses, and on each ellipse the field points to the inside. So a solution crosses each ellipse once, from the outside to the inside, and never comes back.

::: figure fig:lyap-level-sets {fig=n4-lyap-level-sets width=1.0}
The system @eq:lyap-level-system with $V = x_1^2 + 2 x_2^2$, for which $\dot V = -2V$. Left: the ellipses $V = 0.5$, $1$, $2$ and $3$, with the direction of the field at twelve points of each. Every arrow points into the ellipse. Right: the orbits from eight points of the ellipse $V = 3.5$ cross the smaller ellipses inward.
:::

## Lyapunov's theorem

::: definition def:lyap-function (Lyapunov function)
Let $\mathbf{p}$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, and let $U \subseteq W$ be an open set that contains $\mathbf{p}$. A function $V \colon U \to \mathbb{R}$ of class $C^1$ is a **Lyapunov function** for $\mathbf{f}$ at $\mathbf{p}$ if

1. $V(\mathbf{p}) = 0$ and $V(\mathbf{x}) > 0$ for every $\mathbf{x} \in U$ with $\mathbf{x} \ne \mathbf{p}$, and
2. $\dot V(\mathbf{x}) \le 0$ for every $\mathbf{x} \in U$.
:::

::: lean def:lyap-function
:::

Condition 1 says that $V$ has a strict minimum at $\mathbf{p}$ with the value $0$. A function with a strict minimum at $\mathbf{p}$ becomes such a $V$ when we subtract its value at $\mathbf{p}$, and $\dot V$ does not change. The set $U$ may be small: only the behaviour near $\mathbf{p}$ counts.

::: theorem thm:lyap-stability (Lyapunov's stability theorem)
Let $\mathbf{f}$ be of class $C^1$ on the open set $W \subseteq \mathbb{R}^n$, and let $\mathbf{p} \in W$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. If $\mathbf{f}$ has a Lyapunov function at $\mathbf{p}$, then $\mathbf{p}$ is a stable equilibrium.
:::

::: proof
Plan: a solution that starts where $V$ is small cannot climb over the values of $V$ on a sphere about $\mathbf{p}$.

Let $V \colon U \to \mathbb{R}$ be the Lyapunov function, and let $\varepsilon > 0$. As noted after @def:lyap-stable, we may make $\varepsilon$ smaller, so we may assume that the closed ball $\overline{B}_\varepsilon$ lies in $U$. The sphere $S_\varepsilon = \{ \mathbf{x} : \lVert \mathbf{x} - \mathbf{p} \rVert = \varepsilon \}$ is compact, and $V > 0$ on it, so $m = \min_{S_\varepsilon} V$ is positive. Since $V$ is continuous and $V(\mathbf{p}) = 0$, there is a $\delta \in (0, \varepsilon)$ with $V(\mathbf{x}) < m$ for all $\mathbf{x} \in B_\delta$.

Let $\boldsymbol{\xi} \in B_\delta$, and let $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ on the interval $J(\boldsymbol{\xi})$ of the maximal solution. We claim that $\mathbf{x}(t) \in B_\varepsilon$ for all $t \ge 0$ in $J(\boldsymbol{\xi})$. If not, there is a first time $t_1 > 0$ with $\lVert \mathbf{x}(t_1) - \mathbf{p} \rVert = \varepsilon$, since the distance to $\mathbf{p}$ is continuous and smaller than $\varepsilon$ at $t = 0$. On $[0, t_1]$ the solution lies in $\overline{B}_\varepsilon \subseteq U$, so by @eq:lyap-chain and $\dot V \le 0$ the function $t \mapsto V(\mathbf{x}(t))$ does not increase there. So $V(\mathbf{x}(t_1)) \le V(\boldsymbol{\xi}) < m$. But $\mathbf{x}(t_1) \in S_\varepsilon$, where $V \ge m$. This contradiction proves the claim.

So the solution stays in the compact set $\overline{B}_\varepsilon \subseteq W$ for $t \ge 0$. By @thm:exu-blowup, applied to the compact sets $[0, T] \times \overline{B}_\varepsilon$, it exists for all $t \ge 0$. Together with the claim, this is @eq:lyap-stable.
:::

The proof finds $\delta$ from $V$ only. So a Lyapunov function gives explicit bounds: a solution that starts where $V < m$ stays in $B_\varepsilon$.

## Examples

::: example ex:lyap-pendulum (The pendulum)
For the pendulum @eq:exu-pendulum, let $U = \{ \mathbf{x} : |x_1| < 2\pi \}$. The energy $E = \frac12 x_2^2 + 1 - \cos x_1$ is positive on $U$ except at $\mathbf{0}$, since $1 - \cos x_1 > 0$ for $0 < |x_1| < 2\pi$, and $\dot E = 0$. So $E$ is a Lyapunov function, and the lowest position is stable by @thm:lyap-stability.

It is not asymptotically stable. Let $\boldsymbol{\xi} \in U$ with $\boldsymbol{\xi} \ne \mathbf{0}$. Then $E(\varphi_t(\boldsymbol{\xi})) = E(\boldsymbol{\xi}) > 0$ for all $t$. If $\varphi_t(\boldsymbol{\xi})$ tended to $\mathbf{0}$, then by continuity $E(\varphi_t(\boldsymbol{\xi}))$ would tend to $E(\mathbf{0}) = 0$.

With friction the equation becomes $x_1' = x_2$, $x_2' = -\sin x_1 - b x_2$ with $b > 0$. Now $\dot E = x_2 (-\sin x_1 - b x_2) + x_2 \sin x_1 = -b x_2^2 \le 0$. So $E$ is still a Lyapunov function, and $\mathbf{0}$ is stable. The energy decreases except when $x_2 = 0$, and @fig:lyap-opening suggests that the solutions tend to $\mathbf{0}$. Since $\dot E$ vanishes on the whole $x_1$ axis, @thm:lyap-stability cannot show this. Section 10.5 does (@ex:lyap-damped-pendulum).
:::

::: example ex:lyap-center-cubic (The linearization is a center)
Take $x_1' = x_2$, $x_2' = -x_1 - x_2^3$. The linearization at $\mathbf{0}$ is $x_1' = x_2$, $x_2' = -x_1$, a center, so the method of Chapter 9 does not decide. With $V = x_1^2 + x_2^2$,
$$ \dot V = 2 x_1 x_2 + 2 x_2 (-x_1 - x_2^3) = -2 x_2^4 \le 0 . $$
So $V$ is a Lyapunov function on $U = \mathbb{R}^2$, and $\mathbf{0}$ is stable. The cubic term acts as a weak friction. Since $\dot V = 0$ on the $x_1$ axis, this does not yet show that the solutions tend to $\mathbf{0}$. They do, by @exr:lyap-cubic-friction.
:::

For a mechanical system the energy is the first candidate. For other systems a quadratic form with unknown coefficients, as in @ex:lyap-find-quadratic, is the next. Section 10.4 shows that a quadratic form always works near an equilibrium whose linearization has all eigenvalues in the left half plane. There is no general method beyond that, and finding a Lyapunov function is often the hard part of a proof.

::: pitfall pit:lyap-not-definite (A function that is not positive)
The condition $\dot V \le 0$ by itself proves nothing. For the saddle $x_1' = -x_1$, $x_2' = x_2$, the function $V = x_1^2$ has $\dot V = -2 x_1^2 \le 0$, but the origin is unstable. The function fails condition 1, since $V(0, x_2) = 0$ for every $x_2$. Check both conditions of @def:lyap-function, each on a whole neighbourhood of $\mathbf{p}$, and not only on the axes.
:::

::: check chk:lyap-functions
1. Compute $\dot V$ for $V = x^2$ and $x' = -x^3$. What does @thm:lyap-stability give?
2. Show that $V = x_1^2 + x_2^2$ is a Lyapunov function at $\mathbf{0}$ for $x_1' = x_2$, $x_2' = -x_1$. Is $\mathbf{0}$ asymptotically stable?
3. For $x_1' = -x_1 + x_2$, $x_2' = -x_2$, find $a > 0$ such that $V = x_1^2 + a x_2^2$ has $\dot V \le 0$ everywhere.
:::
