---
title: Exercises
---

::: exercise exr:mnlb-histogram {level=1}
Cut $\mathbb{R}$ into cells of the length $h$. The histogram estimates $f(x)$ by the number of data in the cell of $x$, divided by $nh$. Bound its bias and its variance for $f \in \mathcal{P}(1, L)$, and find the rate. Show that at the left end of a cell the bias has the order $h$ if $f$ is differentiable there with $f'(x) \ne 0$. What does this say about smoother densities?
:::

::: exercise exr:mnlb-two-normals {level=1}
Let $\varphi_v$ be the density of $N(0, v)$, and let $c > 1$. Find numbers $a$ and $b$ such that $a \varphi_1 + b \varphi_{c^2}$ is a kernel of order $4$. Which kernel do you get for $c^2 = 2$?
:::

::: exercise exr:mnlb-uniform-kernel {level=1}
Find the best bandwidth @eq:mnlb-best-bandwidth for the uniform kernel, $\frac12$ on $[-1, 1]$, and the law $N(\mu, \sigma^2)$.
:::

::: exercise exr:mnlb-die {level=1}
A person throws a die in secret. For $1$ to $5$ the person gives the true answer to a question, and for $6$ the opposite answer. Which level $\varepsilon$ of privacy is this? In a survey $40$ percent of the answers are "yes". Estimate the true proportion. How many such answers are worth $1000$ open ones for the proportion $\frac12$?
:::

::: exercise exr:mnlb-uniform-end {level=2}
The sample has $n$ independent values from the uniform law on $[0, \theta]$. Compute $d_{TV}$ of the samples for $\theta = 1$ and $\theta = 1 + \delta$ exactly. Conclude that the worst risk over $\theta \in [1, 3]$ is at least $\frac{0.067}{n^2}$. Which estimator has this rate?
:::

::: exercise exr:mnlb-derivative {level=2}
Let $\beta > 1$. Show that the minimax risk for $f'(x_0)$ over $\mathcal{P}(\beta, L)$ is at least $c \, n^{-2(\beta - 1)/(2\beta + 1)}$. Then find the bias and the variance of $\hat f_h'(x_0)$ for a continuously differentiable kernel with bounded support and an order of at least $\beta$, and an $h$ with this rate.
:::

::: exercise exr:mnlb-many-dimensions {level=2}
Let $0 < \beta \le 1$, and take the densities on $\mathbb{R}^d$ with $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert^\beta$. Show that the minimax rate at a point is $n^{-2\beta/(2\beta + d)}$. How many data does half the error cost for $\beta = 1$ and $d = 10$, in the limit?
:::

::: exercise exr:mnlb-fano-normal {level=2}
The sample has $n$ independent values from $N(\theta, \mathbf{1}_d)$ with $\theta \in \mathbb{R}^d$ and $d \ge 32$. Show with @lem:mnlb-fano and @lem:mnlb-varshamov-gilbert that the minimax risk for the squared Euclidean distance is at least $c \, \frac dn$ with a number $c$.
:::

::: exercise exr:mnlb-assouad-normal {level=2}
Do the last exercise with @thm:mnlb-assouad for all $d \ge 1$. Compare the constant with the true minimax risk (@prop:dcsn-mean-minimax).
:::

::: exercise exr:mnlb-finite-variance {level=2}
Let $0 < \delta < \frac14$. An estimator $T$ of the mean from $n$ independent data satisfies $P(\lvert T - \mu \rvert \ge t) \le \delta$ for all laws with the mean $\mu$ and the variance $\sigma^2$. Show with two normal laws that $t \ge \sigma \sqrt{\ln(\frac{1}{4\delta})/(2n)}$. Compare with the median of means in Section 5.10.
:::

::: exercise exr:mnlb-square-integral {level=3}
Let $f$ be a bounded density on $[0, 1]$, and let $X$ have the density $f$. Suppose that $V = \operatorname{Var} f(X) > 0$. We estimate $\Psi(f) = \int_0^1 f^2 \, dx$. Show with $f$ and the densities $f_t = f \cdot (1 + t (f - \Psi(f)))$ that for large $n$ the worst risk over these densities is at least $\frac{V}{8n}$. When is $V = 0$, and why does the proof fail then?
:::

::: exercise exr:mnlb-hard-threshold {level=3}
The hard threshold keeps $y$ if $\lvert y \rvert > \lambda$, and puts $0$ otherwise. Let $\lambda = \sqrt{2 \ln d}$ and $d \ge 2$. Show for the model of @thm:mnlb-oracle that its risk is at most $(4 \ln d + 2) \big( 1 + \sum_j \min(\theta_j^2, 1) \big)$.
:::

::: exercise exr:mnlb-unbiased-risk {level=3}
Take the model @eq:mnlb-sequence with $\sum_j \theta_j^2 < \infty$. Let $R_N = N \varepsilon^2 + \sum_{j > N} \theta_j^2$ be the risk of the projection on the first $N$ coefficients. Let $\hat N$ be the $N \in \{0, \ldots, m\}$ with the least value of $C_N = \sum_{j \le N} (2 \varepsilon^2 - y_j^2)$.

1. Show that $C_N + \sum_j \theta_j^2$ is an unbiased estimate of $R_N$.
2. Show that $P \big( \sum_{j \le N} (\xi_j^2 - 1) \ge aN + t \big) \le e^{-a^2 N/8 - at/4}$ for $0 < a \le 1$ and $t \ge 0$.
3. Show that the projection on the first $\hat N$ coefficients has a risk of at most $2 \min_{N \le m} R_N + C \varepsilon^2$, with a number $C$ that depends on nothing. What does this give for the ellipsoids $\Theta(\beta, Q)$?
:::

::: exercise exr:mnlb-pinsker {level=4}
Let $a_j = j^\beta$, and let $r$ be as in @thm:mnlb-projection.

1. Show that for $\varepsilon \to 0$ the risk @eq:mnlb-linear-risk is $(1 + o(1)) P_\beta \, r$ with $P_\beta$ from @eq:mnlb-pinsker-constant.
2. Let $\beta = 1$. Show that the best projection has the worst risk $(1 + o(1)) \, 3 \cdot 2^{-2/3} \, r$.
3. Let $\beta = Q = 1$. Find a formula for @eq:mnlb-linear-risk if $\frac1\mu$ is a whole number $t$. For which $\varepsilon$ is $t = 40$, and how far is the risk from the limit?
:::

::: exercise exr:mnlb-jump {level=2 compute=true}
Take the uniform law on $[0, 1]$ and the uniform kernel, $\frac12$ on $[-1, 1]$. For $h \le \frac12$ the mean integrated squared error is $\frac h3 + \frac{1}{2nh} - \frac1n \big( 1 - \frac{2h}{3} \big)$. Prove this. Compute the least error for $n = 10^2, \ldots, 10^6$ and the slopes on logarithmic axes. Which slope is the limit, and why is it not $-\frac45$?
:::

::: exercise exr:mnlb-lean {level=2 lean=true}
Prove in Lean the inequality for the sum of the two risks that leads to @eq:mnlb-direct, for a finite sample space and real numbers. Useful names are `Finset.sum_le_sum`, `min_le_left` and `nlinarith`.

```lean
example {X : Type*} [Fintype X] (p₀ p₁ T : X → ℝ) (a b : ℝ)
    (h₀ : ∀ x, 0 ≤ p₀ x) (h₁ : ∀ x, 0 ≤ p₁ x) :
    (b - a) ^ 2 / 2 * ∑ x, min (p₀ x) (p₁ x) ≤
      ∑ x, p₀ x * (T x - a) ^ 2 + ∑ x, p₁ x * (T x - b) ^ 2 := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:mnlb-two-points why no method can find a density at a point with an error of the order $\frac1n$.
- **Discuss.** A survey promises privacy at the level $\varepsilon = 8$. What does this promise mean for one person?
- **Project.** Take data that you know. Compare the bandwidth from cross-validation with the rule $1.06 \, S \, n^{-1/5}$, and look at both estimates.
