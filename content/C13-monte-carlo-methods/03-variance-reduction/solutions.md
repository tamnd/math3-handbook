---
title: Solutions
---

## Check yourself

::: answer chk:vred-opening

1. The crude estimator with $n$ values has the variance $0.242036/n$. For $0.000985$ we need $n = 0.242036/0.000985 = 245.7$, so about 246 values of $f$.
2. For any $X, Y$ in $L^2$, $\operatorname{Var}\frac{1}{2}(X + Y) = \frac{1}{4}(\operatorname{Var} X + 2\operatorname{Cov}(X, Y) + \operatorname{Var} Y)$. Here $\operatorname{Var} e^{1 - U} = \operatorname{Var} e^U = \sigma^2$, because $1 - U$ has the law of $U$.
3. $\sigma^2 - 2c + \frac{1}{12} = 0.242036 - 0.281718 + 0.083333 = 0.043651$.
:::

::: answer chk:vred-antithetic

1. Yes. $\mathbb{E}[U^2(1 - U)^2] = \frac{1}{30}$ and $\mathbb{E} U^2 = \frac{1}{3}$, so the covariance is $\frac{1}{30} - \frac{1}{9} = -\frac{7}{90} = -0.0778$.
2. All means exist. Tonelli's theorem applies to $f + M \ge 0$, so $F$, $G$ and $H$ are Borel, and Fubini's theorem applies to $fg$, $f$ and $g$.
3. The variance of $m$ pairs is $0.1443/(2m)$, and that of 1000 crude values is $0.4828/1000$. So $m = 0.1443 \cdot 1000/(2 \cdot 0.4828) = 149.4$, about 150 pairs.
:::

::: answer chk:vred-control

1. $\rho^2 = 12c^2/\sigma^2 = 0.98372$, so the control removes 98.4% of the variance.
2. For a fixed $\beta$ it is the crude estimator of $f - \beta(h - \mu_h)$, whose mean is $\theta$. The coefficient $\hat{\beta}$ depends on the same sample as $\bar{h}$, so $\mathbb{E}[\hat{\beta}(\bar{h} - \mu_h)]$ need not be 0.
3. Then $S_{fh} = S_{hh}$, so $\hat{\beta} = 1$ when $S_{hh} > 0$, and the estimate is $\bar{f} - (\bar{f} - \mu_h) = \mu_h = \theta$ with no error. But we need $\mu_h = \theta$ to use the control, so we knew the answer already.
:::

::: answer chk:vred-stratified

1. $n_k$ is proportional to $p_k \sigma_k$, so $n_1 = 25$ and $n_2 = 75$. The variance is $(\frac{1}{2} + \frac{3}{2})^2/100 = 0.04$. Proportional allocation gives $(\frac{1}{2} \cdot 1 + \frac{1}{2} \cdot 9)/100 = 0.05$.
2. With $n_k = 0$ the mean $\mu_k$ is not estimated, and the estimator misses $p_k \mu_k$, so it is biased.
3. Not when all $p_k n$ are integers, by @prop:vred-proportional. After rounding, the allocation is only near proportional, and it can lose a little.
:::

::: answer chk:vred-cube

1. For $d = 3$ and $L = 1$ the bound is $\frac{\sqrt{3}}{\sqrt{12}} n^{-5/6} = \frac{1}{2} k^{-5/2}$. It is $1.01 \cdot 10^{-4}$ at $k = 30$ and $9.34 \cdot 10^{-5}$ at $k = 31$. So $k = 31$ and $n = 29\,791$.
2. $\mathbb{E}(Y - c)^2 = \operatorname{Var} Y + (\mathbb{E} Y - c)^2 \ge \operatorname{Var} Y$.
3. Yes. The proof of unbiasedness uses only that $f$ is integrable.
:::

::: answer chk:vred-latin

1. Exactly one. The interval $[0.2, 0.4)$ is the interval $[1/5, 2/5)$ of the grid, and each interval holds one point.
2. By @prop:vred-latin-additive with $L_1 = 1$ and $L_2 = 2$, the variance is at most $5/(12 \cdot 1000) = 4.17 \cdot 10^{-4}$. For linear $f_j$ the bound is an equality.
3. $\tau_1(1) + \tau_1(2) = 1$, so $X_{11} + X_{21} = (1 + V_{11} + V_{21})/2$. They are not independent: both first coordinates lie in $[0, \frac{1}{2})$ with probability 0, not $\frac{1}{4}$.
:::

::: answer chk:vred-conditional

1. The indicator is a function of $X + Y'$, so its conditional expectation given $X + Y'$ is the indicator itself, and no variance is removed.
2. $f(U) - g(U) = 2U - 1$ has the variance $\frac{1}{3}$. With independent numbers the variance is $\frac{1}{12} + \frac{1}{12} = \frac{1}{6}$. The function $g$ is nonincreasing, so $f$ and $g$ move in opposite directions.
3. Not for the same number of samples, by @prop:vred-conditional. For the same cost it can be worse, if $\psi$ costs much more than one value of $Y$.
:::

::: answer chk:vred-compare

1. One point per cube needs $n = k^{20}$, and $k = 2$ already gives about $10^6$, so it is out. Latin hypercube sampling works for any $n$. Antithetic pairs help if $f$ is monotone, a control if we know one with a known mean, and conditioning if part of the model can be integrated exactly.
2. In three places: $\lvert e_i b_i \rvert \le E_\infty B$ bounds $\mathbb{E}(\frac{1}{n}\sum_i e_i b_i)^2$; $\operatorname{Var} b_1^2 \le B^4$ enters Chebyshev's inequality; and $\lvert \beta^* b_i \rvert \le MB/\sqrt{v}$ enters $E_\infty$.
3. No. The payoff and the stock are not bounded. But they have finite second moments and $\operatorname{Var} h > 0$, so @thm:vred-control-estimated gives the limit law $N(0, 31.479)$ for $\sqrt{n}(\hat{\theta}_{\hat{\beta}} - \theta)$.
:::

::: answer chk:vred-next

1. Stratification draws from the laws $\pi_k$ of the strata, and the weights $p_k = \pi(A_k)$ correct for this. Chapter 4 uses any law $q$ and the weight $\pi/q$.
2. If the small region $R$ is known and $\pi(R)$ can be computed, make $R$ a stratum and give it many points. If the event lies in $R$, then $\sigma_k = 0$ outside $R$, and Neyman allocation puts all the points in $R$. If $R$ is unknown, we cannot choose such strata.
:::

## Exercises

::: solution exr:vred-exp-antithetic
$\mathbb{E} f(U)^2 = \int_0^1 (1 + x)^{-2} dx = \frac{1}{2}$, so $\operatorname{Var} f(U) = \frac{1}{2} - (\ln 2)^2 = 0.019547$. Next, $\frac{1}{(1 + x)(2 - x)} = \frac{1}{3}\big(\frac{1}{1 + x} + \frac{1}{2 - x}\big)$, so $\mathbb{E}[f(U)f(1 - U)] = \frac{2}{3}\ln 2$. The covariance is $\frac{2}{3}\ln 2 - (\ln 2)^2 = -0.018355$, and the pair has the variance $(0.019547 - 0.018355)/2 = 0.000596$. The gain per value of $f$ is $0.019547/(2 \cdot 0.000596) = 16.4$.
:::

::: solution exr:vred-exp-beta
$\mathbb{E}[U e^U] = 1$, so $c = \operatorname{Cov}(e^U, U) = 1 - \frac{1}{2}(e - 1) = \frac{3 - e}{2}$, and $\beta^* = c/\operatorname{Var} U = 12c = 6(3 - e) = 1.690309$. For $\beta = 1.5$ the variance is $\sigma^2 - 3c + \frac{2.25}{12} = 0.006958$, against $0.003940$ at $\beta^*$.
:::

::: solution exr:vred-two-strata
In each stratum $f$ is uniform on an interval of length $1/K$, so $\sigma_k^2 = 1/(12K^2)$. By @prop:vred-proportional the variance is $\frac{1}{n}\sum_k \frac{1}{K} \cdot \frac{1}{12K^2} = \frac{1}{12K^2 n}$. The crude variance is $\frac{1}{12n}$, so the gain is $K^2$.
:::

::: solution exr:vred-latin-hand
The points are $(\frac{5}{8}, \frac{3}{8})$, $(\frac{1}{8}, \frac{7}{8})$, $(\frac{7}{8}, \frac{1}{8})$ and $(\frac{3}{8}, \frac{5}{8})$. The first coordinates are $\frac{1}{8}, \frac{3}{8}, \frac{5}{8}, \frac{7}{8}$ in some order, and so are the second, so each column and each row holds one point. The estimate is $\frac{1}{4} \cdot \frac{15 + 7 + 7 + 15}{64} = \frac{11}{64} = 0.171875$. The points lie near the falling diagonal, where $x_1 x_2$ is small. The function is not additive, so the pairing of the coordinates matters.
:::

::: solution exr:vred-antithetic-worse
$f(1 - x) = f(x)$, so the pair mean is $f(U)$ with the variance $\sigma^2 = \frac{1}{80} - \frac{1}{144} = \frac{1}{180}$. Two independent values give $\frac{1}{360}$. For the second part take $g(x) = (x - \frac{1}{2})^3 - (x - \frac{1}{2})/8$. Then $g(1 - x) = -g(x)$, so the pair mean is 0, the exact value. And $g'(x) = 3(x - \frac{1}{2})^2 - \frac{1}{8} < 0$ at $x = \frac{1}{2}$ and $> 0$ at $x = 0$, so $g$ is not monotone.
:::

::: solution exr:vred-multiple-r2
For $a \ne 0$, $\operatorname{Var}(a^{\top} h) = a^{\top}\Sigma_h a > 0$ and $\operatorname{Cov}(f, a^{\top} h) = a^{\top} c$. So the squared correlation is $(a^{\top} c)^2/(\sigma^2 a^{\top}\Sigma_h a)$. With the inner product $\langle x, y \rangle = x^{\top}\Sigma_h y$, the Cauchy-Schwarz inequality gives

$$ (a^{\top} c)^2 = \langle a, \Sigma_h^{-1} c \rangle^2 \le (a^{\top}\Sigma_h a)(c^{\top}\Sigma_h^{-1} c) , $$

with equality when $a$ is a multiple of $\Sigma_h^{-1} c = \beta^*$. So the largest value is $c^{\top}\Sigma_h^{-1} c/\sigma^2 = R^2$.
:::

::: solution exr:vred-pilot
Let $S = \sum_j p_j s_j$. Given the pilot, the main run is a stratified estimator, and @eq:vred-stratified-variance gives $\sum_k p_k^2\sigma_k^2 S/(n p_k s_k) = \frac{S}{n}\sum_k p_k\sigma_k^2/s_k$. With $s_k = \sigma_k(1 + e_k)$ and $\lvert e_k \rvert \le \varepsilon$, we have $S \le (1 + \varepsilon)\sum_k p_k\sigma_k$ and $\sum_k p_k\sigma_k^2/s_k \le \sum_k p_k\sigma_k/(1 - \varepsilon)$. So the variance is at most $\frac{1 + \varepsilon}{1 - \varepsilon} \cdot \frac{1}{n}(\sum_k p_k\sigma_k)^2$. If the $m$ pilot points are not used in the estimate, the pilot pays when $\frac{1 + \varepsilon}{1 - \varepsilon}(\sum_k p_k\sigma_k)^2/n < \sum_k p_k\sigma_k^2/(n + m)$.
:::

::: solution exr:vred-post-stratification
Let $L_i$ be the stratum of $X_i$. For Borel sets $B_i$ and strata $l_i$,

$$ \mathbb{P}(X_i \in B_i, L_i = l_i \text{ for all } i) = \prod_i \pi(B_i \cap A_{l_i}) = \prod_i p_{l_i} \pi_{l_i}(B_i) . $$

So given the labels, the $X_i$ are independent with $X_i \sim \pi_{L_i}$, and the points in $A_k$ are $N_k$ independent samples of $\pi_k$. Given the labels, $\tilde{\theta}$ is the stratified estimator with the allocation $N_k$. It is unbiased, and @eq:vred-stratified-variance gives the variance. So given $E$, the variance is $\sum_k p_k^2 \sigma_k^2 \, \mathbb{E}[1/N_k \mid E]$. The function $x \mapsto 1/x$ is convex on $(0, \infty)$, so $\mathbb{E}[1/N_k \mid E] \ge 1/\mathbb{E}[N_k \mid E]$. Also $\mathbb{E}[N_k \mid E] = \mathbb{E}[N_k 1_E]/\mathbb{P}(E) \le n p_k/\mathbb{P}(E)$. So $\mathbb{E}[1/N_k \mid E] \ge \mathbb{P}(E)/(n p_k)$, and $\mathbb{P}(E) \to 1$. So for large $n$ each stratum contributes at least about $p_k\sigma_k^2/n$, as under proportional allocation: post-stratification cannot do much better.
:::

::: solution exr:vred-max-normals
For a real $z$, $\mathbb{E}\max(z, Z_2) = z\Phi(z) + \int_z^\infty t\varphi(t) \, dt = z\Phi(z) + \varphi(z)$, since $\varphi'(t) = -t\varphi(t)$. As in the example with two exponentials, Fubini's theorem on the product law turns this into $\mathbb{E}[\max(Z_1, Z_2) \mid Z_1] = Z_1\Phi(Z_1) + \varphi(Z_1)$.

Next, $\max^2 + \min^2 = Z_1^2 + Z_2^2$, and $-\min(Z_1, Z_2) = \max(-Z_1, -Z_2)$ has the law of $\max(Z_1, Z_2)$. So $\mathbb{E}\max^2 = 1$. Also $\max = \frac{1}{2}(Z_1 + Z_2 + \lvert Z_1 - Z_2 \rvert)$, and $Z_1 - Z_2$ has the law of $\sqrt{2} Z_1$, with $\mathbb{E}\lvert Z_1 \rvert = 2\varphi(0)$. So $\mathbb{E}\max = \sqrt{2}\varphi(0) = 0.564190$ and $\operatorname{Var}\max = 1 - 2\varphi(0)^2 = 0.681690$. Simpson's rule with $2 \cdot 10^5$ intervals on $[-12, 12]$ gives $\operatorname{Var}(Z_1\Phi(Z_1) + \varphi(Z_1)) = 0.290688$, so the gain is $2.345$.
:::

::: solution exr:vred-crn-calls
$\max(s - 100, 0) - \max(s - 105, 0)$ is 0 for $s \le 100$, $s - 100$ for $100 < s \le 105$, and 5 for $s > 105$. So $0 \le f - g \le c = 5e^{-rT} = 4.756$. A variable $W$ with values in $[0, c]$ has $\operatorname{Var} W \le \mathbb{E}(W - \frac{c}{2})^2 \le \frac{c^2}{4} = 5.655$, which agrees with $5.286$. Independent pairs have the variance $390.705$ per pair, so they need $100 \cdot 390.705/5.286 = 7391$ pairs.
:::

::: solution exr:vred-cube-sharp
$f(U_c) = U_{c,1}$ is uniform on an interval of length $1/k$, so $\operatorname{Var} f(U_c) = 1/(12k^2)$. Then $\operatorname{Var}\hat{\theta}_{\mathrm{cube}} = n \cdot \frac{1}{12k^2}/n^2 = n^{-1-2/d}/12$, and the error is $n^{-1/2-1/d}/\sqrt{12}$. Here $L = 1$, and the bound is $\sqrt{d}\,n^{-1/2-1/d}/\sqrt{12}$. They agree for $d = 1$ and differ by the factor $\sqrt{d}$ in general, so the order $n^{-1/2-1/d}$ is the true order for this estimator.
:::

::: solution exr:vred-compute-table
The exact values are $0.4828$ for crude sampling and $0.1443$ for antithetic pairs, and the table gives $0.0713 \pm 0.0015$ for the Latin hypercube. With 4000 estimates the standard errors are near those of the table, so a run with new seeds should land within three of them. `ReplicateSE` treats the sample variance $m_2$ as a mean of the $R$ terms $(Y_r - \bar{Y})^2$. Their variance is near $m_4 - m_2^2$, with $m_4$ the fourth central sample moment, so the standard error of $m_2$ is $\sqrt{(m_4 - m_2^2)/R}$, as for any mean of $R$ terms.
:::

::: solution exr:vred-dependent-harris
Let $V$ be uniform on $[0, 1]$, $U = (V, 1 - V)$, $f(x) = x_1$ and $g(x) = x_2$. Then $\operatorname{Cov}(f(U), g(U)) = -\operatorname{Var} V = -\frac{1}{12}$. The step that fails is the induction: the law of $U$ is not the product $\mu' \otimes \nu$. So Fubini's theorem does not split $\mathbb{E}[f(U)g(U)]$ into the inner integrals $F$, $G$ and $H$. If $U_2 = \phi(U_1)$ with $\phi$ nondecreasing and Borel, then $u \mapsto f(u, \phi(u))$ and $u \mapsto g(u, \phi(u))$ are bounded, Borel and nondecreasing, and the case $d = 1$ applies to them.
:::

::: solution exr:vred-latin-product
The pair $(\tau_1(1), \tau_1(2))$ is uniform on the $n(n - 1)$ ordered pairs $(a, b)$ with $a \ne b$, and it is independent of the $V$. So $\mathbb{E}[X_{11}X_{21}] = n^{-2}\,\mathbb{E}[(a + \frac{1}{2})(b + \frac{1}{2})]$. With $\sum_a (a + \frac{1}{2}) = \frac{n^2}{2}$ and $\sum_a (a + \frac{1}{2})^2 = \frac{n^3}{3} - \frac{n}{12}$,

$$ \mathbb{E}[X_{11}X_{21}] = \frac{n^4/4 - n^3/3 + n/12}{n^3(n - 1)} = \frac{3n^2 - n - 1}{12n^2} = c_n . $$

The coordinates are independent, so $\mathbb{E}[f(X_1)f(X_2)] = c_n^2$ and $\operatorname{Cov}(f(X_1), f(X_2)) = c_n^2 - \frac{1}{16}$. The points have the same law and every pair the same joint law, so $\operatorname{Var}\hat{\theta}_{\mathrm{LHS}} = \frac{1}{n}\operatorname{Var} f(U) + \frac{n - 1}{n}\operatorname{Cov}(f(X_1), f(X_2))$, with $\operatorname{Var} f(U) = \frac{1}{9} - \frac{1}{16} = \frac{7}{144}$. At $n = 2$ the formula gives $1.063368 \cdot 10^{-2}$, and $10^6$ Latin hypercube estimates with the seed $(12, 2)$ had the sample variance $(1.06222 \pm 0.0014) \cdot 10^{-2}$.

For the limit, $c_n^2 - \frac{1}{16} = (c_n - \frac{1}{4})(c_n + \frac{1}{4})$ and $c_n - \frac{1}{4} = -\frac{n + 1}{12n^2}$, so $(n - 1)(c_n^2 - \frac{1}{16}) \to -\frac{1}{12} \cdot \frac{1}{2} = -\frac{6}{144}$. So $n\operatorname{Var}\hat{\theta}_{\mathrm{LHS}} \to \frac{1}{144}$. On the other side, $g_j(t) = \frac{t}{2} - \frac{1}{4}$ has the variance $\frac{1}{48}$, and @eq:vred-anova gives $\operatorname{Var} r(U) = \frac{7}{144} - \frac{2}{48} = \frac{1}{144}$.
:::

::: solution exr:vred-latin-owen-bound
This is our own proof; we did not open the proof in [@owen1997]. Replace $f$ by $f - \theta$, so $\theta = 0$ and $\sigma^2 = \lVert f \rVert^2$ in $L^2[0, 1]^d$.

1. For each $j$, $(\tau_j(1), \tau_j(2))$ is uniform on the $n(n - 1)$ pairs of different cells, and given the pair $(a, b)$, the point $(X_{1j}, X_{2j})$ is uniform on a square of area $n^{-2}$. So $(X_{1j}, X_{2j})$ has the density $n^2/(n(n - 1)) = a$ off the diagonal cells and 0 on them. Different $j$ use independent $\tau_j$ and $V_{ij}$, so the density is the product.
2. $P_j$ is the conditional expectation given the other coordinates, and $A_j$ is the conditional expectation given the other coordinates and the cell of $x_j$. Both are orthogonal projections, and the first σ-algebra lies in the second, so $A_j P_j = P_j A_j = P_j$. Then $Q_j^2 = A_j - 2P_j + P_j = Q_j$, $Q_j$ is self-adjoint, and $P_j Q_j = P_j - P_j = 0$. Operators for different $j$ act on different coordinates, and they commute by Fubini's theorem.
3. By step 1 and Fubini's theorem, $\mathbb{E}[f(X_1)f(X_2)] = \langle f, K_1 \cdots K_d f \rangle$ with $K_j g(x) = \int_0^1 g(x_1, \dots, t, \dots, x_d)\, a(1 - S(x_j, t)) \, dt$. The integral over all $t$ is $P_j g$ and the integral over the cell of $x_j$ is $A_j g/n$, so $K_j = a(P_j - A_j/n) = P_j - Q_j/(n - 1)$. The integrals exist, since the density is at most $a^d$ and $f \in L^1$.
4. The $\Pi_B$ are products of commuting orthogonal projections, so they are orthogonal projections. For $B \ne B'$ some $j$ lies in one set only, and $\Pi_B \Pi_{B'}$ contains $P_j Q_j = 0$. So $\sum_B \lVert \Pi_B f \rVert^2 = \lVert \prod_j (P_j + Q_j) f \rVert^2 = \lVert \prod_j A_j f \rVert^2 \le \sigma^2$. Also $\Pi_\emptyset f = \int f = 0$. So

$$ \operatorname{Cov}(f(X_1), f(X_2)) = \sum_{B \ne \emptyset} \Big( \frac{-1}{n - 1} \Big)^{\lvert B \rvert} \lVert \Pi_B f \rVert^2 \le \sum_{\lvert B \rvert \ge 2 \text{ even}} \frac{\lVert \Pi_B f \rVert^2}{(n - 1)^{\lvert B \rvert}} \le \frac{\sigma^2}{(n - 1)^2} . $$

Finally, as in the previous solution, $\operatorname{Var}\hat{\theta}_{\mathrm{LHS}} = \frac{\sigma^2}{n} + \frac{n - 1}{n}\operatorname{Cov}(f(X_1), f(X_2)) \le \frac{\sigma^2}{n}\big(1 + \frac{1}{n - 1}\big) = \frac{\sigma^2}{n - 1}$.
:::

::: solution exr:vred-lean-total-variance
Apply `variance_add` to $Y - G$ and $G$, cancel $Y - G + G = Y$, and use the hypothesis. The code was compiled with Lean 4 and Mathlib.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {Y G : Ω → ℝ} (hY : MemLp Y 2 μ) (hG : MemLp G 2 μ) (horth : cov[Y - G, G; μ] = 0) :
    Var[Y; μ] = Var[Y - G; μ] + Var[G; μ] := by
  have h := variance_add (hY.sub hG) hG
  rw [sub_add_cancel] at h
  rw [h, horth]
  ring
```
:::
