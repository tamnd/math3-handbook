---
title: The Karhunen-Loève expansion
---

A Gaussian vector with the covariance $\Sigma$ has independent coordinates in the basis of the eigenvectors of $\Sigma$ (@thm:spectral-real). A process on $[0, 1]$ has the same property, with functions in the place of vectors and an integral in the place of the matrix product. In this section $L^2$ is the space of square integrable functions on $[0, 1]$.

::: proposition prop:gpr-mercer (Mercer's theorem) {lean="none: Mercer's theorem is not in Mathlib"}
Let $K$ be a continuous covariance function on $[0, 1]$. Then there are finitely or countably many numbers $\lambda_1 \ge \lambda_2 \ge \cdots > 0$ and continuous functions $e_1, e_2, \ldots$, orthonormal in $L^2$, with
$$ \int_0^1 K(s, t) \, e_k(t) \, dt = \lambda_k e_k(s) , \qquad K(s, t) = \sum_k \lambda_k e_k(s) e_k(t) , $$ {#eq:gpr-mercer}
where the series converges absolutely and uniformly on $[0, 1]^2$.
:::

This is Mercer's theorem of 1909 [@mercer1909]. We do not prove it here. @exr:gpr-mercer gives the steps, from the spectral theorem for compact self-adjoint operators. With $s = t$ and one more integration, @eq:gpr-mercer gives
$$ \int_0^1 K(t, t) \, dt = \sum_k \lambda_k . $$ {#eq:gpr-trace}

::: theorem thm:gpr-karhunen-loeve (Karhunen-Loève theorem) {lean="none: the proof rests on Mercer's theorem, which is not in Lean yet"}
Let $K$ be a continuous covariance function on $[0, 1]$, with $\lambda_k$ and $e_k$ as in @prop:gpr-mercer.

1. Let $(X_t)_{0 \le t \le 1}$ be a centered Gaussian process with the covariance $K$ and with almost surely continuous paths. Then the variables
$$ Z_k = \frac{1}{\sqrt{\lambda_k}} \int_0^1 X_t \, e_k(t) \, dt $$ {#eq:gpr-coefficients}
are independent and standard normal, and
$$ \sup_{0 \le t \le 1} \mathbb{E}\Big[ \Big( X_t - \sum_{k \le n} \sqrt{\lambda_k} \, Z_k \, e_k(t) \Big)^2 \Big] = \sup_{0 \le t \le 1} \sum_{k > n} \lambda_k e_k(t)^2 \to 0 . $$ {#eq:gpr-kl}
2. Conversely, let $Z_1, Z_2, \ldots$ be independent and standard normal. For each $t$ the series $\sum_k \sqrt{\lambda_k} Z_k e_k(t)$ converges in mean square, and its sums form a centered Gaussian process with the covariance $K$.
:::

The series in part 1 is the **Karhunen-Loève expansion** of $X$.

::: proof
We use one fact twice. If centered normal variables $V_m$ converge to $V$ almost surely or in mean square, and $\operatorname{Var} V_m \to v$, then $V \sim \mathcal{N}(0, v)$, where $\mathcal{N}(0, 0)$ is the law of the constant $0$. To see it, let $m \to \infty$ on both sides of $\mathbb{E}[e^{iuV_m}] = e^{-u^2 \operatorname{Var}(V_m)/2}$.

1. On the null set of paths that are not continuous we put $X = 0$. The integral in @eq:gpr-coefficients is the limit of the Riemann sums $R_{k,m} = \frac1m \sum_{j=1}^{m} X_{j/m} e_k(j/m)$, so $Z_k$ is a random variable. As $K$ and the $e_k$ are continuous, for $m \to \infty$
$$ \mathbb{E}[R_{k,m} R_{l,m}] \to \int_0^1 \!\! \int_0^1 K(s, t) e_k(s) e_l(t) \, ds \, dt = \lambda_k \mathbf{1}\{k = l\} , \qquad \mathbb{E}[X_t R_{k,m}] \to \lambda_k e_k(t) . $$
Consider a linear combination $V$ of $X_t$, $Z_1, \ldots, Z_n$. It is the limit of the same combinations $V_m$ of $X_t$ and the $\lambda_k^{-1/2} R_{k,m}$. These are centered and normal or constant, and their variances converge. So $V$ is normal or constant, with the limit variance. By @prop:lind-gaussian-linear the vector $(X_t, Z_1, \ldots, Z_n)$ is Gaussian, with
$$ \mathbb{E}[Z_k Z_l] = \mathbf{1}\{k = l\} , \qquad \mathbb{E}[X_t Z_k] = \sqrt{\lambda_k} \, e_k(t) . $$
The first equation gives independent standard normal $Z_k$ (@prop:lind-uncorrelated-independent). With both, an expansion of the square shows that the mean in @eq:gpr-kl is $K(t, t) - \sum_{k \le n} \lambda_k e_k(t)^2$. This is $\sum_{k > n} \lambda_k e_k(t)^2$, and it tends to $0$ uniformly by @prop:gpr-mercer.

2. Let $S_n(t)$ be the partial sum. For $m < n$ we have $\mathbb{E}[(S_n(t) - S_m(t))^2] = \sum_{m < k \le n} \lambda_k e_k(t)^2$, so the partial sums are a Cauchy sequence in mean square and have a limit $X_t$. Each combination $\sum_i a_i X_{t_i}$ is the limit in mean square of $\sum_i a_i S_n(t_i)$, so it is normal or constant. Finally $\mathbb{E}[X_s X_t] = \lim_n \sum_{k \le n} \lambda_k e_k(s) e_k(t) = K(s, t)$.
:::

The theorem does not claim that the series converges uniformly on almost every path. Chapter 10 proves this for the series @eq:gpr-wiener-series, and so for the expansion of the bridge.

::: example ex:gpr-bridge-expansion (The bridge as a sine series)
Let $K(s, t) = \min(s, t) - st$, let $f$ be continuous and $u(s) = \int_0^1 K(s, t) f(t) \, dt$. Then
$$ u(s) = (1 - s) \int_0^s t f(t) \, dt + s \int_s^1 (1 - t) f(t) \, dt . $$
So $u(0) = u(1) = 0$, and two derivatives give $u'' = -f$. If $u = \lambda f$ with $\lambda > 0$, then $\lambda f'' = -f$ and $f(0) = f(1) = 0$, so $f$ is a multiple of $\sin(k \pi t)$ with $k \ge 1$ and $\lambda = 1/(k^2 \pi^2)$. Conversely, for $f = \sin(k \pi t)$ the function $f/(k^2\pi^2)$ has the second derivative $-f$ and the value $0$ at both ends, as $u$ has, so the two are equal. The list of @prop:gpr-mercer contains each of these. If $f$ were orthogonal to all $e_k$, then @eq:gpr-mercer would give $u = 0$. Thus
$$ e_k(t) = \sqrt2 \sin(k \pi t) , \qquad \lambda_k = \frac{1}{k^2 \pi^2} , \qquad X_t = \sqrt2 \sum_{k \ge 1} Z_k \frac{\sin(k \pi t)}{k \pi} . $$ {#eq:gpr-bridge-series}
Here @eq:gpr-trace reads $\frac16 = \sum_k 1/(k^2 \pi^2)$, which is Euler's $\sum 1/k^2 = \pi^2/6$.

Now let $B$ be a Brownian motion on $[0, 1]$ and $Z_0 = B_1$. By @prop:gpr-bridge, $B_t = t Z_0 + X_t$ with a bridge $X$ that is independent of $Z_0$. So for each $t$, in mean square,
$$ B_t = t Z_0 + \sqrt2 \sum_{k \ge 1} Z_k \frac{\sin(k \pi t)}{k \pi} , $$ {#eq:gpr-wiener-series}
with independent standard normal $Z_0, Z_1, \ldots$
:::

The Karhunen-Loève expansion of Brownian motion itself is different. Its functions and numbers are
$$ e_k(t) = \sqrt2 \sin\big( (k - \tfrac12) \pi t \big) , \qquad \lambda_k = \frac{1}{(k - \frac12)^2 \pi^2} \qquad (k \ge 1) , $$ {#eq:gpr-brownian-eigen}
by the same method (@exr:gpr-eigenvalues). The total $\int_0^1 \mathbb{E}[B_t^2] \, dt = \frac12$ is the sum of the $\lambda_k$. The first, $4/\pi^2 \approx 0.405$, has $81$ percent of it, the first four together have $95$ percent, and the first $50$ have $99.6$ percent (@fig:gpr-karhunen).

::: figure fig:gpr-karhunen {fig=p4-gpr-karhunen width=1.0 panels=2}
Brownian motion on $[0, 1]$. (a) The first four eigenfunctions $e_1, \ldots, e_4$. (b) One simulated path with $50$ terms of its expansion, and the sum of the first $4$ terms, from numpy seed $5$.
:::

::: check chk:gpr-karhunen
1. What are the numbers $\lambda_k$ and the functions $e_k$ for $K(s, t) = 1$?
2. Which hypothesis of part 1 makes the integral in @eq:gpr-coefficients meaningful?
3. Why do @eq:gpr-wiener-series and @eq:gpr-brownian-eigen not contradict each other?
:::
