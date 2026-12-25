---
title: Exercises
---

::: exercise exr:gpr-min {level=1}
Let $0 = t_0 < t_1 < \cdots < t_n$ and let $M$ be the matrix with the entries $\min(t_i, t_j)$, $i, j \ge 1$.

1. Show that $\sum_{i, j} a_i a_j \min(t_i, t_j) = \sum_{k=1}^{n} (t_k - t_{k-1}) (a_k + \cdots + a_n)^2$. Deduce that $\min(s, t)$ is a covariance function on $[0, \infty)$, and that $M$ is positive definite.
2. Find $\det M$.
3. Is $\max(s, t)$ a covariance function on $[0, \infty)$?
:::

::: exercise exr:gpr-bridge-numbers {level=1}
Let $X_t = B_t - t B_1$ for a Brownian motion $B$.

1. Find the variance of $X_t$ and the correlation of $X_{1/4}$ and $X_{3/4}$.
2. Find $\mathbb{P}(|X_{1/2}| > 1)$, and compare with $\mathbb{P}(|B_{1/2}| > 1)$.
:::

::: exercise exr:gpr-cosine {level=1}
1. Find a stationary Gaussian process on $\mathbb{R}$ with the covariance $r(t) = \cos t$.
2. Let $X$ be any centered Gaussian process with this covariance. Show that $X_t = X_0 \cos t + X_{\pi/2} \sin t$ almost surely, for each $t$.
3. For the process in part 1, find $\mathbb{P}(\sup_t X_t > x)$ for $x > 0$.
:::

::: exercise exr:gpr-closure {level=2}
Let $K$ be a covariance function on $T$.

1. Let $K(t, t) > 0$ for all $t$. Show that $K(s, t) / \sqrt{K(s, s) K(t, t)}$ is a covariance function.
2. Let $|K(s, t)| < 1$ for all $s, t$. Show that $1/(1 - K(s, t))$ and $-\ln(1 - K(s, t))$ are covariance functions.
3. The function $e^{-|s - t|} - \frac12$ is symmetric and positive on the diagonal. Show that it is not a covariance function on $\mathbb{R}$, so @prop:gpr-closure has no rule for differences.
:::

::: exercise exr:gpr-stationary {level=2}
1. Let $U$ be uniform on $[0, 2\pi)$ and $X_t = \sqrt2 \cos(t + U)$. Show that $X$ is stationary, find its covariance, and show that $X$ is not Gaussian.
2. Let $\xi_n$, $n \in \mathbb{Z}$, be independent with the same law, the mean $0$ and the variance $1$. Let $X_n = \xi_n + c \, \xi_{n-1}$. Show that $X$ is stationary, and find $r$.
3. Which values of $r(1)/r(0)$ are possible in part 2? Which are possible for a weakly stationary sequence with $r(h) = 0$ for $|h| \ge 2$?
:::

::: exercise exr:gpr-ou-inverse {level=2}
Let $X$ be an Ornstein-Uhlenbeck process on $\mathbb{R}$ with $\sigma = 1$, the rate $\lambda$ and continuous paths. Let $W_0 = 0$ and $W_t = \sqrt{t} \, X_{(\ln t)/(2 \lambda)}$ for $t > 0$. Show that $W$ is a Brownian motion. For the continuity at $0$, compare the values at rational times with those of a Brownian motion.
:::

::: exercise exr:gpr-bridge-time {level=2}
Let $B$ be a Brownian motion, $Y_t = (1 - t) B_{t/(1-t)}$ for $0 \le t < 1$, and $Y_1 = 0$. Show that $Y$ is a Brownian bridge. Deduce that $\mathbb{P}(X_t \le a (1 - t) + bt \text{ for all } t \in [0, 1]) = \mathbb{P}(B_u \le a + bu \text{ for all } u \ge 0)$ for a bridge $X$ and $a, b > 0$.
:::

::: exercise exr:gpr-eigenvalues {level=2}
Prove @eq:gpr-brownian-eigen for $K(s, t) = \min(s, t)$ on $[0, 1]$. Which boundary conditions replace those of @ex:gpr-bridge-expansion? What does @eq:gpr-trace say?
:::

::: exercise exr:gpr-hurst {level=2}
Consider $K_H$ in @eq:gpr-fbm for $H \ge 1$.

1. For $H = 1$ find a Gaussian process with this covariance. How do its paths look?
2. For $H > 1$ show that $K_H$ is not a covariance function. Use the times $1$ and $2$.
3. Where does the proof of @prop:gpr-fbm fail for $H \ge 1$?
:::

::: exercise exr:gpr-existence {level=3}
Prove part 2 of @thm:gpr-existence with $m = 0$ in two cases without Kolmogorov's extension theorem. Let $Z_1, Z_2, \ldots$ be independent and standard normal.

1. Let $T = \{t_1, t_2, \ldots\}$ be countable. Find numbers $L_{nj}$ such that $X_{t_n} = \sum_{j \le n} L_{nj} Z_j$ has the covariance $K$. The matrices can be singular.
2. Let $T = \mathbb{R}$ and let $K$ be continuous. Extend the process of part 1 from the rational times to $\mathbb{R}$ by limits in mean square.
:::

::: exercise exr:gpr-herglotz {level=3}
Prove the form of @thm:gpr-spectral for sequences. An even function $r \colon \mathbb{Z} \to \mathbb{R}$ is the covariance of a weakly stationary sequence if and only if $r(n) = \int \cos(nx) \, \mu(dx)$ for a finite measure $\mu$ on $[-\pi, \pi]$. For the harder direction, consider
$$ f_N(x) = \frac{1}{2 \pi N} \sum_{j=1}^{N} \sum_{k=1}^{N} r(j - k) e^{-i(j - k)x} . $$
Show that $f_N \ge 0$, compute $\int_{-\pi}^{\pi} e^{inx} f_N(x) \, dx$, and use @thm:wconv-prokhorov.
:::

::: exercise exr:gpr-markov {level=3}
Let $(X_t)_{t \in T}$ be a centered Gaussian process on an interval $T$ with the covariance $K$, and $K(t, t) > 0$ for all $t \in T$.

1. Show that $X$ has the Markov property if and only if $K(s, u) K(t, t) = K(s, t) K(t, u)$ for all $s < t < u$ in $T$.
2. Check this for Brownian motion on $(0, \infty)$ and for the bridge on $(0, 1)$. Deduce @prop:gpr-doob again for a covariance that is continuous.
3. Show that fractional Brownian motion on $(0, \infty)$ is Markov only for $H = \frac12$. Use the times $1$, $2$, $3$.
:::

::: exercise exr:gpr-posterior {level=3}
Extend @thm:gpr-posterior to a singular matrix $A$, so $\sigma^2 = 0$.

1. Show that for each $s$ the system $A w = k(s)$ has a solution $w(s)$.
2. Show that $\hat m(s) = m(s) + \langle w(s), Y - m_n \rangle$ does not depend on the solution, almost surely, and that part 1 of the theorem holds with $\hat K(s, t) = K(s, t) - \langle w(s), k(t) \rangle$.
3. Apply this to $K(s, t) = \cos(s - t)$ and the times $0$, $\frac{\pi}{2}$, $\pi$.
:::

::: exercise exr:gpr-bridge-square {level=3}
Let $X$ be a Brownian bridge and $U = \int_0^1 X_t^2 \, dt$.

1. Show that $U = \sum_{k \ge 1} Z_k^2 / (k^2 \pi^2)$ almost surely, with $Z_k$ from @eq:gpr-coefficients.
2. Find the mean and the variance of $U$. You may use $\sum 1/k^4 = \pi^4/90$.
3. Show that $\mathbb{E}[e^{-uU}] = \prod_{k \ge 1} \big( 1 + 2u/(k^2 \pi^2) \big)^{-1/2}$ for $u \ge 0$.
:::

::: exercise exr:gpr-displacement {level=4 source=uhlenbeckornstein1930}
Let the velocity $V$ of a particle be an Ornstein-Uhlenbeck process with continuous paths, and $D_t = \int_0^t V_s \, ds$ its displacement.

1. Show that $D_t$ is normal with the mean $0$ and the variance $\frac{2 \sigma^2}{\lambda^2} (\lambda t - 1 + e^{-\lambda t})$. What is this for small and for large $t$?
2. Let $\lambda \to \infty$ with $2 \sigma^2 / \lambda = c$ fixed. Show that the finite-dimensional distributions of $D$ converge to those of $\sqrt{c} \, B$.
3. Read the paper. Find its formula for the mean square displacement, and decide whether the start of the velocity is fixed or random there.
:::

::: exercise exr:gpr-mercer {level=4 source=mercer1909}
Prove @prop:gpr-mercer. Let $\mathcal{K} f(s) = \int_0^1 K(s, t) f(t) \, dt$. You may use that $\mathcal{K}$ is a compact self-adjoint operator on $L^2$. So $\mathcal{K} f = \sum_k \lambda_k \langle f, e_k \rangle e_k$ in $L^2$ for an orthonormal sequence $(e_k)$ of eigenfunctions with $\lambda_k \ne 0$.

1. Show that $\langle \mathcal{K} f, f \rangle \ge 0$ for continuous $f$, that $\lambda_k > 0$, and that each $e_k$ can be taken continuous.
2. Show that $K - \sum_{k \le n} \lambda_k e_k(s) e_k(t)$ has a nonnegative diagonal. Deduce $\sum_k \lambda_k e_k(t)^2 \le K(t, t)$.
3. For fixed $s$, show that $\sum_k \lambda_k e_k(s) e_k(t)$ converges uniformly in $t$, to $K(s, t)$.
4. Finish with Dini's theorem on the diagonal.
5. Read the paper. Which of these steps does it have, and under which hypothesis on $K$?
:::

::: exercise exr:gpr-fit {level=3 compute=true}
Fit a Gaussian process to the months of `co2_mm_mlo.txt` to December 2015 with the covariance @eq:gpr-mauna-loa and $\theta_8 = 1$. Use at least $30$ starts.

1. Report the parameters and the log likelihood of the best two local maxima.
2. For both, report the mean error on 2016 to 2025 and the number of months in the band of $95$ percent.
3. Repeat the test with the data to December 2005 and the ten years after it. Fix the rule for the choice of the maximum before you look at the later months.
:::

::: exercise exr:gpr-lean-min {level=2 lean=true}
Mathlib has the matrix of the covariances of Brownian motion on a finite set of times as `ProbabilityTheory.BrownianReal.covMatrix`. Prove that all its quadratic forms are nonnegative.

```lean
open ProbabilityTheory

example (I : Finset NNReal) (a : I → ℝ) :
    0 ≤ a ⬝ᵥ (BrownianReal.covMatrix I).mulVec a := by
  sorry
```
:::
