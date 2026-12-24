---
title: The heat trace
---

Let $U \subset \mathbb{R}^n$ be open with $|U| < \infty$, not necessarily bounded or with a regular boundary. When $-\Delta_U$ has compact resolvent, its eigenvalues $0 < \lambda_1 \le \lambda_2 \le \cdots$ are counted by $N(\lambda) = \#\{k : \lambda_k < \lambda\}$, and the **heat trace** is
$$ \operatorname{tr} e^{t\Delta_U} = \sum_{k} e^{-t\lambda_k} = \int_0^\infty e^{-t\lambda} \, dN(\lambda) , \qquad t > 0 . $$ {#eq:trid-heat-trace}

::: proposition prop:trid-heat-upper (Upper bound for the heat trace)
For $t > 0$, $e^{t\Delta_U}$ is trace class with $\operatorname{tr} e^{t\Delta_U} \le (4\pi t)^{-n/2} |U|$. So $-\Delta_U$ has compact resolvent.
:::

::: proof
Let $T = e^{t\Delta_U/2}$, so $T = T^*$ and $T^2 = e^{t\Delta_U}$. Since $K_s * K_s = K_{2s}$ and $K_s$ is even, $\lVert K_{t/2} \rVert_2^2 = K_t(0) = (4\pi t)^{-n/2}$. Let $(e_j)$ be an orthonormal basis of $L^2(U)$ and fix $N$. For $c \in \mathbb{C}^N$ with $|c| \le 1$ and $f = \sum_{j \le N} c_j e_j$, @prop:qfrm-domination and the Cauchy-Schwarz inequality give $|\sum_{j \le N} c_j \, T e_j(x)| \le (K_{t/2} * |f|)(x) \le \lVert K_{t/2} \rVert_2 \lVert f \rVert_2 \le (4\pi t)^{-n/4}$ for almost every $x$. Outside one null set this holds for all $c$ with rational real and imaginary parts, so for all $c$ with $|c| \le 1$, and then $\sum_{j \le N} |T e_j(x)|^2 \le (4\pi t)^{-n/2}$. Integrate over $U$ and let $N \to \infty$: $\lVert T \rVert_{\mathcal{S}_2}^2 \le (4\pi t)^{-n/2} |U|$. So $e^{t\Delta_U} = T^* T$ is trace class with trace $\lVert T \rVert_{\mathcal{S}_2}^2$ (@prop:trid-trace).

On the range of the spectral projection of $-\Delta_U$ for $(-\infty, \lambda)$, $\lVert e^{t\Delta_U} u \rVert \ge e^{-t\lambda} \lVert u \rVert$. A compact operator is bounded below only on a finite-dimensional subspace, so this range is finite-dimensional, $\sigma_{ess}(-\Delta_U) = \emptyset$, and @cor:essp-compact-resolvent applies.
:::

A lower bound needs the kernel of a cube. On $I = (-r, r)$ the eigenfunctions are $\varphi_k(x) = r^{-1/2} \sin(k\pi (x + r)/(2r))$ with eigenvalues $\lambda_k = (k\pi/(2r))^2$, and as in @ex:spub-heat-interval, $e^{t\Delta_I}$ has the continuous kernel $p_I(t, x, y) = \sum_k e^{-t\lambda_k} \varphi_k(x) \varphi_k(y)$. On the cube $Q = I^n$ the products $\Phi_k = \varphi_{k_1}(x_1) \cdots \varphi_{k_n}(x_n)$ are smooth on $\overline{Q}$ with $-\Delta \Phi_k = (\lambda_{k_1} + \cdots + \lambda_{k_n}) \Phi_k$. They are $H^1$ limits of products of test functions on $I$, since $\varphi_k \in Q_I$. So they lie in the form domain of $-\Delta_Q$ and are eigenfunctions by @eq:qfrm-dirichlet-domain. They are orthonormal by Fubini's theorem (@thm:fub-fubini, @thm:fub-complete). They are also complete. For $n = 1$ this is @ex:spub-dirichlet-interval after a change of scale. Let $f \in L^2(Q)$ be orthogonal to all of them, and let $\Psi$ be a product in the last $n - 1$ variables. By Tonelli's theorem (@thm:fub-tonelli) and the Cauchy-Schwarz inequality, $g(x_1) = \langle f(x_1, \cdot), \Psi \rangle$ lies in $L^2(I)$, and by Fubini's theorem it is orthogonal to every $\varphi_k$, so $g(x_1) = 0$ for almost every $x_1$. There are countably many $\Psi$, so for almost every $x_1$ the function $f(x_1, \cdot)$ is orthogonal to all of them. By induction on $n$ it is zero, and so $f = 0$. By @thm:spub-compact-resolvent, $e^{t\Delta_Q} u = \sum_k e^{-t(\lambda_{k_1} + \cdots + \lambda_{k_n})} \langle u, \Phi_k \rangle \Phi_k$. Since $|\varphi_k| \le r^{-1/2}$ and $\sum_k e^{-t\lambda_k} < \infty$, the kernel series $\sum_k e^{-t(\lambda_{k_1} + \cdots + \lambda_{k_n})} \Phi_k(x) \Phi_k(y)$ converges absolutely and uniformly. It is the kernel of $e^{t\Delta_Q}$, and it factors as $p_Q(t, x, y) = \prod_i p_I(t, x_i, y_i)$.

::: lemma lem:trid-interval-kernel (The kernel at the centre of a cube)
$p_I(t, 0, 0) = (4\pi t)^{-1/2} \sum_{j \in \mathbb{Z}} (-1)^j e^{-j^2 r^2/t}$, and $p_Q(t, 0, 0) \ge (4\pi t)^{-n/2} (1 - 2n e^{-r^2/t})$.
:::

::: proof
Since $\varphi_k(0)^2$ is $1/r$ for odd $k$ and $0$ for even $k$, $p_I(t, 0, 0) = \frac{1}{2r} \sum_{k \text{ odd}} e^{-ak^2}$ with $a = \pi^2 t/(4r^2)$, the sum over all odd $k \in \mathbb{Z}$. This sum is $\vartheta(a/\pi) - \vartheta(4a/\pi)$ for $\vartheta(s) = \sum_{m \in \mathbb{Z}} e^{-\pi m^2 s}$. Apply @thm:psum-theta to both terms. Since $\pi^2/a = 4r^2/t$,
$$ \sum_{k \text{ odd}} e^{-ak^2} = \sqrt{\frac{\pi}{a}} \Big( \sum_{m} e^{-4m^2 r^2/t} - \frac12 \sum_{j} e^{-j^2 r^2/t} \Big) = \frac{r}{\sqrt{\pi t}} \sum_{j} (-1)^j e^{-j^2 r^2/t} , $$
because the first sum is the part of the second over even $j$. This is the formula. The sum is $1 - 2e^{-r^2/t} + 2(e^{-4r^2/t} - e^{-9r^2/t}) + \cdots$ with decreasing terms, so it is at least $1 - 2e^{-r^2/t}$. Bernoulli's inequality $(1 - s)^n \ge 1 - ns$ for $s \le 1$ bounds $p_Q(t, 0, 0) = p_I(t, 0, 0)^n$; for $s > 1$ the bound is negative, so it holds.
:::

The term $j$ is the free kernel $K_t$ of an image source at $2rj$ with the sign $(-1)^j$, and the signs make the sum vanish at $\pm r$ (@fig:trid-images).

::: figure fig:trid-images {fig=n12-trid-images width=0.95}
(a) $p_I(t, x, 0)$ on $I = (-1, 1)$ for $t = 0.1$ (solid) as the sum of the signed Gaussians at $2j$ (dashed). (b) $(4\pi t)^{1/2} p_I(t, 0, 0)$ (solid) and the bound $1 - 2e^{-1/t}$ (dashed).
:::

Let $d(x)$ be the distance from $x \in U$ to $\mathbb{R}^n \setminus U$.

::: theorem thm:trid-heat-trace (The heat trace to first order)
Let $U \subset \mathbb{R}^n$ be open with $|U| < \infty$, and let $M, \rho_0 > 0$ with $|\{x \in U : d(x) < \rho\}| \le M\rho$ for $0 < \rho \le \rho_0$. Then for $t > 0$,
$$ |U| - nM\sqrt{\pi n t} - 2n |U| e^{-\rho_0^2/(nt)} \le (4\pi t)^{n/2} \operatorname{tr} e^{t\Delta_U} \le |U| . $$ {#eq:trid-heat-trace-bounds}
So $\operatorname{tr} e^{t\Delta_U} = (4\pi t)^{-n/2} (|U| + O(\sqrt t))$ as $t \to 0$.
:::

::: proof
*The kernel.* By the proof of @prop:trid-heat-upper, $T = e^{t\Delta_U/2}$ is a Hilbert-Schmidt operator, so it has a kernel $k \in L^2(U \times U)$, real and symmetric since $T$ is self-adjoint and real. Let $p_U(x) = \int_U k(x, z)^2 \, dz$. Then $\operatorname{tr} e^{t\Delta_U} = \lVert T \rVert_{\mathcal{S}_2}^2 = \int_U p_U(x) \, dx$.

*Comparison with a cube.* Let $Q \subset U$ be a cube and $k_Q$ the kernel of $e^{t\Delta_Q/2}$. By @prop:qfrm-domination, $0 \le e^{t\Delta_Q/2} f \le T f$ for $f \ge 0$ supported in $Q$. Testing with $f = \mathbf{1}_A$ and $\mathbf{1}_B$ for boxes $A, B \subset Q$ gives $0 \le k_Q \le k$ almost everywhere on $Q \times Q$. So for almost every $x \in Q$, $p_U(x) \ge \int_Q k_Q(x, z)^2 \, dz = p_Q(t, x, x)$, where the equality is Parseval's identity for the expansion of $k_Q(x, \cdot)$ in the eigenfunctions of $Q$. Take all cubes with rational centres and sides at once. Since $p_Q(t, x, x)$ is continuous in the centre and the side of $Q$, for almost every $x \in U$ the inequality holds for every cube $Q$ with $x \in Q \subset U$.

*The cube at $x$.* The cube with centre $x$ and half-side $r = d(x)/\sqrt n$ has half-diagonal $d(x)$, so it lies in $U$ (@fig:trid-cubes). By @lem:trid-interval-kernel, translated to $x$, $p_U(x) \ge (4\pi t)^{-n/2} (1 - 2n e^{-d(x)^2/(nt)})$.

*Integration.* By Tonelli's theorem,
$$ \int_U e^{-d^2/(nt)} \, dx = \int_0^\infty |\{d < \rho\}| \, \frac{2\rho}{nt} e^{-\rho^2/(nt)} \, d\rho \le \frac{M\sqrt{\pi n t}}{2} + |U| e^{-\rho_0^2/(nt)} , $$
by $|\{d < \rho\}| \le M\rho$ for $\rho \le \rho_0$, $|\{d < \rho\}| \le |U|$ for $\rho > \rho_0$, and $\int_0^\infty \rho^2 e^{-\rho^2/(nt)} \, d\rho = \sqrt{\pi} (nt)^{3/2}/4$. Integrating the bound for $p_U$ gives the left side of @eq:trid-heat-trace-bounds, and the right side is @prop:trid-heat-upper.
:::

::: figure fig:trid-cubes {fig=n12-trid-cubes width=0.8}
An ellipse with, at some points $x$, the square of centre $x$ and half-diagonal $d(x)$. The dashed curve is at the distance $\sqrt{2t}$ from the boundary, $t = 0.03$. Outside it the bound of @lem:trid-interval-kernel is poor, on a strip of measure about $|\partial U| \sqrt{2t}$.
:::

For a planar domain with a piecewise smooth boundary, $M$ is about $|\partial U|$, and the error has the order of the true second term $-|\partial U| / (8\sqrt{\pi t})$.

::: check chk:trid-heat-trace
1. For the interval $(0, L)$, show that the heat trace is at most $L/\sqrt{4\pi t}$ for every $t > 0$.
2. Why is $p_U(x) \le (4\pi t)^{-n/2}$ for almost every $x$?
:::
