---
title: Exercises
---

::: exercise exr:lsi-two-values {level=1}
Let $Y$ have the value $a > 0$ with probability $p \in (0, 1)$ and the value $0$ otherwise.

1. Compute $\operatorname{Ent}(Y)$.
2. Keep the mean $m = pa$ fixed. What happens for $p \to 0$? Compare with the variance of $\sqrt Y$.
:::

::: exercise exr:lsi-sum {level=1}
Let $f(x) = u_1(x_1) + \cdots + u_n(x_n)$ with square integrable $u_i(X_i)$. Show that both sides of @eq:lsi-efron-stein are equal.
:::

::: exercise exr:lsi-normal-laws {level=1}
Let $\nu = N(a, 1)$ and $\mu = N(b, 1)$. Compute $D(\nu \Vert \mu)$ and $W_1(\nu, \mu)$ for $d(x, y) = \lvert x - y \rvert$. Compare with @eq:lsi-otto-villani for $v = 1$.
:::

::: exercise exr:lsi-quadratic {level=1}
Compute both sides of @eq:lsi-poincare for $f(x) = \alpha x + \beta x^2$ on the line. For which $\alpha$ and $\beta$ are they equal?
:::

::: exercise exr:lsi-two-points {level=2}
Prove @lem:lsi-two-points. Let $a = f(1)$ and $b = f(-1)$.

1. Show that it is enough to take $a \ge b > 0$.
2. Fix $b$ and let $h(a) = \frac12(a - b)^2 - \operatorname{Ent}(f(\varepsilon_1)^2)$. Show that $h(b) = h'(b) = 0$ and $h''(a) = u - 1 - \log u$ with $u = \frac{2a^2}{a^2 + b^2}$. Finish the proof.
3. Show that there is equality only for $a = b$.
:::

::: exercise exr:lsi-poincare-from-log {level=2}
Let $Y$ be a random vector in $\mathbb{R}^n$ with $\operatorname{Ent}(f(Y)^2) \le 2v \, \mathbb{E} \lvert \nabla f(Y) \rvert^2$ for all bounded, continuously differentiable $f$ with bounded gradient. Show that $\operatorname{Var} f(Y) \le v \, \mathbb{E} \lvert \nabla f(Y) \rvert^2$ for these $f$. Hint: apply the inequality to $1 + sf$ and let $s \to 0$.
:::

::: exercise exr:lsi-variational {level=2}
Prove @thm:lsi-variational. Hint: for a law $\nu$ with density $h$ use $T = f - \log \int e^f d\mu$ in @thm:lsi-entropy-dual.
:::

::: exercise exr:lsi-different-values {level=2}
Let $X_1, \ldots, X_n$ be independent with values in a countable set, and let $N$ be the number of different values among them.

1. Show that $\operatorname{Var} N$ is at most the mean number of values that occur exactly once.
2. Let the $X_i$ be uniform on $m$ values. Compute $\mathbb{E}N$ and the bound. Evaluate them for $m = n = 100$. The variance is then $9.74$.
:::

::: exercise exr:lsi-covariance {level=2}
Let $Y$ be a Gaussian vector in $\mathbb{R}^n$ with mean $0$ and the covariance matrix $\Sigma \ne 0$. Let $f$ be continuously differentiable with square integrable $f(Y)$ and $\lvert \nabla f(Y) \rvert$.

1. Show that $\operatorname{Ent}(f(Y)^2) \le 2 \, \mathbb{E} \langle \Sigma \nabla f(Y), \nabla f(Y) \rangle$. Hint: $Y$ has the law of $Ag$ with $AA^{\mathsf T} = \Sigma$.
2. Let $f$ be $L$-Lipschitz, $L > 0$. Find a tail bound for $f(Y) - \mathbb{E}f(Y)$ with the operator norm $\lVert \Sigma \rVert$.
:::

::: exercise exr:lsi-lean-sign {level=2 lean=true}
Prove in Lean that a function of one random sign has the variance $\frac14 (f(1) - f(-1))^2$. Useful names are `ProbabilityTheory.variance_eq_integral`, `integral_add_measure` and `integral_dirac`.

```lean
open MeasureTheory

example (f : ℝ → ℝ) (hf : Measurable f) :
    ProbabilityTheory.variance f
        ((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = (f 1 - f (-1)) ^ 2 / 4 := by
  sorry
```
:::

::: exercise exr:lsi-best-constant {level=2 compute=true}
For $n = 2$ study the quotient $\operatorname{Ent}(f^2) / \Delta$, with $\Delta$ as in @alg:lsi-cube.

1. Compute it for the indicator of a vertex and for $1 + s(x_1 + x_2)$ with $s = 0.5$, $0.1$, $0.01$.
2. Search for the largest value with random functions $f$. Where are the large values?
3. What is the supremum? Is it a maximum?
:::

::: exercise exr:lsi-subadditivity {level=3}
Let $S_1, \ldots, S_n$ be finite sets, and let $X$ be a random element of $S_1 \times \cdots \times S_n$ with any law $p$. The coordinates need not be independent. Let $H(X) = - \sum_x p(x) \log p(x)$, and let $X^{(-i)}$ be $X$ without the coordinate $i$.

1. Apply @thm:lsi-tensorization to the uniform law on the product and the density of $p$. Deduce $\sum_i \big( H(X) - H(X^{(-i)}) \big) \le H(X)$.
2. Take $n = 2$ and prove $H(X) \le H(X_1) + H(X_2)$. Deduce $H(X) \le \sum_i H(X_i)$ for all $n$.
:::

::: exercise exr:lsi-transport-product {level=3}
Let $S_1, \ldots, S_n$ be finite sets with metrics $d_i$. Let each law $\mu_i$ on $S_i$ satisfy @eq:lsi-transport with the same constant $v$. Show that $\mu_1 \otimes \cdots \otimes \mu_n$ satisfies it with the constant $nv$ for the metric $\sum_i d_i(x_i, y_i)$. Hint: follow the proof of @thm:lsi-marton.
:::

::: exercise exr:lsi-convex-potential {level=3}
Let $\mu$ be a law on $\mathbb{R}$ with the density $p = e^{-V}$, where $V$ is twice continuously differentiable and $V'' \ge \kappa > 0$. Let $F$ be its distribution function and $\Phi$ the one of $N(0, 1)$, and let $T = F^{-1} \circ \Phi$. So $T(g_1)$ has the law $\mu$.

1. Let $y \in \mathbb{R}$ and $b = V'(y)/\sqrt\kappa$. Show that $1 - F(y) \le \frac{p(y)}{\sqrt\kappa} \cdot \frac{1 - \Phi(b)}{\varphi(b)}$ and $F(y) \le \frac{p(y)}{\sqrt\kappa} \cdot \frac{\Phi(b)}{\varphi(b)}$. Here $\varphi = \Phi'$.
2. Show that $(1 - \Phi)/\varphi$ is decreasing. Deduce that $0 < T' \le \kappa^{-1/2}$. Hint: for $y = T(x)$ treat $b \ge x$ and $b \le x$ separately.
3. Show that $\operatorname{Ent}_\mu(f^2) \le \frac2\kappa \int f'^2 \, d\mu$ for all bounded, continuously differentiable $f$ with bounded derivative.
:::

::: exercise exr:lsi-exponential-law {level=3}
Let $\mu$ have the density $e^{-x}$ on $(0, \infty)$. Show with $f(x) = e^{ax/2}$, $0 < a < 1$, that there is no constant $v$ with $\operatorname{Ent}_\mu(f^2) \le 2v \int f'^2 \, d\mu$ for all continuously differentiable $f$ with square integrable $f$ and $f'$.
:::

::: exercise exr:lsi-hypercontractive {level=3}
For $f : \{-1, 1\}^n \to \mathbb{R}$ and $s \ge 0$ let $P_s f(x) = \mathbb{E}f(Y)$. The coordinates of $Y$ are independent, $Y_i = x_i$ with probability $\frac12(1 + e^{-s})$, and $Y_i = -x_i$ otherwise. Let $p > 1$, $q(s) = 1 + (p - 1)e^{2s}$ and $\lVert f \rVert_p = (\mathbb{E} \lvert f(\varepsilon) \rvert^p)^{1/p}$. Prove that $\lVert P_s f \rVert_{q(s)} \le \lVert f \rVert_p$.

1. Show that it is enough to take $f > 0$, and that $u = P_s f$ satisfies $\frac{d}{ds} u(x) = -\frac12 \sum_i (u(x) - u(x^{(i)}))$. Here $x^{(i)}$ is $x$ with the sign $i$ flipped.
2. Prove $(a^{q/2} - b^{q/2})^2 \le \frac{q^2}{4(q - 1)} (a^{q-1} - b^{q-1})(a - b)$ for $a, b > 0$ and $q > 1$.
3. Show that $q^2 \, \mathbb{E}u^q \, \frac{d}{ds} \log \lVert u \rVert_q = q' \operatorname{Ent}(u^q) + q^2 \, \mathbb{E}\big[ u^{q-1} \frac{du}{ds} \big]$, and that this is at most $0$ by @thm:lsi-cube.
:::

::: exercise exr:lsi-gaussian-matrix {level=3}
Let $R$ be a random symmetric $n \times n$ matrix with independent entries $r_{ij}$, $i \le j$. Let $r_{ij}$ have the law $N(0, 1)$ for $i < j$ and $N(0, 2)$ for $i = j$. Show that $\operatorname{Var} \lambda_1(R) \le 2$ and $\mathbb{P}(\lambda_1(R) - \mathbb{E}\lambda_1(R) \ge t) \le e^{-t^2/4}$ for $t \ge 0$.
:::

::: exercise exr:lsi-superconcentration {level=4 source=talagrand1994}
For $f : \{-1, 1\}^N \to \mathbb{R}$ let $D_i f = \frac12 (f(\varepsilon) - f(\varepsilon^{(i)}))$. Talagrand proved that there is a constant $C$ with
$$ \operatorname{Var} f(\varepsilon) \le C \sum_{i=1}^N \frac{\lVert D_i f \rVert_2^2}{1 + \log \big( \lVert D_i f \rVert_2 / \lVert D_i f \rVert_1 \big)} $$
for all $N$ and $f$, where terms with $D_i f = 0$ are $0$ [@talagrand1994]. Use this to show that $\operatorname{Var} \max_{k \le n} g_k \le \frac{2C}{\log n}$ for $n \ge 2$.

1. Let $S_1, \ldots, S_n$ be independent normalized sums of $m$ signs each, and $M = \max_k S_k$. Let $D$ be the difference $D_iM$ for a sign in $S_1$. Show that $\lvert D \rvert \le m^{-1/2}$, and that $\mathbb{P}(D \ne 0) \le p_m$ with $p_m = \mathbb{P}(S_1 \ge \max_{k \ge 2} S_k - 2m^{-1/2})$.
2. Show that $\operatorname{Var} M \le C n p_m / (1 + \frac12 \log \frac1{p_m})$.
3. Let $m \to \infty$.
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:lsi-opening why the variance is at most the sum of the variances over single coordinates. Then draw a function for which the sum is much too large.
- **Discuss.** You have a function of independent data and need a window for its value. Which questions about the function decide between the methods of Chapters 3 to 5?
- **Project.** Compute the largest eigenvalue of random symmetric matrices of signs for several sizes. How does its standard deviation change with $n$, and how does this compare with the bounds?
