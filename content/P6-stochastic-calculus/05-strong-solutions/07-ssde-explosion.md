---
title: "Explosion"
---

The growth condition in @eq:ssde-lipschitz cannot simply be dropped. Already without noise, an equation with a smooth drift may have a solution that runs off to infinity in finite time.

::: example ex:ssde-blowup (A solution that explodes)
The equation $x' = x^2$ with $x(0) = x_0 > 0$ has the solution $x(t) = x_0/(1 - x_0 t)$, since $x' = x_0^2/(1 - x_0 t)^2 = x^2$. It tends to $\infty$ as $t \uparrow 1/x_0$, so the explosion time is $1/x_0$, and from $x_0 = 1$ the solution explodes at $t = 1$. The drift $x^2$ is Lipschitz on every bounded set, and it is the growth that fails.
:::

Such coefficients are locally Lipschitz: for each $N$ there is a constant $K_N$ with $\lvert b(x) - b(y) \rvert + \lvert \sigma(x) - \sigma(y) \rvert \le K_N \lvert x - y \rvert$ for $\lvert x \rvert, \lvert y \rvert \le N$. In this section $b$ and $\sigma$ do not depend on $t$, and the start is a fixed point $x \in \mathbb{R}^d$.

::: proposition prop:ssde-local (Solutions up to explosion)
Let $b$ and $\sigma$ be locally Lipschitz. There are stopping times $\tau_N \uparrow \zeta$ and a continuous adapted process $(X_t)_{t < \zeta}$ with $X_0 = x$ such that, for every $N > \lvert x \rvert$, $\tau_N = \inf \{ t < \zeta : \lvert X_t \rvert \ge N \}$ and
$$ X_{t \wedge \tau_N} = x + \int_0^{t \wedge \tau_N} b(X_s) \, ds + \int_0^{t \wedge \tau_N} \sigma(X_s) \, dB_s \quad \text{for all } t . $$
On the event $\{ \zeta < \infty \}$, $\sup_{t < \zeta} \lvert X_t \rvert = \infty$. Any other process with these properties agrees with $X$ on $[0, \tau_N]$ for every $N$.
:::

::: proof
Let $\pi_N(y) = y$ for $\lvert y \rvert \le N$ and $\pi_N(y) = N y/\lvert y \rvert$ otherwise, the radial projection onto the closed ball of radius $N$. It is $1$-Lipschitz. The coefficients $b \circ \pi_N$ and $\sigma \circ \pi_N$ are Lipschitz with the constant $K_N$ and bounded, so they satisfy @eq:ssde-lipschitz. Let $X^N$ be the solution of @thm:ssde-existence for them from $x$, and let $\tau_N$ be the first time with $\lvert X^N_t \rvert \ge N$. For $M > N$ the coefficients for $M$ and for $N$ agree on the ball of radius $N$. So $X^M$ and $X^N$ both solve, up to $\tau_N$, the stopped equation with the coefficients for $N$, and the argument of Step 3 of @thm:ssde-existence shows that $X^M = X^N$ on $[0, \tau_N]$. In particular the first time with $\lvert X^M \rvert \ge N$ is $\tau_N$, and $\tau_N \le \tau_M$. Put $\zeta = \lim_N \tau_N$, and $X = X^N$ on $[0, \tau_N]$. This is consistent, and it has the stated properties. On $\{ \zeta < \infty \}$, $\lvert X_{\tau_N} \rvert = N$ with $\tau_N < \zeta$ for every $N$, so $\sup_{t < \zeta} \lvert X_t \rvert = \infty$. The same Step 3 gives the uniqueness.
:::

The time $\zeta$ is the explosion time. If $\zeta = \infty$ almost surely, then $X$ is a strong solution in the sense of @def:ssde-strong-solution, the only one. A test for this uses the operator that Itô's formula attaches to the equation. With $a = \sigma \sigma^{\mathsf T}$ and $f \in C^2(\mathbb{R}^d)$, let
$$ \mathcal{L} f(x) = \frac12 \sum_{i, j} a_{ij}(x) \, \partial_{ij} f(x) + \sum_i b_i(x) \, \partial_i f(x) . $$ {#eq:ssde-generator}
By @thm:itof-ito and $d\langle X^i, X^j \rangle = a_{ij}(X) \, dt$, the process $f(X_t) - \int_0^t \mathcal{L} f(X_s) \, ds$ is a continuous local martingale.

::: theorem thm:ssde-khasminskii (The test of Khasminskii)
Let $b$ and $\sigma$ be locally Lipschitz, and let $V \ge 0$ be a function in $C^2(\mathbb{R}^d)$ with $v_N = \inf_{\lvert y \rvert = N} V(y) \to \infty$ as $N \to \infty$ and
$$ \mathcal{L} V \le c V \quad \text{for a constant } c \ge 0 . $$
Then $\mathbb{P}(\tau_N \le t) \le e^{ct} V(x)/v_N$ for all $t$ and $N > \lvert x \rvert$, and $\zeta = \infty$ almost surely.
:::

::: proof
Apply @cor:itof-time to $f(s, y) = e^{-cs} V(y)$ and the process $X^N$ of the last proof, stopped at $\tau_N$:
$$ e^{-c (t \wedge \tau_N)} V(X_{t \wedge \tau_N}) = V(x) + \int_0^{t \wedge \tau_N} e^{-cs} (\mathcal{L} V - c V)(X_s) \, ds + \int_0^{t \wedge \tau_N} e^{-cs} \nabla V(X_s)^{\mathsf T} \sigma(X_s) \, dB_s . $$
Before $\tau_N$ the path stays in the ball of radius $N$, where $\nabla V^{\mathsf T} \sigma$ is bounded. So the last integral is a martingale with mean $0$ by @cor:itoi-isometry, and the middle integral is at most $0$. Taking means, $\mathbb{E} \, e^{-c (t \wedge \tau_N)} V(X_{t \wedge \tau_N}) \le V(x)$. On $\{ \tau_N \le t \}$ the integrand on the left is at least $e^{-ct} v_N$, since $\lvert X_{\tau_N} \rvert = N$, and $V \ge 0$ elsewhere. So $e^{-ct} v_N \, \mathbb{P}(\tau_N \le t) \le V(x)$. Finally $\{ \zeta \le t \} \subseteq \{ \tau_N \le t \}$ for every $N$, and the bound tends to $0$ as $N \to \infty$.
:::

The function $V$ is a Lyapunov function, and $\mathcal{L} V \le c V$ says that $\mathbb{E} V(X_t)$ grows at most like $e^{ct}$. Two choices cover the common cases. If $b$ and $\sigma$ grow at most linearly, $\lvert b(x) \rvert + \lvert \sigma(x) \rvert \le K (1 + \lvert x \rvert)$, take $V(x) = 1 + \lvert x \rvert^2$. Then $\mathcal{L} V = 2 x \cdot b(x) + \lvert \sigma(x) \rvert^2 \le 2K \lvert x \rvert (1 + \lvert x \rvert) + K^2 (1 + \lvert x \rvert)^2 \le c V$ with $c = 3K + 2K^2$, since $2 \lvert x \rvert \le 1 + \lvert x \rvert^2$. So locally Lipschitz coefficients with linear growth never explode. A drift that points inwards may grow fast: @exr:ssde-cubic shows with the same $V$ that $dX = -X^3 \, dt + dB$ does not explode. In @ex:ssde-blowup the drift points outwards, and no such $V$ exists, since the solution explodes. @fig:ssde-explosion shows both behaviours.

::: figure fig:ssde-explosion {fig=p6-ssde-explosion width=0.95}
(a) Five paths of the scheme of Euler and Maruyama for $dX = X^2 \, dt + 0.5 \, dB$ from $1$ (thin), each drawn until it leaves $[-5, 20]$, and the solution $1/(1 - t)$ of $x' = x^2$ from $1$ (dashed), which explodes at $t = 1$. (b) Five paths of $dX = -X^3 \, dt + dB$ from $3$ on $[0, 10]$. The drift brings them to the interval $[-2, 2]$ within a short time, and they stay near it.
:::

::: check chk:ssde-explosion
1. Does $x' = x^2$ explode from $x_0 < 0$?
2. For geometric Brownian motion $dX = X \, dt + X \, dB$ and $V(x) = 1 + x^2$, compute $\mathcal{L} V$ and find the least $c$ with $\mathcal{L} V \le c V$.
:::
