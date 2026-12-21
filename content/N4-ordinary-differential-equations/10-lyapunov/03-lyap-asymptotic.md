---
title: Asymptotic stability and basins
---

In @ex:lyap-find-quadratic the function $V = x_1^2 + 2 x_2^2$ satisfies $\dot V = -2V$, so $V(\mathbf{x}(t)) = V(\boldsymbol{\xi}) e^{-2t}$ tends to $0$. Since $V \ge \lVert \mathbf{x} \rVert^2$, every solution tends to $\mathbf{0}$. Here $\dot V$ is negative at every point except the equilibrium, and this is what makes the solutions come back. This section proves that a negative $\dot V$ gives asymptotic stability, and it uses the level sets of $V$ to find a region of points that are attracted.

## Strict Lyapunov functions

A Lyapunov function $V \colon U \to \mathbb{R}$ at $\mathbf{p}$ with $\dot V(\mathbf{x}) < 0$ for every $\mathbf{x} \in U$ with $\mathbf{x} \ne \mathbf{p}$ is a **strict Lyapunov function**. The energy of the pendulum in @ex:lyap-pendulum is not strict, with or without friction, since $\dot E = 0$ wherever $x_2 = 0$.

::: theorem thm:lyap-asymptotic (Lyapunov's theorem on asymptotic stability)
Let $\mathbf{f}$ be of class $C^1$ on the open set $W \subseteq \mathbb{R}^n$, and let $\mathbf{p} \in W$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. If $\mathbf{f}$ has a strict Lyapunov function at $\mathbf{p}$, then $\mathbf{p}$ is an asymptotically stable equilibrium.
:::

::: proof
Plan: $V$ decreases along each solution near $\mathbf{p}$; if its limit were positive, the solution would stay where $\dot V$ is bounded away from $0$, and $V$ would fall below $0$.

By @thm:lyap-stability, $\mathbf{p}$ is stable. Choose $\varepsilon > 0$ with $\overline{B}_\varepsilon \subseteq U$, and let $\delta$ be as in @def:lyap-stable for this $\varepsilon$. We show that $\eta = \delta$ works in @def:lyap-asymptotic. Let $\boldsymbol{\xi} \in B_\delta$. Then $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ exists and lies in $B_\varepsilon$ for all $t \ge 0$. By @eq:lyap-chain the function $v(t) = V(\mathbf{x}(t))$ does not increase, and $v \ge 0$. So $v(t)$ tends to a limit $L \ge 0$ as $t \to \infty$, and $v(t) \ge L$ for all $t \ge 0$.

Step 1: $L = 0$. Suppose $L > 0$. Since $V$ is continuous and $V(\mathbf{p}) = 0$, there is a $\rho \in (0, \varepsilon)$ with $V < L$ on $B_\rho$. As $v(t) \ge L$, the solution never enters $B_\rho$. So it stays in the compact set $K = \{ \mathbf{x} : \rho \le \lVert \mathbf{x} - \mathbf{p} \rVert \le \varepsilon \}$. The continuous function $\dot V$ is negative on $K$, so it has a maximum $-\mu < 0$ there. Then $v(t) = v(0) + \int_0^t \dot V(\mathbf{x}(s)) \, ds \le v(0) - \mu t$, which is negative for large $t$. This contradicts $v \ge 0$.

Step 2: $\mathbf{x}(t) \to \mathbf{p}$. Suppose not. Then there are a $\rho \in (0, \varepsilon)$ and times $t_k \to \infty$ with $\mathbf{x}(t_k) \in K$, with $K$ as in Step 1. The minimum $m$ of $V$ on $K$ is positive, so $v(t_k) \ge m$ for all $k$. This contradicts $v(t) \to 0$.
:::

The proof needs $\dot V < 0$ only on $B_\varepsilon$ minus $\mathbf{p}$, and only for a solution that stays in a compact set. We use this form again for sublevel sets.

::: example ex:lyap-cubic-pair (The linearization is a rotation)
Take $x_1' = -x_2 - x_1^3$, $x_2' = x_1 - x_2^3$. The linearization at $\mathbf{0}$ is the rotation $x_1' = -x_2$, $x_2' = x_1$, a center. With $V = x_1^2 + x_2^2$,
$$ \dot V = 2 x_1 (-x_2 - x_1^3) + 2 x_2 (x_1 - x_2^3) = -2 (x_1^4 + x_2^4) , $$
which is negative except at $\mathbf{0}$. So $V$ is a strict Lyapunov function on $\mathbb{R}^2$, and $\mathbf{0}$ is asymptotically stable. The decay is slow: from $x_1^4 + x_2^4 \ge \frac12 V^2$ we get $\dot V \le -V^2$, so $V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) / (1 + V(\boldsymbol{\xi}) t)$. From $x_1^4 + x_2^4 \le V^2$ we get $\dot V \ge -2V^2$ and a lower bound of the same kind. So $V$ decays like $1/t$, not exponentially. Section 10.7 shows that the signs $+x_1^3$ and $+x_2^3$ make the origin unstable (@ex:lyap-cubic-unstable). The linear part is the same in both systems, and the cubic terms decide.
:::

## The basin of attraction

An asymptotically stable equilibrium attracts the points of some ball. The set of all the points that it attracts is the object of interest in applications.

::: definition def:lyap-basin (Basin of attraction)
Let $\mathbf{p}$ be an asymptotically stable equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. The **basin of attraction** of $\mathbf{p}$ is the set $\mathcal{A}(\mathbf{p})$ of the points $\boldsymbol{\xi} \in W$ whose solution $\varphi_t(\boldsymbol{\xi})$ exists for all $t \ge 0$ and tends to $\mathbf{p}$ as $t \to \infty$.
:::

::: lean def:lyap-basin
:::

By @def:lyap-asymptotic the basin contains the ball $B_\eta$. It is an invariant set (@def:exu-invariant), since two points on one orbit have the same future up to a shift of time. It is also open, by the continuity of the flow (@exr:lyap-basin-open). When $\mathcal{A}(\mathbf{p}) = W$, we say that $\mathbf{p}$ is globally asymptotically stable. In @ex:lyap-cubic-pair the origin is globally asymptotically stable, since $V$ is strict on all of $\mathbb{R}^2$ and every disk $V \le c$ is compact. The next proposition gives this argument in general.

::: proposition prop:lyap-sublevel (Sublevel sets lie in the basin)
Let $\mathbf{p}$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, let $V \colon U \to \mathbb{R}$ be a Lyapunov function at $\mathbf{p}$, and let $c > 0$. Suppose that the set
$$ \Omega_c = \{ \mathbf{x} \in U : V(\mathbf{x}) \le c \} $$ {#eq:lyap-sublevel}
is compact. Then $\Omega_c$ is positively invariant, and each solution that starts in $\Omega_c$ exists for all $t \ge 0$. If also $\dot V(\mathbf{x}) < 0$ for every $\mathbf{x} \in \Omega_c$ with $\mathbf{x} \ne \mathbf{p}$, then $\mathbf{p}$ is asymptotically stable and $\Omega_c \subseteq \mathcal{A}(\mathbf{p})$.
:::

::: proof
Let $\boldsymbol{\xi} \in \Omega_c$ and $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. Suppose that the solution leaves $\Omega_c$, and let $t_1 \ge 0$ be the supremum of the times $s$ with $\mathbf{x}([0, s]) \subseteq \Omega_c$. Then $\mathbf{x}(t_1) \in \Omega_c$, since $\Omega_c$ is closed. As $U$ is open, $\mathbf{x}(t) \in U$ for $t$ in some interval $[t_1, t_1 + h)$. On $[0, t_1 + h)$ the solution lies in $U$, so $V(\mathbf{x}(t))$ does not increase there, and $V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) \le c$. So $\mathbf{x}(t) \in \Omega_c$ on $[0, t_1 + h)$, which contradicts the choice of $t_1$. Hence $\mathbf{x}(t) \in \Omega_c$ as long as it exists, and by @thm:exu-blowup it exists for all $t \ge 0$.

Now let $\dot V < 0$ on $\Omega_c$ minus $\mathbf{p}$. The set $U' = \{ \mathbf{x} \in U : V(\mathbf{x}) < c \}$ is open and contains $\mathbf{p}$, and $V$ restricted to $U'$ is a strict Lyapunov function. So $\mathbf{p}$ is asymptotically stable by @thm:lyap-asymptotic. For $\boldsymbol{\xi} \in \Omega_c$ the two steps of the proof of @thm:lyap-asymptotic go through with $\Omega_c$ in place of $\overline{B}_\varepsilon$, since the solution stays in the compact set $\Omega_c$. In Step 1 the set $K$ is now $\Omega_c$ minus $B_\rho$, which is compact and does not contain $\mathbf{p}$. So $\mathbf{x}(t) \to \mathbf{p}$.
:::

The proof uses the compactness of $\Omega_c$ twice: for the existence of the solutions for all $t \ge 0$, and for the maximum of $\dot V$ on $K$. For $V = x_1^2 / (1 + x_1^2) + x_2^2$ on $\mathbb{R}^2$ the set $V \le c$ is unbounded when $c \ge 1$, and then the proposition says nothing about it.

::: example ex:lyap-basin (A basin with a known edge)
Take the system
$$ x_1' = -x_1 + x_1^2 x_2 , \qquad x_2' = -x_2 . $$ {#eq:lyap-basin-system}
With $V = x_1^2 + x_2^2$ we get $\dot V = -2 x_1^2 + 2 x_1^3 x_2 - 2 x_2^2$. In polar coordinates this is $\dot V = 2 r^2 (r^2 \cos^3 s \sin s - 1)$. The largest value of $\cos^3 s \sin s$ is $3\sqrt3/16$, at $s = \pi/6$. So $\dot V < 0$ on the disk $0 < r^2 < c^* = 16 / (3\sqrt3) \approx 3.079$. Each closed disk $V \le c$ with $c < c^*$ is compact, so by @prop:lyap-sublevel the open disk $V < c^*$ lies in the basin. On its edge $\dot V = 0$ at the angles $\pi/6$ and $7\pi/6$.

Here the basin is known exactly. The second equation gives $x_2 = \xi_2 e^{-t}$. If $\xi_1 = 0$, then $x_1 = 0$ for all $t$. If $\xi_1 \ne 0$, then $u = 1/x_1$ solves the linear equation $u' = u - \xi_2 e^{-t}$, with the solution $u(t) = C e^t + \frac12 \xi_2 e^{-t}$, where $C = 1/\xi_1 - \frac12 \xi_2$. If $1 - \frac12 \xi_1 \xi_2 > 0$, then $u$ has no zero for $t \ge 0$ and $|u| \to \infty$, so $x_1 \to 0$. If $1 - \frac12 \xi_1 \xi_2 \le 0$, then $x_1$ does not tend to $0$, and it blows up in finite time unless $\xi_1 \xi_2 = 2$ (@exr:lyap-basin-exact). So $\mathcal{A}(\mathbf{0}) = \{ x_1 x_2 < 2 \}$, and the edge of the basin is the hyperbola $x_1 x_2 = 2$, which consists of two orbits.
:::

@fig:lyap-basin shows that the disk is a small part of the basin. A Lyapunov function gives a region that is certainly attracted, and it is often much smaller than the basin. Another $V$ gives another region, and the union of such regions is again in the basin.

::: figure fig:lyap-basin {fig=n4-lyap-basin width=0.8}
The basin $x_1 x_2 < 2$ of the origin for @eq:lyap-basin-system (shaded), bounded by the two branches of the hyperbola $x_1 x_2 = 2$, which are orbits. The disk $V < c^*$ (accent) is the estimate from @prop:lyap-sublevel; $\dot V$ vanishes at the two marked points of its edge. Orbits from inside the basin tend to $\mathbf{0}$, and orbits from outside leave the picture.
:::

## Basins by a program

When the basin is not known, a program can estimate it. We take a grid of points, solve from each one, and mark the points whose solutions come near $\mathbf{p}$.

::: algorithm alg:lyap-basin (A grid estimate of a basin)
1. input: the field $\mathbf{f}$, the equilibrium $\mathbf{p}$, a grid of points in a rectangle, a final time $T$, a step $h$, and two radii $r < R$
2. for each point $\boldsymbol{\xi}$ of the grid, set $\mathbf{x} = \boldsymbol{\xi}$ and $t = 0$
3. $\quad$ while $t \le T$:
4. $\quad\quad$ if $\lVert \mathbf{x} - \mathbf{p} \rVert < r$, mark $\boldsymbol{\xi}$ as attracted and go to the next point
5. $\quad\quad$ if $\lVert \mathbf{x} - \mathbf{p} \rVert \ge R$ or $\mathbf{x}$ is not a number, mark $\boldsymbol{\xi}$ as not attracted and go to the next point
6. $\quad\quad$ replace $\mathbf{x}$ by one step of @alg:foe-rk4 with the step $h$, and $t$ by $t + h$
7. $\quad$ mark $\boldsymbol{\xi}$ as not attracted
:::

The radius $r$ should be small enough that the ball $B_r$ lies in a region that is known to be attracted, such as a set $\Omega_c$ of @prop:lyap-sublevel. Then a point marked as attracted is attracted, up to the error of the steps. A point marked as not attracted may only be slow, so the estimate of the basin errs on the small side. The Go package `lyapunov` of this volume has the method as `Basin`. The loop of steps 3 to 6 is this.

```go file=examples/N4/lyapunov/lyapunov.go region=lyap-basin
for t := 0.0; t <= T; t += h {
    d := math.Hypot(x[0]-eq[0], x[1]-eq[1])
    switch {
    case d < r:
        return true
    case !(d < R): // also true for NaN
        return false
    }
    x = rk.RK4(f, t, x, h)
}
return false
```

The test of the package runs the method on @eq:lyap-basin-system with a grid of $41 \times 41$ points on the square $[-4, 4]^2$, $T = 40$, $h = 0.01$, $r = 10^{-3}$ and $R = 100$. Every grid point with $|x_1 x_2 - 2| \ge 0.1$ lands on the right side of the hyperbola. The share of the grid that is marked attracted is $0.6847$. The exact share of the area of the square in the basin is $1 - (28 - 12 \ln 2)/64 \approx 0.6925$, and the difference comes from the grid points near the hyperbola.

::: check chk:lyap-asymptotic
1. Is $V = x_1^2 + x_2^2$ a strict Lyapunov function at $\mathbf{0}$ for $x_1' = -x_1$, $x_2' = -x_2 + x_1 x_2$ on all of $\mathbb{R}^2$? On which disk is it strict?
2. The equilibrium $0$ of $x' = -x + x^3$ is asymptotically stable. Find its basin.
3. Why does the basin of an asymptotically stable equilibrium never contain a second equilibrium?
:::
