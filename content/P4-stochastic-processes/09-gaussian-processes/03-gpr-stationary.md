---
title: Stationary processes
---

In this section $T$ is $\mathbb{R}$, $[0, \infty)$ or $\mathbb{Z}$.

::: definition def:gpr-stationary (Stationary process)
A process $(X_t)_{t \in T}$ is a **stationary process** if for all $n$, all $t_1, \ldots, t_n \in T$ and all $h$ with $t_i + h \in T$ for each $i$, the vectors $(X_{t_1 + h}, \ldots, X_{t_n + h})$ and $(X_{t_1}, \ldots, X_{t_n})$ have the same law. It is also called strictly stationary.
:::

::: lean def:gpr-stationary
:::

::: definition def:gpr-weakly-stationary (Weakly stationary process)
A real process $(X_t)_{t \in T}$ is a **weakly stationary process** if $\mathbb{E}[X_t^2] < \infty$ for all $t$, the mean $\mathbb{E}[X_t]$ does not depend on $t$, and $\operatorname{Cov}(X_s, X_t) = r(t - s)$ for a function $r$ of the difference.
:::

::: lean def:gpr-weakly-stationary
:::

The function $r$ is also called the covariance of $X$. It is even, $r(0)$ is the variance of each $X_t$, and $|r(h)| \le r(0)$ by the Cauchy-Schwarz inequality.

::: proposition prop:gpr-stationary (The two kinds of stationarity) {lean="none: this library has not stated the part on Gaussian processes yet"}
1. A stationary process with $\mathbb{E}[X_t^2] < \infty$ is weakly stationary.
2. A weakly stationary Gaussian process is stationary.
:::

::: proof
1. The law of $X_t$ and the law of $(X_s, X_t)$ do not change under a common shift, so the mean is constant and the covariance depends only on $t - s$.
2. The vectors $(X_{t_i + h})_i$ and $(X_{t_i})_i$ are Gaussian. They have the same mean vector, and the same covariance matrix with the entries $r(t_j - t_i)$. So they have the same law (@def:lind-gaussian-vector).
:::

Part 2 needs the Gaussian hypothesis. Let $X_t$, $t \in \mathbb{Z}$, be independent, with the law $\mathcal{N}(0, 1)$ for even $t$ and the values $\pm 1$ with probability $\frac12$ each for odd $t$. The mean is $0$ and $r(h) = \mathbf{1}\{h = 0\}$, but $X_0$ and $X_1$ have different laws.

## The spectral measure

The possible continuous functions $r$ on $\mathbb{R}$ follow from Bochner's theorem of P3. A measure $\mu$ on $\mathbb{R}$ is called symmetric when $\mu(-A) = \mu(A)$ for all Borel sets $A$.

::: theorem thm:gpr-spectral (Spectral representation of a stationary covariance) {lean="none: Bochner's theorem is not in Mathlib"}
Let $r \colon \mathbb{R} \to \mathbb{R}$ be continuous. Then $r$ is the covariance of a weakly stationary process on $\mathbb{R}$ if and only if there is a finite symmetric Borel measure $\mu$ on $\mathbb{R}$ with
$$ r(t) = \int_{\mathbb{R}} \cos(tx) \, \mu(dx) \qquad (t \in \mathbb{R}) . $$ {#eq:gpr-spectral}
The measure $\mu$ is unique, and $\mu(\mathbb{R}) = r(0)$. If moreover $\int_{\mathbb{R}} |r(t)| \, dt < \infty$, then $\mu$ has the bounded continuous density
$$ f(x) = \frac{1}{2\pi} \int_{\mathbb{R}} e^{-itx} r(t) \, dt = \frac1\pi \int_0^\infty \cos(tx) \, r(t) \, dt . $$ {#eq:gpr-spectral-density}
:::

::: proof
Suppose @eq:gpr-spectral. By the symmetry of $\mu$ the integral of $\sin(tx)$ is $0$, so $r(t) = \int e^{itx} \mu(dx)$. Then for real $a_j$
$$ \sum_{j, k} a_j a_k \, r(t_j - t_k) = \int_{\mathbb{R}} \Big| \sum_j a_j e^{i t_j x} \Big|^2 \mu(dx) \ge 0 , $$
and $r$ is even. So $K(s, t) = r(t - s)$ is a covariance function, and @thm:gpr-existence gives a centered Gaussian process with it.

Conversely let $r$ be the covariance of a weakly stationary process. If $r(0) = 0$, then $r = 0$ and $\mu = 0$ is the only choice, since $\mu(\mathbb{R}) = r(0)$. Let $r(0) > 0$ and $g = r / r(0)$. Then $g$ is continuous with $g(0) = 1$. Bochner's theorem needs an inequality for complex numbers $z_j = a_j + i b_j$. As $g$ is even,
$$ \sum_{j, k} g(t_j - t_k) z_j \overline{z_k} = \sum_{j, k} g(t_j - t_k) (a_j a_k + b_j b_k) \ge 0 , $$
because the terms with $b_j a_k - a_j b_k$ cancel in pairs. By @prop:chf-bochner, $g$ is the characteristic function of a law $\nu$. The law $\nu(-A)$ has the characteristic function $\overline{g} = g$, so it is $\nu$ by @thm:chf-uniqueness. Thus $\nu$ is symmetric, $g(t) = \int \cos(tx) \, \nu(dx)$, and $\mu = r(0) \nu$ satisfies @eq:gpr-spectral.

For the uniqueness, each $\mu$ with @eq:gpr-spectral has the total mass $r(0)$, and $\mu / r(0)$ is a law with the characteristic function $g$. The density of $\nu$ is given by @prop:chf-density, and the second form uses that $r$ is even.
:::

::: definition def:gpr-spectral-measure (Spectral measure)
Let $X$ be a weakly stationary process on $\mathbb{R}$ with a continuous covariance $r$. The **spectral measure of a stationary process** $X$ of this kind is the measure $\mu$ of @thm:gpr-spectral. If it has a density $f$, then $f$ is the spectral density of $X$.
:::

::: lean def:gpr-spectral-measure
:::

::: example ex:gpr-spectral-pairs (Three spectral measures)
1. For $r(t) = e^{-\lambda |t|}$ with $\lambda > 0$ the spectral density is $\lambda / (\pi (\lambda^2 + x^2))$. For $\lambda = 1$ it is the Cauchy density (@ex:chf-laplace-cauchy), and the scale $t \mapsto \lambda t$ gives the general case.
2. For $r(t) = e^{-t^2/(2\ell^2)}$ the spectral measure is $\mathcal{N}(0, 1/\ell^2)$, whose characteristic function is $r$. A long length $\ell$ means low frequencies.
3. For $r(t) = \cos(xt)$ with $x > 0$ the spectral measure has the mass $\frac12$ at each of the points $x$ and $-x$. More generally let $\mu$ have the masses $\frac12 c_k$ at $\pm x_k$, $k \le n$, with $c_k, x_k > 0$. For independent standard normal $A_k$, $B_k$ the process
$$ X_t = \sum_{k=1}^{n} \sqrt{c_k} \, \big( A_k \cos(x_k t) + B_k \sin(x_k t) \big) $$ {#eq:gpr-finite-spectrum}
is Gaussian, and its covariance is $\sum_k c_k \cos(x_k (t - s))$.
:::

In 3 the process is a sum of independent waves, and the wave with the angular frequency $x_k$ contributes $c_k$ to the variance. The general spectral measure spreads the variance $r(0)$ over all frequencies (@fig:gpr-spectral).

::: figure fig:gpr-spectral {fig=p4-gpr-spectral width=1.0 panels=2}
Two covariances with $r(0) = 1$ and their spectral densities. In (a) $e^{-|t|}$ has a corner at $0$, and $e^{-t^2/2}$ is smooth there. In (b) the first has the Cauchy density, with much mass at high frequencies, and the second has the standard normal density.
:::

The tail of $\mu$ decides how rough the process is. By @eq:gpr-variogram,
$$ \mathbb{E}\Big[ \Big( \frac{X_{t+h} - X_t}{h} \Big)^2 \Big] = \int_{\mathbb{R}} \frac{2 (1 - \cos(hx))}{h^2} \, \mu(dx) \to \int_{\mathbb{R}} x^2 \, \mu(dx) \qquad (h \to 0) . $$ {#eq:gpr-slope}
The integrand is at most $x^2$ and converges to $x^2$. So the limit holds by dominated convergence if the right side is finite, and by Fatou's lemma if it is infinite. For the squared exponential the limit is $1/\ell^2$. For $e^{-\lambda |t|}$ it is infinite: the difference quotients have no limit in mean square.

A covariance $r$ whose spectral measure has a density that is positive on an interval is positive definite in the strict sense. The reason is that a sum $\sum_j a_j e^{i t_j x}$ with different $t_j$ is analytic in $x$, and if it is $0$ on an interval, then all $a_j$ are $0$. So the matrices of the two covariances of @fig:gpr-spectral are invertible for different times.

::: pitfall pit:gpr-white-noise (A stationary covariance can lack a spectral measure)
The continuity of $r$ is a hypothesis. Independent standard normal variables $X_t$, $t \in \mathbb{R}$, form a stationary Gaussian process with $r(t) = \mathbf{1}\{t = 0\}$. No measure $\mu$ satisfies @eq:gpr-spectral for this $r$, since the right side is continuous in $t$.
:::

::: check chk:gpr-stationary
1. Is Brownian motion on $[0, \infty)$ weakly stationary?
2. A weakly stationary process has the spectral measure $3 \delta_0$. What do you know about its values?
3. Is $r(t) = \max(1 - |t|, 0)$ a covariance on $\mathbb{R}$? Compute @eq:gpr-spectral-density.
:::
