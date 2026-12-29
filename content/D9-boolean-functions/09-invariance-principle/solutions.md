---
title: Solutions
---

## Check yourself

::: answer chk:gsip-space

1. For $f(z) = z_1$, $U_\rho f(z) = \mathbb{E}[\rho z_1 + s W_1] = \rho z_1$. For $f(z) = \lvert z \rvert^2$, each coordinate gives $\mathbb{E}[(\rho z_i + s W_i)^2] = \rho^2 z_i^2 + s^2$. So $U_\rho f(z) = \rho^2 \lvert z \rvert^2 + n (1 - \rho^2)$.
2. For $\rho = \pm 1$ we have $s = 0$ and $U_\rho f(z) = f(\pm z)$. This is not defined at every $z$ for a class in $L^1(\gamma_n)$, and it is not smooth for $f = \mathbf{1}\{z_1 \le 0\}$. The proof also needs $s > 0$ for the density of $\rho z + s W$.
3. $\mathbb{E}[(G - G')^2] = 1 - 2 \rho + 1 = 2 - 2 \rho$.
:::

::: answer chk:gsip-hermite

1. $z_1 z_2 = h_1(z_1) h_1(z_2) = h_{(1, 1)}$. Since $z^2 = 1 + \sqrt{2} \, h_2(z)$, $z_1^2 z_2 = \sqrt{2} \, h_{(2, 1)} + h_{(0, 1)}$.
2. $U_\rho (z^2) = U_\rho (h_0 + \sqrt{2} \, h_2) = 1 + \rho^2 (z^2 - 1) = \rho^2 z^2 + 1 - \rho^2$. This is the case $n = 1$ of the second answer in @chk:gsip-space.
3. The coefficients are $c_{\{1, 2\}} = c_{\{3\}} = 1$. By @eq:gsip-multilinear both stabilities are $\rho^2 + \rho$.
:::

::: answer chk:gsip-hypercontractive

1. Step 1 uses $q > 1$ for a finite $q' = q/(q - 1)$, for a continuous $g = \operatorname{sgn}(h) \lvert h \rvert^{q - 1}$, and for $s = 1/(q - 1) > 0$. It uses $p > 1$ for $r = p - 1 > 0$. Part 2 of @thm:hypc-main needs $r, s > 0$.
2. Here $U_\rho h_1 = \rho z$. So $\lVert U_\rho h_1 \rVert_4 = \rho \, \mathbb{E}[Z^4]^{1/4} = 3^{-1/2} \, 3^{1/4} = 3^{-1/4} = 0.760$, and $\lVert h_1 \rVert_2 = 1$.
3. Step 2 applies Step 1 only to the bounded continuous $f_k$. For $U_\rho f$ it uses only that $U_\rho f$ is measurable and the limit almost everywhere of a subsequence of $U_\rho f_k$, and Fatou's lemma needs no more.
:::

::: answer chk:gsip-sums

1. $\beta = \frac{27}{125} + \frac{64}{125} = \frac{91}{125} = 0.728$, and $1.99 \cdot 0.728^{1/4} = 1.84$. A bound above $1$ on a difference of probabilities says nothing.
2. The terms of order $1$ and $2$ cancel only if $\mathbb{E}[X_t] = \mathbb{E}[Y_t]$ and $\mathbb{E}[X_t^2] = \mathbb{E}[Y_t^2]$. Otherwise $a_t \mathbb{E}[\psi'(A_t)] (\mathbb{E} X_t - \mathbb{E} Y_t)$ and the similar term of order $2$ remain, and they are of the order $\lvert a_t \rvert$ and $a_t^2$, not $\lvert a_t \rvert^3$.
3. At $\eta = (3b/a)^{1/4}$ with $a = 1/\sqrt{2 \pi}$ and $b = 60 K \beta$. With $K = 0.43263$ and $\beta = 10^{-4}$ this is $(180 K \beta \sqrt{2 \pi})^{1/4} = 0.374$.
:::

::: answer chk:gsip-invariance

1. Here $k = 1$, each $\operatorname{Inf}_t[F] = \frac{1}{4}$ and $\sum_t \operatorname{Inf}_t[F]^2 = \frac{1}{4}$. With $M = 24$ the right side is $2 \cdot 9 \cdot \frac{1}{4} = 4.5$. The true difference is $3 - 2.5 = 0.5$, since $\mathbb{E}[(x_1 + \dots + x_4)^4] = 4 + 3 \cdot 4 \cdot 3 = 40$.
2. The terms of order $2$ no longer cancel: $\mathbb{E}[\psi''(a) b^2] (\mathbb{E}[X_t^2] - \mathbb{E}[Y_t^2])/2$ remains. Also part 1 of @lem:gsip-bonami fails, so the influences of $F(X)$ change.
3. The polynomial $x_t B(x)$ is the part of $F$ whose sets contain $t$. Its terms are $c_S x^S$ with $\lvert S \rvert \le k$, and the factor $x_t$ counts in the degree. The step needs the fourth moment of $b X_t$, the value of this polynomial, and not of $b$.
:::

::: answer chk:gsip-tests

1. $\psi_\eta(s) = s + \eta \, \mathbb{E}[Z] = s$, so $\psi_\eta''' = 0$, with the Lipschitz constant $0$. The general bound $c_4 L/\eta^3$ is far from it here.
2. $r(\frac{1}{2}) = 1 - \frac{35}{16} + \frac{84}{32} - \frac{70}{64} + \frac{20}{128} = \frac{128 - 280 + 336 - 140 + 20}{128} = \frac{1}{2}$.
3. Here $\sum_i a_i^4 = 1/n$, and $2.88 \, n^{-1/5} < 0.1$ holds for $n > 28.8^5$, that is, for $n \ge 19\,813\,557$. With the sharper constant $2.8702$ of the proof, $n > 1.948 \cdot 10^7$ is enough.
:::

::: answer chk:gsip-bounded

1. $\zeta_\eta''(a) = 2 \Phi((a - b)/\eta) + 2 \Phi(0)$, which is close to $2 \Phi(0) = 1$. It is the mean of the two values $0$ and $2$ of $\zeta''$ near $a$.
2. For $\lvert \rho \rvert \le 1$ the numbers $(1 + \rho a b)/4$ of @def:nstb-correlated are probabilities, so $T_\rho f(x)$ is a mean of values of $f$. For $\rho = \frac{3}{2}$ no such pair exists, and $T_\rho x_1 = \frac{3}{2} x_1$ leaves $[-1, 1]$.
3. $\ln(10^{12})/\ln 81 = 27.631/4.394 = 6.29$, so $k = 6$ and $3^6 = 729$. This is below $\varepsilon^{-1/4} = 1000$, as Step 5 says.
:::

## Exercises

::: solution exr:gsip-exp-noise
By @prop:mgf-normal, $U_\rho f(z) = e^{\rho a z} \, \mathbb{E}[e^{a s W}] = e^{\rho a z + (1 - \rho^2) a^2/2}$. By @eq:gsip-generating with $t = a$, $e^{a z} = e^{a^2/2} \sum_j a^j H_j(z)/j! = e^{a^2/2} \sum_j a^j h_j(z)/\sqrt{j!}$. The squares of the coefficients have the finite sum $e^{a^2} e^{a^2}$, so the series converges in $L^2(\gamma_1)$. It converges to $e^{a z}$ at each point, so this is also its limit in $L^2(\gamma_1)$, and the series is the Hermite expansion. By @prop:gsip-eigen, $U_\rho f = e^{a^2/2} \sum_j (\rho a)^j H_j/j!$, and @eq:gsip-generating with $t = \rho a$ gives $e^{a^2/2} e^{\rho a z - \rho^2 a^2/2}$, the same function.
:::

::: solution exr:gsip-halfspace-stab
Let $(G, G')$ be $\rho$-correlated, and put $V = \langle a, G \rangle$ and $V' = \langle a, G' \rangle$. The pair $(V, V')$ is a linear image of the Gaussian vector $(G, G')$, so it is Gaussian by @prop:lind-gaussian-linear, with mean $0$. Its variances are $\sum_i a_i^2 = 1$, and its covariance is $\sum_{i, j} a_i a_j \mathbb{E}[G_i G'_j] = \rho \sum_i a_i^2 = \rho$. So $(V, V')$ is a standard bivariate normal pair with the correlation $\rho$. Then $\operatorname{Stab}_\rho[f] = \Pr[V \le 0, \ V' \le 0] = \frac{1}{4} + \frac{1}{2 \pi} \arcsin \rho$ by @lem:nstb-sheppard. For $\rho = 0$ this is $(\frac{1}{2})^2$, as it must be.
:::

::: solution exr:gsip-h2h3
The product $h_2 h_3 = (z^2 - 1)(z^3 - 3z)/\sqrt{12}$ is odd and has finite moments, so its mean is $0$. Next, $\mathbb{E}[h_2^2] = \frac{1}{2} \mathbb{E}[Z^4 - 2 Z^2 + 1] = \frac{1}{2}(3 - 2 + 1) = 1$ and $\mathbb{E}[h_3^2] = \frac{1}{6} \mathbb{E}[Z^6 - 6 Z^4 + 9 Z^2] = \frac{1}{6}(15 - 18 + 9) = 1$.
:::

::: solution exr:gsip-cube-power
From $H_3 = z^3 - 3z$, $z^3 = H_3 + 3 H_1 = \sqrt{6} \, h_3 + 3 h_1$. From $H_4 = z^4 - 6 z^2 + 3$ and $z^2 = H_2 + 1$, $z^4 = H_4 + 6 H_2 + 3 = 2 \sqrt{6} \, h_4 + 6 \sqrt{2} \, h_2 + 3 h_0$. As a check, $24 + 72 + 9 = 105 = \mathbb{E}[Z^8]$. By @prop:gsip-eigen, $U_\rho (z^3) = \rho^3 (z^3 - 3z) + 3 \rho z$. Directly, $\mathbb{E}[(\rho z + s W)^3] = \rho^3 z^3 + 3 \rho z s^2$, which is the same.
:::

::: solution exr:gsip-derivative
The derivative of the term of index $m$ in @eq:gsip-hermite-formula is $\frac{j!}{m! \, (j - 2m - 1)!} (-\frac{1}{2})^m z^{j - 1 - 2m}$ when $j - 2m \ge 1$, and $0$ when $j = 2m$. This is $j$ times the term of index $m$ of $H_{j-1}$, and $H_{j-1}$ has exactly the indices $m \le (j - 1)/2$. So $H_j' = j H_{j-1}$, and $h_j' = j H_{j-1}/\sqrt{j!} = \sqrt{j} \, h_{j-1}$. For $j = 3$: $h_3' = (3 z^2 - 3)/\sqrt{6} = \sqrt{3} \, (z^2 - 1)/\sqrt{2} = \sqrt{3} \, h_2$.
:::

::: solution exr:gsip-step-coefficients
First $\hat{f}(0) = \Pr[Z \le \theta] = \Phi(\theta)$. For $j \ge 1$, @eq:gsip-rodrigues gives $H_j \Phi' = -(H_{j-1} \Phi')'$. A polynomial times $\Phi'$ tends to $0$ at $-\infty$, so
$$ \hat{f}(j) = \frac{1}{\sqrt{j!}} \int_{-\infty}^\theta H_j \Phi' \, dz = - \frac{H_{j-1}(\theta) \, \Phi'(\theta)}{\sqrt{j!}} = - \frac{\Phi'(\theta) \, h_{j-1}(\theta)}{\sqrt{j}} . $$
For $j = 1$ this is $\mathbb{E}[Z \mathbf{1}\{Z \le \theta\}] = -\Phi'(\theta)$, which a direct integration confirms.
:::

::: solution exr:gsip-majority-weights
Almost everywhere $\operatorname{sgn} = 1 - 2 \cdot \mathbf{1}\{z \le 0\}$. So $\widehat{\operatorname{sgn}}(0) = 1 - 2 \Phi(0) = 0$ and $\widehat{\operatorname{sgn}}(j) = 2 \Phi'(0) h_{j-1}(0)/\sqrt{j} = 2 \Phi'(0) H_{j-1}(0)/\sqrt{j!}$ for $j \ge 1$. For even $j$, $H_{j-1}$ is odd and the coefficient is $0$. For $j = 2m + 1$ the term $j - 1 - 2m = 0$ of @eq:gsip-hermite-formula gives $H_{2m}(0) = (-1)^m (2m)!/(m! \, 2^m) = (-1)^m (2m - 1)!!$. With $4 \Phi'(0)^2 = 2/\pi$ and $(2m)! = 2^m m! \, (2m - 1)!!$,
$$ \widehat{\operatorname{sgn}}(2m + 1)^2 = \frac{2}{\pi} \, \frac{((2m - 1)!!)^2}{(2m + 1)!} = \frac{2}{\pi} \, \frac{(2m - 1)!!}{(2m + 1) \, 2^m m!} . $$
The same computation turns $c_{2m+1} = \frac{2}{\pi} \binom{2m}{m}/((2m + 1) 4^m)$ of @eq:nstb-arcsin into $\frac{2}{\pi} (2m - 1)!!/((2m + 1) 2^m m!)$. So the squares are the $c_j$. By part 3 of @prop:gsip-eigen, $\operatorname{Stab}_\rho[\operatorname{sgn}] = \sum_j \rho^j c_j$, which is $\frac{2}{\pi} \arcsin \rho$ by @eq:nstb-arcsin for $\lvert \rho \rvert < 1$. For $\rho = \pm 1$ both sides are $\pm 1$, by Parseval's identity, since only odd $j$ occur.
:::

::: solution exr:gsip-completeness
Every polynomial lies in $L^2(\mu)$, since $v^{2m} \le C_m e^{c \lvert v \rvert}$. Put $\varphi(t) = \int f(v) e^{i t v} \, d\mu(v)$.

1. Let $\lvert t \rvert < c/2$. The partial sums of $e^{i t v} = \sum_m (i t v)^m/m!$ are bounded by $e^{c \lvert v \rvert/2}$, and $\int \lvert f \rvert e^{c \lvert v \rvert/2} \, d\mu \le \lVert f \rVert_2 \, (\int e^{c \lvert v \rvert} \, d\mu)^{1/2}$ by Cauchy and Schwarz. By dominated convergence, $\varphi(t) = \sum_m \frac{(i t)^m}{m!} \int f v^m \, d\mu = 0$.
2. Let $t_0 \in \mathbb{R}$. The same domination, with the factor $e^{i t_0 v}$ of modulus $1$, gives $\varphi(t_0 + u) = \sum_m b_m u^m$ for $\lvert u \rvert < c/2$, with $b_m = \frac{i^m}{m!} \int f v^m e^{i t_0 v} \, d\mu$. If $\varphi = 0$ near $t_0$, this power series vanishes near $u = 0$, so all $b_m = 0$ and $\varphi = 0$ on $(t_0 - c/2, t_0 + c/2)$.
3. Let $T$ be the supremum of the $T'$ with $\varphi = 0$ on $(-T', T')$. By step 1, $T \ge c/2$. If $T < \infty$, step 2 at $t_0 = \pm (T - c/8)$ gives $\varphi = 0$ on $(-T - 3c/8, T + 3c/8)$, which contradicts the choice of $T$. So $\varphi = 0$ on $\mathbb{R}$.
4. Now finish as in the proof of @thm:gsip-hermite-basis. The finite measures $A \mapsto \int_A f^\pm \, d\mu$ have the same mass and the same characteristic function, so they are equal by @prop:chf-vector-uniqueness, and $f^+ = f^- = 0$ almost everywhere.

The standard normal law has $\mathbb{E}[e^{c \lvert Z \rvert}] < \infty$ for all $c$, so this gives the completeness in @thm:gsip-hermite-basis again for $n = 1$.
:::

::: solution exr:gsip-lean-h2
On paper: $\mathbb{E}[Z^2] = 1$ and $\mathbb{E}[1] = 1$, so $\mathbb{E}[(Z^2 - 1)/\sqrt{2}] = 0$ by linearity. In Lean, the second moment `hsq` comes from `variance_id_gaussianReal`, since the mean is $0$. Mathlib gives an integral the value $0$ if the function is not integrable. So `hsq` also shows that $x^2$ is integrable. Then split the integral by linearity. Lean with Mathlib accepts this proof.

```lean
theorem hermite_two_orth_zero :
    ∫ x, (x ^ 2 - 1) / Real.sqrt 2 ∂(gaussianReal 0 1) = 0 := by
  have hsq : ∫ x, x ^ 2 ∂(gaussianReal 0 1) = 1 := by
    have hv := variance_id_gaussianReal (μ := 0) (v := 1)
    rw [variance_eq_integral measurable_id.aemeasurable] at hv
    simpa [integral_id_gaussianReal] using hv
  have hint : Integrable (fun x : ℝ => x ^ 2) (gaussianReal 0 1) := by
    by_contra h
    rw [integral_undef h] at hsq
    exact zero_ne_one hsq
  rw [integral_div, integral_sub hint (integrable_const 1), hsq]
  simp
```
:::

::: solution exr:gsip-sharp
By @prop:mgf-normal, $\lVert f \rVert_p^p = \mathbb{E}[e^{p a Z}] = e^{p^2 a^2/2}$, so $\lVert f \rVert_p = e^{p a^2/2}$. By @exr:gsip-exp-noise, $U_\rho f = e^{(1 - \rho^2) a^2/2} \, e^{\rho a z}$, so $\lVert U_\rho f \rVert_q = e^{(1 - \rho^2) a^2/2} \, e^{q \rho^2 a^2/2}$. The logarithm of the quotient $\lVert U_\rho f \rVert_q/\lVert f \rVert_p$ is $\frac{a^2}{2} \big( (q - 1) \rho^2 - (p - 1) \big)$. It is positive for $a \ne 0$ exactly when $\rho^2 > (p - 1)/(q - 1)$.
:::

::: solution exr:gsip-sum-influences
Each $\operatorname{Inf}_t[F] = \frac{1}{n}$, so $\sum_t \operatorname{Inf}_t[F]^2 = \frac{1}{n}$, and the right side is $\frac{M}{12} \cdot 9 \cdot \frac{1}{n} = \frac{3M}{4n}$. For $\psi(s) = s^4$, $M = 24$ gives $\frac{18}{n}$. On the cube $\mathbb{E}[(x_1 + \dots + x_n)^4] = n + 3n(n - 1)$, so $\mathbb{E}[F(x)^4] = 3 - \frac{2}{n}$. On the Gaussian side $F(G)$ is standard normal, with the fourth moment $3$. The true difference $\frac{2}{n}$ is $\frac{1}{9}$ of the bound.
:::

::: solution exr:gsip-fourth-nine
Let $Z = \pm 3$ with probability $\frac{1}{18}$ each, and $Z = 0$ with probability $\frac{8}{9}$. By symmetry the odd moments are $0$, $\mathbb{E}[Z^2] = 2 \cdot \frac{9}{18} = 1$ and $\mathbb{E}[Z^4] = 2 \cdot \frac{81}{18} = 9$. For $Z$ uniform on $[-\sqrt{3}, \sqrt{3}]$ the odd moments are $0$ by symmetry, $\mathbb{E}[Z^2] = \frac{1}{2\sqrt{3}} \cdot \frac{2 (\sqrt{3})^3}{3} = 1$ and $\mathbb{E}[Z^4] = \frac{1}{2\sqrt{3}} \cdot \frac{2 (\sqrt{3})^5}{5} = \frac{9}{5}$.
:::

::: solution exr:gsip-cyclic-moments
Let $w_e = x_i x_{i+1}$ for the edge $e = \{i, i + 1\}$. Then $n^2 f^4$ is the sum of $w_{e_1} w_{e_2} w_{e_3} w_{e_4}$ over ordered quadruples of edges. The product is $\prod_v x_v^{d_v}$, where $d_v$ counts the edges of the quadruple at $v$. Its mean is $0$ if some $d_v$ is odd, for signs and for Gaussian variables. If all $d_v$ are even, the edges that occur an odd number of times form a set in which each vertex has even degree. In a cycle the only such nonempty set is the whole cycle, with $n \ge 5 > 4$ edges. So each edge occurs an even number of times.

The quadruples left are $n$ with one edge four times and $\binom{n}{2} \cdot 6 = 3n(n - 1)$ with two edges twice each. For signs each has mean $1$, so $\mathbb{E}[f(x)^4] = (3n^2 - 2n)/n^2 = 3 - 2/n$. For Gaussian variables one edge four times gives $\mathbb{E}[g_u^4] \, \mathbb{E}[g_v^4] = 9$. Two neighbouring edges give $\mathbb{E}[g_v^4] = 3$ at the shared vertex, and there are $6n$ such quadruples. The other $3n(n - 1) - 6n$ give $1$. The sum is $9n + 18n + 3n(n - 1) - 6n = 3n^2 + 18n$, so $\mathbb{E}[f(g)^4] = 3 + 18/n$.

For $n = 4$ the $24$ orderings of the four distinct edges also count, each with mean $1$ on both sides. Then $\mathbb{E}[f(x)^4] = 64/16 = 4$ and $\mathbb{E}[f(g)^4] = 144/16 = 9$. As a check, $f = (x_1 + x_3)(x_2 + x_4)/2$ for $n = 4$.
:::

::: solution exr:gsip-two-bits
Here $k = 2$, $\operatorname{Inf}_1[F] = \operatorname{Inf}_2[F] = 1$, and the right side for $M = 24$ is $2 \cdot 81 \cdot 2 = 324$. The true difference is $\mathbb{E}[G_1^4] \mathbb{E}[G_2^4] - 1 = 8$. The bound holds, but it is far above $8$. Next, $\lvert x_1 x_2 \rvert = 1$, so $\Pr[\lvert F(x) \rvert \le \frac{1}{2}] = 0$. If $\lvert G_1 \rvert \le \frac{1}{2}$ and $\lvert G_2 \rvert \le 1$, then $\lvert G_1 G_2 \rvert \le \frac{1}{2}$. So the Gaussian probability is at least $0.3829 \cdot 0.6827 = 0.261$. The sum $\sum_t \operatorname{Inf}_t[F]^2 = 2$ stays large, and more unused variables do not change it.
:::

::: solution exr:gsip-third-moment
Use the rows $Z^{(t)}$ and the split $F = A + x_t B$ of the proof of @thm:gsip-invariance. Each row has independent coordinates with mean $0$ and variance $1$ and finitely many values of probability at least $\lambda$. So part 1 of @prop:hypc-biased gives $\mathbb{E}[(b X_t)^4] \le (9/\lambda)^k \operatorname{Inf}_t[F]^2$, and the same for $b Y_t$. All variables are bounded, so all means are finite. Apply @eq:gsip-taylor3 with $w = a$ and $d = b X_t$, and the same for $Y_t$. The terms of order $0$, $1$ and $2$ cancel, since $X_t$ and $Y_t$ have the same mean and variance. By Hölder's inequality $\mathbb{E} \lvert b X_t \rvert^3 \le \mathbb{E}[(b X_t)^4]^{3/4}$. So one step costs at most $\frac{M}{6} \cdot 2 \, (9/\lambda)^{3k/4} \operatorname{Inf}_t[F]^{3/2}$, and the sum over $t$ is the claim. If all influences are at most $\tau$, the sum is at most $\sqrt{\tau} \, k \operatorname{Var}$, of the order $\sqrt{\tau}$ and not $\tau$.
:::

::: solution exr:gsip-two-polynomials
Use the rows $Z^{(t)}$, and write $F_i = A_i + x_t B_i$, $a_i = A_i(V)$ and $b_i = B_i(V)$ as in the proof of @thm:gsip-invariance. Put $w = (a_1, a_2)$ and $d = X_t (b_1, b_2)$. The function $\phi(u) = \Psi(w + u d)$ has $\phi'''' = \sum_{\lvert \beta \rvert = 4} \frac{4!}{\beta!} \partial^\beta \Psi \, d^\beta$, so $\lvert \phi'''' \rvert \le M (\lvert d_1 \rvert + \lvert d_2 \rvert)^4$. Taylor's formula for $\phi$ on $[0, 1]$ bounds the remainder by $\frac{M}{24} (\lvert d_1 \rvert + \lvert d_2 \rvert)^4$. The terms of order $j \le 3$ are sums of $\partial^\beta \Psi(w) \, b^\beta X_t^j/\beta!$, and their means factor and cancel as in the theorem. The means are finite since $\lvert \partial^\beta \Psi(w) \rvert \le C (1 + \lvert w \rvert^{4 - \lvert \beta \rvert})$. By convexity $(u + v)^4 \le 8 (u^4 + v^4)$, and by @lem:gsip-bonami,
$$ \mathbb{E}\big[ (\lvert b_1 X_t \rvert + \lvert b_2 X_t \rvert)^4 \big] \le 8 \cdot 9^k \big( \operatorname{Inf}_t[F_1]^2 + \operatorname{Inf}_t[F_2]^2 \big) . $$
The same holds for $Y_t$. One step costs at most $\frac{M}{24} \cdot 16 \cdot 9^k (\operatorname{Inf}_t[F_1]^2 + \operatorname{Inf}_t[F_2]^2)$. Sum over $t$.
:::

::: solution exr:gsip-mean-abs
Here $\psi(s) = \lvert s \rvert$ has $L = 1$, $k = 1$ and $\delta = 9 \cdot n \cdot n^{-2} = 9/n$. The variable $F(G)$ is standard normal, with $\mathbb{E} \lvert F(G) \rvert = \sqrt{2/\pi}$. Part 1 gives $\lvert \mathbb{E} \lvert F(x) \rvert - \sqrt{2/\pi} \rvert \le 1.49 \, (9/n)^{1/4}$, which is $0.816$ for $n = 100$. The formula gives $\mathbb{E} \lvert F(x) \rvert = 100 \binom{99}{49} 2^{-99}/10 = 0.795892$, against $\sqrt{2/\pi} = 0.797885$. The true difference is $0.00199$, about $400$ times smaller than the bound.
:::

::: solution exr:gsip-cyclic-cdf
The program `CDFGap` in examples/D9/invariance does it. On the cube the distribution function is a step function with the jumps $\binom{n}{m}/2^{n-1}$ at the values $(n - 2m)/\sqrt{n}$, $m$ even. On the Gaussian side it inverts the characteristic function $\prod_j (1 - 2 i \lambda_j t)^{-1/2}$, with the eigenvalues $\lambda_j = \cos(2 \pi j/n)/\sqrt{n}$, by the formula of Gil-Pelaez. The supremum is at an atom, from the left or from the right. Some values:

| $n$ | $5$ | $10$ | $20$ | $50$ | $100$ |
| --- | --- | --- | --- | --- | --- |
| gap | $0.4239$ | $0.2736$ | $0.1762$ | $0.1163$ | $0.0796$ |

For $5 \le n \le 100$ the gap times $\sqrt{n}$ lies between $0.75$ and $0.95$. A continuous function differs by at least $J/2$ from one side of a jump of size $J$. So the gap is at least half of the largest atom $\binom{n}{m}/2^{n-1}$. Near the middle this atom is about $2 \sqrt{2/(\pi n)}$, so half of it is about $\sqrt{2/(\pi n)} = 2 \Phi'(0)/\sqrt{n}$. For $n = 100$ half the atom at $0$ is $\binom{100}{50} 2^{-100} = 0.0796$, equal to the gap in four digits.
:::

::: solution exr:gsip-cdf-degree
By part 1 of @lem:gsip-bonami, $\operatorname{Var}(F(G)) = \operatorname{Var}(F(X)) = 1$. So some $c_S$ with $S \ne \emptyset$ is not $0$, and $\delta > 0$. Let $\eta > 0$ and $\psi(s) = r((s - u)/\eta)$ with the step $r$ of @cor:gsip-lipschitz, so that $\psi'''$ is Lipschitz with $M = 840/\eta^4$. By @thm:gsip-invariance,
$$ \begin{aligned} \Pr[F(X) \le u] &\le \mathbb{E}[\psi(F(X))] \le \mathbb{E}[\psi(F(G))] + \frac{70 \, \delta}{\eta^4} \\ &\le \Pr[F(G) \le u + \eta] + \frac{70 \, \delta}{\eta^4} . \end{aligned} $$
Let $m = u + \eta/2$ and $s = \lVert F(G) - m \rVert_2 = (1 + (\mathbb{E}[F(G)] - m)^2)^{1/2} \ge 1$. The polynomial $p = (F - m)/s$ has degree at most $k$ and $\mathbb{E}[p(G)^2] = 1$. By @eq:gsip-carbery-wright,
$$ \Pr[u < F(G) \le u + \eta] \le \Pr\big[ \lvert p(G) \rvert \le \eta/(2s) \big] \le C k \, (\eta/2)^{1/k} \le C k \, \eta^{1/k} . $$
The step $r((s - u + \eta)/\eta)$ gives in the same way $\Pr[F(X) \le u] \ge \Pr[F(G) \le u] - C k \, \eta^{1/k} - 70 \delta/\eta^4$. With $\eta = \delta^{k/(4k + 1)}$ both $\eta^{1/k}$ and $\delta/\eta^4$ are $\delta^{1/(4k + 1)}$.
:::

::: solution exr:gsip-carbery-wright-two
Let $E = \{ z : \lvert p(z) \rvert \le \varepsilon \}$, and write $\kappa = 1 + 2 \cdot 3^{1/4} = 3.6321$.

1. If $p$ is constant, then $E$ is empty or $\mathbb{R}$. If $a = 0 \ne b$, then $E$ is a closed interval. If $a > 0$, then $\{ p \le \varepsilon \}$ is a closed interval or empty, since $p$ is convex, and $\{ p \ge -\varepsilon \}$ is $\mathbb{R}$ or the union of at most two closed rays. Their intersection has at most two components. For $a < 0$ use $-p$.
2. Let $z_0, z_1, z_2 = c_0 - L/2, c_0, c_0 + L/2$ with $L > 0$, and let $\ell_i$ be the Lagrange polynomials of degree $2$ with $\ell_i(z_j) = 1$ for $i = j$ and $0$ otherwise. Then $p = \sum_i p(z_i) \ell_i$. With $u = \lvert z - c_0 \rvert$, $\lvert \ell_0 \rvert$ and $\lvert \ell_2 \rvert$ are at most $u (u + L/2)/(L^2/2)$, and $\lvert \ell_1 \rvert \le (u + L/2)^2/(L^2/4)$. The sum is at most $8 (u + L/2)^2/L^2 = 2 (1 + 2u/L)^2$.
3. Let $J$ be a component with length $L \le 1$ and centre $c_0$; for $L = 0$ its probability is $0$. By step 2 and $1 + 2u/L \le (1 + 2u)/L$, $1 = \mathbb{E}[p(Z)^2] \le 4 \varepsilon^2 L^{-4} \, \mathbb{E}[(1 + 2 \lvert Z - c_0 \rvert)^4]$. Minkowski's inequality (@thm:lsp-minkowski) and $\mathbb{E}[Z^4] = 3$ bound the $L^4$ norm by $\kappa + 2 \lvert c_0 \rvert$. So $L \le \sqrt{2 \varepsilon} \, (\kappa + 2 \lvert c_0 \rvert)$. On $J$, $\lvert z \rvert \ge \lvert c_0 \rvert - \frac{1}{2}$. So $\Pr[Z \in J] \le \sqrt{2 \varepsilon} \, g(\lvert c_0 \rvert)$, with $g(c) = (\kappa + 2c) \, \Phi'(\max(c - \frac{1}{2}, 0))$. The function $g$ increases for $c \le \frac{1}{2}$. For $c > \frac{1}{2}$, $g'(c) = 0$ means $(\kappa + 2c)(c - \frac{1}{2}) = 2$, so $c \approx 0.872$. The largest value of $g$ is about $2.0014$, and $\sqrt{2} \cdot 2.0014 = 2.8304$.
4. Let $J$ be a component of length more than $1$, at the distance $d$ from $0$. It contains an interval of length $1$ whose centre $c_0$ has $\lvert c_0 \rvert \le d + \frac{1}{2}$. Step 3 with $L = 1$ gives $1 \le 2 \varepsilon (\kappa + 1 + 2d)^2$. Also $\Pr[Z \in J] \le \Pr[\lvert Z \rvert \ge d] = 2 - 2 \Phi(d)$. So $\Pr[Z \in J] \le \sqrt{2 \varepsilon} \, (\kappa + 1 + 2d) (2 - 2 \Phi(d))$. The factor $(\kappa + 1 + 2d) (2 - 2 \Phi(d))$ decreases for $d \ge 0$. Indeed $1 - \Phi(d) = \int_0^\infty \Phi'(d + v) \, dv \le \sqrt{\pi/2} \, \Phi'(d)$, since $\Phi'(d + v) \le \Phi'(d) \, e^{-v^2/2}$. So its derivative $4 (1 - \Phi(d)) - 2 (\kappa + 1 + 2d) \Phi'(d)$ is at most $(5.02 - 9.26) \, \Phi'(d) < 0$. Its largest value is $\kappa + 1 = 4.6321$, at $d = 0$, and $\sqrt{2} \cdot 4.6321 = 6.5508$.

There are at most two components, so $\Pr[\lvert p(Z) \rvert \le \varepsilon] \le 2 \cdot 6.56 \sqrt{\varepsilon} \le 14 \sqrt{\varepsilon}$.
:::
