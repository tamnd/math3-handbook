---
title: Solutions
---

## Check yourself

::: answer chk:dcsn-opening
1. At $p = \frac12$ the bias is $0$ and the variance is $\frac{10/4}{144}$, so the error is $0.0174$. At $p = 0$ the estimate is always $\frac{1}{12}$, and the error is $\frac{1}{144} = 0.0069$.
2. At $p = \frac12$ its error is $0$. An estimate that is nowhere worse has the error $0$ there too, so it is $\frac12$ for each $x$ in $0, \ldots, 10$. It is the same estimate.
3. As in @eq:dcsn-ten-tosses it does not depend on $p$: $\frac{100 \cdot \frac14}{110^2} = \frac{1}{484} = 0.00207$.
:::

::: answer chk:dcsn-risk
1. By @eq:dcsn-test-risk $R(p) = p^n$ for $p \le \frac12$ and $R(p) = 1 - p^n$ for $p > \frac12$.
2. Given $X$ all orders of heads and tails have the same chance, so the first toss is a head with the chance $X/n$. The rule is $X/n$. Its risk is $\frac{p(1 - p)}{n}$, and the first toss has the risk $p(1 - p)$.
3. From $\lvert a \rvert \le \lvert \theta \rvert + 1 + \lvert a - \theta \rvert^2$ and the finite risk we get $\int \int \lvert a \rvert \, \delta(x, da) \, P_\theta(dx) < \infty$. The squared loss is convex, and so is $A = \mathbb{R}^k$.
:::

::: answer chk:dcsn-bayes
1. The posterior law has the mass $\frac23$ at the chance $\frac23$ and $\frac13$ at $\frac13$. For the squared loss the Bayes rule gives its mean $\frac49 + \frac19 = \frac59$. The test names the chance $\frac23$.
2. The posterior law is the unit mass at $0$, and the posterior loss of $a$ is $a^2$. So the Bayes rules are the rules with $\delta(X) = 0$ $P_0$-almost surely. This holds $P_1$-almost surely too, since the null sets are the same. By part 1 of @prop:dcsn-bayes-admissible they are admissible, although they are useless for $\theta = 1$.
3. The median of $N(\bar\theta, v)$ is $\bar\theta$. A constant in the loss does not move the minimum, so the second rule is the posterior mean.
:::

::: answer chk:dcsn-minimax
1. No. The function $p(1 - p)$ increases on $[0, \frac14]$, so the largest risk is $\frac{3}{16n}$. The proof for $\delta_n$ fails, because its prior has mass outside $[0, \frac14]$. For $n \ge 42$ the number $\frac{3}{16n}$ is smaller than $\frac{1}{4(\sqrt n + 1)^2}$, so $\delta_n$ is not minimax there.
2. The Bayes risk is $0.3$, and the risk is nowhere larger. By @thm:dcsn-minimax the rule is minimax, and $\pi$ is least favorable.
3. The variance and the square of the bias give $\frac{c^2 d \sigma^2}{n} + (1 - c)^2 \lvert \theta \rvert^2$. This is unbounded for $c \ne 1$. So only $c = 1$ is minimax.
:::

::: answer chk:dcsn-admissibility
1. The variance is $\frac{j^2}{(1 + j)^2}$ and the bias is $-\frac{\theta}{1 + j}$. The risk $\frac{j^2 + \theta^2}{(1 + j)^2}$ is smaller than $1$ exactly for $\theta^2 < 1 + 2j$.
2. For $N(0, j)$ property 2 fails: the mass of a bounded set $U$ tends to $0$. For $j \cdot N(0, j)$ property 3 fails: the difference is $\frac{j}{1 + j} \to 1$.
3. No. The rule $\max(X, 0)$ is better: for $\theta \ge 0$ it is never farther from $\theta$ than $X$, and it is nearer when $X < 0$.
:::

::: answer chk:dcsn-stein
1. Take $g(x) = (c - 1) x$. Then $\operatorname{div} g = (c - 1) d$ and $E_\theta \lvert g(X) \rvert^2 = (c - 1)^2 (d + \lvert \theta \rvert^2)$. The risk is $d + 2(c - 1) d + (c - 1)^2 (d + \lvert \theta \rvert^2) = c^2 d + (1 - c)^2 \lvert \theta \rvert^2$, as the variance and the bias give.
2. The number $d - 2$ is $0$, and the rule is $X$ itself. Its risk is $2$. The proof uses $E_\theta \lvert X \rvert^{-2} < \infty$, which is false for $d = 2$. No other proof can help, because $X$ is admissible for $d = 2$ (@exr:dcsn-plane).
3. Use the theorem for $X/\sigma$ and multiply by $\sigma$. The rule is $\big( 1 - \frac{(d - 2) \sigma^2}{\lvert X \rvert^2} \big) X$, and its risk at $0$ is $2 \sigma^2$.
:::

::: answer chk:dcsn-finite
1. The prior $(\frac23, \frac13)$. At $X = 2$ the two products of prior and chance are $\frac23 \cdot \frac{6}{27}$ and $\frac13 \cdot \frac{12}{27}$, which are equal, so both answers are best. At $X = 3$ the answer $\frac23$ is best, and at $X \le 1$ the answer $\frac13$. Both rules have the Bayes risk $\frac{7}{27}$.
2. The rules with the opposite answers, "say $\frac23$ if $X < m$". The point $(1, 1)$ is not in $S$. A rule with $R_1 = 1$ says $\frac23$ for every $X$, and then $R_2 = 0$.
3. A rule can choose its answers on the two supports separately. So $S = [0, 1]^2$ and $V = 0$. Every prior has $r(\pi) = 0 = V$, so every prior is least favorable.
:::

::: answer chk:dcsn-equivariance
1. The largest value, the trimmed mean and $\bar X + 1$ are equivariant. A shift by $c$ adds only $\frac{n c}{n + 1}$ to $\frac{1}{n + 1} \sum_i X_i$.
2. The equivariant rules are $X + c$. The best one has no bias, so $\delta_P = X - \mathbb{E} \, \varepsilon$.
3. Every equivariant rule is $X + c$, and $\mathbb{E}(\varepsilon + c)^2 = \infty$. So no equivariant rule has a finite risk.
:::

::: answer chk:dcsn-computing
1. We need $\frac{\ln 2}{2N} \le 10^{-6}$, so $N \ge 346{,}574$.
2. Divide all risks by $5$, and multiply $V_-$ and $V_+$ by $5$ at the end. The bound for the gap is $5 \sqrt{\ln k/(2N)}$.
3. We have $\lvert \tanh u \rvert < 1$ and $\tanh(u)/u \to 1$ for $u \to 0$. So $\delta_m(x)/x = m^2 \, \frac{\tanh(mx)}{mx} \to m^2$. The best factor $c = \frac{m^2}{1 + m^2}$ is nearly $m^2$ for small $m$, so the two rules nearly agree for small $m$ and moderate $x$.
:::

## Exercises

::: solution exr:dcsn-half
The risk is $(p - \frac12)^2$. Put $t = (p - \frac12)^2$, so $p(1 - p) = \frac14 - t$. Then $t < \frac{1}{n}(\frac14 - t)$ means $t < \frac{1}{4(n + 1)}$. The constant has the smaller risk exactly for $\lvert p - \frac12 \rvert < \frac{1}{2 \sqrt{n + 1}}$.
:::

::: solution exr:dcsn-weighted
After $X = x$ the posterior density is a constant times $p^x (1 - p)^{n - x}$. So the posterior loss of $a$ is a constant times
$$ \int_0^1 (p - a)^2 \, p^{x - 1} (1 - p)^{n - x - 1} \, dp . $$
For $1 \le x \le n - 1$ this is a constant times the mean of $(p - a)^2$ under $\operatorname{Beta}(x, n - x)$. It is smallest at the mean $\frac{x}{n}$ of this law.

For $x = 0$ the factor $p^{-1}$ makes the integral infinite if $a \ne 0$. For $a = 0$ it is $\int_0^1 p (1 - p)^{n - 1} \, dp < \infty$. So $a = 0 = \frac{x}{n}$ is the only minimizer. In the same way $a = 1$ is the only one for $x = n$. The risk of $X/n$ is $\frac{p(1 - p)/n}{p(1 - p)} = \frac1n$, so its Bayes risk is finite, and by @thm:dcsn-bayes it is the Bayes rule.
:::

::: solution exr:dcsn-plus-one
The rule $X$ has the risk $1$ for all $\theta$. The rule $X + 1$ has the variance $1$ and the bias $1$, so its risk is $2$ for all $\theta$.
:::

::: solution exr:dcsn-risk-set
Let $\phi_i$ be the chance to say $2$ at the point $i$. Then $R_1 = \frac12 (\phi_1 + \phi_2)$ and $R_2 = 1 - \frac12 (\phi_2 + \phi_3)$. The eight rules without random draws give the points $(0, 1)$, $(\frac12, 1)$, $(0, \frac12)$, $(\frac12, \frac12)$ twice, $(1, \frac12)$, $(\frac12, 0)$ and $(1, 0)$. So $S$ is the hexagon with the corners $(0, \frac12)$, $(\frac12, 0)$, $(1, 0)$, $(1, \frac12)$, $(\frac12, 1)$ and $(0, 1)$.

For $\phi_1 = 0$, $\phi_3 = 1$ and $\phi_2 = \frac12$ both risks are $\frac14$. For the prior $(\frac12, \frac12)$ the Bayes risk of a rule is $\frac12 + \frac14 (\phi_1 - \phi_3) \ge \frac14$. So the value is $\frac14$ and this prior is least favorable (@thm:dcsn-minimax). The minimax rule says $1$ at the first point and $2$ at the third one, and it tosses a fair coin at the second one.
:::

::: solution exr:dcsn-weighted-minimax
The risk of $X/n$ is $\frac1n$ for every $p \in (0, 1)$. So it is equal to the Bayes risk of $X/n$ for the uniform prior, and $X/n$ is the Bayes rule for this prior. By @thm:dcsn-minimax it is minimax.
:::

::: solution exr:dcsn-constant-risk
Let $\delta$ have the constant risk $c < \infty$, and suppose that it is not minimax. Then some rule $\delta'$ has $\sup_\theta R(\theta, \delta') < c$. So $R(\theta, \delta') < R(\theta, \delta)$ for all $\theta$. Then $\delta'$ is better than $\delta$, and $\delta$ is not admissible.
:::

::: solution exr:dcsn-uniform-prior
The Bayes risk of $X/n$ is $\int_0^1 \frac{p(1 - p)}{n} \, dp = \frac{1}{6n}$. That of $\delta_n$ is its constant risk $\frac{1}{4(\sqrt n + 1)^2}$. The first is smaller exactly if $2 (\sqrt n + 1)^2 < 3 n$, so $\sqrt n \, (\sqrt{1.5} - 1) > 1$. This means $\sqrt n > 4.449$ and $n > 19.8$, so $n \ge 20$. The best rule for this prior is the posterior mean $\frac{X + 1}{n + 2}$.
:::

::: solution exr:dcsn-linex
The posterior law for Lebesgue measure is $N(x, 1)$. For $\vartheta$ with this law $\mathbb{E} \, e^{a - \vartheta} = e^{a - x + \frac12}$, so the posterior loss is
$$ \rho(a \mid x) = e^{a - x + \frac12} - (a - x) - 1 . $$
Its derivative $e^{a - x + \frac12} - 1$ is $0$ at $a = x - \frac12$ and increases, so this is the minimizer.

Let $Z = X - \theta$, with the law $N(0, 1)$. The rule $X - \frac12$ has the risk $\mathbb{E} \, e^{Z - \frac12} + \frac12 - 1 = \frac12$. The rule $X$ has the risk $\mathbb{E} \, e^Z - 1 = e^{\frac12} - 1 = 0.649$. Both numbers do not depend on $\theta$, so $X - \frac12$ is better, and $X$ is not admissible.
:::

::: solution exr:dcsn-affine
The risk is $a^2 + \big( (a - 1) \theta + b \big)^2$. For $a > 1$ it is at least $a^2 > 1$, so $X$ is better.

Let $a < 0$ and $c = \frac{b}{1 - a}$. Then $(a - 1) \theta + b = -(1 - a)(\theta - c)$, and $1 - a > 1$. So the risk is $a^2 + (1 - a)^2 (\theta - c)^2 > (\theta - c)^2$, which is the risk of the constant rule $c$.
:::

::: solution exr:dcsn-quantile
Let $q$ be an $\alpha$-quantile of the posterior law $\Pi$: $\Pi(\theta \le q) \ge \alpha$ and $\Pi(\theta \ge q) \ge 1 - \alpha$. All posterior losses are finite, since $\Pi$ has a mean. Let $a > q$. The difference $L(\theta, a) - L(\theta, q)$ is $(1 - \alpha)(a - q)$ for $\theta \le q$. For $\theta > q$ it is at least $-\alpha (a - q)$: for $q < \theta < a$ it is $(a - \theta) - \alpha (a - q)$, and for $\theta \ge a$ it is $-\alpha(a - q)$. So
$$ \begin{aligned} \rho(a) - \rho(q) &\ge (a - q) \big( (1 - \alpha) \, \Pi(\theta \le q) - \alpha \, \Pi(\theta > q) \big) \\ &= (a - q) \big( \Pi(\theta \le q) - \alpha \big) \ge 0 . \end{aligned} $$
For $a < q$ the same steps with the two sides exchanged give $\rho(a) - \rho(q) \ge (q - a) \big( \Pi(\theta \ge q) - (1 - \alpha) \big) \ge 0$.
:::

::: solution exr:dcsn-common-mean
Let $O$ be an orthogonal matrix with the first row $\frac{1}{\sqrt d} (1, \ldots, 1)$, and let $U = OX$. Then $U$ has the law $N(O \theta, \mathbf{1}_d)$. The first coordinate of $U$ is $U_1 = \sqrt d \, \bar X$, and $O(\bar X \mathbf{1}) = (U_1, 0, \ldots, 0)$. So $OY = (0, U')$ with $U' = (U_2, \ldots, U_d)$, and $\lvert Y \rvert = \lvert U' \rvert$.

The rotation $O$ keeps the total squared error. It changes the rule into $U_1$ for the first coordinate and $\big( 1 - \frac{d - 3}{\lvert U' \rvert^2} \big) U'$ for the other $d - 1$. The first part has the risk $1$. The second part is the James-Stein rule in dimension $d - 1 \ge 3$, because $(d - 1) - 2 = d - 3$. By @thm:dcsn-james-stein its risk is $(d - 1) - (d - 3)^2 E_\theta \lvert U' \rvert^{-2}$. The sum is $d - (d - 3)^2 E_\theta \lvert Y \rvert^{-2} < d$.
:::

::: solution exr:dcsn-exponential
Let $x_{(1)} = \min_i x_i$. The likelihood is $e^{n \theta - \sum_i x_i}$ for $\theta < x_{(1)}$ and $0$ otherwise. Divided by its integral it is $n \, e^{-n (x_{(1)} - \theta)}$. So $x_{(1)} - \theta$ is exponential with the mean $\frac1n$ under this law, and $\delta_P = X_{(1)} - \frac1n$.

Under $P_\theta$ the variable $X_{(1)} - \theta$ is the least of $n$ independent exponential variables. It is exponential with the mean $\frac1n$ and the variance $\frac{1}{n^2}$. So the risk of $\delta_P$ is $\frac{1}{n^2}$. The rule $\bar X - 1$ is equivariant and has the risk $\frac1n$, which is $n$ times as large.
:::

::: solution exr:dcsn-not-closed
Let $\Theta = \{1, 2\}$, $A = (0, 1]$, $L(1, a) = 1 + a$ and $L(2, a) = 1$, and let $P_1 = P_2$. If the mean of the action of a rule is $s$, its risk vector is $(1 + s, 1)$. Here $s \in (0, 1]$, and every such $s$ is possible. So $S = \{(1 + s, 1) : 0 < s \le 1\}$, which is not closed.

The largest risk is $1 + s$. Its infimum is $V = 1$, and no rule reaches it. The constant rule $\frac{s}{2}$ is better than a rule with the mean $s$. So no rule is admissible.
:::

::: solution exr:dcsn-plane
*Part 1.* If $h = 0$, both sides are $0$. Otherwise $m > 0$ everywhere. We may differentiate under the integral, because $h$ is bounded and is $0$ outside a disk. From $\nabla_x \varphi(x - \theta) = (\theta - x) \, \varphi(x - \theta)$ we get
$$ \nabla m(x) = \int (\theta - x) \, \varphi(x - \theta) \, h(\theta)^2 \, d\theta = m(x) \big( \delta_\pi(x) - x \big) , $$
where $\delta_\pi$ is the posterior mean. So $\delta_\pi(x) = x + \frac{\nabla m(x)}{m(x)}$. By @eq:dcsn-posterior-mean the posterior loss of $x$ is larger than that of $\delta_\pi(x)$ by $\lvert x - \delta_\pi(x) \rvert^2$. Integrate with the density $m$ as in @eq:dcsn-bayes-exchange:
$$ r(\pi, X) - r(\pi) = \int \frac{\lvert \nabla m(x) \rvert^2}{m(x)} \, dx . $$

The function $h^2$ is Lipschitz and $0$ outside a disk. An integration by parts in each coordinate moves the derivative from $\varphi$ to $h^2$:
$$ \nabla m(x) = \int \varphi(x - \theta) \, \nabla (h^2)(\theta) \, d\theta = 2 \int \varphi(x - \theta) \, h(\theta) \, \nabla h(\theta) \, d\theta . $$
By the Cauchy-Schwarz inequality $\lvert \nabla m(x) \rvert^2 \le 4 \, m(x) \int \varphi(x - \theta) \lvert \nabla h(\theta) \rvert^2 \, d\theta$. Divide by $m(x)$ and integrate over $x$. Since $\int \varphi(x - \theta) \, dx = 1$, Tonelli's theorem gives the bound $4 \int \lvert \nabla h \rvert^2 \, d\theta$.

*Part 2.* Let $j \ge 2$, and let $\pi_j$ have the density $h_j^2$. The function $h_j$ is Lipschitz, and $\lvert \nabla h_j(\theta) \rvert = \frac{1}{\lvert \theta \rvert \ln j}$ for $1 < \lvert \theta \rvert < j$, and $0$ for $\lvert \theta \rvert < 1$ and $\lvert \theta \rvert > j$. In polar coordinates
$$ r(\pi_j, X) - r(\pi_j) \le 4 \int_1^j \frac{2 \pi r}{r^2 (\ln j)^2} \, dr = \frac{8 \pi}{\ln j} \to 0 . $$
This is property 3 of @thm:dcsn-blyth. Property 1 holds, because the risk of $X$ is $2$ and $\pi_j$ has a finite mass. For fixed $\theta$ the number $h_j(\theta)$ increases with $j$ and tends to $1$. Let $U$ be nonempty and open. Then $\pi_{j_0}(U) > 0$ for some $j_0$, and $\pi_j(U) \ge \pi_{j_0}(U)$ for $j \ge j_0$. This is property 2.

It remains to see that finite risk functions are continuous. The proof of @thm:dcsn-mean-admissible works again. For $\theta$ in a square the convex function $\theta \mapsto e^{\langle \theta, x \rangle}$ is at most the sum of its values at the four corners. So the integrand of the risk at $\theta$ is at most a constant times the sum of the integrands at the corners, plus an integrable function. Dominated convergence gives the continuity, and $X$ is admissible.
:::

::: solution exr:dcsn-three-points
The function `ThreePoints(1.5)` finds $w$ by bisection, with the risks from `MeanRisk`. The result is $w = 0.3117$. The risks at $0$ and at $\pm 1.5$ are then both $0.5562$. On a grid of $601$ points of $[0, 1.5]$ no risk is larger, and by symmetry the same holds on $[-1.5, 0]$.

So the risk is nowhere above the Bayes risk $0.5562$. By @thm:dcsn-minimax the rule is minimax and the prior is least favorable, as far as a computation on a grid can show it. The best rule $cX$ has the largest risk $0.6923$.
:::

::: solution exr:dcsn-lean
The left side of `hd` is $c$, because the prior has the sum $1$. The right side is a mean of the risks of `e`, so it is at most the largest one.

```lean
example {Θ D : Type*} [Fintype Θ] [Nonempty Θ] (R : Θ → D → ℝ) (p : Θ → ℝ)
    (hp : ∀ t, 0 ≤ p t) (hsum : ∑ t, p t = 1) (d : D) (c : ℝ) (hc : ∀ t, R t d = c)
    (hd : ∀ e, ∑ t, p t * R t d ≤ ∑ t, p t * R t e) (e : D) :
    ⨆ t, R t d ≤ ⨆ t, R t e := by
  have h1 : ∑ t, p t * R t d = c := by simp [hc, ← Finset.sum_mul, hsum]
  have h2 : ∀ t, R t e ≤ ⨆ t, R t e := le_ciSup (Set.finite_range _).bddAbove
  have h3 : ∑ t, p t * R t e ≤ ⨆ t, R t e := by
    calc ∑ t, p t * R t e ≤ ∑ t, p t * ⨆ t, R t e :=
          Finset.sum_le_sum fun t _ ↦ mul_le_mul_of_nonneg_left (h2 t) (hp t)
      _ = _ := by rw [← Finset.sum_mul, hsum, one_mul]
  calc ⨆ t, R t d = c := by simp [hc]
    _ ≤ _ := h1 ▸ (hd e).trans h3
```
:::
