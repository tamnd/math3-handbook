---
title: When no continuous law exists
---

A unicycle on the plane has the position $(x, y)$ and the heading $\theta$. It can roll forward with the speed $u_1$ and turn with the rate $u_2$:
$$ x' = u_1 \cos \theta , \qquad y' = u_1 \sin \theta , \qquad \theta' = u_2 . $$ {#eq:lyct-unicycle}
It cannot slide sideways. Still it can reach each state. To move from $(0, 0, 0)$ to $(0, d, 0)$, turn by $\pi / 2$, roll the distance $d$, and turn back by $-\pi / 2$. Is there a law $u = k(x, y, \theta)$ that brings it to the origin from each nearby start? This section shows that no locally Lipschitz law does.

## Brockett's theorem

For a set $A$ write $F(A) = \{ F(x) : x \in A \}$, and let $B_r$ be the open ball of radius $r$ about $0$.

The proof of the theorem below uses Brouwer's fixed point theorem, @thm:cmap-brouwer. It says that each continuous map of the closed unit ball $\bar B$ of $\mathbb{R}^n$ into itself has a fixed point. Its proof for $n \ge 2$ is in the volume on algebraic topology, G5. Let $S = \{ y : |y| = 1 \}$ be the unit sphere. We need three facts about maps into $S$.

::: lemma lem:lyct-no-retraction (Extensions of maps of the sphere) {lean="none: no Lean tie is planned"}
1. No continuous map $R \colon \bar B \to S$ has $R(y) = y$ for all $y \in S$.
2. Let $h \colon S \times [0, 1] \to S$ be continuous, and let $h_0 = h(\cdot, 0)$ be the restriction to $S$ of a continuous map $\bar B \to S$. Then $h_1 = h(\cdot, 1)$ is also such a restriction.
3. The map $y \mapsto -y$ of $S$ is not the restriction of a continuous map $\bar B \to S$.
:::

::: proof
*Part 1.* Suppose that $R$ exists. The map $y \mapsto -R(y)$ sends $\bar B$ into $S \subseteq \bar B$, so it has a fixed point $y$ by @thm:cmap-brouwer. Then $y = -R(y) \in S$, so $R(y) = y$ and $y = -y$. Hence $y = 0$, which is not in $S$.

*Part 2.* Let $g_0 \colon \bar B \to S$ be continuous with $g_0 = h_0$ on $S$. Put $g(y) = g_0(2y)$ for $|y| \le \frac12$, and $g(y) = h(y / |y|, 2|y| - 1)$ for $\frac12 \le |y| \le 1$. For $|y| = \frac12$ both formulas give $g_0(2y) = h_0(2y)$, so $g$ is continuous on $\bar B$. For $|y| = 1$ it gives $h_1(y)$.

*Part 3.* If $y \mapsto -y$ were the restriction of a continuous $g \colon \bar B \to S$, then $R = -g$ would contradict part 1.
:::

::: theorem thm:lyct-brockett (Brockett's condition) {lean="none: Mathlib has Brouwer only in special cases; no Lean tie is planned"}
Let $W \subseteq \mathbb{R}^n$ be open with $0 \in W$, let $F \colon W \to \mathbb{R}^n$ be locally Lipschitz with $F(0) = 0$, and let the origin be asymptotically stable for $x' = F(x)$. Then there is an $r_0 > 0$ such that for each $r \in (0, r_0]$ the set $F(B_r)$ contains a ball $B_\rho$ with $\rho > 0$.
:::

In words: near an asymptotically stable equilibrium the field takes all small values. The condition is called **Brockett's condition**. For a system $x' = f(x, u)$ and a law $u = k(x)$, the closed-loop field is $F(x) = f(x, k(x))$. So a stabilizing law can exist only if $f$ maps each neighbourhood of $(0, 0)$ onto a neighbourhood of $0$, when $k$ is locally Lipschitz with $k(0) = 0$.

The proof has four steps. First choose $r_0$ so that the solutions from $\bar B_{r_0}$ stay in $W$ and tend to $0$. Then $F$ has no zero on each sphere $S_r$, and the flow gives a homotopy without zeros from $F$ to a negative multiple of $x$ on $S_r$. If $F$ missed a small value $p$ on $\bar B_r$, then $F - p$, scaled to length $1$, and this homotopy would extend $y \mapsto -y$ from $S$ to $\bar B$. Part 3 of @lem:lyct-no-retraction says that no such extension exists.

::: proof
*Choice of $r_0$.* Take $r_1 > 0$ with $\bar B_{r_1} \subseteq W$. By stability and attraction (@def:lyap-asymptotic) there is an $r_0 > 0$ such that each solution from $\bar B_{r_0}$ exists for all $t \ge 0$, stays in $B_{r_1}$ and tends to $0$. Fix $r \in (0, r_0]$, let $S_r$ be the sphere $|x| = r$, and let $\varphi_t$ be the flow, as in @def:exu-flow.

*No equilibrium and no periodic point on $S_r$.* Let $x \in S_r$ and $\tau > 0$. If $\varphi_\tau(x) = x$, then $\varphi_{j\tau}(x) = x$ for all $j$, and $\varphi_{j\tau}(x) \to 0$, so $x = 0$, which is false. In the same way $F(x) \ne 0$, since otherwise $\varphi_t(x) = x$ for all $t$.

*A time $T$.* By stability there is a $\delta > 0$ such that solutions from $B_\delta$ stay in $B_{r/2}$. Each $x \in S_r$ has a time $t_x$ with $|\varphi_{t_x}(x)| < \delta$. By @prop:dep-flow-continuous the same holds for all points of an open neighbourhood of $x$. Finitely many of these neighbourhoods cover the compact set $S_r$. Let $T$ be the largest of their times. Then $|\varphi_T(x)| < r / 2$ for all $x \in S_r$.

*A homotopy to $-x$.* For $x \in S_r$ and $\tau \in [0, 2T]$ put
$$ H(x, \tau) = \begin{cases} F(x) & \tau = 0 , \\ \big( \varphi_\tau(x) - x \big) / \tau & 0 < \tau \le T , \\ \big( (2 - \tau / T) \varphi_T(x) - x \big) / T & T \le \tau \le 2T . \end{cases} $$
The two formulas agree at $\tau = T$. The map $H$ is continuous for $\tau > 0$ by @prop:dep-flow-continuous. At $\tau = 0$ write $(\varphi_\tau(x) - x) / \tau = \frac1\tau \int_0^\tau F(\varphi_s(x)) \, ds$. The flow is uniformly continuous on the compact set $[0, T] \times S_r$, and $F$ is uniformly continuous on $\bar B_{r_1}$. So this mean tends to $F(x)$ as $\tau \to 0$, uniformly in $x$, and $H$ is continuous. It has no zero. For $\tau = 0$ and $0 < \tau \le T$ this was shown above. For $T \le \tau \le 2T$ the factor $2 - \tau / T$ lies in $[0, 1]$, so the first term has length less than $r / 2 < |x|$. At $\tau = 2T$ we get $H(x, 2T) = -x / T$.

*Brouwer.* The number $m = \min \{ |F(x)| : x \in S_r \}$ is positive. Let $|p| < m$, and suppose that $F(x) \ne p$ for all $x \in \bar B_r$. Write $N(v) = v / |v|$ for $v \ne 0$. Then $g(y) = N(F(ry) - p)$ is a continuous map $\bar B \to S$. For $y \in S$ and $\sigma \in [0, 2]$ put
$$ h(y, \sigma) = \begin{cases} N\big( F(ry) - (1 - \sigma) p \big) & 0 \le \sigma \le 1 , \\ N\big( H(ry, 2T(\sigma - 1)) \big) & 1 \le \sigma \le 2 . \end{cases} $$
The first vector is not $0$, since $|F(ry)| \ge m > |p|$, and $H$ has no zero. At $\sigma = 1$ both formulas give $N(F(ry))$. So $h$ is continuous, and after the change $\sigma = 2s$ of the parameter it is a map $S \times [0, 1] \to S$. At $\sigma = 0$ it is $g$ on $S$, and at $\sigma = 2$ it is $N(-ry / T) = -y$. By part 2 of @lem:lyct-no-retraction the map $y \mapsto -y$ of $S$ is the restriction of a continuous map $\bar B \to S$. This contradicts part 3. So $F(x) = p$ for some $x \in \bar B_r$.

*The ball.* We proved that $F(\bar B_r) \supseteq B_{m(r)}$ for each $r \in (0, r_0]$, with $m(r) > 0$. For the open ball, $F(B_r) \supseteq F(\bar B_{r/2}) \supseteq B_\rho$ with $\rho = m(r/2)$.
:::

For $n = 1$ no topology is needed. The field has no zero on $0 < |x| \le r_0$. If $F(x) > 0$ for some $x \in (0, r_0]$, then $F > 0$ on $(0, r_0]$ by the intermediate value theorem, and the solution from $r_0 / 2$ moves away from $0$. So $F < 0$ on $(0, r_0]$ and, in the same way, $F > 0$ on $[-r_0, 0)$. Then the intermediate value theorem gives $F([-r, r]) \supseteq [F(r), F(-r)]$, an interval with $0$ inside.

The theorem was stated by Brockett in 1983 [@brockett1983]. Sontag gives it for $C^1$ data as [@sontag1998, Theorem 22, p. 253], and he proves it with a homotopy, as above, and the degree of a map [@sontag1998, Section 5.9, pp. 254-255]. The condition is necessary and not sufficient. For $x_1' = u$, $x_2' = x_2$ the map $f(x, u) = (u, x_2)$ sends each neighbourhood of $(0, 0)$ onto a neighbourhood of $0$. But $x_2' = x_2$ does not feel the control, and no law stabilizes the origin.

## Systems without drift

::: corollary cor:lyct-driftless (Systems without drift) {lean="none: no Lean tie is planned"}
Let $g_1, \dots, g_m \colon \mathbb{R}^n \to \mathbb{R}^n$ be locally Lipschitz with $m < n$, and let $g_1(0), \dots, g_m(0)$ be linearly independent. For the system
$$ x' = u_1 g_1(x) + \dots + u_m g_m(x) = G(x) u $$ {#eq:lyct-driftless}
no locally Lipschitz law $k \colon \mathbb{R}^n \to \mathbb{R}^m$ with $k(0) = 0$ makes the origin asymptotically stable.
:::

::: proof
Suppose that $k$ is such a law. Then $F(x) = G(x) k(x)$ is locally Lipschitz, since sums and products of locally Lipschitz functions are locally Lipschitz, and $F(0) = 0$. Since $m < n$ there is a vector $e \ne 0$ orthogonal to $g_1(0), \dots, g_m(0)$. Let $\Pi$ be the orthogonal projection onto the span of $g_1(0), \dots, g_m(0)$. The Gram determinant $\det \big( \Pi g_i(x) \cdot \Pi g_j(x) \big)_{i, j \le m}$ is a continuous function of $x$, and at $x = 0$ it is the Gram determinant of independent vectors, which is not $0$. So there is an $r_2 > 0$ such that $\Pi g_1(x), \dots, \Pi g_m(x)$ are linearly independent for $|x| < r_2$.

Let $|x| < r_2$ and $F(x) = \varepsilon e$ with a real $\varepsilon$. Apply $\Pi$: $\sum_i k_i(x) \, \Pi g_i(x) = \varepsilon \Pi e = 0$. So $k(x) = 0$, and then $\varepsilon e = F(x) = 0$, so $\varepsilon = 0$. Hence $F(B_r)$ contains no point $\varepsilon e$ with $\varepsilon \ne 0$ for $r \le r_2$, and it is not a neighbourhood of $0$. This contradicts @thm:lyct-brockett.
:::

::: example ex:lyct-unicycle (The unicycle)
For @eq:lyct-unicycle the fields are $g_1 = (\cos \theta, \sin \theta, 0)$ and $g_2 = (0, 0, 1)$. At the origin they are $(1, 0, 0)$ and $(0, 0, 1)$, which are independent, and $m = 2 < 3$. So no locally Lipschitz law $k$ with $k(0) = 0$ makes the origin asymptotically stable, although the unicycle can reach each state. The vector $e = (0, 1, 0)$ of the proof is the sideways motion. At states with $|\theta| \le \theta_0 < \pi / 2$ the velocity $(x', y') = u_1 (\cos \theta, \sin \theta)$ lies in the two sectors $|y'| \le |x'| \tan \theta_0$. So it is never $(0, \varepsilon)$ with $\varepsilon \ne 0$. @fig:lyct-brockett shows this.
:::

::: figure fig:lyct-brockett {fig=c24-lyct-brockett width=0.6}
The velocities $(x', y')$ of the unicycle at states with $|\theta| \le 0.3$ and controls with $|u_1| \le 1$. They fill two sectors around the $x'$ axis. The sideways velocity $(0, \varepsilon)$ is not among them for any $\varepsilon \ne 0$, so the closed-loop field of a law does not take all small values.
:::

The way out is to give up laws that depend only on the state. A law that depends on the time can stabilize the unicycle. Chapter 11 builds such laws in Section 11.7, with the periodic form of @thm:lyct-global.

::: check chk:lyct-brockett
1. For $n = 1$ and $F(x) = -x^3$, find $F(B_r)$.
2. Check that $x_1' = u_1$, $x_2' = u_2$, $x_3' = x_1 u_2 - x_2 u_1$ satisfies the hypotheses of @cor:lyct-driftless, and find the vector $e$.
3. For $F(x_1, x_2) = (x_2, -x_1)$, show that $F(B_r) = B_r$, while the origin is not asymptotically stable. What does this say about the converse of @thm:lyct-brockett?
:::
