---
title: Solutions
---

## Check yourself

::: answer chk:girs-opening
1. Complete the square: $e^{\theta x - \theta^2 t/2} (2 \pi t)^{-1/2} e^{-x^2/(2t)} = (2 \pi t)^{-1/2} e^{-(x - \theta t)^2/(2t)}$, the density of $N(\theta t, t)$, whose integral is $1$.
2. The weight depends on the path only through the passage time $T_1$ of $B$, whose law is known exactly: $T_1$ has the law of $1/Z^2$. One normal variable gives one draw. The plain estimate must decide whether the path with drift reaches $1$, and that depends on the whole path.
:::

::: answer chk:girs-density
1. For $t < 1$, $Z_t = 2 \, \mathbb{P}(B_1 > 0 \mid \mathcal{F}_t) = 2 \Phi(B_t/\sqrt{1 - t})$, and $Z_1 = D$. Here $\mathbb{Q} \ll \mathbb{P}$, but $\mathbb{Q}(B_1 \le 0) = 0 < \frac12 = \mathbb{P}(B_1 \le 0)$, so $\mathbb{P} \not\ll \mathbb{Q}$, and $Z$ reaches $0$ at $t = 1$ on half of the paths.
2. Since $\mathbb{Q} \sim \mathbb{P}$, $Z_t > 0$ almost surely. For $s \le t \le T$ the formula of Bayes gives $\mathbb{E}_{\mathbb{Q}}[1/Z_t \mid \mathcal{F}_s] = \mathbb{E}[Z_t/Z_t \mid \mathcal{F}_s]/Z_s = 1/Z_s$. For $A \in \mathcal{F}_t$, $\mathbb{E}_{\mathbb{Q}}[\mathbf{1}_A/Z_t] = \mathbb{E}[\mathbf{1}_A] = \mathbb{P}(A)$, so $1/Z$ is the density process of $\mathbb{P}$ with respect to $\mathbb{Q}$.
:::

::: answer chk:girs-girsanov
1. Under $\mathbb{P}$, $B^2_t = 2 \int_0^t B \, dB + t$. With $L = \theta B$, part 2 of @thm:girs-girsanov makes $2 \int B \, dB - \langle 2 \int B \, dB, \theta B \rangle = 2 \int B \, dB - 2 \theta \int B \, ds$ a $\mathbb{Q}$-local martingale on $[0, T]$. It equals $2 \int B \, dW$ with $W_t = B_t - \theta t$, and $B^2_t = 2 \int_0^t B \, dW + 2 \theta \int_0^t B_s \, ds + t$.
2. The process $\langle M, L \rangle^T = \int_0^{\cdot \wedge T} H_s \, d\langle B, L \rangle_s$, which is $\int_0^{\cdot \wedge T} H_s \theta_s \, ds$ for $L = \int \theta \, dB$.
:::

::: answer chk:girs-novikov
1. $\langle L \rangle_T = \int_0^T \cos^2(B_s) \, ds \le T$, so $\mathbb{E} \exp(\frac12 \langle L \rangle_T) \le e^{T/2} < \infty$.
2. Smaller: the mean at $t = 4$ is $2 \Phi(1/2) - 1 = 0.3829$, against $0.6827$ at $t = 1$. A positive local martingale is a supermartingale, so its mean cannot grow, and here it falls since the local martingale is strict.
:::

::: answer chk:girs-cameron-martin
1. For $h(t) = \sqrt t$, $h'(t)^2 = 1/(4t)$ is not integrable at $0$, so $h \notin H$. For $h(t) = t^{3/4}$, $h'(t)^2 = \frac{9}{16} t^{-1/2}$ is integrable, so $h \in H$ with $\lVert h \rVert_H^2 = \frac98$.
2. Directly, $x(1) = B_1 + 1 > 1$ exactly when $B_1 > 0$, which has the probability $\frac12$. By @eq:girs-cameron-martin, $I_h(x) = x(1)$ and $\mathbb{W}_h(x(1) > 1) = \int_1^\infty \varphi(y) e^{y - 1/2} \, dy = \int_1^\infty \varphi(y - 1) \, dy = \frac12$, where $\varphi$ is the standard normal density.
:::

::: answer chk:girs-weak-solutions
1. The bound $\lvert b \rvert \le K$ gives $\langle L \rangle_n \le K^2 n$, so Novikov's condition holds and each $\mathbb{Q}_n$ is a probability. A finite integral of $\lvert b(X) \rvert^2$ is not enough for $\mathbb{E} \, \mathcal{E}(L)_n = 1$; @ex:girs-strict shows that the mean can fall. The bound is used again for $N$ in the proof of uniqueness.
2. With $b = \mu$ it says $\mathbb{P}(X_1 \le c) = \mathbb{E}[\mathbf{1}\{W_1 \le c\} e^{\mu W_1 - \mu^2/2}] = \Phi(c - \mu)$, the law $N(\mu, 1)$ of $\mu + W_1$: the theorem of Cameron and Martin for $h(t) = \mu t$.
:::

::: answer chk:girs-first-passage
1. By @prop:girs-negative-drift, $e^{-2 \cdot \frac12 \cdot 1} = e^{-1} = 0.3679$, the probability of @eq:girs-opening.
2. The values accepted have a density proportional to $e^{\mu a - \mu^2 t/2}$ times the density of $S_a$, which is the integrand of @eq:girs-inverse-gaussian. For $\mu < 0$ we have $(a - \mu t)^2 = (a - \lvert \mu \rvert t)^2 + 4 \lvert \mu \rvert a t$, so the integrand is $e^{-2 \lvert \mu \rvert a}$ times the integrand for the drift $\lvert \mu \rvert$. After normalization the values have the inverse Gaussian law with the drift $\lvert \mu \rvert$, which is the law of $T_a$ given $T_a < \infty$.
:::

## Exercises

::: solution exr:girs-drift-density
Write $t_0 = 0$, $x_0 = 0$, $\Delta_k = t_k - t_{k-1}$ and $y_k = x_k - x_{k-1}$. The increments are independent, so the two joint densities are $\prod_k (2 \pi \Delta_k)^{-1/2} e^{-(y_k - \theta \Delta_k)^2/(2 \Delta_k)}$ and $\prod_k (2 \pi \Delta_k)^{-1/2} e^{-y_k^2/(2 \Delta_k)}$. Each factor of the ratio is $e^{\theta y_k - \theta^2 \Delta_k/2}$, and the product is $e^{\theta x_n - \theta^2 t/2}$. So for every set $A = \{x : (x(t_1), \ldots, x(t_n)) \in E\}$ with $t_n = t$,
$$ \mathbb{P}\big( (B_s + \theta s)_{s \le t} \in A \big) = \mathbb{E}\big[ \mathbf{1}_A(B) \, e^{\theta B_t - \theta^2 t/2} \big] . $$
A set that involves times only up to some $t_n < t$ is of this form too, with $t$ added and $E$ enlarged. Both sides are probabilities in $A$, the right side since the weight has mean $1$. They agree on these sets, a π-system that generates the σ-algebra of $C[0, t]$, so by @thm:salg-pi-lambda they agree on every Borel set.
:::

::: solution exr:girs-drift-two
Here $\mu = -1$ and $a = 2$, so @prop:girs-negative-drift gives $e^{-2 \cdot 1 \cdot 2} = e^{-4} = 0.0183$. The level $a$ is reached with probability $e^{-2a} \ge \frac12$ exactly when $a \le \frac12 \log 2 = 0.3466$.
:::

::: solution exr:girs-bayes-check
By @ex:girs-density-drift, $Z_t = e^{\theta B_t - \theta^2 t/2}$. Write $B_t = B_s + Y$ with $Y = B_t - B_s$, independent of $\mathcal{F}_s$ and normal with mean $0$ and variance $t - s$. Then $Z_t/Z_s = e^{\theta Y - \theta^2 (t - s)/2}$, and @eq:girs-bayes gives
$$ \mathbb{E}_{\mathbb{Q}}[B_t \mid \mathcal{F}_s] = B_s \, \mathbb{E}\big[ e^{\theta Y - \theta^2 (t - s)/2} \big] + \mathbb{E}\big[ Y e^{\theta Y - \theta^2 (t - s)/2} \big] = B_s + \theta (t - s) , $$
since $\mathbb{E}[Y e^{\theta Y}] = \frac{d}{d\theta} e^{\theta^2 (t - s)/2} = \theta (t - s) e^{\theta^2 (t - s)/2}$. By @cor:girs-brownian, $B_t = W_t + \theta t$ with a $\mathbb{Q}$-Brownian motion $W$, and $\mathbb{E}_{\mathbb{Q}}[W_t + \theta t \mid \mathcal{F}_s] = W_s + \theta t = B_s + \theta (t - s)$.
:::

::: solution exr:girs-novikov-bounded
$\langle L \rangle_T = \int_0^T \theta_s^2 \, ds \le K^2 T$, so $\mathbb{E} \exp(\frac12 \langle L \rangle_T) \le e^{K^2 T/2} < \infty$. By @thm:girs-novikov, $\mathcal{E}(L)^T$ is a martingale for each $T$, and so $\mathcal{E}(L)$ is a martingale.
:::

::: solution exr:girs-singular
On $\mathcal{C}_t$ the density of $\mathbb{P}_\mu$ with respect to $\mathbb{P}_0$ is $e^{\mu X_t - \mu^2 t/2}$ by @exr:girs-drift-density. It is positive, so the two laws are equivalent on $\mathcal{C}_t$. Let $A = \{x : x(t)/t \to \mu\}$, a set of $\mathcal{C}$. Since $B_t/t \to 0$ almost surely, $\mathbb{P}_\mu(A) = \mathbb{P}(B_t/t + \mu \to \mu) = 1$, while $\mathbb{P}_0(A) = \mathbb{P}(B_t/t \to \mu) = 0$. So the laws are singular on $\mathcal{C}$. Under $\mathbb{P}_0$, $\mu X_t - \mu^2 t/2 = t (\mu X_t/t - \mu^2/2) \to -\infty$, so the densities tend to $0$ almost surely. They have the mean $1$, so they do not converge in $L^1$, and a uniformly integrable martingale would (@thm:mct-vitali).
:::

::: solution exr:girs-ito-proof
By @thm:itof-exponential, $Z = 1 + \int Z \theta \, dB$, so $\langle W, Z \rangle = \langle B, Z \rangle = \int Z \theta \, ds$ on $[0, T]$. The product rule (@thm:itof-product) gives
$$ W_t Z_t = \int_0^t W \, dZ + \int_0^t Z \, dB - \int_0^t Z \theta \, ds + \int_0^t Z \theta \, ds = \int_0^t W \, dZ + \int_0^t Z \, dB , $$
a $\mathbb{P}$-local martingale. Under $\mathbb{P}$, $\langle W \rangle_t = t$, so Itô's formula gives $W_t^2 - t = 2 \int_0^t W \, dW$, and in the same way
$$ (W_t^2 - t) Z_t = \int_0^t (W^2 - s) \, dZ + 2 \int_0^t Z W \, dB - 2 \int_0^t Z W \theta \, ds + 2 \int_0^t W Z \theta \, ds , $$
again a $\mathbb{P}$-local martingale. Both $W$ and $W^2 - t$ vanish at $0$, so by the lemma in the proof of @thm:girs-girsanov they are $\mathbb{Q}$-local martingales. Hence $\langle W \rangle_t = t$ under $\mathbb{Q}$ by @thm:qvs-bracket, and $W$ is a $\mathbb{Q}$-Brownian motion on $[0, T]$ by @thm:bdg-levy.
:::

::: solution exr:girs-ig-moments
The first form of @eq:girs-inverse-gaussian says that $\mathbb{E} \, g(T_a) = \mathbb{E}[g(S_a) e^{\mu a - \mu^2 S_a/2}]$ for $g = \mathbf{1}_{[0, s]}$, and so for every Borel $g \ge 0$ on $[0, \infty)$, by @thm:salg-pi-lambda and monotone convergence. With $g(t) = e^{-\lambda t}$ and @prop:ctm-first-passage,
$$ \mathbb{E} \, e^{-\lambda T_a} = e^{\mu a} \, \mathbb{E} \, e^{-(\lambda + \mu^2/2) S_a} = e^{\mu a - a \sqrt{2 \lambda + \mu^2}} . $$
The right side is finite for $\lambda > -\mu^2/2$, so $T_a$ has all moments, and its cumulants are the derivatives at $0$ of $\psi(\lambda) = a (\mu - \sqrt{\mu^2 + 2 \lambda})$ with alternating signs. Here $\psi'(\lambda) = -a (\mu^2 + 2 \lambda)^{-1/2}$ and $\psi''(\lambda) = a (\mu^2 + 2 \lambda)^{-3/2}$, so $\mathbb{E} \, T_a = -\psi'(0) = a/\mu$ and $\operatorname{Var} T_a = \psi''(0) = a/\mu^3$.
:::

::: solution exr:girs-quadratic-lambda
Let $c = \sqrt{2 \lambda}$ and $L = -c \int B \, dB$ on $[0, 1]$, with $\langle L \rangle_1 = c^2 \int_0^1 B_s^2 \, ds = 2 \lambda \int_0^1 B_s^2 \, ds$. For $c \le 1$, that is $\lambda \le \frac12$, Novikov's condition holds by the bound in the proof of @prop:girs-quadratic-functional: $\mathbb{E} \exp(\frac{c^2}{2} \int_0^1 B_s^2 \, ds) \le \int_0^1 (1 - c^2 s)^{-1/2} \, ds < \infty$. For $c > 1$, that is $\lambda > \frac12$, $\mathcal{E}(L)$ is a martingale on $[0, 1]$ by Beneš's criterion (@exr:girs-benes) with $b(t, x) = -cx$. Under $\mathbb{Q} = \mathcal{E}(L)_1 \cdot \mathbb{P}$, @cor:girs-brownian makes $B$ a solution of $dB_t = -c B_t \, dt + dW_t$ from $0$, so by @prop:ssde-ou the variable $B_1$ is normal with mean $0$ and variance $v = (1 - e^{-2c})/(2c)$. Since $\int_0^1 B \, dB = (B_1^2 - 1)/2$,
$$ \exp\Big( -\lambda \int_0^1 B_s^2 \, ds \Big) = \mathcal{E}(L)_1 \, e^{c (B_1^2 - 1)/2} . $$
Here $c v = (1 - e^{-2c})/2 < \frac12$, so
$$ \mathbb{E} \exp\Big( -\lambda \int_0^1 B_s^2 \, ds \Big) = e^{-c/2} (1 - c v)^{-1/2} = e^{-c/2} \Big( \frac{1 + e^{-2c}}{2} \Big)^{-1/2} = (\cosh c)^{-1/2} . $$
For $\lambda = 1$, $c = \sqrt 2$ and the value is $(\cosh \sqrt 2)^{-1/2} = 0.6776$.
:::

::: solution exr:girs-kazamaki
Since $x \le 2 e^{x/2}$, Novikov's condition gives $\mathbb{E} \langle L \rangle_T < \infty$, so $L^T$ is a martingale bounded in $L^2$ by @prop:qvs-h2-bracket. By Step 1 of the proof of @thm:girs-novikov, $\mathbb{E} \, e^{L_t/2} < \infty$ for $t \le T$, and the conditional form of Jensen's inequality for the convex function $e^{x/2}$ makes $e^{L/2}$ a submartingale on $[0, T]$. For $t \le T$ and an event $A$, the Cauchy-Schwarz inequality as in Step 1 gives
$$ \mathbb{E}\big[ e^{L_t/2} \mathbf{1}_A \big] \le \big( \mathbb{E} \, \mathcal{E}(L)_t \big)^{1/2} \big( \mathbb{E}\big[ e^{\langle L \rangle_T/2} \mathbf{1}_A \big] \big)^{1/2} \le \big( \mathbb{E}\big[ e^{\langle L \rangle_T/2} \mathbf{1}_A \big] \big)^{1/2} . $$
The right side does not depend on $t$, and it is small when $\mathbb{P}(A)$ is small, since $e^{\langle L \rangle_T/2}$ is integrable. So the family $\{e^{L_t/2} : t \le T\}$ is uniformly integrable, which is Kazamaki's condition.
:::

::: solution exr:girs-max-drift
Let $M_t = \max_{s \le t} B_s$ and $\varphi_t$ the density of $N(0, t)$. By @ex:girs-constant-drift with $\theta = \mu$ and $A = \{x : \max_{s \le t} x(s) \ge a\}$, the probability is $\mathbb{E}[\mathbf{1}\{M_t \ge a\} \, e^{\mu B_t - \mu^2 t/2}]$. For $x > a$ the event $M_t \ge a$ holds when $B_t = x$, and for $x \le a$ @eq:ctm-bridge gives $\mathbb{P}(M_t \ge a \mid B_t = x) \, \varphi_t(x) = e^{-2a(a - x)/t} \varphi_t(x) = \varphi_t(2a - x)$. So the probability is
$$ \int_a^\infty \varphi_t(x) \, e^{\mu x - \mu^2 t/2} \, dx + \int_{-\infty}^a \varphi_t(2a - x) \, e^{\mu x - \mu^2 t/2} \, dx . $$
In the first integral $\varphi_t(x) e^{\mu x - \mu^2 t/2} = \varphi_t(x - \mu t)$, which gives $\bar\Phi((a - \mu t)/\sqrt t)$. In the second put $y = 2a - x \ge a$: the integrand becomes $e^{2 \mu a} \varphi_t(y) e^{-\mu y - \mu^2 t/2} = e^{2 \mu a} \varphi_t(y + \mu t)$, which gives $e^{2 \mu a} \bar\Phi((a + \mu t)/\sqrt t)$. For $a = 1$, $\mu = -\frac12$ and $t = 1$ the value is $\bar\Phi(1.5) + e^{-1} \bar\Phi(0.5) = 0.0668 + 0.3679 \cdot 0.3085 = 0.1803$.
:::

::: solution exr:girs-mle
Under $\mathbb{P}_\theta$, $\hat\theta = \theta + B_T/T$, with mean $\theta$ and variance $T/T^2 = 1/T$. Since $B_T/T \to 0$ almost surely, $\hat\theta \to \theta$ almost surely. The grid increments $\Delta_k = X_{kT/n} - X_{(k-1)T/n}$ are independent and normal with mean $\theta T/n$ and variance $T/n$, so the log-likelihood of the grid values is, up to a term free of $\theta$,
$$ \sum_{k=1}^n \Big( \theta \Delta_k - \frac{\theta^2 T}{2n} \Big) = \theta X_T - \frac{\theta^2 T}{2} , $$
the log of @eq:girs-likelihood. Its maximum is at $X_T/T$ for every $n$.
:::

::: solution exr:girs-sgn-stationary
$\int p = 2 \int_0^\infty e^{-2y} \, dy = 1$. On $(0, \infty)$, $p' = -2p$ and $-\operatorname{sgn} = -1$, and integration by parts gives
$$ \int_0^\infty \Big( -f' + \frac12 f'' \Big) p \, dy = -\int_0^\infty f' p \, dy - \frac12 f'(0) - \frac12 \int_0^\infty f' p' \, dy = -\frac12 f'(0) . $$
On $(-\infty, 0)$, $p' = 2p$ and $-\operatorname{sgn} = 1$, and the same computation gives $+\frac12 f'(0)$. The sum is $0$. For the drift $-c \operatorname{sgn}$, the same computation works for $p(y) = c \, e^{-2c \lvert y \rvert}$, whose variance is $2c \int_0^\infty y^2 e^{-2cy} \, dy = 2c \cdot 2/(2c)^3 = 1/(2c^2)$.
:::

::: solution exr:girs-bridge
Let $0 < t_1 < \cdots < t_n = t$, $Y = (B_{t_1}, \ldots, B_{t_n})$, and $p_s(x, y)$ the density of $N(x, s)$ at $y$. The pair $(Y, B_1)$ is Gaussian, and the Gaussian vector with the density $g(x) = p_{t_1}(0, x_1) \cdots p_{t_n - t_{n-1}}(x_{n-1}, x_n) \, p_{1 - t}(x_n, 0)/p_1(0, 0)$ is the conditional law of $Y$ given $B_1 = 0$, with mean $0$ and covariance $\min(t_i, t_j) - t_i t_j$. This is the covariance of the bridge, so $g$ is the density of $(X_{t_1}, \ldots, X_{t_n})$. Divided by the density of $Y$ it is
$$ \frac{p_{1 - t}(x_n, 0)}{p_1(0, 0)} = (1 - t)^{-1/2} \exp\Big( -\frac{x_n^2}{2 (1 - t)} \Big) , $$
and @thm:salg-pi-lambda gives the density on $\mathcal{F}_t$ as in @exr:girs-drift-density. These densities $D_t$ form the density process on $[0, t_0]$ for each $t_0 < 1$. Itô's formula for $\log D_t = -\frac12 \log(1 - t) - B_t^2/(2(1 - t))$ gives
$$ d \log D_t = -\frac{B_t}{1 - t} \, dB_t - \frac12 \frac{B_t^2}{(1 - t)^2} \, dt , $$
so $D = \mathcal{E}(L)$ with $L = -\int B_s/(1 - s) \, dB_s$. By @cor:girs-brownian, $W_t = B_t + \int_0^t B_s/(1 - s) \, ds$ is a Brownian motion under the new measure, which is the equation stated. As $t \to 1$, $D_t \to 0$ almost surely under $\mathbb{P}$, since $B_1 \ne 0$ almost surely. With the mean $1$ this rules out convergence in $L^1$. The law of the bridge on $[0, 1]$ is singular to the law of $B$: it puts the mass $1$ on $\{x(1) = 0\}$.
:::

::: solution exr:girs-uniqueness-time
Put $L = \int b(s, X_s) \cdot dX_s$, so $\langle L \rangle_n \le K^2 n$, and define $\mathbb{Q}_n$, $\mathbb{Q}$ and $W_t = X_t - x - \int_0^t b(s, X_s) \, ds$ as in the proof; the gluing does not change. By @cor:girs-brownian, $W$ is a Brownian motion on $[0, n]$ under $\mathbb{Q}_n$. For $s \le t \le n$, $A \in \mathcal{C}_s$ and a Borel set $E$, the event $A \cap \{W_t - W_s \in E\}$ lies in $\mathcal{C}_n$, so $\mathbb{Q}(A \cap \{W_t - W_s \in E\}) = \mathbb{Q}_n(A \cap \{W_t - W_s \in E\}) = \mathbb{Q}_n(A) \, \mathbb{P}(N \in E) = \mathbb{Q}(A) \, \mathbb{P}(N \in E)$ for $N \sim N(0, (t - s) I)$. So $W$ is a $(\mathcal{C}_t)$ Brownian motion under $\mathbb{Q}$, also for the completed and right-continuous filtration, and $(X, W)$ is a weak solution. This replaces the step through @thm:wsol-equivalence, which is stated for coefficients that do not depend on time. In the proof of uniqueness the integrand is $b(s, X'_s) = \bar b(\bar X_s)$ for the continuous adapted process $\bar X_s = (s, X'_s)$ in $\mathbb{R}^{1 + d}$ and the Borel map $\bar b(u, y) = b(u, y)$. Part 1 of @lem:wsol-law for the pair $(\bar X, W)$, whose law under $\mathbb{R}$ is again fixed, gives the rest.
:::

::: solution exr:girs-entropy
Under $\mathbb{W}_h$ the path is $B + h$. Along the step functions $g_k$ that define $I_h$, $\int g_k \, d(B + h) = \int g_k \, dB + \int_0^1 g_k h' \, ds$. The first term converges almost surely along the subsequence, and the second tends to $\lVert h \rVert_H^2$. So $I_h(B + h) = I_h(B) + \lVert h \rVert_H^2$ almost surely, and $I_h$ has the law $N(\lVert h \rVert_H^2, \lVert h \rVert_H^2)$ under $\mathbb{W}_h$. By @eq:girs-cameron-martin,
$$ \int \log \frac{d\mathbb{W}_h}{d\mathbb{W}} \, d\mathbb{W}_h = \int \Big( I_h - \frac12 \lVert h \rVert_H^2 \Big) \, d\mathbb{W}_h = \lVert h \rVert_H^2 - \frac12 \lVert h \rVert_H^2 = \frac12 \int_0^1 h'(s)^2 \, ds . $$
For $h(t) = (\theta - \theta') t$ on $[0, 1]$ this is $(\theta - \theta')^2/2$. A common shift by $\theta' t$ does not change the divergence, so this agrees with the divergence $(\theta - \theta')^2 T/2$ between the laws of $\theta t + B$ and $\theta' t + B$ on $[0, T]$ for $T = 1$.
:::

::: solution exr:girs-benes
Let $L = \int b(s, B_s) \, dB_s$, $Z = \mathcal{E}(L)$ and $B^*_T = \sup_{s \le T} \lvert B_s \rvert$. By @cor:ctm-maximum applied to $B$ and $-B$, $\mathbb{P}(B^*_T > r) \le 4 \, \mathbb{P}(B_T > r) \le 4 e^{-r^2/(2T)}$, so $\mathbb{E} \, e^{c (B^*_T)^2} < \infty$ for $c < 1/(2T)$. Choose $\delta$ with $K^2 \delta < 1/(2T)$ and $T/\delta$ an integer, and cut $[0, T]$ at $t_k = k \delta$. For an interval $[u, v]$ of the cut, the process $L^{(u)}_t = L_{t \wedge v} - L_{t \wedge u}$ is a continuous local martingale with
$$ \frac12 \langle L^{(u)} \rangle_T = \frac12 \int_u^v b(s, B_s)^2 \, ds \le K^2 \delta \big( 1 + (B^*_T)^2 \big) , $$
so Novikov's condition holds, and $\mathcal{E}(L^{(u)})$ is a martingale. Since $\mathcal{E}(L^{(u)})_T = Z_v/Z_u$, this gives $\mathbb{E}[Z_v/Z_u \mid \mathcal{F}_u] = 1$. By the tower rule, $\mathbb{E} \, Z_{t_k} = \mathbb{E}[Z_{t_{k-1}} \, \mathbb{E}[Z_{t_k}/Z_{t_{k-1}} \mid \mathcal{F}_{t_{k-1}}]] = \mathbb{E} \, Z_{t_{k-1}}$, so $\mathbb{E} \, Z_T = 1$ by induction. A supermartingale with constant mean is a martingale, as at the start of @sec:girs-girsanov.
:::

::: solution exr:girs-compute
`PlainSample` with the seed $71$ draws $10000$ paths of $B_t - t/2$ on $2000$ steps of $[0, 20]$ with the bridge test, and `WeightSample` with the seed $72$ draws $10000$ passage times. `MeanSE` gives $0.3692$ with the standard error $0.0048$ for the plain method, and $0.3674$ with the standard error $0.0022$ for the weights. @exr:girs-max-drift with $a = 1$, $\mu = -\frac12$ and $t = 20$ gives $\bar\Phi(2.4597) + e^{-1} \bar\Phi(-2.0125) = 0.0070 + 0.3598 = 0.3667$, and both estimates are within one standard error of it. The standard error falls like $n^{-1/2}$, so the plain method needs about $10000 \cdot (0.0048/0.0022)^2 \approx 48000$ paths, each of $2000$ steps, to match $10000$ draws of a single normal variable.
:::

::: solution exr:girs-lean
Complete the square, so that the integrand is $(2 \pi)^{-1/2} e^{-(x - \theta)^2/2}$, shift the variable, and use `integral_gaussian` with $b = \frac12$.

```lean
import Mathlib

open Real MeasureTheory

example (θ : ℝ) :
    ∫ x : ℝ, Real.exp (θ * x - θ ^ 2 / 2) * ((Real.sqrt (2 * π))⁻¹ * Real.exp (-x ^ 2 / 2)) = 1 := by
  have h : ∀ x : ℝ, Real.exp (θ * x - θ ^ 2 / 2) * ((Real.sqrt (2 * π))⁻¹ * Real.exp (-x ^ 2 / 2))
      = (Real.sqrt (2 * π))⁻¹ * Real.exp (-(1 / 2) * (x - θ) ^ 2) := by
    intro x
    rw [mul_left_comm, ← Real.exp_add]
    congr 2
    ring
  simp_rw [h]
  rw [integral_const_mul, integral_sub_right_eq_self (fun x => Real.exp (-(1 / 2) * x ^ 2)) θ,
    integral_gaussian]
  have h2 : π / (1 / 2 : ℝ) = 2 * π := by ring
  rw [h2]
  have hpos : 0 < Real.sqrt (2 * π) := Real.sqrt_pos.mpr (by positivity)
  field_simp
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
