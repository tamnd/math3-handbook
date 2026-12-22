---
title: Positivity
---

Heat flows from hot to cold, so a positive initial temperature stays positive. For $-\Delta$ on $\mathbb{R}^n$ this is visible in the kernel: $e^{t\Delta} f = K_t * f$ with the positive Gaussian $K_t$ of @def:fpde-heat-kernel. On a general open set there is no formula for the kernel. This section reads positivity off the form instead.

Let $\mathcal{H} = L^2(X, \mu)$ for a $\sigma$-finite measure space. A bounded operator $T$ is positivity preserving if $f \ge 0$ implies $T f \ge 0$ almost everywhere. Such a $T$ maps real functions to real functions, and $|T f| \le T |f|$. For real $f$ this follows from $T f = T f^+ - T f^-$. For complex $f$, $\operatorname{Re}(e^{i\theta} T f) = T \operatorname{Re}(e^{i\theta} f) \le T |f|$ for each $\theta$, and the supremum over a countable dense set of $\theta$ is $|T f|$. A limit in norm of positivity preserving operators is positivity preserving, since a subsequence converges almost everywhere.

::: theorem thm:qfrm-beurling-deny (The criterion of Beurling and Deny)
Let $A \ge m$ be self-adjoint in $L^2(X, \mu)$, with the closed form $q$. The following are equivalent.

1. $e^{-tA}$ is positivity preserving for every $t > 0$.
2. If $u \in Q(q)$, then $|u| \in Q(q)$ and $q(|u|) \le q(u)$.
3. $(\lambda + A)^{-1}$ is positivity preserving for every $\lambda > -m$.
:::

Part 2 is the **Beurling-Deny criterion**: an energy that does not increase when $u$ is replaced by $|u|$ gives a heat flow that keeps positive functions positive.

::: proof
Replacing $A$ by $A - m$ multiplies $e^{-tA}$ by $e^{tm}$, shifts $\lambda$ by $m$, and subtracts $m \lVert u \rVert^2 = m \lVert |u| \rVert^2$ from both sides of $q(|u|) \le q(u)$. So we may assume $m = 0$.

*1 implies 2.* Let $P_t = e^{-tA}$ and $q_t(u) = \frac1t \langle u, (1 - P_t) u \rangle$. Since $\langle u, P_t u \rangle$ is real and $|P_t u| \le P_t |u|$,
$$ \langle u, P_t u \rangle \le \int |u| \, |P_t u| \, d\mu \le \langle |u|, P_t |u| \rangle , $$
so $q_t(|u|) \le q_t(u)$. For $u \in Q(q)$, @eq:qfrm-form-limit gives $q_t(|u|) \le q_t(u) \le q(u)$, and as $t \to 0$ the limit of $q_t(|u|)$ is finite. By @eq:qfrm-form-limit again, $|u| \in Q(q)$ and $q(|u|) \le q(u)$.

*2 implies 3.* Let $\lambda > 0$, $f \ge 0$ and $u = (\lambda + A)^{-1} f$. The form $p = q + \lambda \lVert \cdot \rVert^2$ is closed with the operator $\lambda + A$, so $p(v, u) = \langle v, f \rangle$ for $v \in Q(q)$, and
$$ J(v) = p(v) - 2 \operatorname{Re} \langle f, v \rangle = p(v - u) - p(u) . $$
Since $p(w) \ge \lambda \lVert w \rVert^2$, $u$ is the only minimizer of $J$ on $Q(q)$. By part 2, $p(|u|) \le p(u)$, and since $f \ge 0$, $\operatorname{Re} \langle f, u \rangle \le \langle f, |u| \rangle$. So $J(|u|) \le J(u)$, hence $|u| = u$, and $u \ge 0$.

*3 implies 1.* The operator $(1 + \frac tn A)^{-n} = (\frac nt)^n (\frac nt + A)^{-n}$ is positivity preserving, and it tends to $e^{-tA}$ in norm by @prop:ston-euler.
:::

::: figure fig:qfrm-beurling-deny {fig=n12-qfrm-beurling-deny width=0.95}
Two functions $u$ in $H_0^1(0, 1)$ and their moduli, with the energies $\int |u'|^2$. (a) $u = \sin 2\pi x$, a real function: $|u|$ has a corner at $\frac12$ and the same energy $2\pi^2$. (b) $u = \sin(\pi x) e^{2\pi i x}$, a complex function drawn by its real and imaginary parts: $|u| = \sin \pi x$ has the energy $\pi^2 / 2$, much less than $q(u) = 5\pi^2 / 2$, since the phase of $u$ turns and $|u|$ does not.
:::

## The Dirichlet Laplacian

To apply the criterion to $-\Delta_U$ we need $|u| \in Q_U$. We also prove two facts about the order of functions that the domination below and the finite elements of @sec:qfrm-computing use. Let $G_\varepsilon(s) = \operatorname{sign}(s) \, g_\varepsilon(|s|)$ for real $s$, where $g_\varepsilon(r) = 0$ for $r \le \varepsilon$, $g_\varepsilon(r) = (r - \varepsilon)^2 / (2\varepsilon)$ for $\varepsilon \le r \le 2\varepsilon$, and $g_\varepsilon(r) = r - \frac32 \varepsilon$ for $r \ge 2\varepsilon$. Then $G_\varepsilon$ is $C^1$ with $0 \le G_\varepsilon' \le 1$, $G_\varepsilon = 0$ on $[-\varepsilon, \varepsilon]$, and $|G_\varepsilon(s) - s| \le 2\varepsilon$.

::: lemma lem:qfrm-lattice (The lattice of form domains)
Let $U \subset \mathbb{R}^n$ be open.

1. If $u \in Q_U$, then $|u| \in Q_U$ and $\int |\nabla |u||^2 \le \int |\nabla u|^2$.
2. If $u \in H^1(\mathbb{R}^n)$ vanishes outside a compact subset of $U$, then $u \in Q_U$. The same holds if $u \in H^1(\mathbb{R}^n)$ is real and continuous with bounded support, and $u = 0$ outside $U$.
3. If $u \in Q_U$, $w \in H^1(\mathbb{R}^n)$ and $0 \le w \le |u|$, then $w \in Q_U$.
:::

::: proof
*Part 1.* For $u \in C_c^\infty(U)$ and $\varepsilon > 0$, the function $g = (|u|^2 + \varepsilon^2)^{1/2} - \varepsilon$ lies in $C_c^\infty(U)$, with $\nabla g = \operatorname{Re}(\bar u \nabla u) / (|u|^2 + \varepsilon^2)^{1/2}$, so $|\nabla g| \le |\nabla u|$. As $\varepsilon \to 0$, $g \to |u|$ uniformly on the support of $u$. By @prop:qfrm-lower-semicontinuous, $|u| \in Q_U$ with $q_U(|u|) \le q_U(u)$. For general $u$ take $u_k \in C_c^\infty(U)$ with $u_k \to u$ in the form norm. Then $|u_k| \to |u|$ in $L^2$ and $q_U(|u_k|) \le q_U(u_k) \to q_U(u)$, and the same proposition applies.

*Part 2.* Let $\varphi_\delta$ be a mollifier. For small $\delta$, $\varphi_\delta * u$ lies in $C_c^\infty(U)$, and its transform $\hat \varphi_\delta \hat u$ tends to $\hat u$ in $L^2((1 + |\xi|^2) \, d\xi)$ by dominated convergence, since $|\hat \varphi_\delta| \le 1$ and $\hat \varphi_\delta \to 1$. So $\varphi_\delta * u \to u$ in $H^1(\mathbb{R}^n)$, and $u \in Q_U$. For the second statement we first prove the chain rule: $G_\varepsilon(u) \in H^1(\mathbb{R}^n)$ with $\nabla G_\varepsilon(u) = G_\varepsilon'(u) \nabla u$. Let $u_k = \varphi_{1/k} * u$, which tends to $u$ in $H^1$ and, for a subsequence, almost everywhere. Then $G_\varepsilon(u_k) \to G_\varepsilon(u)$ in $L^2$, since $G_\varepsilon$ has Lipschitz constant $1$, and
$$ G_\varepsilon'(u_k) \nabla u_k - G_\varepsilon'(u) \nabla u = G_\varepsilon'(u_k) (\nabla u_k - \nabla u) + (G_\varepsilon'(u_k) - G_\varepsilon'(u)) \nabla u \to 0 $$
in $L^2$, the second term by dominated convergence. Integrating $G_\varepsilon(u_k) \partial_j \varphi$ by parts and passing to the limit gives the rule. Now $G_\varepsilon(u)$ vanishes outside the set $\{ |u| \ge \varepsilon \}$, which is closed, bounded and contained in $U$, so $G_\varepsilon(u) \in Q_U$ with $q_U(G_\varepsilon(u)) \le \int |\nabla u|^2$. As $\varepsilon \to 0$, $G_\varepsilon(u) \to u$ in $L^2$, and @prop:qfrm-lower-semicontinuous gives $u \in Q_U$.

*Part 3.* Take $u_k \in C_c^\infty(U)$ with $u_k \to u$ in the form norm, and let $z_k = \min(w, |u_k|) = \frac12 (w + |u_k| - |w - |u_k||)$. By part 1 for $\mathbb{R}^n$, where $Q_{\mathbb{R}^n} = H^1(\mathbb{R}^n)$, $z_k \in H^1(\mathbb{R}^n)$ with $\lVert \nabla z_k \rVert \le \lVert \nabla w \rVert + \lVert \nabla u_k \rVert$, which is bounded. $z_k$ vanishes outside the support of $u_k$, so $z_k \in Q_U$ by part 2. Since $|\min(w, a) - \min(w, b)| \le |a - b|$, $z_k \to \min(w, |u|) = w$ in $L^2$, and @prop:qfrm-lower-semicontinuous gives $w \in Q_U$.
:::

By part 1 and @thm:qfrm-beurling-deny, the heat operators $e^{t\Delta_U}$ are positivity preserving for every open set $U$. The next proposition compares them for two sets.

::: proposition prop:qfrm-domination (Domination of heat operators)
Let $U \subset V$ be open, $f \in L^2(U)$ extended by $0$ to $V$, and $t \ge 0$. Then, almost everywhere on $V$,
$$ |e^{t\Delta_U} f| \le e^{t\Delta_V} |f| \le K_t * |f| , $$
with $e^{t\Delta_U} f$ extended by $0$ outside $U$ and the heat kernel $K_t$ of @def:fpde-heat-kernel.
:::

::: proof
*The resolvents.* Let $\lambda > 0$, $f \ge 0$, $u = (\lambda - \Delta_U)^{-1} f$ and $v = (\lambda - \Delta_V)^{-1} f$. Both are $\ge 0$ by part 3 of @thm:qfrm-beurling-deny. Let $p(w) = \int |\nabla w|^2 + \lambda \lVert w \rVert^2$ and $J(w) = p(w) - 2 \operatorname{Re} \langle f, w \rangle$. As in the proof of that theorem, $u$ is the only minimizer of $J$ on $Q_U$ and $v$ the only minimizer on $Q_V$, and $Q_U \subset Q_V$ by @prop:qfrm-domain-inclusion. The function $\min(u, v) = \frac12 (u + v - |u - v|)$ lies in $H^1(\mathbb{R}^n)$ and $0 \le \min(u, v) \le u$, so it lies in $Q_U$ by part 3 of @lem:qfrm-lattice, and $\max(u, v) = \frac12 (u + v + |u - v|)$ lies in $Q_V$ by part 1. By the parallelogram law and part 1,
$$ p(\min(u, v)) + p(\max(u, v)) = \tfrac12 \big( p(u + v) + p(|u - v|) \big) \le \tfrac12 \big( p(u + v) + p(u - v) \big) = p(u) + p(v) , $$
and the linear terms satisfy $\langle f, \min(u, v) \rangle + \langle f, \max(u, v) \rangle = \langle f, u \rangle + \langle f, v \rangle$. So $J(\min(u, v)) + J(\max(u, v)) \le J(u) + J(v)$. Since $J(\min(u, v)) \ge J(u)$ and $J(\max(u, v)) \ge J(v)$, equality holds, and $\min(u, v) = u$ by uniqueness. So $u \le v$.

*The heat operators.* Let $R_U = (\lambda - \Delta_U)^{-1}$ and $R_V = (\lambda - \Delta_V)^{-1}$, both positivity preserving. If $0 \le g \le h$ with $g$ supported in $U$, then $R_U g \le R_V g \le R_V h$. By induction $R_U^k f \le R_V^k f$ for $f \ge 0$ and all $k$. With $\lambda = n/t$, $(1 - \frac tn \Delta_U)^{-n} f \le (1 - \frac tn \Delta_V)^{-n} f$, and @prop:ston-euler gives $e^{t\Delta_U} f \le e^{t\Delta_V} f$ in the limit. For complex $f$, $|e^{t\Delta_U} f| \le e^{t\Delta_U} |f| \le e^{t\Delta_V} |f|$. For $V = \mathbb{R}^n$, $e^{t\Delta} |f| = K_t * |f|$ by @prop:spub-laplacian, since the transform of $K_t$ is $e^{-4\pi^2 t |\xi|^2}$.
:::

When the heat operators have continuous kernels, the inequality holds for the kernels at every point. On $(0, \pi)$ the kernel $p_t(x, y)$ of @ex:spub-heat-interval is continuous, and for $f \ge 0$ concentrating at $y$ the proposition gives $0 \le p_t(x, y) \le K_t(x - y)$ (@fig:qfrm-heat-domination). For small $t$ the two kernels are close away from the ends, since the heat has not yet felt the boundary.

::: figure fig:qfrm-heat-domination {fig=n12-qfrm-heat-domination width=0.95}
The Dirichlet heat kernel $p_t(x, \pi/4)$ of $(0, \pi)$ (solid) and the free kernel $K_t(x - \pi/4)$ (dashed), for $t = 0.05$, $0.2$ and $0.5$. The Dirichlet kernel is $0$ at the ends and stays below the free one. At $t = 0.05$ the two nearly agree. Later the heat leaves through the ends: the integral $\int_0^\pi p_t(x, \pi/4) \, dx$ is $0.99$, $0.79$ and $0.55$ for the three times, while the free kernel keeps the integral $1$ over the line.
:::

::: pitfall
Not every closed form satisfies the criterion. On $L^2(0, 1)$ let $q(u) = \int_0^1 |u'|^2$ on $\{ u \in H^1(0, 1) : u(1) = -u(0) \}$, a closed subspace of $H^1(0, 1)$ by @eq:ubd-sup-bound, so $q$ is closed. If $u(0) = 1$, then $|u|(1) = 1 \ne -|u|(0)$, so $|u|$ is not in the form domain. The operator is $-u''$ with $u(1) = -u(0)$ and $u'(1) = -u'(0)$. Its eigenvalues are $(2j + 1)^2 \pi^2$, $j \ge 0$, with the eigenfunctions $\cos (2j+1)\pi x$ and $\sin (2j+1)\pi x$. For $f = \chi_{(0, 1/2)} \ge 0$ the first two terms dominate for large $t$, and $e^{-tA} f \approx \frac{2}{\pi} e^{-\pi^2 t} (\cos \pi x + \sin \pi x)$, which is negative near $x = 1$.
:::

::: check chk:qfrm-positivity
1. Show that a positivity preserving self-adjoint $T$ with $\lVert T \rVert \le 1$ satisfies $\langle |u|, (1 - T) |u| \rangle \le \langle u, (1 - T) u \rangle$.
2. Let $u \in C^1[0, 1]$ be real with finitely many zeros. Show that $|u| \in H^1(0, 1)$ with $\int_0^1 |(|u|)'|^2 = \int_0^1 |u'|^2$.
:::
