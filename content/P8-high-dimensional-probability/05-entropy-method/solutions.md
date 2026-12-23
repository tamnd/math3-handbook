---
title: Solutions
---

## Check yourself

::: answer chk:lsi-opening
1. The product is a random sign, so $\operatorname{Var} f(X) = 1$. For a fixed value of one factor it is still a random sign, so the sum is $1 + 1 = 2$.
2. There can be several largest chains, and the point $i$ need not be in all of them.
:::

::: answer chk:lsi-poincare
1. $\operatorname{Var} g^2 = \mathbb{E}g^4 - 1 = 2$ and $\mathbb{E}(2g)^2 = 4$.
2. The norm is $1$-Lipschitz, so $\operatorname{Var} \lvert g \rvert \le 1$ in every dimension. Since $\mathbb{E}\lvert g \rvert^2 = n$, this gives $\sqrt{n - 1} \le \mathbb{E}\lvert g \rvert \le \sqrt n$.
:::

::: answer chk:lsi-entropy
1. With $F(\lambda) = \mathbb{E}e^{\lambda g_1} = e^{\lambda^2/2}$ we have $\mathbb{E}[\lambda g_1 e^{\lambda g_1}] = \lambda F'(\lambda) = \lambda^2 F(\lambda)$. So the entropy is $\frac{\lambda^2}2 e^{\lambda^2/2}$.
2. For $T = \log(Y / \mathbb{E}Y)$, which is bounded here.
:::

::: answer chk:lsi-relative
1. Let $\nu$ be the point mass at $0$ and $\mu$ the fair coin. Then $D(\nu \Vert \mu) = \log 2$, and $\mu$ has no density with respect to $\nu$.
2. For $f = c$ both sides are $c$. The supremum of $c - D(\nu \Vert \mu)$ is attained at $\nu = \mu$.
:::

::: answer chk:lsi-gross
1. The mean of $\mathbf{1}_A$ is $k 2^{-n}$, and $\operatorname{Ent}(\mathbf{1}_A) = k2^{-n} \log(2^n/k)$. Let $e$ be the number of these edges. Each of them counts at both ends, so the right side of @eq:lsi-cube is $\frac12 \cdot 2e \cdot 2^{-n}$. So $e \ge k \log(2^n/k)$.
2. Convergence in law gives the limits of the means only for bounded continuous functions. Also the constant $C'$ needs bounded derivatives.
:::

::: answer chk:lsi-herbst
1. The bound is $e^{-t^2/2}$ for every $n$. It is below $0.01$ for $t > \sqrt{2 \log 100} = 3.03$.
2. If $F(\lambda) = \infty$, the right side of the hypothesis is $\infty$, so the hypothesis says nothing. We also need the derivative $F'$.
:::

::: answer chk:lsi-self-bounding
1. Let $f_i$ be the sum without $x_i$. Then $f - f_i = x_i \in [0, 1]$, and the sum of these differences is $f$. So @eq:lsi-self-bounding-tails holds with $m = \sum \mathbb{E}X_i$.
2. Yes. Let $f_i$ be the largest of the other numbers, and $0$ for $n = 1$. At most one difference $f - f_i$ is positive, and it is at most $f \le 1$.
:::

::: answer chk:lsi-transport
1. The only coupling is the point mass at $(x, y)$, so $W_1 = d(x, y)$.
2. For each coupling $\pi$ the Cauchy-Schwarz inequality gives $\big( \int \lvert x - y \rvert \, d\pi \big)^2 \le \int \lvert x - y \rvert^2 d\pi$. Take the infimum.
:::

::: answer chk:lsi-computing
1. $\operatorname{Ent}(f^2) = 2^{-n} n \log 2$. For $\Delta$ the vertex gives $n$ and each of its $n$ neighbors gives $1$, so $\frac12 \Delta = n2^{-n}$.
2. The entropy depends only on $f^2$, and the two functions have the same squares.
:::

## Exercises

::: solution exr:lsi-two-values
1. $\mathbb{E}[Y \log Y] = pa \log a$ and $\mathbb{E}Y = pa$, so $\operatorname{Ent}(Y) = pa \log a - pa \log(pa) = pa \log \frac1p$.
2. The entropy $m \log \frac1p$ tends to $\infty$. The variance of $\sqrt Y$ is $pa - p^2a = m(1 - p) \le m$. So the entropy of a square sees rare large values, and the variance does not.
:::

::: solution exr:lsi-sum
The variances of independent variables add, so $\operatorname{Var} f(X) = \sum \operatorname{Var} u_i(X_i)$. If all coordinates except $X_i$ are fixed, the other terms are constants, and $\operatorname{Var}^{(i)} f(X) = \operatorname{Var} u_i(X_i)$.
:::

::: solution exr:lsi-normal-laws
The logarithm of the density of $\nu$ with respect to $\mu$ is $(a - b)x - \frac12(a^2 - b^2)$. Its mean for $N(a, 1)$ is $(a - b)a - \frac12(a^2 - b^2) = \frac12(a - b)^2$. The pair $(g_1 + a, g_1 + b)$ is a coupling with the cost $\lvert a - b \rvert$. No coupling is cheaper, because $\mathbb{E}\lvert X - Y \rvert \ge \lvert \mathbb{E}X - \mathbb{E}Y \rvert$. The same two arguments give $W_2(\nu, \mu)^2 = (a - b)^2 = 2D(\nu \Vert \mu)$, so there is equality in @eq:lsi-otto-villani.
:::

::: solution exr:lsi-quadratic
Since $\operatorname{Var} g = 1$, $\operatorname{Var} g^2 = 2$ and $\mathbb{E}g^3 = 0$, the variance is $\alpha^2 + 2\beta^2$. The right side is $\mathbb{E}(\alpha + 2\beta g)^2 = \alpha^2 + 4\beta^2$. They are equal only for $\beta = 0$.
:::

::: solution exr:lsi-two-points
1. The left side depends only on $\lvert a \rvert$ and $\lvert b \rvert$, and $\lvert \lvert a \rvert - \lvert b \rvert \rvert \le \lvert a - b \rvert$. Both sides are symmetric in $a$ and $b$, and continuous, so $b = 0$ follows from $b > 0$.
2. Let $q = \frac12(a^2 + b^2)$. Then $\operatorname{Ent} = \frac12(a^2 \log a^2 + b^2 \log b^2) - q \log q$, and $\frac{dq}{da} = a$. So the derivative of the entropy is $a \log a^2 + a - a \log q - a = a \log u$ with $u = a^2/q$. Therefore $h'(a) = a - b - a \log u$, and with $\frac{du}{da} = \frac{2a}q - \frac{a^3}{q^2} = \frac ua(2 - u)$
$$ h''(a) = 1 - \log u - (2 - u) = u - 1 - \log u \ge 0 . $$
For $a = b$ we have $u = 1$ and $h = h' = 0$. So $h$ is convex on $[b, \infty)$ and $h \ge 0$.
3. For $a > b > 0$ we have $u > 1$ and $h'' > 0$, so $h(a) > 0$. For $a > b = 0$ the two sides are $\frac12a^2 \log 2$ and $\frac12a^2$. In general, equality needs $\lvert a \rvert = \lvert b \rvert$ and $\lvert a - b \rvert = 0$.
:::

::: solution exr:lsi-poincare-from-log
The gradient and the variance do not change if we subtract a constant, so let $\mathbb{E}f(Y) = 0$. For small $x$ we have $(1 + x)^2 \log (1 + x)^2 = 2x + 3x^2 + O(\lvert x \rvert^3)$. With $x = sf(Y)$ and $f$ bounded, the mean of this is $3s^2 \, \mathbb{E}f(Y)^2 + O(s^3)$. The mean of $(1 + sf(Y))^2$ is $1 + s^2 \, \mathbb{E}f(Y)^2$, and $y \log y = (y - 1) + O((y - 1)^2)$ near $y = 1$. So
$$ \operatorname{Ent}\big( (1 + sf(Y))^2 \big) = 2s^2 \, \mathbb{E}f(Y)^2 + O(s^3) \le 2v s^2 \, \mathbb{E}\lvert \nabla f(Y) \rvert^2 . $$
Divide by $2s^2$ and let $s \to 0$.
:::

::: solution exr:lsi-variational
Let $\ell = \log \int e^f d\mu$ and $T = f - \ell$. Then $T$ is bounded and $\int e^T d\mu = 1$. If $D(\nu \Vert \mu) = \infty$, the expression is $-\infty$. Otherwise $\nu$ has a density $h$, and @thm:lsi-entropy-dual gives $\int f \, d\nu - \ell = \int hT \, d\mu \le \operatorname{Ent}_\mu(h) = D(\nu \Vert \mu)$. For $h = e^T$ we have $D(\nu \Vert \mu) = \int T \, d\nu = \int f \, d\nu - \ell$, so there is equality.
:::

::: solution exr:lsi-different-values
1. Let $N_i$ be the number of different values without $X_i$. Then $N - N_i$ is $1$ if the value $X_i$ occurs only once, and $0$ otherwise. So $\sum (N - N_i)^2$ is the number of values that occur once. Use @eq:lsi-leave-out.
2. A value is missing with probability $(1 - \frac1m)^n$, so $\mathbb{E}N = m - m(1 - \frac1m)^n$. The bound is $n(1 - \frac1m)^{n-1}$, because each $X_i$ is the only one with its value with probability $(1 - \frac1m)^{n-1}$. For $m = n = 100$ these are $63.4$ and $37.0$.
:::

::: solution exr:lsi-covariance
1. Let $A = \Sigma^{1/2}$ and $h(x) = f(Ax)$. Then $\nabla h(x) = A^{\mathsf T} \nabla f(Ax)$ and $\lvert \nabla h(x) \rvert^2 = \langle AA^{\mathsf T} \nabla f(Ax), \nabla f(Ax) \rangle$. Use @thm:lsi-gauss for $h$.
2. The function $h$ has the Lipschitz constant $L \lVert A \rVert$, and $\lVert A \rVert^2 = \lVert \Sigma \rVert$. By @thm:lsi-herbst the probability of $f(Y) - \mathbb{E}f(Y) \ge t$ is at most $\exp\big( -\frac{t^2}{2L^2 \lVert \Sigma \rVert} \big)$.
:::

::: solution exr:lsi-lean-sign
The integral for the law of a sign is half the sum of two values. Then the claim is an identity for two real numbers.

```lean
open MeasureTheory

example (f : ℝ → ℝ) (hf : Measurable f) :
    ProbabilityTheory.variance f
        ((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = (f 1 - f (-1)) ^ 2 / 4 := by
  have h : ∀ (u : ℝ → ℝ) (a : ℝ), Integrable u ((1 / 2 : ENNReal) • Measure.dirac a) :=
    fun u a => (integrable_dirac (by simp)).smul_measure (by simp)
  have key : ∀ u : ℝ → ℝ, ∫ x, u x
        ∂((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = (u 1 + u (-1)) / 2 := by
    intro u
    rw [integral_add_measure (h u 1) (h u (-1)), integral_smul_measure,
      integral_smul_measure, integral_dirac, integral_dirac]
    simp
    ring
  rw [ProbabilityTheory.variance_eq_integral hf.aemeasurable, key, key]
  ring
```
:::

::: solution exr:lsi-best-constant
1. For the indicator the quotient is $\frac14 \log 4 = 0.347$. For the three values of $s$ it is $0.389$, $0.496$ and $0.49996$.
2. The best one of $200{,}000$ random functions had the quotient $0.4998$. Its four values were $1$, $0.968$, $0.942$ and $0.911$. The large values are at functions that are nearly constant.
3. By @thm:lsi-cube the quotient is at most $\frac12$. For $1 + sf$ with $\mathbb{E}f = 0$ the solution of @exr:lsi-poincare-from-log gives $\operatorname{Ent} = 2s^2 \operatorname{Var} f + O(s^3)$. For $f = x_1 + x_2$ we have $\operatorname{Var} f = 2$ and $\Delta = 8s^2$, so the quotient tends to $\frac12$. The supremum is $\frac12$. It is not a maximum, because in @lem:lsi-two-points there is equality only for equal values.
:::

::: solution exr:lsi-subadditivity
1. Let $N_i$ be the number of elements of $S_i$ and $N = N_1 \cdots N_n$. The density of $p$ for the uniform law is $Y = Np$, with mean $1$, and $\operatorname{Ent}(Y) = \sum_x p(x) \log (Np(x)) = \log N - H(X)$. The mean of $Y$ over the coordinate $i$ is the density of $X^{(-i)}$ for the uniform law on the other factors. So
$$ \mathbb{E} \operatorname{Ent}^{(i)}(Y) = \big( \log N - H(X) \big) - \big( \log \tfrac N{N_i} - H(X^{(-i)}) \big) = \log N_i - \big( H(X) - H(X^{(-i)}) \big) . $$
Sum over $i$. The theorem gives $\log N - H(X) \le \log N - \sum_i (H(X) - H(X^{(-i)}))$.
2. For $n = 2$ this is $2H(X) - H(X_2) - H(X_1) \le H(X)$. For larger $n$ treat $(X_1, \ldots, X_{n-1})$ as one coordinate and use induction.
:::

::: solution exr:lsi-transport-product
Let $D(\nu \Vert \mu) < \infty$. As in the proof of @thm:lsi-marton let $\nu_k$ be the law of $x_k$ under $\nu$ for given $x_1, \ldots, x_{k-1}$, and $D_k = D(\nu_k \Vert \mu_k)$. The couplings of two laws on finite sets form a compact set, so there is one with the least cost. Build $(X, Y)$ step by step: for a given past, $(X_k, Y_k)$ has the law of a coupling of $\nu_k$ and $\mu_k$ with the least cost. Then $X$ has the law $\nu$ and $Y$ has the law $\mu$, and $\mathbb{E}d_k(X_k, Y_k) \le \mathbb{E}\sqrt{2vD_k}$. By the Cauchy-Schwarz inequality
$$ \mathbb{E} \sum_{k=1}^n d_k(X_k, Y_k) \le \sum_{k=1}^n \big( 2v \, \mathbb{E}D_k \big)^{1/2} \le \Big( 2nv \sum_{k=1}^n \mathbb{E}D_k \Big)^{1/2} = \big( 2nv \, D(\nu \Vert \mu) \big)^{1/2} . $$
:::

::: solution exr:lsi-convex-potential
1. For $s \ge 0$ Taylor's formula gives $V(y + s) \ge V(y) + \sqrt\kappa \, bs + \frac\kappa2 s^2$. With $r = \sqrt\kappa \, s$
$$ 1 - F(y) \le \frac{p(y)}{\sqrt\kappa} \int_0^\infty e^{-br - r^2/2} \, dr = \frac{p(y)}{\sqrt\kappa} \cdot \frac{1 - \Phi(b)}{\varphi(b)} . $$
In the same way $V(y - s) \ge V(y) - \sqrt\kappa \, bs + \frac\kappa2 s^2$ gives the second bound.
2. The integral above shows that $\frac{1 - \Phi(b)}{\varphi(b)}$ decreases in $b$, and by symmetry $\Phi/\varphi$ increases. Let $y = T(x)$, so $F(y) = \Phi(x)$ and $T'(x) = \varphi(x)/p(y)$. If $b \ge x$, the first bound gives $1 - \Phi(x) \le \frac{p(y)}{\sqrt\kappa} \cdot \frac{1 - \Phi(x)}{\varphi(x)}$, so $\varphi(x) \le p(y)/\sqrt\kappa$. If $b \le x$, the second bound gives the same.
3. Use @thm:lsi-gauss for $f \circ T$ on the line. Its derivative at $g_1$ has the square $f'(T(g_1))^2 \, T'(g_1)^2 \le \frac1\kappa f'(T(g_1))^2$.
:::

::: solution exr:lsi-exponential-law
We have $\int e^{ax} d\mu = \frac1{1 - a}$ and $\int ax \, e^{ax} d\mu = \frac a{(1 - a)^2}$. So $\operatorname{Ent}_\mu(f^2) = \frac{1}{1 - a} \big( \frac a{1 - a} + \log(1 - a) \big)$ and $\int f'^2 d\mu = \frac{a^2}{4(1 - a)}$. The quotient $\frac4{a^2} \big( \frac a{1 - a} + \log(1 - a) \big)$ tends to $\infty$ for $a \to 1$.
:::

::: solution exr:lsi-hypercontractive
1. Since $\lvert P_s f \rvert \le P_s \lvert f \rvert$, we can take $f \ge 0$, and $f + \delta$ with $\delta \to 0$ shows that $f > 0$ is enough. Then $P_sf > 0$. The function $P_sf$ is linear in $f$, so it is enough to check the equation for products $f(x) = \prod_{i \in I} x_i$, which span all functions. For them $P_s f = e^{-s \lvert I \rvert} f$, and the right side is $-\lvert I \rvert P_s f$.
2. Let $a > b$. Then $a^{q/2} - b^{q/2} = \frac q2 \int_b^a t^{q/2 - 1} dt$. By the Cauchy-Schwarz inequality its square is at most $\frac{q^2}4 (a - b) \int_b^a t^{q-2} dt$, which is the right side.
3. Let $\psi = \mathbb{E}u^q$, a function of $s$. Then $\psi' = q' \, \mathbb{E}[u^q \log u] + q \, \mathbb{E}[u^{q-1} \frac{du}{ds}]$. Since $\log \lVert u \rVert_q = \frac1q \log \psi$, its derivative times $q^2 \psi$ is $q\psi' - q' \psi \log \psi$, and this is the formula. A flip of the sign $i$ does not change the law of $\varepsilon$. So with $u = u(\varepsilon)$ and $u_i = u(\varepsilon^{(i)})$
$$ \mathbb{E}\Big[ u^{q-1} \frac{du}{ds} \Big] = -\frac14 \Theta , \qquad \Theta = \sum_{i=1}^n \mathbb{E}\big[ (u^{q-1} - u_i^{q-1})(u - u_i) \big] . $$
By @thm:lsi-cube for $u^{q/2}$ and part 2, $\operatorname{Ent}(u^q) \le \frac{q^2}{8(q - 1)} \Theta$. Since $q' = 2(q - 1)$, the sum is at most $\frac{q^2}4 \Theta - \frac{q^2}4 \Theta = 0$. So $\lVert P_sf \rVert_{q(s)}$ does not increase, and at $s = 0$ it is $\lVert f \rVert_p$.
:::

::: solution exr:lsi-gaussian-matrix
Write $r_{ij} = g_{ij}$ for $i < j$ and $r_{ii} = \sqrt2 \, g_{ii}$, with a standard Gaussian vector $g$ with $\frac12n(n + 1)$ coordinates. For two vectors $g$ and $g'$ the matrices satisfy
$$ \sum_{i,j} (r_{ij} - r_{ij}')^2 = 2 \sum_{i < j} (g_{ij} - g_{ij}')^2 + 2 \sum_i (g_{ii} - g_{ii}')^2 = 2 \lvert g - g' \rvert^2 . $$
For a unit eigenvector $v$ for $\lambda_1(R)$ we have $\lambda_1(R) - \lambda_1(R') \le v^{\mathsf T}(R - R')v$. This is at most the root of the sum above, by the Cauchy-Schwarz inequality. So $\lambda_1$ is a $\sqrt2$-Lipschitz function of $g$. Use @thm:lsi-poincare and @thm:lsi-herbst.
:::

::: solution exr:lsi-superconcentration
1. A flip of the sign moves $S_1$ by $2m^{-1/2}$, and a maximum moves at most as much. So $\lvert D \rvert \le m^{-1/2}$. If $S_1 < \max_{k \ge 2} S_k - 2m^{-1/2}$, then $S_1$ is below the maximum before and after the flip, and $D = 0$.
2. Let $p = \mathbb{P}(D \ne 0) > 0$. Then $\lVert D \rVert_2^2 \le p/m$. By the Cauchy-Schwarz inequality $\lVert D \rVert_1 \le \sqrt p \, \lVert D \rVert_2$, so the logarithm is at least $\frac12 \log \frac1p$. The term is at most $\frac pm / (1 + \frac12 \log \frac1p)$, which increases with $p$. By symmetry the same holds for all $nm$ signs.
3. By the central limit theorem $(S_1, \ldots, S_n)$ converges in law to $g$. The law of $g_1 - \max_{k \ge 2} g_k$ has no point masses, so $p_m \to \mathbb{P}(g_1 \ge \max_{k \ge 2} g_k) = \frac1n$. Also $M$ converges in law to $\max_k g_k$, and $\mathbb{E}M^4 \le \sum_k \mathbb{E}S_k^4 \le 3n$. So $\mathbb{E}M$ and $\mathbb{E}M^2$ converge too (@prop:wconv-ui-means). The limit is $\operatorname{Var} \max_k g_k \le C / (1 + \frac12 \log n) \le \frac{2C}{\log n}$.
:::
