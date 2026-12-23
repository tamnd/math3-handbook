---
title: Exercises
---

::: exercise exr:aps-halves {level=1}
Compute the effective rank of $\operatorname{diag}(1, \frac12, \frac14, \ldots, 2^{-(n-1)})$. Which bound does @eq:aps-effective-rank give for $n \to \infty$?
:::

::: exercise exr:aps-accuracy {level=1}
A sample of $10{,}000$ points gives $\Sigma$ with an error of $10$ percent of $\lVert \Sigma \rVert$. The error is proportional to $1/\sqrt N$. Which $N$ gives $1$ percent?
:::

::: exercise exr:aps-corner {level=1}
Find the descent cone of $\lVert \cdot \rVert_1$ at $(1, 1)$ in $\mathbb{R}^2$. Which $1 \times 2$ matrices recover $(1, 1)$?
:::

::: exercise exr:aps-dependent {level=1}
Let $2s \le n$, and let $A$ be a matrix with $2s$ linearly dependent columns. Show that no method can find every $s$-sparse vector $x$ from $Ax$. Deduce that $m \ge 2s$ is necessary.
:::

::: exercise exr:aps-unknown-mean {level=2}
Let $X$ have the covariance matrix $\Sigma$ and an unknown mean $\mu$. Let $\bar X = \frac1N \sum_i X_i$ and $\hat\Sigma = \frac1N \sum_i (X_i - \bar X)(X_i - \bar X)^{\mathsf T}$.

1. Show that $\hat\Sigma = \frac1N \sum_i (X_i - \mu)(X_i - \mu)^{\mathsf T} - (\bar X - \mu)(\bar X - \mu)^{\mathsf T}$.
2. Show that the last matrix has a norm with a mean of at most $\frac nN \lVert \Sigma \rVert$. Deduce that @eq:aps-covariance holds for $\hat\Sigma$ with another $C$, if $X - \mu$ satisfies @eq:aps-relative.
3. For which factor in the place of $\frac1N$ is the mean of $\hat\Sigma$ equal to $\Sigma$?
:::

::: exercise exr:aps-kernel {level=2}
Prove @prop:aps-kernel. Do not forget that a solution exists.
:::

::: exercise exr:aps-supports {level=2}
Let $A$ be an $m \times n$ matrix with independent $N(0, 1)$ entries and $1 \le s \le n$. For $u \ge 0$ let
$$ \delta = \frac1{\sqrt m} \Big( \sqrt s + \sqrt{2s \log \frac{en}s} + u \Big) . $$
Show with @thm:gcp-gaussian-matrix that @eq:aps-isometry holds with a probability of at least $1 - 2e^{-u^2/2}$, if $\delta \le 1$. How many rows does this need for $n = 1{,}000$, $s = 30$ and $\delta = \frac16$?
:::

::: exercise exr:aps-few-samples {level=2}
Let $\Sigma$ be invertible with the smallest eigenvalue $\lambda_n > 0$.

1. Show that $\Sigma_N$ is invertible if $\lVert \Sigma_N - \Sigma \rVert < \lambda_n$. Deduce that this needs $N \ge n$.
2. Show that $\lVert \Sigma^{-1/2} \Sigma_N \Sigma^{-1/2} - I \rVert \ge 1$ for each $N < n$ and each sample.
:::

::: exercise exr:aps-components {level=2}
Prove @prop:aps-components. Then let $\Sigma = \operatorname{diag}(1 + \gamma, 1)$ and $S = \operatorname{diag}(1, 1 + \gamma)$. What is the norm of $S - \Sigma$, and how far are the first eigenvectors from each other?
:::

::: exercise exr:aps-width {level=3}
Let $1 \le s \le n$ and $\tau = \sqrt{2 \log(n/s)}$.

1. Show that $\mathbb{E} (\lvert g_1 \rvert - \tau)_+^2 = \frac{2 e^{-\tau^2/2}}{\sqrt{2\pi}} \int_0^\infty v^2 e^{-\tau v - v^2/2} \, dv$.
2. Show that $1 - \frac sn \le \frac{\tau}{\sqrt2}$ and $\tau e^{-\tau v} \le \frac1{ev}$ for $v > 0$.
3. Prove @eq:aps-descent-width.
:::

::: exercise exr:aps-lower {level=3}
Let $X$ be a standard Gaussian vector and $L = \lVert \Sigma_N - I \rVert$. Prove @prop:aps-covariance-lower in these steps.

1. For $n \ge 2$ use the direction of $X_1$ to show $\mathbb{E} L \ge \frac{n-1}N$.
2. For $n \ge 2$ use the first column of $\Sigma_N - I$ to show $\mathbb{E} L \ge \frac1N a_N a_{n-1} \ge \frac2\pi \sqrt{\frac{n-1}N}$.
3. For $n = 1$ show $\mathbb{E} L \ge \frac{0.36}{\sqrt N}$ with the second and the fourth moment of $\sum_i (X_i^2 - 1)$.
:::

::: exercise exr:aps-low-rank {level=3}
Let $X = U \operatorname{diag}(\sigma_k) V^{\mathsf T}$ have the rank $r \ge 1$, as in @sec:aps-low-rank. For a matrix $G$ let $G_\perp = (I - UU^{\mathsf T}) G (I - VV^{\mathsf T})$ and $G_1 = G - G_\perp$.

1. Show that $\langle UV^{\mathsf T} + W, H \rangle \le 0$ for all $H$ in the closure of the descent cone, if $\lVert W \rVert \le 1$, $U^{\mathsf T} W = 0$ and $WV = 0$.
2. Let $G$ have independent $N(0, 1)$ entries. Show that $G_1$ and $G_\perp$ are independent and $\mathbb{E} \lVert G_1 \rVert_F^2 = r(n_1 + n_2 - r)$.
3. Take $Z = \tau UV^{\mathsf T} + G_\perp$ with $\tau = \lVert G_\perp \rVert$, and prove @eq:aps-low-rank.
:::

::: exercise exr:aps-coupons {level=3}
Let $X = \sqrt n \, e_J$ as in @ex:aps-basis, $n \ge 10$ and $N \le \frac12 n \log n$. Show that $\mathbb{E} \lVert \Sigma_N - I \rVert \ge 0.6$. So a number of samples of a smaller order than $n \log n$ is not enough in @thm:aps-covariance-general.
:::

::: exercise exr:aps-noise {level=3}
Prove @cor:aps-noise. Use the set $V$ from @eq:aps-long-directions with $\rho = 4 (w(T) + \eta \sqrt m)/a_m$, and @thm:lsi-herbst for the function $A \mapsto \min_{v \in V} \lvert Av \rvert$.
:::

::: exercise exr:aps-one-bit {level=3 source=planvershynin2013}
Let $T \subseteq S^{n-1}$ be compact and $x \in T$. Let $A_1, \ldots, A_m$ be independent standard Gaussian vectors in $\mathbb{R}^n$. We see only the signs $b_i = \operatorname{sgn} \langle A_i, x \rangle$. Let $z = \sqrt{\frac\pi2} \, \frac1m \sum_i b_i A_i$, and let $\hat x$ be any point of $T$ with the largest $\langle z, \hat x \rangle$.

1. Show that $\mathbb{E} z = x$.
2. Show that $\lvert \hat x - x \rvert^2 \le 2 \langle z - x, \hat x - x \rangle$.
3. Write $A_i = \langle A_i, x \rangle x + A_i'$. Show that $\frac{1}{\sqrt m} \sum_i b_i A_i'$ is a standard Gaussian vector in $x^\perp$.
4. Show that the largest $\lvert \hat x - x \rvert^2$ over all choices of $\hat x$ has a mean of at most $9 w(T)/\sqrt m$.
:::

::: exercise exr:aps-four-moments {level=4 source=srivastavavershynin2013}
Let $X$ be an isotropic vector with $\mathbb{E} \langle X, x \rangle^4 \le L$ for each unit vector $x$. Show that $N \ge 1{,}700 L n$ samples are enough for $\mathbb{E} \lambda_{\min}(\Sigma_N) \ge \frac12$. No bound for the length of $X$ and no logarithm are needed.

1. Let $R > 0$ and $\psi(u) = \min(u^2, R^2)$. Show that $\mathbb{E} \psi(\langle X, x \rangle) \ge 1 - L/R^2$, and that $\psi$ is $2R$-Lipschitz.
2. Let $D = \sup_{\lvert x \rvert = 1} \big( \mathbb{E} \psi(\langle X, x \rangle) - \frac1N \sum_i \psi(\langle X_i, x \rangle) \big)$. With an independent copy of the sample show that $\mathbb{E} D \le \frac2N \sqrt{\frac\pi2} \, \mathbb{E} \sup_{\lvert x \rvert = 1} \sum_i g_i \psi(\langle X_i, x \rangle)$, where the $g_i$ are standard normal and independent of the sample.
3. Remove $\psi$ with @thm:gcp-sudakov-fernique, and finish the proof.
:::

::: exercise exr:aps-table {level=2 compute=true}
Take $n = 200$ and $s = 5, 10, 20$. For $m = 10, 20, \ldots, 120$ count the successes of @alg:aps-l1 in $20$ runs. Compare the first $m$ with at least $10$ successes, and the first $m$ with $20$ successes, with $2s \log(n/s) + \frac54 s$.
:::

::: exercise exr:aps-lean-unique {level=2 lean=true}
Prove one half of @prop:aps-kernel in Lean. If $\lVert x + h \rVert_1 > \lVert x \rVert_1$ for each $h \ne 0$ in the kernel of $A$, then $x$ is the only solution of the least $\ell^1$ norm.

```lean
example {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (x : Fin n → ℝ)
    (hx : ∀ h : Fin n → ℝ, A.mulVec h = 0 → h ≠ 0 →
      ∑ i, |x i| < ∑ i, |x i + h i|)
    (z : Fin n → ℝ) (hz : A.mulVec z = A.mulVec x) (hne : z ≠ x) :
    ∑ i, |x i| < ∑ i, |z i| := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Draw the ball of $\ell^1$ in the plane and explain why a line through a corner often misses the rest of the ball. Then explain what changes in $\mathbb{R}^{100}$.
- **Discuss.** A bank has $500$ daily returns of $1{,}000$ shares. What can it say about the covariance matrix, and which extra knowledge would help?
- **Project.** Replace the Gaussian entries of $A$ by random signs in the program, and repeat @fig:aps-success. Then use rows from the basis of $\mathbb{R}^n$. What happens, and why?
