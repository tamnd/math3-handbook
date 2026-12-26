---
title: Solutions
---

## Check yourself

::: answer chk:cms-opening
1. The sphere is $\{-1, 1\}$. For $\varepsilon > 0$ the cap is the point $u$, with the measure $\frac12$. The bound is $e^{-\varepsilon^2/2} \ge e^{-1/2} > 0.6$.
2. $e^{-n/200} \le 10^{-6}$ holds for $n \ge 200 \cdot 6 \log 10 = 2763.1$, so for $n \ge 2{,}764$.
3. The cone has points near the origin. Their distance to $\varepsilon u$ is near $\varepsilon$, and $\varepsilon > \sqrt{1 - \varepsilon^2}$ for $\varepsilon > 1/\sqrt2$.
:::

::: answer chk:cms-function
1. A set with at least the measure $\frac12$ has one point or two. For one point $a$ we have $\{a\}_t = \{a\}$ if $t \le 1$, and $\{a\}_t$ is the whole space if $t > 1$. So $\alpha(t) = \frac12$ for $t \le 1$ and $\alpha(t) = 0$ for $t > 1$.
2. The function $f/L$ is $1$-Lipschitz with the median $Mf/L$. So $\mu(f \ge Mf + t) = \mu(f/L \ge Mf/L + t/L) \le \alpha(t/L)$.
3. A constant function is its median, so the three sets are empty, and the bounds are true.
:::

::: answer chk:cms-gauss
1. It is $\lVert A \rVert$. We have $\big\lvert \lvert Ax \rvert - \lvert Ay \rvert \big\rvert \le \lvert A(x - y) \rvert \le \lVert A \rVert \, \lvert x - y \rvert$, and with $y = 0$ no smaller constant is possible.
2. It is used for the law of $(h, g)$ as a standard Gaussian vector in $\mathbb{R}^{2n}$, so that the rotated pair has the same law. Step 2 uses it again to split the mean of the product.
3. The step where $\dot g_\varphi$ is averaged for a fixed value of $g_\varphi$. The velocity of the straight path is $g - h$, and its coordinates have the covariance $s - (1 - s) = 2s - 1$ with those of the point. So the point and the velocity are independent only for $s = \frac12$.
:::

::: answer chk:cms-sphere
1. It gives $\lvert f \rvert \le 2$, so that $F$ is Lipschitz, and it gives $\mathbb{E} F(g) = 0$, so that no mean remains in the exponent.
2. The bound is below $1$ only for $t > 3\pi \sqrt{\log2} = 7.8$. The two values of $f$ differ by at most $2$, so for these $t$ the probability is $0$ anyway. The theorem says nothing for $n = 1$.
3. The function $\xi \mapsto f(\sqrt n \, \xi)/\sqrt n$ is $1$-Lipschitz on the unit sphere. So the deviation of $f(\sqrt n \, \theta)$ from its mean is at least $t$ with at most the probability $2e^{-cn(t/\sqrt n)^2} = 2e^{-ct^2}$.
:::

::: answer chk:cms-isoperimetry
1. Here $a = 0.674$, and $A_a = \{ x \ne 0 \}$ has the measure $1$.
2. A point with $\xi_1 = \sin\varphi > 0$ has the distance $2\sin\frac\varphi2$ to $A$. It is below $\sqrt2$ for $\varphi < \frac\pi2$, so only the point $e_1$ is missing, and the measure is $1$.
3. The distance $t$ is the length of a chord. The point at this distance has the height $t\sqrt{1 - t^2/4}$, which is smaller than $t$ and at least $t/\sqrt2$ for $t \le \sqrt2$. The square of $1/\sqrt2$ is the lost factor.
:::

::: answer chk:cms-spaces
1. The map is $\frac a{\sqrt{2\pi}}$-Lipschitz, so $\mathbb{P}(f(U) - \mathbb{E} f(U) \ge t) \le e^{-4t^2/(\pi a^2)}$.
2. For $f(x) = x_1$ we have $\mathbb{P}(\lvert U_1 - \frac12 \rvert \ge t) = 1 - 2t$ for $t \le \frac12$, in every dimension.
3. The orthogonal matrix $U^{\mathsf T}V$ has the determinant $-1$, so it has the eigenvalue $-1$. Let $v$ be a unit eigenvector. Then $Vv = -Uv$ and $\lvert (U - V)v \rvert = \lvert 2Uv \rvert = 2$. For a unit vector $v$ the Cauchy-Schwarz inequality gives $\lvert (U - V)v \rvert \le \lvert U - V \rvert$. So two matrices with different determinants have at least the distance $2$, and the determinants differ by $2$.
:::

::: answer chk:cms-projection
1. The projection is the identity, so $\lvert Px \rvert = \lvert x \rvert$ always. The theorem gives only a bound for the probability. It is true but weak.
2. By the factor $\log 10^6/\log 10^3 = 2$.
3. No. The matrix $A$ has a nonzero kernel, because $m < n$. If $x_1 - x_2 \ne 0$ is in the kernel, then $Ax_1 = Ax_2$, and the lower bound fails.
:::

::: answer chk:cms-limits
1. Yes, by part 1 of @prop:cms-lp with $L_1 = \sqrt n$.
2. The exponent is $4 \cdot 10^{-4} \cdot 10^6/\pi^3 = 12.9$, and the bound is $2e^{-12.9} = 5.0 \cdot 10^{-6}$.
3. Yes: $\lvert f(X) - \mathbb{E} f(X) \rvert \le \sup f - \inf f$. But this bound comes from the range of $f$ and not from concentration.
:::

::: answer chk:cms-computing
1. Step 1 gives $b = \varepsilon$ and $d = \frac14\varepsilon(1 - \varepsilon^2)$, and one step of the loop gives $b = \varepsilon + \frac12\varepsilon(1 - \varepsilon^2) = \frac{3\varepsilon - \varepsilon^3}2$.
2. The quotient of two terms is near $1 - \varepsilon^2$, so the number of steps has the order $\varepsilon^{-2} \log(10^{17}/\varepsilon^2)$. For $\varepsilon = 10^{-3}$ this estimate is about $5 \cdot 10^7$, and for $n = 10$ the loop makes $3.7 \cdot 10^7$ steps. For $n = 10$ the cap has almost half of the measure, so $(1 - b)/2$ loses no digits.
3. The distance to any nonempty set is $1$-Lipschitz, by the proof of part 2 of @prop:cms-equivalence.
:::

## Exercises

::: solution exr:cms-cap-bound
1. The bound is $e^{-12.5} = 3.73 \cdot 10^{-6}$. It is too large by the factor $13.2$.
2. The two caps have the bound $7.5 \cdot 10^{-6}$. The bound from Chapter 2 is $2e^{-3 \cdot 25/8} = 1.7 \cdot 10^{-4}$.
3. $n\varepsilon^2/2 = 6\log10$ gives $\varepsilon = \sqrt{12 \log 10/n} = 0.0526$.
:::

::: solution exr:cms-which-lipschitz
$\lvert x \rvert$: yes, by the triangle inequality, and the constant $1$ is the least one ($y = 0$). $\lvert x \rvert^2$: it is not Lipschitz, because $\lvert re_1 \rvert^2 - \lvert 0 \rvert^2 = r^2$ is not bounded by a multiple of $r$. $\max_i x_i$: yes, by @ex:cms-maximum. The points $0$ and $e_1$ have the distance $1$ and the values $0$ and $1$, so the constant $1$ is the least one. $\lVert x \rVert_1$: by the Cauchy-Schwarz inequality $\big\lvert \lVert x \rVert_1 - \lVert y \rVert_1 \big\rvert \le \sum_i \lvert x_i - y_i \rvert \le \sqrt n \, \lvert x - y \rvert$, with equality for $x = (1, \ldots, 1)$ and $y = 0$. So the least constant is $\sqrt n$, and the function is $1$-Lipschitz only for $n = 1$.
:::

::: solution exr:cms-archimedes
1. For $n = 3$ and $k = 1$ the exponent of $1 - y^2$ in @eq:rvd-coordinates is $0$. So the density of $\theta_1$ is constant on $(-1, 1)$, and the constant is $\frac12$. The zone has the measure $\int_a^b \frac12 \, dy$.
2. The height of these points is between $\sin 30^\circ = \frac12$ and $1$. So it is one quarter.
3. The algorithm starts with $b = \varepsilon$ and $d > 0$. For $n \ge 5$ it makes at least one step, and each step adds the positive number $2d$.
:::

::: solution exr:cms-uniform-map
1. The function $\Phi$ is continuous and increases from $0$ to $1$. So $\mathbb{P}(\Phi(g_1) \le \Phi(x)) = \mathbb{P}(g_1 \le x) = \Phi(x)$ for every $x$, and $\Phi(g_1)$ is uniform. The derivative $\frac1{\sqrt{2\pi}} e^{-x^2/2}$ has the maximum $\frac1{\sqrt{2\pi}}$ at $0$. By the mean value theorem this is a Lipschitz constant. The quotients at $0$ tend to it, so it is the least one.
2. Since $F$ is not constant, $L > 0$. Let $\alpha'$ be the concentration function of the uniform law. The set $[0, \frac12]$ gives $\alpha'(t) \ge \frac12 - t$ for $t \le \frac12$. The concentration function of $\gamma^1$ is $1 - \Phi(t)$ by @prop:cms-half-measure. So part 1 of @prop:cms-lipschitz-image gives $\frac12 - t \le 1 - \Phi(t/L)$, that is, $\Phi(t/L) - \Phi(0) \le t$. Divide by $t$ and let $t \to 0$. The result is $\frac1{L\sqrt{2\pi}} \le 1$.
:::

::: solution exr:cms-median-mean
1. The integral of the tail (@prop:fub-layer-cake) gives
$$ \mathbb{E} \lvert Y - m \rvert = \int_0^\infty \mathbb{P}(\lvert Y - m \rvert \ge t) \, dt \le \int_0^\infty 2e^{-t^2/K^2} \, dt = \sqrt\pi \, K . $$
So $Y$ is integrable and $\lvert \mathbb{E} Y - m \rvert \le \sqrt\pi \, K$. The hypothesis is statement (1) of @thm:sgv-equivalence for $Y - m$. So $\lVert Y - m \rVert_{\psi_2} \le \sqrt3 K$. By part 4 of @prop:sgv-norm the variable $Y - \mathbb{E} Y = (Y - m) - \mathbb{E}(Y - m)$ has at most the norm $2\sqrt3 K$. Statement (1) with this constant is the claim, since $(2\sqrt3 K)^2 = 12K^2$.
2. Let $m$ be a median with $m = \mathbb{E} Y + s$ and $s > 0$. Then $\frac12 \le \mathbb{P}(Y \ge m) = \mathbb{P}(Y - \mathbb{E} Y \ge s) \le 2e^{-s^2/K^2}$, so $s \le K\sqrt{\log4}$. For $m < \mathbb{E} Y$ use $-Y$. By @thm:sgv-equivalence $\lVert Y - \mathbb{E} Y \rVert_{\psi_2} \le \sqrt3 K$. The constant $\mathbb{E} Y - m$ has at most the norm $K\sqrt{\log4}/\sqrt{\log2} = \sqrt2 K$ by part 2 of @prop:sgv-norm. So $\lVert Y - m \rVert_{\psi_2} \le (\sqrt3 + \sqrt2)K$, and $(\sqrt3 + \sqrt2)^2 = 5 + 2\sqrt6 < 10$.
:::

::: solution exr:cms-sets-functions
1. The function $-f$ is $1$-Lipschitz with the median $-Mf$. The first bound for $-f$ is $\mu(-f \ge -Mf + t) \le \alpha(t)$, which is the second bound for $f$. The set $\{ \lvert f - Mf \rvert \ge t \}$ is the union of the two sets, and this gives the third bound.
2. The function $f/L$ is $1$-Lipschitz with the median $Mf/L$. So $\mu(\lvert f - Mf \rvert \ge t) \le 2\alpha(t/L)$.
3. Let $m < m'$ be medians, and suppose that $m' - m \ge Lt$. Then $\frac12 \le \mu(f \ge m') \le \mu(f \ge m + Lt) \le \alpha(t) < \frac12$, a contradiction.
:::

::: solution exr:cms-great-subspheres
1. Let $\eta$ be the projection of $\xi$ to $V$. If $\eta = 0$, then $d(\xi, V) = 1$ and each point of $S_V$ has the distance $\sqrt2$ from $\xi$. Let $\eta \ne 0$, and let $\varphi \in [0, \frac\pi2)$ be the angle between $\xi$ and $\eta$. Then $d(\xi, V) = \sin\varphi$, and the point $\eta/\lvert \eta \rvert$ of $S_V$ has the distance $2\sin\frac\varphi2$ from $\xi$. Since $\cos\frac\varphi2 \ge \frac1{\sqrt2}$,
$$ \sin\varphi = 2\sin\tfrac\varphi2 \cos\tfrac\varphi2 \ge \sqrt2 \, \sin\tfrac\varphi2 , \qquad \text{so} \quad 2\sin\tfrac\varphi2 \le \sqrt2 \sin\varphi . $$
2. The function $f(\xi) = d(\xi, V)$ is $1$-Lipschitz, and $\mathbb{E} f(\theta) \le (\mathbb{E} f(\theta)^2)^{1/2} = \sqrt{k/n}$ by @ex:cms-subspace. By part 1 the event is contained in $\{ f \ge \sqrt{k/n} + t \} \subseteq \{ f - \mathbb{E} f(\theta) \ge t \}$. Now use the bound for one tail in @thm:cms-sphere.
3. Take $t = 0.02$. The probability is at most $e^{-400/(9\pi^2)} < 0.012$, and $\delta = \sqrt2(\sqrt{0.001} + 0.02) < 0.0731$.
:::

::: solution exr:cms-psi2-lipschitz
1. Statement (4) of @thm:sgv-equivalence holds for $f(g) - \mathbb{E} f(g)$ with $K = \frac{\pi L}{2\sqrt2}$. So the norm is at most $\frac4{\sqrt3} K = \pi\sqrt{2/3} \, L < 2.57 L$.
2. For $f(x) = x_1$ and $L = 1$ the norm is $\lVert g_1 \rVert_{\psi_2} = \sqrt{8/3}$.
3. By @thm:cms-sphere statement (1) of @thm:sgv-equivalence holds with $K^2 = \frac{9\pi^2}n$. So the norm is at most $\sqrt3 K = \frac{3\sqrt3 \, \pi}{\sqrt n}$.
:::

::: solution exr:cms-l1-norm
1. $\mathbb{E} \lvert g_1 \rvert = \sqrt{2/\pi}$ and $\mathbb{E} g_1^2 = 1$. So $\mathbb{E} Y = \sqrt{2/\pi} \, n$ and $\operatorname{Var} Y = (1 - \frac2\pi)n$. The ratio is $\sqrt{\frac\pi2 - 1}/\sqrt n = 0.756/\sqrt n$. For $n = 1{,}000$ this is $0.024$, as in @fig:cms-lp.
2. The least constant is $\sqrt n$ by @exr:cms-which-lipschitz. @thm:cms-gauss with $L^2 = n$ and $t = \varepsilon \, \mathbb{E} Y$ gives the exponent $\frac{2t^2}{\pi^2n} = \frac{4\varepsilon^2n}{\pi^3}$ for each tail.
3. By part 4 of @prop:sgv-norm $\lVert \lvert g_i \rvert - \mathbb{E} \lvert g_i \rvert \rVert_{\psi_2} \le 2\sqrt{8/3}$. So @thm:sgv-hoeffding with $\sum K_i^2 = \frac{32n}3$ gives the exponent
$$ \frac{3t^2}{128n} = \frac{3\varepsilon^2n}{64\pi} = 0.0149 \, \varepsilon^2n . $$
The theorem on Lipschitz functions gives $\frac4{\pi^3}\varepsilon^2n = 0.129 \, \varepsilon^2n$, which is better by the factor $8.6$. Both have the right order in $\varepsilon$ and $n$.
:::

::: solution exr:cms-signs
1. The rows are independent, so the variables are independent. We have $\mathbb{E} \langle r_i, x \rangle^2 = \sum_j x_j^2 = 1$, because the mixed terms have the mean $0$. By @eq:sgv-signs $\lVert \langle r_i, x \rangle \rVert_{\psi_2} \le \sqrt{8/3}$, so @lem:sgv-product gives $\lVert \langle r_i, x \rangle^2 \rVert_{\psi_1} \le \frac83$. Centring gives at most the factor $2$ (see the text after @def:sgv-psi1).
2. $\lvert Ax \rvert^2 - 1 = \sum_{i=1}^m \frac1m (\langle r_i, x \rangle^2 - 1)$. Use @eq:sgv-bernstein-weights with $K = \frac{16}3$, $a_i = \frac1m$ and $t = \varepsilon$. The exponent is the smaller one of $\frac{\varepsilon^2m}{4K^2} = \frac{9\varepsilon^2m}{1024}$ and $\frac{\varepsilon m}{2K} = \frac{96\varepsilon m}{1024}$. For $\varepsilon < 1$ it is the first one.
3. If $\lvert z^2 - 1 \rvert < \varepsilon$ for $z \ge 0$, then $\lvert z - 1 \rvert \le \lvert z - 1 \rvert (z + 1) < \varepsilon$. For $x_i = x_j$ there is nothing to prove. For the other pairs apply part 2 to the unit vector $\frac{x_i - x_j}{\lvert x_i - x_j \rvert}$. By the union bound @eq:cms-distances fails with at most the probability $N^2 e^{-9\varepsilon^2m/1024}$. This is at most $\frac1N$ if $m \ge \frac{1024}3 \varepsilon^{-2} \log N$, so $C = 342$ is enough. The proof does not use $m \le n$. For $m > n$ the statement is true, but such a map does not reduce the dimension.
:::

::: solution exr:cms-exponent
1. By @prop:rvd-gallery $\mathbb{E}\theta_1^2 = \frac1n$, and $\mathbb{E}\theta_1 = 0$. So
$$ \frac1n = \int_0^\infty 2t \, \mathbb{P}(\lvert \theta_1 \rvert \ge t) \, dt \le \int_0^\infty 4te^{-at^2} \, dt = \frac2a . $$
2. Fix $s > 0$. By the hypothesis with $t = s/\sqrt n$, $\mathbb{P}(\lvert \sqrt n \, \theta_1 \rvert \ge s) \le 2e^{-a_ns^2/n}$. By @thm:rvd-maxwell the left side tends to $2(1 - \Phi(s)) > 0$. So $\limsup \frac{a_n}n \le -\frac1{s^2} \log(1 - \Phi(s))$ for each $s > 0$. The density of $N(0, 1)$ decreases on $[s, s + 1]$, so $1 - \Phi(s) \ge \frac1{\sqrt{2\pi}} e^{-(s+1)^2/2}$. Therefore
$$ \limsup_{n \to \infty} \frac{a_n}n \le \frac{(s + 1)^2 + \log(2\pi)}{2s^2} \to \frac12 \qquad (s \to \infty) . $$
:::

::: solution exr:cms-two-sets
1. Let $f(\xi) = d(\xi, A)$ and $\kappa = \mathbb{E} f(\theta)$. By @thm:cms-sphere the set $D = \{ \lvert f - \kappa \rvert \ge \delta \}$ has at most the measure $2e^{-cn\delta^2}$. So $A$ and $B$ are not contained in $D$. There is an $a' \in A$ with $\lvert 0 - \kappa \rvert < \delta$, so $\kappa < \delta$. There is a $b \in B$ with $f(b) < \kappa + \delta < 2\delta$. By the definition of the distance some $a \in A$ has $\lvert a - b \rvert < 2\delta$.
2. Let $B$ be the complement of $A_{2\delta}$. All its points have at least the distance $2\delta$ from $A$. So part 1 is not possible for $A$ and $B$, and $\sigma_{n-1}(B) \le 2e^{-cn\delta^2}$.
:::

::: solution exr:cms-average-lipschitz
1. Jensen's inequality for $\lvert \cdot \rvert^p$ in @eq:cms-path gives
$$ \lvert f(g) - f(h) \rvert^p \le \frac2\pi \int_0^{\pi/2} \Big( \frac\pi2 \Big)^p \lvert \langle \nabla f(g_\varphi), \dot g_\varphi \rangle \rvert^p \, d\varphi . $$
Take the mean and exchange it with the integral. For a fixed $\varphi$ and a fixed value $v$ of $\nabla f(g_\varphi)$, $\langle v, \dot g_\varphi \rangle$ has the law of $\lvert v \rvert Z$. So the mean of the integrand is $\big( \frac\pi2 \big)^p \, \mathbb{E} \lvert Z \rvert^p \, \mathbb{E} \lvert \nabla f(g_\varphi) \rvert^p$, and $g_\varphi$ has the law of $g$.
2. By part 1 and Tonelli's theorem $\mathbb{E} \lvert f(g) - f(y) \rvert^p < \infty$ for almost every $y$. Take one such $y$. Then $f(g)$ has a finite $p$-th moment, so it is integrable. For a fixed value of $g$ the variable $f(g) - \mathbb{E} f(h)$ is the mean of $f(g) - f(h)$ over $h$. So by Jensen's inequality $\mathbb{E} \lvert f(g) - \mathbb{E} f(g) \rvert^p \le \mathbb{E} \lvert f(g) - f(h) \rvert^p$. Markov's inequality for the $p$-th power gives the claim.
3. Here $\lvert \nabla f(g) \rvert^4 = 16 \lvert g \rvert^4$, $\mathbb{E} \lvert g \rvert^4 = n^2 + 2n$ and $\mathbb{E} Z^4 = 3$. The bound is
$$ \frac{\pi^4}{16} \cdot 3 \cdot \frac{16(n^2 + 2n)}{\delta^4n^4} = \frac{3\pi^4(n + 2)}{\delta^4n^3} . $$
It has the order $n^{-2}$. The bound tends to $0$, but only like a power of $n$. For this function @eq:sgv-chi-squared gives an exponential bound.
:::

::: solution exr:cms-second-moment
1. By @exr:cms-average-lipschitz with $p = 2$, $f(g)$ has a finite second moment, and $\mathbb{E}(f(g) - f(h))^2 \le \frac{\pi^2}4 \, \mathbb{E} \lvert \nabla f(g) \rvert^2$, since $\mathbb{E} Z^2 = 1$. The left side is $2\operatorname{Var} f(g)$, because $f(g)$ and $f(h)$ are independent with the same law.
2. The functions $f_\varepsilon$ of @lem:cms-smoothing have $\lvert \nabla f_\varepsilon \rvert \le L$, so $\operatorname{Var} f_\varepsilon(g) \le \frac{\pi^2}8 L^2$. Since $\lvert f_\varepsilon - f \rvert \le \varepsilon L \sqrt n$ everywhere, the variances tend to $\operatorname{Var} f(g)$ as $\varepsilon \to 0$.
3. For $f(x) = x_1$ the variance is $1$ and the right side is $\frac{\pi^2}8 = 1.23$. For $f(x) = \lvert x \rvert^2$ the variance is $2n$, and the right side is $\frac{\pi^2}8 \cdot 4n = 4.93n$. The linear function shows that no constant below $1$ is possible. Chapter 5 proves the inequality with the constant $1$.
:::

::: solution exr:cms-extension-constant
1. Let $a = \lvert x \rvert$, $b = \lvert y \rvert$, and let $\varphi$ be the angle between $x$ and $y$. Then
$$ \lvert x - y \rvert^2 - b^2 \Big\lvert \frac xa - \frac yb \Big\rvert^2 = (a^2 + b^2 - 2ab\cos\varphi) - (2b^2 - 2b^2\cos\varphi) = (a - b)(a + b - 2b\cos\varphi) . $$
The last factor is at least $a - b$, so the product is at least $(a - b)^2 \ge 0$. There is equality exactly for $a = b$.
2. For $\xi \in S^{n-1}$ we have $\lvert f(\xi) \rvert \le \mathbb{E} \lvert \xi - \theta \rvert \le (\mathbb{E} \lvert \xi - \theta \rvert^2)^{1/2}$. Here $\mathbb{E} \lvert \xi - \theta \rvert^2 = 2 - 2\,\mathbb{E}\langle \xi, \theta \rangle = 2$. In the proof of @thm:cms-sphere the first term is then at most $\sqrt2 \, \lvert x - y \rvert$. The second one is at most $\lvert x - y \rvert$ by part 1, and for $y = 0$ we have $\lvert F(x) \rvert \le \sqrt2 \lvert x \rvert$.
3. With $L$ in the place of $3$ the proof gives $c = \frac1{L^2\pi^2}$. For $L = 1 + \sqrt2$ this is $\frac1{(3 + 2\sqrt2)\pi^2} = 0.0174$ in place of $0.0113$.
4. Polar coordinates give $w(r)^n = na \int_0^r s^{n-1} e^{-s^2/2} \, ds$. The factor $e^{-s^2/2}$ is between $e^{-r^2/2}$ and $1$, which gives the two bounds. So $w(r)/r \le a^{1/n}$. Differentiate $w^n$ and use the lower bound:
$$ w'(r) = \frac{a \, r^{n-1} e^{-r^2/2}}{w(r)^{n-1}} \le a^{1/n} \exp\Big( -\frac{r^2}2 + \frac{(n-1) r^2}{2n} \Big) \le a^{1/n} . $$
At $x \ne 0$ the derivative of $F$ is a symmetric matrix. It has the eigenvalue $w'(\lvert x \rvert)$ for the direction $x$ and $w(\lvert x \rvert)/\lvert x \rvert$ for the directions orthogonal to $x$. So its operator norm is at most $a^{1/n}$. Take a segment that does not meet $0$. By the mean value inequality (@thm:mean-value-inequality) the images of its ends have at most the distance $a^{1/n}$ times its length. Since $F$ is continuous, a limit along the segment gives this also for a segment with one end at $0$. Split a segment through $0$ at the point $0$ and add the two estimates.

It remains to bound $a$. For $x > 0$ we have $\Gamma(x + 1) \ge \int_x^\infty s^x e^{-s} \, ds \ge x^x e^{-x}$. By @prop:cvar-sphere-area $\omega_n = \pi^{n/2}/\Gamma(\frac n2 + 1) \le (2\pi e/n)^{n/2}$, so $a^{1/n} \le \sqrt{e/n}$.
:::

::: solution exr:cms-two-point
The proof follows [@benyamini1984]. The reflection $\rho$ keeps distances and the measure $\sigma$ (@thm:cvar-polar).

1. The sets $A$, $\rho A$ and $S_+$ are closed, so $A^u$ is closed. For a point $x$ with $\langle x, u \rangle > 0$ look at the pair $\{ x, \rho x \}$. The sets $A$ and $A^u$ have the same number of points in it. So $\mathbf{1}_A(x) + \mathbf{1}_A(\rho x) = \mathbf{1}_{A^u}(x) + \mathbf{1}_{A^u}(\rho x)$. Integrate over these $x$. The set $\langle x, u \rangle = 0$ does not change.

2. For $x, y \in S_+$ we have $\langle x, \rho y \rangle = \langle x, y \rangle - 2\langle x, u \rangle \langle y, u \rangle$, so $\lvert x - \rho y \rvert^2 - \lvert x - y \rvert^2 = 4\langle x, u \rangle\langle y, u \rangle \ge 0$.

Now let $x \in (A^u)_{\le t}$. The set $A^u$ is compact, so there is a $y \in A^u$ with $\lvert x - y \rvert \le t$. In each case below we show that $x$ is in $(A_{\le t})^u$.

*Both $y$ and $\rho y$ are in $A$.* Since $\lvert \rho x - \rho y \rvert = \lvert x - y \rvert$, both $x$ and $\rho x$ are in $A_{\le t}$. So $x \in A_{\le t} \cap \rho A_{\le t}$.

*Exactly one of them is in $A$, and $x \in S_+$.* Then $y \in S_+$. If $y \in A$, then $x \in A_{\le t}$. If $\rho y \in A$, then $\rho x \in A_{\le t}$. In both cases $x \in S_+ \cap (A_{\le t} \cup \rho A_{\le t})$.

*Exactly one of them is in $A$, and $x \notin S_+$.* Then $y$ and $\rho x$ are in $S_+$. By the first claim $\lvert \rho x - y \rvert \le \lvert \rho x - \rho y \rvert = \lvert x - y \rvert \le t$. So $x$ and $\rho x$ are both within $t$ of $y$, and after a reflection both are within $t$ of $\rho y$. One of $y$ and $\rho y$ is in $A$, so $x \in A_{\le t} \cap \rho A_{\le t}$.

The set $A_{\le t}$ is closed, so part 1 gives $\sigma((A^u)_{\le t}) \le \sigma((A_{\le t})^u) = \sigma(A_{\le t})$.

3. The class contains $A$. Let $M$ be the supremum of $\sigma(C \cap B)$ over $\mathcal{C}$, and let $C_k \in \mathcal{C}$ with $\sigma(C_k \cap B) \to M$. The functions $f_k = d(\cdot, C_k)$ are $1$-Lipschitz with values in $[0, 2]$. By @thm:asc-arzela-ascoli a subsequence converges uniformly to a function $f$. We keep the notation $f_k$ for it. Let $C = \{ f = 0 \}$, a closed set.

Let $\delta > 0$. For large $k$ we have $\lvert f_k - f \rvert \le \delta$ everywhere, so $C_k \subseteq \{ f \le \delta \}$. This gives $\sigma(\{ f \le \delta \}) \ge \sigma(A)$, and for $\delta \to 0$ we get $\sigma(C) \ge \sigma(A)$. In particular $C$ is not empty. In the same way $\sigma(C \cap B) \ge M$.

Let $t \ge 0$ and $x \in C_{\le t}$. There is a $y \in C$ with $\lvert x - y \rvert \le t$. For large $k$, which does not depend on $x$, $f_k(x) \le f_k(y) + t \le t + \delta$. So $C_{\le t} \subseteq (C_k)_{\le t + \delta}$ and $\sigma(C_{\le t}) \le \sigma(A_{\le t + \delta})$. The sets $A_{\le t + \delta}$ decrease to $A_{\le t}$ as $\delta \to 0$. So $\sigma(C_{\le t}) \le \sigma(A_{\le t})$. For $t = 0$ this gives $\sigma(C) \le \sigma(A)$. So $C \in \mathcal{C}$, and $\sigma(C \cap B) = M$.

4. *The difference has the measure $0$.* Suppose that $\sigma(B \setminus C) > 0$. Since $\sigma(B) = \sigma(C)$, also $\sigma(C \setminus B) > 0$. The cones over these two sets have a positive volume. By Lebesgue's density theorem (@thm:ldiff-density) almost all their points are points of density. Let $K = \{ r\xi : 0 < r \le 1, \ \xi \in E \}$ be a cone, and let $0 < r < 1$. Multiplication by $\frac1{2r}$ sends the points of $K$ near $r\xi$ exactly to the points of $K$ near $\frac12\xi$, because both points have a length below $1$. So if $r\xi$ is a point of density of $K$, then so is $\frac12\xi$. Therefore there are $x \in C \setminus B$ and $y \in B \setminus C$ such that $\frac12x$ and $\frac12y$ are points of density of the two cones.

We have $\langle x, e \rangle < s \le \langle y, e \rangle$. Let $u = (y - x)/\lvert y - x \rvert$. Then $\langle u, e \rangle > 0$, $\rho x = y$ because $\lvert x \rvert = \lvert y \rvert$, and $\langle y, u \rangle = (1 - \langle x, y \rangle)/\lvert y - x \rvert > 0$. The map $\rho$ is linear and keeps distances. So $\frac12y$ is a point of density of the cone over $\rho(C \setminus B)$ and of the cone over $B \setminus C$. In a small ball around $\frac12y$ each of the two cones has more than half of the volume. So their intersection has a positive volume, also inside $\{ \langle \cdot, u \rangle > 0 \}$. This means that the set
$$ Z = \{ z : \langle z, u \rangle > 0 , \ z \in B \setminus C , \ \rho z \in C \setminus B \} $$
has a positive measure.

Compare $C$ with $C^u$ on a pair $\{ z, \rho z \}$ with $\langle z, u \rangle > 0$. Since $\langle z, e \rangle - \langle \rho z, e \rangle = 2\langle z, u \rangle\langle u, e \rangle > 0$, $\rho z \in B$ implies $z \in B$. So $C^u$ has at least as many points of the pair in $B$ as $C$. For $z \in Z$ the set $C$ has no point of the pair in $B$, and $C^u$ has the point $z$. So $\sigma(C^u \cap B) \ge \sigma(C \cap B) + \sigma(Z) > M$. But $C^u \in \mathcal{C}$ by parts 1 and 2, a contradiction.

*The set $C$ contains $B$.* Since $0 < \sigma(B) < 1$, we have $-1 < s < 1$. The set $\{ \langle \xi, e \rangle > s \} \setminus C$ is open in the sphere and has the measure $0$, so it is empty. $B$ is the closure of $\{ \langle \xi, e \rangle > s \}$ and $C$ is closed, so $B \subseteq C$.

5. For a closed set $A$ part 4 gives $\sigma(B_{\le t}) \le \sigma(C_{\le t}) \le \sigma(A_{\le t})$ for all $t \ge 0$. Now let $A$ be a Borel set. The measure $\sigma$ is finite on the compact sphere, so it is inner regular (@thm:rmk-regular, @prop:rmk-inner-finite). So there are closed sets $A_k \subseteq A$ with $\sigma(A_k) > 0$ and $\sigma(A_k) \to \sigma(A)$. Let $B_k = \{ \langle \xi, e \rangle \ge s_k \}$ have the measure $\sigma(A_k)$. The measure of $\{ \langle \xi, e \rangle \ge s' \}$ is continuous and strictly decreasing in $s' \in [-1, 1]$. So $s_k \ge s$ and $s_k \to s$.

Let $x \in B_t$. There is a $y \in B$ with $\lvert x - y \rvert < t$. Since $B$ is the closure of $\{ \langle \xi, e \rangle > s \}$, we can choose $y$ in this open set. So for large $k$ we have $y \in B_k$ and $\lvert x - y \rvert \le t - \frac1k$. This means that each point of $B_t$ is in $(B_k)_{\le t - 1/k}$ for all large $k$. By dominated convergence
$$ \sigma(B_t) \le \liminf_{k \to \infty} \sigma\big( (B_k)_{\le t - 1/k} \big) \le \liminf_{k \to \infty} \sigma\big( (A_k)_{\le t - 1/k} \big) \le \sigma(A_t) . $$
:::

::: solution exr:cms-least-dimension
1. We ran `Keeps` for $m = 100, 120, \ldots, 220$ with $50$ projections for each $m$. The shares are $0$, $0.02$, $0.22$, $0.62$, $0.96$, $1$ and $1$. They are not independent, because one run of the projection uses the same basis vectors for every $m$. The least $m$ for one half is near $160$, and for nearly all projections it is near $180$. The points and the projections are random, so another run can move the results by one step.
2. The bound is $24 \cdot 25 \cdot \log 100 = 2{,}763$. It is more than ten times too large. It is even above $n$, so it gives no smaller dimension here. The bound has to hold for all sets of $100$ points and with the probability $0.99$, and the union bound and the bound for one vector both lose something.
3. There are $4{,}950$ distances and two signs, so take the maximum of $9{,}900$ errors. By @prop:sgv-maximum the mean of the maximum is at most $\sqrt{2 \log 9{,}900} = 4.29$ standard deviations. The equation $\frac15 = 4.29 \sqrt{(1 - m/n)/(2m)}$ with $n = 1{,}000$ has the solution $m = 187$. This is above the $160$ of part 1, because $4.29$ is only an upper bound for the mean. With the mean $3.86$ in the table of @sec:cms-computing for $10{,}000$ variables the solution is $157$. Both are predictions and not proofs, because the errors are only approximately Gaussian.
:::

::: solution exr:cms-lean-direction
Both sides are not negative, so it is enough to compare the squares. With $a = \lvert x \rvert$, $b = \lvert y \rvert$ and $q = \langle x, y \rangle/(ab) \le 1$, the difference of the squares is $(a - b)^2 + 2(ab - 1)(1 - q) \ge 0$.

```lean
open scoped RealInnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {x y : E}
    (hx : 1 ≤ ‖x‖) (hy : 1 ≤ ‖y‖) :
    ‖‖x‖⁻¹ • x - ‖y‖⁻¹ • y‖ ≤ ‖x - y‖ := by
  have ha : 0 < ‖x‖ := by linarith
  have hb : 0 < ‖y‖ := by linarith
  have h1 : ‖‖x‖⁻¹ • x‖ = 1 := by
    rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ ha.ne']
  have h2 : ‖‖y‖⁻¹ • y‖ = 1 := by
    rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hb.ne']
  have hp : ⟪x, y⟫ ≤ ‖x‖ * ‖y‖ := real_inner_le_norm x y
  have hq : ‖x‖⁻¹ * (‖y‖⁻¹ * ⟪x, y⟫) = ⟪x, y⟫ / (‖x‖ * ‖y‖) := by
    field_simp
  have hab : 1 ≤ ‖x‖ * ‖y‖ := one_le_mul_of_one_le_of_one_le hx hy
  have hr : ⟪x, y⟫ / (‖x‖ * ‖y‖) ≤ 1 := (div_le_one (by positivity)).2 hp
  have hs : ⟪x, y⟫ / (‖x‖ * ‖y‖) * (‖x‖ * ‖y‖) = ⟪x, y⟫ :=
    div_mul_cancel₀ _ (by positivity)
  refine le_of_sq_le_sq ?_ (norm_nonneg _)
  rw [norm_sub_sq_real, norm_sub_sq_real, h1, h2, real_inner_smul_left,
    real_inner_smul_right, hq]
  nlinarith [sq_nonneg (‖x‖ - ‖y‖), mul_nonneg (sub_nonneg.2 hab) (sub_nonneg.2 hr)]
```
:::
