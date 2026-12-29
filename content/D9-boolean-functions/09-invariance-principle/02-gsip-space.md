---
title: Gaussian space
---

The Gaussian side of @sec:gsip-opening needs a home. On the cube we had the uniform measure, the inner product $\mathbb{E}[f g]$ and the noise operator $T_\rho$. This section builds the same three things on $\mathbb{R}^n$.

Let $\gamma_n$ be the standard Gaussian measure on $\mathbb{R}^n$, the law of a vector $G = (G_1, \dots, G_n)$ with independent standard normal coordinates. It has the density $(2 \pi)^{-n/2} e^{-\lvert z \rvert^2/2}$. On the line we write $\Phi$ for the distribution function of $\gamma_1$ (@def:standard-normal-cdf) and $\Phi'$ for its density. For $1 \le p < \infty$ the space $L^p(\gamma_n)$ holds the measurable $f : \mathbb{R}^n \to \mathbb{R}$ with $\lVert f \rVert_p = \mathbb{E}[\lvert f(G) \rvert^p]^{1/p} < \infty$, where functions that agree almost everywhere count as one element (@def:lsp-norm). The space $L^\infty(\gamma_n)$ holds the measurable functions that are bounded outside a null set. The space $L^2(\gamma_n)$ with the inner product $\langle f, g \rangle = \mathbb{E}[f(G) g(G)]$ is **Gaussian space**. We write $\langle f, g \rangle$ also for other $f$ and $g$ when $f(G) g(G)$ has a finite mean. Since $\gamma_n$ is a probability measure, $L^q(\gamma_n) \subseteq L^p(\gamma_n)$ for $p \le q$ and $\lVert f \rVert_p \le \lVert f \rVert_q$ (@prop:lsp-inclusions).

## Correlated vectors and the noise operator

On the cube a $\rho$-correlated pair keeps each bit with probability $\frac{1 + \rho}{2}$ (@def:nstb-correlated). In Gaussian space the pair is a Gaussian vector with a fixed covariance.

::: definition def:gsip-correlated (Correlated Gaussian vectors) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $n \ge 1$ and $-1 \le \rho \le 1$. A pair $(G, G')$ of random vectors in $\mathbb{R}^n$ is a $\rho$-correlated Gaussian pair when the vector $(G, G')$ in $\mathbb{R}^{2n}$ is Gaussian (@def:lind-gaussian-vector) with the mean $0$ and the covariance matrix
$$ \begin{pmatrix} I_n & \rho I_n \\ \rho I_n & I_n \end{pmatrix} . $$
:::

Such pairs exist. Let $G$ and $W$ be independent with the law $\gamma_n$, and put $s = \sqrt{1 - \rho^2}$. By parts 1 and 2 of @prop:lind-gaussian-linear, the vector $(G, \rho G + s W)$ is Gaussian, and its covariance is the matrix above, since $\rho^2 + s^2 = 1$. The law of a Gaussian vector is fixed by its mean and its covariance. So every $\rho$-correlated pair has the law of $(G, \rho G + s W)$, and we may always assume $G' = \rho G + s W$. Four facts follow at once. Both $G$ and $G'$ have the law $\gamma_n$. The swapped pair $(G', G)$ is again $\rho$-correlated, since the matrix does not change. The $n$ pairs $(G_i, G'_i)$ are independent. For $\lvert \rho \rvert < 1$ each is a standard bivariate normal pair with the correlation $\rho$ (@def:bivariate-normal), since the characteristic function of $(G, G')$ is a product over $i$ (@prop:chf-vector-uniqueness). For $\rho = 1$ the pair is $(G, G)$, and for $\rho = 0$ the two vectors are independent.

::: definition def:gsip-noise (The Gaussian noise operator) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $-1 \le \rho \le 1$, $s = \sqrt{1 - \rho^2}$, and let $W$ have the law $\gamma_n$. For $f \in L^1(\gamma_n)$ the function $U_\rho f$ is
$$ U_\rho f(z) = \mathbb{E}\big[ f(\rho z + s W) \big] \qquad (z \in \mathbb{R}^n) , $$ {#eq:gsip-noise}
at each $z$ where the mean converges absolutely. The operator $U_\rho$ is the **Gaussian noise operator**.
:::

The definition makes sense. By Tonelli's theorem (@thm:fub-tonelli), $\mathbb{E}\big[ \lvert f(\rho G + s W) \rvert \big] = \mathbb{E}[\lvert f(G) \rvert] < \infty$, since $\rho G + s W$ has the law $\gamma_n$. So the mean in @eq:gsip-noise converges for almost every $z$, and $U_\rho f$ is measurable by Fubini's theorem (@thm:fub-fubini). If $f = \tilde{f}$ almost everywhere, then $\mathbb{E} \lvert f - \tilde{f} \rvert(\rho G + s W) = 0$, so $U_\rho f = U_\rho \tilde{f}$ almost everywhere. In words, $U_\rho f(z)$ is the mean of $f$ at a $\rho$-correlated copy of the point $z$. The family $P_t = U_{e^{-t}}$, $t \ge 0$, is the semigroup of the Ornstein-Uhlenbeck process, a process in time that P4 studies.

::: proposition prop:gsip-noise (Properties of the noise operator) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $-1 \le \rho, \sigma \le 1$ and $1 \le p < \infty$. Let $p'$ satisfy $\frac{1}{p} + \frac{1}{p'} = 1$, with $p' = \infty$ for $p = 1$.

1. For $f \in L^p(\gamma_n)$, $\mathbb{E}[U_\rho f(G)] = \mathbb{E}[f(G)]$ and $\lVert U_\rho f \rVert_p \le \lVert f \rVert_p$.
2. For $f \in L^p(\gamma_n)$, $g \in L^{p'}(\gamma_n)$ and a $\rho$-correlated pair $(G, G')$, $\langle U_\rho f, g \rangle = \mathbb{E}[f(G') g(G)] = \langle f, U_\rho g \rangle$.
3. For $f \in L^1(\gamma_n)$, $U_\rho U_\sigma f = U_{\rho \sigma} f$ almost everywhere, $U_1 f = f$ and $U_0 f = \mathbb{E}[f(G)]$. So $P_0 f = f$ and $P_t P_u f = P_{t + u} f$ for $t, u \ge 0$.
4. If $f$ is bounded and continuous, so is $U_\rho f$. If $\lvert \rho \rvert < 1$ and $f \in L^1(\gamma_n)$, then $U_\rho f(z)$ is defined at every $z$. It does not change when $f$ changes on a null set, and it has continuous partial derivatives of all orders.
:::

::: proof
Write $s = \sqrt{1 - \rho^2}$, and let $G$ and $W$ be independent with the law $\gamma_n$.

Part 1. The vector $\rho G + s W$ has the law $\gamma_n$. By Fubini's theorem, $\mathbb{E}[U_\rho f(G)] = \mathbb{E}[f(\rho G + s W)] = \mathbb{E}[f(G)]$. The function $t \mapsto \lvert t \rvert^p$ is convex, so Jensen's inequality (@thm:jensen) for the law of $W$ gives $\lvert U_\rho f(z) \rvert^p \le \mathbb{E}\big[ \lvert f(\rho z + s W) \rvert^p \big]$ at each $z$ where $U_\rho f(z)$ is defined. Take the mean over $z = G$ and use Tonelli's theorem: $\mathbb{E}[\lvert U_\rho f(G) \rvert^p] \le \mathbb{E}[\lvert f(\rho G + s W) \rvert^p] = \lVert f \rVert_p^p$.

Part 2. Take $G' = \rho G + s W$. By Hölder's inequality (@thm:lsp-holder), $\mathbb{E}\lvert f(G') g(G) \rvert \le \lVert f \rVert_p \lVert g \rVert_{p'}$, since $G$ and $G'$ both have the law $\gamma_n$. So Fubini's theorem applies, and the inner mean over $W$ gives $\mathbb{E}[f(G') g(G)] = \mathbb{E}[U_\rho f(G) \, g(G)]$. The swapped pair $(G', G)$ is also $\rho$-correlated, so the same argument with $f$ and $g$ exchanged gives $\mathbb{E}[g(G') f(G)] = \langle f, U_\rho g \rangle$, and the two means are equal.

Part 3. Let $W_1, W_2$ be independent with the law $\gamma_n$, and $s' = \sqrt{1 - \sigma^2}$. At almost every $z$, Fubini's theorem gives $U_\rho U_\sigma f(z) = \mathbb{E}\big[ f(\sigma \rho z + \sigma s W_1 + s' W_2) \big]$. The vector $\sigma s W_1 + s' W_2$ is Gaussian with the covariance $(\sigma^2 (1 - \rho^2) + 1 - \sigma^2) I_n = (1 - \rho^2 \sigma^2) I_n$, so it has the law of $\sqrt{1 - \rho^2 \sigma^2} \, W$, and the right side is $U_{\rho \sigma} f(z)$. For $\rho = 1$, $s = 0$ and $U_1 f(z) = f(z)$. For $\rho = 0$, $U_0 f(z) = \mathbb{E}[f(W)]$. Finally $e^{-t} e^{-u} = e^{-(t + u)}$.

Part 4. If $f$ is bounded and continuous and $z_m \to z$, then $f(\rho z_m + s W) \to f(\rho z + s W)$ at each point, and the values are bounded by $\sup \lvert f \rvert$. Dominated convergence (@thm:mct-dominated) gives $U_\rho f(z_m) \to U_\rho f(z)$. Now let $\lvert \rho \rvert < 1$, so $s > 0$. The vector $\rho z + s W$ has the density $(2 \pi s^2)^{-n/2} e^{-\lvert y - \rho z \rvert^2/(2 s^2)}$, and dividing by the density of $\gamma_n$ gives
$$ \begin{aligned} U_\rho f(z) &= \mathbb{E}\big[ f(G) \, K_\rho(z, G) \big] , \\ K_\rho(z, y) &= s^{-n} \exp\Big( - \frac{\rho^2 \lvert z \rvert^2 - 2 \rho \langle z, y \rangle + \rho^2 \lvert y \rvert^2}{2 s^2} \Big) . \end{aligned} $$ {#eq:gsip-mehler}
For $\lvert z \rvert \le R$, $2 \rho \langle z, y \rangle - \rho^2 \lvert y \rvert^2 \le 2 \lvert \rho \rvert R \lvert y \rvert - \rho^2 \lvert y \rvert^2 \le R^2$, so $K_\rho(z, y) \le s^{-n} e^{R^2/(2 s^2)}$ for all $y$. Hence the mean in @eq:gsip-mehler converges at every $z$, and it depends only on the class of $f$. Each partial derivative $\partial_z^\beta K_\rho(z, y)$ is $K_\rho(z, y)$ times a polynomial in $z$ and $y$. For $\lvert z \rvert \le R$ and $\rho \ne 0$ it is at most a constant times $(1 + \lvert y \rvert)^{\lvert \beta \rvert} e^{\lvert \rho \rvert R \lvert y \rvert/s^2 - \rho^2 \lvert y \rvert^2/(2 s^2)}$, which is bounded in $y$. For $\rho = 0$ the kernel is $1$. So $\lvert f(y) \rvert$ times a constant dominates every derivative on the ball. Differentiation under the integral sign (@thm:mct-parameter-derivative), one coordinate at a time, gives all the partial derivatives, and dominated convergence shows that they are continuous.
:::

The kernel $K_\rho$ of @eq:gsip-mehler is symmetric in $z$ and $y$, and this gives part 2 again. The name of Mehler is attached to it [@mehler1866].

::: example ex:gsip-halfspace (A halfspace under noise)
Let $\theta \in \mathbb{R}$ and $f(z) = \mathbf{1}\{z_1 \le \theta\}$, the indicator of a halfspace. For $\lvert \rho \rvert < 1$,
$$ U_\rho f(z) = \Pr[\rho z_1 + s W_1 \le \theta] = \Phi\Big( \frac{\theta - \rho z_1}{\sqrt{1 - \rho^2}} \Big) . $$
This is a smooth function of $z_1$ with values strictly between $0$ and $1$. As $\rho \to 1$ it tends to $f(z)$ at each $z$ with $z_1 \ne \theta$, and to $\frac{1}{2}$ on the boundary. @fig:gsip-smoothing shows it for $\theta = 0$. @exr:gsip-halfspace-stab finds its noise stability.
:::

::: figure fig:gsip-smoothing {fig=d9-gsip-smoothing width=0.75}
The indicator $\mathbf{1}\{z \le 0\}$ on the line and the functions $U_\rho \mathbf{1}\{z \le 0\} = \Phi(-\rho z/\sqrt{1 - \rho^2})$ for $\rho = 0.5$, $0.8$ and $0.95$. The more noise, the smaller $\rho$ and the flatter the curve.
:::

## A dense class

Many proofs in this chapter work first for bounded continuous functions and then pass to all of $L^p(\gamma_n)$. The step uses the next lemma.

::: lemma lem:gsip-dense (Continuous functions are dense) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $1 \le p < \infty$. The continuous functions with compact support are dense in $L^p(\gamma_n)$. So are the bounded continuous functions.
:::

::: proof
Let $f \in L^p(\gamma_n)$ and $\varepsilon > 0$. For $R > 0$ put $f_R = f \cdot \mathbf{1}\{\lvert f \rvert \le R, \ \lvert z \rvert \le R\}$. Then $\lvert f - f_R \rvert^p \le \lvert f \rvert^p$, and $f_R \to f$ at each point as $R \to \infty$. By dominated convergence, there is an $R$ with $\lVert f - f_R \rVert_p < \varepsilon/2$. The function $f_R$ is bounded by $R$ and is $0$ outside the ball of radius $R$, so it lies in $L^p(\mathbb{R}^n)$ for the Lebesgue measure $m$. By part 2 of @thm:lsp-dense there is a continuous $g$ with compact support and $\int \lvert g - f_R \rvert^p \, dm < (2 \pi)^{n/2} (\varepsilon/2)^p$. The density of $\gamma_n$ is at most $(2 \pi)^{-n/2}$, so $\lVert g - f_R \rVert_p < \varepsilon/2$ in $L^p(\gamma_n)$. Minkowski's inequality (@thm:lsp-minkowski) gives $\lVert f - g \rVert_p < \varepsilon$. A continuous function with compact support is bounded.
:::

::: check chk:gsip-space

1. Compute $U_\rho f$ for $f(z) = z_1$ and for $f(z) = \lvert z \rvert^2$ on $\mathbb{R}^n$.
2. Why does the second claim of part 4 of @prop:gsip-noise need $\lvert \rho \rvert < 1$?
3. Let $(G, G')$ be $\rho$-correlated in $\mathbb{R}^1$. Find $\mathbb{E}[(G - G')^2]$.
:::
