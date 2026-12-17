---
title: Periodic orbits
---

A hyperbolic periodic orbit of a flow has stable and unstable manifolds too, and the Poincaré map reduces them to the manifolds of a fixed point. Each solution on the stable manifold winds closer and closer to the orbit, and it does more: it falls into step with one particular solution on the orbit. In $\mathbb{R}^3$ the manifolds are surfaces, and the sign of a multiplier decides whether they are cylinders or Möbius bands.

## The manifolds of a periodic orbit

Let $\Gamma$ be a periodic orbit of period $T$ of $x' = f(x)$, with $f$ of class $C^k$ on an open set of $\mathbb{R}^n$. Let $p \in \Gamma$, let $\Sigma$ be a hyperplane through $p$ transverse to $f(p)$, and let $P$ be the Poincaré map of @thm:orb-poincare-map. Suppose $\Gamma$ is hyperbolic (@def:hgr-hyperbolic-cycle), with $n_s$ of its nontrivial multipliers inside the unit circle and $n_u$ outside, so $n_s + n_u = n - 1$. The *stable set* of $\Gamma$ is the set $W^s(\Gamma)$ of the points $x$ whose distance $\operatorname{dist}(\varphi_t(x), \Gamma)$ to $\Gamma$ tends to $0$ as $t \to \infty$, and the *unstable set* $W^u(\Gamma)$ is defined with $t \to -\infty$.

::: theorem thm:stm-periodic-orbit (Manifolds of a periodic orbit)
In this setting let $W^s_{\mathrm{loc}}(p)$ be the local stable manifold of $p$ for $P$, a $C^k$ disc of dimension $n_s$ in $\Sigma$.

1. The map $(t, x) \mapsto \varphi_t(x)$ from $\mathbb{R} \times W^s_{\mathrm{loc}}(p)$ to $\mathbb{R}^n$ is of class $C^k$ with an injective derivative, so its image is a $C^k$ surface of dimension $n_s + 1$ near each of its points. It contains $\Gamma$.
2. A point near $\Gamma$ lies in $W^s(\Gamma)$ exactly when its solution meets $W^s_{\mathrm{loc}}(p)$.
3. Every $x \in W^s(\Gamma)$ has an *asymptotic phase*: there is a $y \in \Gamma$ with $\lVert \varphi_t(x) - \varphi_t(y) \rVert \to 0$ exponentially fast as $t \to \infty$.

The same holds for $W^u(\Gamma)$ with $t \to -\infty$ and the dimension $n_u + 1$.
:::

::: proof
By @prop:hgr-cycle-multipliers the eigenvalues of $DP(p)$ are the nontrivial multipliers, so $p$ is a hyperbolic fixed point of $P$, and @thm:stm-smooth gives the disc $W^s_{\mathrm{loc}}(p) = W^s_{B_r}(p)$.

1. The map is $C^k$ by @thm:dep-differentiable. Its derivative at $(t, x)$ sends $(s, v)$, with $v$ tangent to the disc, to $s f(\varphi_t(x)) + D\varphi_t(x) v = D\varphi_t(x) \big( s f(x) + v \big)$, since $D\varphi_t(x) f(x) = f(\varphi_t(x))$. The matrix $D\varphi_t(x)$ is invertible, and $f(x)$ is not tangent to $\Sigma$ for $x$ near $p$, so the derivative is injective. The image contains the orbit of $p$, which is $\Gamma$.

2. Let $x_0 \in W^s_{\mathrm{loc}}(p)$. Then $P^m(x_0) \to p$, and between two crossings of $\Sigma$ the solution stays close to the arc of $\Gamma$ from $p$ back to $p$, by continuous dependence on the initial value (@thm:dep-continuous). So $\operatorname{dist}(\varphi_t(x_0), \Gamma) \to 0$. Conversely, if the distance tends to $0$, then from some time on the solution lies in a thin tube about $\Gamma$. There it crosses $\Sigma$ once per turn near $p$, at points $x_m = P^m(x_0)$, and the only point of $\Gamma$ on $\Sigma$ near $p$ is $p$, so $x_m \to p$. For large $m$ all $x_m$ lie in $B_r$, so $x_m \in W^s_{\mathrm{loc}}(p)$.

3. Let $x_0 \in W^s_{\mathrm{loc}}(p)$ be on the solution of $x$, so that $\lVert P^m(x_0) - p \rVert \le \mu^{-m} r$ with $\mu > 1$. The return time $\tau$ is $C^1$ with $\tau(p) = T$, so $|\tau(P^m(x_0)) - T| \le C \mu^{-m}$, and the sums $s_m = \sum_{i < m} \big( \tau(P^i(x_0)) - T \big)$ converge to some $s$, geometrically fast. At the times $t_m = mT + s_m$ we have $\varphi_{t_m}(x_0) = P^m(x_0)$. Let $y = \varphi_{-s}(p) \in \Gamma$; then $\varphi_{t_m}(y) = \varphi_{s_m - s}(p)$. Both points tend to $p$ geometrically fast, and between $t_m$ and $t_{m+1}$ Grönwall's inequality keeps the distance within a fixed multiple. This proves 3 for $x_0$, and so for $x$.
:::

## Saddle cycles in space

In $\mathbb{R}^3$ a hyperbolic cycle with $n_s = n_u = 1$ is a *saddle cycle*. Its nontrivial multipliers $\mu_s$ and $\mu_u$ are real, since a complex pair would have equal moduli. They have the same sign: by Liouville's formula (@thm:dep-liouville) the monodromy matrix has the determinant $\mu_s \mu_u = \exp \int_0^T \operatorname{tr} Df(\varphi_t(p)) \, dt > 0$.

The local stable manifold of $P$ is an arc through $p$, and $P$ maps it into itself. If $\mu_s > 0$, $P$ keeps each half of the arc on its side of $p$; if $\mu_s < 0$, it swaps the halves. The stable manifold of $\Gamma$ near $\Gamma$ is swept out by the arc as it travels once around $\Gamma$ with the flow, and when it comes back it is glued to itself by $P$. So it is a band glued without a twist, an annulus, if $\mu_s > 0$, and a band glued with a half twist, a Möbius band, if $\mu_s < 0$. The unstable manifold is an annulus or a Möbius band in the same way, with the same type, since $\mu_u$ has the sign of $\mu_s$.

For the saddle cycle of @ex:hgr-saddle-cycle both multipliers are positive. Its stable manifold is the plane $z = 0$ near the circle, an annulus, and its unstable manifold is the cylinder $r = 1$. The next example twists them.

::: example ex:stm-twisted-cycle (A twisted saddle cycle)
In cylindrical coordinates $(r, \theta, z)$ with $u = r - 1$, let
$$ \theta' = 1 , \qquad \begin{pmatrix} u \\ z \end{pmatrix}' = \left( \frac12 \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} - 0.05 \, I - 0.15 \begin{pmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{pmatrix} \right) \begin{pmatrix} u \\ z \end{pmatrix} . $$ {#eq:stm-twisted}
The right side depends on $\theta$ only through $\cos\theta$ and $\sin\theta$, so this is a smooth system on $\mathbb{R}^3$ minus the $z$-axis, and the circle $u = z = 0$ is a periodic orbit of period $2\pi$. Let $R(\phi)$ be the rotation by $\phi$ in the $(u, z)$-plane. In the coordinates $(\tilde u, \tilde z) = R(-\theta/2)(u, z)$, which turn by half the angle of the solution, the system becomes $\tilde u' = -0.2 \tilde u$, $\tilde z' = 0.1 \tilde z$ (@exr:stm-twisted). After one turn $R(\pi) = -I$, so the Poincaré map on $\theta = 0$ is $(u, z) \mapsto (-e^{-0.4\pi} u, \, -e^{0.2\pi} z)$, with the multipliers $-0.2846$ and $-1.8745$. The stable manifold is the set $\tilde z = 0$: in the half-plane at angle $\theta$, the line through the circle in the direction $(\cos\frac\theta2, \sin\frac\theta2)$. This line turns by $\pi$ as $\theta$ goes once around, so the stable manifold is a Möbius band, and so is the unstable manifold $\tilde u = 0$ (@fig:stm-saddle-cycle).
:::

::: figure fig:stm-saddle-cycle {fig=n10-stm-saddle-cycle panels=2 width=1.0}
The stable (grey) and unstable (accent) manifolds of two saddle cycles in space, near the cycle (black). (a) The cycle of @ex:hgr-saddle-cycle, with positive multipliers: the stable manifold is an annulus in the plane $z = 0$ and the unstable manifold a piece of the cylinder $r = 1$. (b) The cycle of @ex:stm-twisted-cycle, with negative multipliers: both manifolds are Möbius bands, and each makes a half turn about the cycle.
:::

::: check chk:stm-periodic-orbits
1. For the cycle of @ex:hgr-saddle-cycle, describe $W^s(\Gamma)$ and $W^u(\Gamma)$ completely, and give the asymptotic phase of a point $(r, \theta, 0)$ with $r > 0$.
2. Can a saddle cycle in $\mathbb{R}^3$ have an annulus as its stable manifold and a Möbius band as its unstable manifold?
3. In @ex:stm-twisted-cycle, where does the solution through $(u, \theta, z) = (0.1, 0, 0.1)$ cross the section $\theta = 0$ after one turn?
:::
