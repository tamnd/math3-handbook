---
title: "The theorem of Cameron and Martin"
---

A deterministic drift is a shift of the whole path. If $B$ is a Brownian motion on $[0, 1]$ and $h$ a fixed function, when are the laws of $B + h$ and of $B$ equivalent? The answer depends only on $h$. In this section $\mathbb{W}$ is Wiener measure on $C[0, 1]$, the law of $(B_t)_{t \le 1}$, and $\mathbb{W}_h$ is the law of $B + h$.

::: definition def:girs-cameron-martin-space (Cameron-Martin space)
The Cameron-Martin space $H$ is the set of absolutely continuous $h \colon [0, 1] \to \mathbb{R}$ with $h(0) = 0$ and $h' \in L^2[0, 1]$, with the norm $\lVert h \rVert_H = (\int_0^1 h'(s)^2 \, ds)^{1/2}$.
:::

This is the **Cameron-Martin space**. The map $h \mapsto h'$ is an isometry onto $L^2[0, 1]$, so $H$ is a Hilbert space. Every $h \in H$ is Hölder continuous with the exponent $\frac12$, since $\lvert h(t) - h(s) \rvert \le \lVert h \rVert_H \lvert t - s \rvert^{1/2}$ by the Cauchy-Schwarz inequality. A Brownian path is not of finite variation, so $\mathbb{W}(H) = 0$: the directions in which $\mathbb{W}$ can be shifted form a set that $\mathbb{W}$ does not see.

For $h \in H$ let $I_h = \int_0^1 h'(s) \, dB_s$, a Wiener integral, normal with mean $0$ and variance $\lVert h \rVert_H^2$ by @prop:itoi-wiener-gaussian. It is a function of the path: choose step functions $g_k \to h'$ in $L^2[0, 1]$ (@thm:lsp-dense), so that each $\int g_k \, dB$ is a finite sum of increments of the path. By the isometry these tend to $I_h$ in $L^2$, and a subsequence converges almost surely (@prop:lsp-riesz-subsequence). The upper limit along it where it is finite, and $0$ elsewhere, is a Borel function $I_h(x)$ of $x \in C[0, 1]$ with $I_h(B) = \int_0^1 h' \, dB$ almost surely.

::: theorem thm:girs-cameron-martin (Cameron-Martin theorem)
For $h \in H$ the laws $\mathbb{W}_h$ and $\mathbb{W}$ are equivalent, and
$$ \frac{d\mathbb{W}_h}{d\mathbb{W}}(x) = \exp\Big( I_h(x) - \frac12 \int_0^1 h'(s)^2 \, ds \Big) . $$ {#eq:girs-cameron-martin}
:::

::: proof
Let $L = \int h' \, dB$ on $[0, 1]$. Its bracket $\langle L \rangle_1 = \lVert h \rVert_H^2$ is a constant, so Novikov's condition (@thm:girs-novikov) holds, and $\mathbb{Q} = \mathcal{E}(L)_1 \cdot \mathbb{P}$ is a probability with $\mathcal{E}(L)_1 = \exp(I_h(B) - \frac12 \lVert h \rVert_H^2)$. By @cor:girs-brownian with $\theta = h'$, the process $W_t = B_t - \int_0^t h'(s) \, ds = B_t - h(t)$ is a Brownian motion on $[0, 1]$ under $\mathbb{Q}$, by absolute continuity. So $B = W + h$ has the law $\mathbb{W}_h$ under $\mathbb{Q}$, and for each Borel set $A \subseteq C[0, 1]$,
$$ \mathbb{W}_h(A) = \mathbb{Q}(B \in A) = \mathbb{E}\big[ \mathbf{1}_A(B) \, \mathcal{E}(L)_1 \big] = \int_A \exp\Big( I_h(x) - \frac12 \lVert h \rVert_H^2 \Big) \, \mathbb{W}(dx) . $$
The density is positive, so the two laws are equivalent.
:::

This is the **Cameron-Martin theorem**. For $h(t) = \theta t$ the density is $e^{\theta x(1) - \theta^2/2}$, the weight of Section 7.1. For $h \notin H$ the laws $\mathbb{W}_h$ and $\mathbb{W}$ are singular; this part of the theorem of Cameron and Martin is stated here without proof [@morters2010, Theorem 1.38]. @fig:girs-cameron-martin shows a path, a shift $h \in H$ and the shifted path.

::: figure fig:girs-cameron-martin {fig=p6-girs-cameron-martin width=0.95}
(a) A Brownian path $B$ on $[0, 1]$ (grey), the function $h(t) = \sin(\pi t)$ of $H$ (dashed) and the shifted path $B + h$ (solid). (b) The density @eq:girs-cameron-martin of the shift, $\exp(\pi \int_0^1 \cos(\pi s) \, dB_s - \pi^2/4)$, as a function of the normal variable $g = \int_0^1 \cos(\pi s) \, dB_s$, with $\lVert h \rVert_H^2 = \pi^2/2$.
:::

The theorem turns some Gaussian functionals into a computation with a linear equation. A drift that depends on the path, $\theta = -B$, gives the Ornstein-Uhlenbeck process.

::: proposition prop:girs-quadratic-functional (A quadratic functional)
For a Brownian motion $B$ from $0$,
$$ \mathbb{E} \exp\Big( -\frac12 \int_0^1 B_s^2 \, ds \Big) = (\cosh 1)^{-1/2} = 0.8050 . $$ {#eq:girs-quadratic}
:::

::: proof
Let $L = -\int B \, dB$ on $[0, 1]$, with $\langle L \rangle_1 = \int_0^1 B_s^2 \, ds$. Novikov's condition holds: Jensen's inequality (@prop:lsp-jensen) for the uniform law on $[0, 1]$ gives $\exp(\frac12 \int_0^1 B_s^2 \, ds) \le \int_0^1 e^{B_s^2/2} \, ds$, and $\mathbb{E} \, e^{B_s^2/2} = (1 - s)^{-1/2}$ for $s < 1$, so by Fubini's theorem (@thm:fub-fubini) the mean is at most $\int_0^1 (1 - s)^{-1/2} \, ds = 2$.

Let $\mathbb{Q} = \mathcal{E}(L)_1 \cdot \mathbb{P}$. By @cor:girs-brownian with $\theta = -B$, the process $W_t = B_t + \int_0^{t \wedge 1} B_s \, ds$ is a Brownian motion under $\mathbb{Q}$. On $[0, 1]$, $B$ solves $dB_t = -B_t \, dt + dW_t$ from $0$, so by @prop:ssde-ou the variable $B_1$ is normal under $\mathbb{Q}$ with mean $0$ and variance $v = (1 - e^{-2})/2 = 0.4323$. Itô's formula gives $\int_0^1 B_s \, dB_s = (B_1^2 - 1)/2$, so
$$ \exp\Big( -\frac12 \int_0^1 B_s^2 \, ds \Big) = \mathcal{E}(L)_1 \, e^{(B_1^2 - 1)/2} . $$
Taking means, with $\mathbb{E} \, e^{Y^2/2} = (1 - v)^{-1/2}$ for $Y \sim N(0, v)$, $v < 1$,
$$ \mathbb{E} \exp\Big( -\frac12 \int_0^1 B_s^2 \, ds \Big) = \mathbb{E}_{\mathbb{Q}} \, e^{(B_1^2 - 1)/2} = e^{-1/2} \Big( \frac{1 + e^{-2}}{2} \Big)^{-1/2} = \Big( \frac{e + e^{-1}}{2} \Big)^{-1/2} = (\cosh 1)^{-1/2} . $$
:::

@fig:girs-ou-weight compares the law of $B_1$ under the two measures. The same computation with $\theta = -\sqrt{2 \lambda} \, B$ gives $\mathbb{E} \exp(-\lambda \int_0^1 B_s^2 \, ds) = (\cosh \sqrt{2 \lambda})^{-1/2}$ for $\lambda > 0$ (@exr:girs-quadratic-lambda). The Jensen bound of the proof gives Novikov's condition only for $\lambda \le \frac12$; for $\lambda > \frac12$ Beneš's criterion (@exr:girs-benes) shows that $\mathcal{E}(-\sqrt{2 \lambda} \int B \, dB)$ is a martingale on $[0, 1]$. At $\lambda = -\frac12$ the formula continues to $(\cos 1)^{-1/2} = 1.3604$, which is the exact value of the mean that Novikov's condition needs (stated here without proof; it is computed in [@cameronmartin1945]). The proof above only bounded it by $2$.

::: figure fig:girs-ou-weight {fig=p6-girs-ou-weight width=0.95}
(a) The density of $B_1$ under $\mathbb{P}$, the standard normal (dashed), and under $\mathbb{Q}$, the normal law with variance $0.4323$ of the Ornstein-Uhlenbeck process (solid). (b) The factor $e^{(y^2 - 1)/2}$ of the proof as a function of $y = B_1$, which is below $1$ for $\lvert y \rvert < 1$ and grows fast outside.
:::

::: example ex:girs-quadratic-sample (The quadratic functional by simulation)
The function `QuadraticSample` of `examples/P6/girsanov` computes $\int_0^1 B_s^2 \, ds$ by the trapezoid rule on $1000$ steps of a path. Over $10000$ paths, the mean of $\exp(-\frac12 \int_0^1 B_s^2 \, ds)$ is $0.8056$ with the standard error $0.0017$, against $(\cosh 1)^{-1/2} = 0.8050$. The mean of $\exp(\frac12 \int_0^1 B_s^2 \, ds)$ over $10000$ other paths is $1.3670$ with the standard error $0.0070$, against $(\cos 1)^{-1/2} = 1.3604$.
:::

::: check chk:girs-cameron-martin
1. Is $h(t) = \sqrt t$ in $H$? Is $h(t) = t^{3/4}$?
2. For $h(t) = t$, compute $\mathbb{W}_h(\{x : x(1) > 1\})$ in two ways: directly, and by @eq:girs-cameron-martin.
:::
