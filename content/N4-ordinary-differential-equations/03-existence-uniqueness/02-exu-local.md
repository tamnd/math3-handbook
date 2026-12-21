---
title: Local existence and uniqueness
---

The local theorem of N3 gives a solution on a short interval to the right of the initial time. This section adds the left side, and it states the theorem for a system on an open set. It also proves that two solutions that agree at one time agree on the whole interval where both exist. The two statements together are the base of the rest of the chapter.

## The theorem

::: theorem thm:exu-picard-lindelof (Picard and Lindelöf for systems)
Let $\mathbf{f} \colon U \to \mathbb{R}^n$ be continuous and locally Lipschitz in $\mathbf{x}$, and let $(t_0, \mathbf{x}_0) \in U$. Let $a, r > 0$ be such that the box
$$ R = [t_0 - a, t_0 + a] \times \bar B(\mathbf{x}_0, r) $$
lies in $U$, let $M > 0$ be a bound for $\lVert \mathbf{f} \rVert$ on $R$, and let $h = \min(a, r/M)$. Then the initial value problem @eq:exu-system, @eq:exu-initial has exactly one solution on $[t_0 - h, t_0 + h]$ with values in $\bar B(\mathbf{x}_0, r)$. The Picard iterates converge to it uniformly.
:::

::: proof
The box $R$ is compact, so @lem:exu-compact-lipschitz gives a Lipschitz constant $L$ for $\mathbf{f}$ on $R$. By @thm:cmap-picard-local there is exactly one solution $\mathbf{x}_+$ on $[t_0, t_0 + h]$ with values in the ball. N3 used the max norm; for another norm the same proof works, since it uses only the triangle inequality and the bound for the norm of an integral.

For the left side, let $\mathbf{g}(s, \mathbf{y}) = -\mathbf{f}(2t_0 - s, \mathbf{y})$ on the reflected box. It has the same bound $M$ and the same constant $L$. A map $\mathbf{x}$ on $[t_0 - h, t_0]$ solves the problem for $\mathbf{f}$ exactly when $\mathbf{y}(s) = \mathbf{x}(2t_0 - s)$ solves $\mathbf{y}' = \mathbf{g}(s, \mathbf{y})$, $\mathbf{y}(t_0) = \mathbf{x}_0$ on $[t_0, t_0 + h]$, by the chain rule. So there is exactly one solution $\mathbf{x}_-$ on $[t_0 - h, t_0]$ with values in the ball.

Let $\mathbf{x}$ be $\mathbf{x}_-$ on $[t_0 - h, t_0]$ and $\mathbf{x}_+$ on $[t_0, t_0 + h]$. Both satisfy the integral equation @eq:exu-integral on their intervals, so $\mathbf{x}$ satisfies it on $[t_0 - h, t_0 + h]$. It is continuous, so it is a solution by @lem:ode-integral-equation. A solution on the whole interval with values in the ball restricts to solutions on the two halves, and these are $\mathbf{x}_-$ and $\mathbf{x}_+$. The iterates converge on each half by N3, so they converge on the whole interval.
:::

::: lean thm:exu-picard-lindelof
:::

The bound $h \le r/M$ has a picture. A solution starts at $\mathbf{x}_0$ and moves with the speed $\lVert \mathbf{x}' \rVert \le M$ while it stays in the box. In the time $|t - t_0|$ it moves at most the distance $M|t - t_0|$, so it can not leave the ball before $|t - t_0| = r/M$. @fig:exu-picard-box shows this for one equation: the solution stays in the cone of slopes $\pm M$ about the initial point, and the cone leaves the box through its sides when $r/M < a$.

::: figure fig:exu-picard-box {fig=n4-exu-picard-box width=0.75}
The theorem for $y' = y^2$, $y(0) = 1$ with $a = 1$ and $r = 1$. The box $R = [-1, 1] \times [0, 2]$ gives $M = 4$, so $h = \tfrac14$. The dashed lines are $y = 1 \pm 4t$, and the solution $y = 1/(1 - t)$ (accent) stays in the shaded cone between them. The theorem promises the solution on $[-\tfrac14, \tfrac14]$. The solution exists on $(-\infty, 1)$, and it leaves the box at $t = \tfrac12$.
:::

::: example ex:exu-box-quadratic (The interval for $y' = y^2$)
Take $y' = y^2$, $y(0) = 1$ on $U = \mathbb{R}^2$. A box with $a > 0$ and $r > 0$ gives $M = (1 + r)^2$ and $h = \min(a, r/(1 + r)^2)$. The function $r/(1 + r)^2$ has its maximum $\tfrac14$ at $r = 1$, so no choice of the box gives more than $h = \tfrac14$. The solution $1/(1 - t)$ exists on $(-\infty, 1)$. The theorem sees only one box, and it can not see that the solution goes on. @sec:exu-maximal continues the solution from box to box.
:::

## Uniqueness on every common interval

The theorem gives uniqueness among the solutions with values in the ball. A solution on a short interval stays in the ball by the argument of the speed, but a solution on a long interval may leave it, and then the theorem says nothing. Grönwall's inequality gives uniqueness without a ball.

::: lemma lem:exu-uniqueness (Uniqueness)
Let $\mathbf{f}$ be continuous and locally Lipschitz in $\mathbf{x}$ on $U$. Let $\mathbf{x}$ and $\mathbf{y}$ be solutions of @eq:exu-system on intervals $J_1$ and $J_2$, and let $\mathbf{x}(\tau) = \mathbf{y}(\tau)$ for one $\tau \in J_1 \cap J_2$. Then $\mathbf{x} = \mathbf{y}$ on $J_1 \cap J_2$.
:::

::: proof
The set $J = J_1 \cap J_2$ is an interval that contains $\tau$. Let $t_1 > \tau$ be a point of $J$; we show $\mathbf{x}(t_1) = \mathbf{y}(t_1)$. The points to the left of $\tau$ follow by the reflection of the last proof.

The set $K = \{ (t, \mathbf{x}(t)) : \tau \le t \le t_1 \} \cup \{ (t, \mathbf{y}(t)) : \tau \le t \le t_1 \}$ is the union of the images of two continuous maps on $[\tau, t_1]$. So it is a compact subset of $U$ (@thm:mcont-compact-image). For each $t$ the points $(t, \mathbf{x}(t))$ and $(t, \mathbf{y}(t))$ lie in $K$, so @lem:exu-compact-lipschitz gives an $L$ with
$$ \lVert \mathbf{f}(t, \mathbf{x}(t)) - \mathbf{f}(t, \mathbf{y}(t)) \rVert \le L \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \qquad (\tau \le t \le t_1) . $$
Let $u(t) = \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert$. The integral equations for $\mathbf{x}$ and $\mathbf{y}$ from the same value at $\tau$ give
$$ u(t) = \Big\lVert \int_\tau^t \big( \mathbf{f}(s, \mathbf{x}(s)) - \mathbf{f}(s, \mathbf{y}(s)) \big) \, ds \Big\rVert \le L \int_\tau^t u(s) \, ds . $$
The function $u$ is continuous and $u \ge 0$, so Grönwall's inequality with $C = 0$ (@thm:gronwall) gives $u = 0$ on $[\tau, t_1]$.
:::

The lemma is the reason why the Lipschitz condition matters. Existence needs only continuity, as @sec:exu-peano shows. Uniqueness needs more, and without it the solutions can split.

Two cases of the theorem need no box. If $\mathbf{f}$ is continuous on $J \times \mathbb{R}^n$ for an interval $J$ and satisfies a Lipschitz condition on each strip $[a, b] \times \mathbb{R}^n$ with $[a, b] \subseteq J$, then @thm:cmap-picard-lindelof gives a solution on each such $[a, b]$ that contains $t_0$. By the lemma these solutions agree where their intervals meet, so they define one solution on all of $J$. This applies to the linear systems $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ with continuous coefficients on $J$, which Chapter 5 studies, and to the pendulum on $\mathbb{R}$.

::: example ex:exu-picard-pendulum (Picard iterates for the pendulum)
For the pendulum @eq:exu-pendulum with $\mathbf{x}(0) = (0, 1)$, the iterates start with the constant $(0, 1)$. The first iterate is $\varphi_1(t) = (t, 1)$, since $x_2 = 1$ and $\sin 0 = 0$. The second is $\varphi_2(t) = \big( t, 1 - \int_0^t \sin s \, ds \big) = (t, \cos t)$. The third is $\varphi_3(t) = (\sin t, \cos t)$, since $\int_0^t \cos s \, ds = \sin t$ and $\int_0^t \sin s \, ds = 1 - \cos t$. This is the solution of the linear pendulum $\theta'' = -\theta$, and for small $t$ it is close to the true solution. The iterates converge on every interval, by the global Lipschitz constant $L = 1$, but slowly when the interval is long: the bound of N3 has the factor $e^{2L(b - a)}$.
:::

::: check chk:exu-local
1. For $y' = 1 + y^2$, $y(0) = 0$, compute the interval $[-h, h]$ of @thm:exu-picard-lindelof for the box with $a = 2$ and $r = 1$. Which $r$ gives the largest $h$?
2. Why does the solution of @thm:exu-picard-lindelof on $[t_0 - h, t_0 + h]$ agree with each other solution of the same problem on the common interval, even one that leaves the ball?
3. The functions $y = 0$ and $y = t^3$ both solve $y' = 3y^{2/3}$, $y(0) = 0$. Which hypothesis of @lem:exu-uniqueness fails?
:::
