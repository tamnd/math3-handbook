---
title: Solutions
---

## Check yourself

::: answer chk:dnkc-opening
1. For two of them. All values of one sample must lie below those of the other one.
2. Two values can then be equal. The order does not say which one comes first, and both functions can jump at the same point.
3. We get $x = \frac{28}{200} \sqrt{100} = 1.4$.
:::

::: answer chk:dnkc-glivenko
1. The largest of finitely many sequences that go to $0$ goes to $0$. For infinitely many brackets this can fail.
2. The law that gives equal masses to the $X_i$ with $F(X_i) \le M$, where equal points add their masses. Under this law $\lVert F \rVert_{Q,2} \le M$, so the radius $\varepsilon \lVert F \rVert_{Q,2}$ is at most $\varepsilon M$. Under $P_n$ one large value of $F$ can make the radius large.
3. Yes. The set $[0, 2\pi]$ is compact, the function is continuous in $\theta$, and its absolute value is at most $1$. @ex:dnkc-criteria applies.
:::

::: answer chk:dnkc-weak
1. For all maps for which each $h(X_n)$ is measurable, for example for the Borel measurable ones.
2. Finitely many balls cover $T$, so the finite vector at their centers comes close to the whole path.
3. No. For $n \delta > 2 \pi$ each interval of a length below $\delta$ and near $\delta$ has a full wave, so $w_\delta(X_n) = 2$.
:::

::: answer chk:dnkc-donsker
1. We have $P(f + c)(g + c) - P(f + c) \, P(g + c) = P f g - P f \, P g$, since all other terms cancel.
2. In Step 3, for the law $R$ with the density $F^2 / Q F^2$ for $Q$.
3. Yes. The class has the VC dimension $4$ (P8, Section 9.3) and the envelope $1$. Rectangles with rational sides that shrink to a given one show that it follows the rule for suprema.
:::

::: answer chk:dnkc-kolmogorov
1. The word begins with $-$ and has the length $4$. The path lies in $B_1, \ldots, B_4$ and in $A_1, A_2, A_3$, which are $7$ sets. The sum of the signs is $0 + 1 = 1$.
2. For equal sizes the sum of the steps is $0$, and all paths have the same chance. So the count gives the exact law. For one sample there is no such count.
3. We get $x = 0.2 \sqrt{80 \cdot 120 / 200} = 1.3856$ and $1 - K(x) = 0.0430$.
:::

::: answer chk:dnkc-functional-delta
1. In the theorem $h_n = r_n (T_n - \theta)$ changes with $n$, and only its limit is fixed. The paths $\sqrt n \, (F_n - F)$ have jumps, so they are not in $\mathbb{D}_0$.
2. In $h_j(y) = h(q(u)) + o(1)$: the point $y$ depends on $j$ and goes to $q(u)$ uniformly in $u$.
3. Here $f = 1$, so the limit is $-B(\frac12)$ with the variance $\frac12 - \frac14 = \frac14$.
:::

::: answer chk:dnkc-m-estimators
1. Step 1, since @eq:dnkc-size needs $P (\delta L)^2 < \infty$. Then Steps 2 and 3 fail too.
2. Condition 3. For $\lvert \theta \rvert \le 1$ the interval $[\theta - 2, \theta + 2]$ lies in $[-3, 3]$, so $P m_\theta$ is constant there and $V = 0$.
3. The rate: Step 2 gives $\sqrt n \, (\hat\theta_n - \theta_0) = O_P(1)$. It does not give the limit law.
:::

::: answer chk:dnkc-rates
1. In the sum of the bounds $\frac8c 2^{(\alpha - 2) j}$ over the shells.
2. Let $d' = \sqrt d$. Then condition 1 holds for $d'$ with the square, and the set $d' \le \delta$ is the set $d \le \delta^2$, with the bound $\omega_n(\delta^2) = \delta$. So $d'(\hat\theta_n) = O_P(n^{-1/2})$ and $d(\hat\theta_n) = O_P(1/n)$.
3. The density jumps at $-1$ and $1$, so it is not continuous near $\theta_0 \pm 1$. We have $P m_\theta = 1 - \frac12 \lvert \theta \rvert$ for $\lvert \theta \rvert \le 2$, so $\theta_0 = 0$. This maximum is a corner, as in question 2.
:::

::: answer chk:dnkc-computing
1. We get $\frac{\sqrt{2\pi}}{0.5} e^{-\pi^2 / 2} = 0.0361$.
2. The values $(X_i - \bar X)/s$ do not change if we shift the data and multiply them by a positive number, and $\hat D$ depends on them only.
3. We get $\sqrt{\ln 40 / 800} = 0.0679$, one half of $0.1358$.
:::

## Exercises

::: solution exr:dnkc-three-atoms
Up to null sets there are four functions, for $t < 0$, $0 \le t < 1$, $1 \le t < 2$ and $t \ge 2$. Their means are $0$, $\frac12$, $\frac34$ and $1$. The means of the functions in one bracket differ by at most $P(u - l)$.

For $\varepsilon = \frac14$ no bracket holds two of the four kinds, so we need at least $4$. The brackets from $\mathbf{1}_{(-\infty, a]}$ to $\mathbf{1}_{(-\infty, b)}$ with $(a, b) = (0, 1)$, $(1, 2)$, $(2, \infty)$ and the bracket from $0$ to $\mathbf{1}_{(-\infty, 0)}$ have $P(u - l) = 0$ and contain the whole class. So the number is $4$.

For $\varepsilon = 0.3$ one bracket from $\mathbf{1}_{(-\infty, 0]}$ to $\mathbf{1}_{(-\infty, 2)}$ with $P(u - l) = \frac14$ holds the second and the third kind. The means $0$, $\frac12$ and $1$ differ by more than $0.3$, so three brackets are needed. The number is $3$.
:::

::: solution exr:dnkc-bridge-covariance
For $s \le t$ we have $f_s f_t = f_s$, so the covariance is $P f_s - P f_s \, P f_t = s - s t$. In general it is $\min(s, t) - s t$. For the Brownian motion
$$ \operatorname{Cov}(W_s - s W_1, W_t - t W_1) = \min(s, t) - s t - s t + s t = \min(s, t) - s t . $$
Both processes are Gaussian with the mean $0$, so all their vectors have the same laws. The variance $t (1 - t)$ is largest at $t = \frac12$, where it is $\frac14$.
:::

::: solution exr:dnkc-size-three
With $\binom63 = 20$, $\binom64 = 15$, $\binom65 = 6$ and $\binom66 = 1$ we get
$$ \begin{aligned} P(D \ge \tfrac13) &= \tfrac{2}{20} (15 - 6 + 1) = 1 , \\ P(D \ge \tfrac23) &= \tfrac{2}{20} \cdot 6 = 0.6 , \\ P(D \ge 1) &= \tfrac2{20} = 0.1 . \end{aligned} $$
So $D$ is $\frac13$, $\frac23$ and $1$ with the chances $0.4$, $0.5$ and $0.1$. The distance is $1$ for the two orders $XXXYYY$ and $YYYXXX$.
:::

::: solution exr:dnkc-rational-intervals
Let $\varepsilon > 0$. Around each $X_i$ take an interval with rational ends and a length of at most $\frac\varepsilon n$. The union $A$ of these $n$ intervals has $P_n(A) = 1$ and $P(A) \le \varepsilon$. So the supremum is at least $1 - \varepsilon$ for every $\varepsilon$. It is at most $1$, since $P_n(A)$ and $P(A)$ lie in $[0, 1]$.

It is not reached, apart from a null set. The value $1$ needs $P_n(A) = 1$ and $P(A) = 0$, or $P_n(A) = 0$ and $P(A) = 1$. In the first case $A$ is a finite set of rational points and holds all data, which has the chance $0$. In the second case $[0, 1] \setminus A$ is a finite set of rational points, and the same holds.
:::

::: solution exr:dnkc-finite
*With the theorem.* A finite class follows the rule for suprema with the envelope $F = \max_i \lvert f_i \rvert$, and $P F^2 \le \sum_i P f_i^2 < \infty$. All covering numbers are at most $m$, so $H(\varepsilon) \le \ln m$ and $J(1) \le \sqrt{\ln m}$.

*With the central limit theorem.* The space $\ell^\infty(\mathcal{F})$ is $\mathbb{R}^m$ with the largest absolute value as the norm. The map $G_n$ is a random vector. So the convergence of @def:dnkc-weak is the usual one, and @thm:lind-multivariate gives the limit $N(0, \Sigma)$ with $\Sigma_{ij} = P f_i f_j - P f_i \, P f_j$, the law of the $P$-bridge. A finite set is totally bounded for the distance that is $1$ for any two different points, and all functions on it are uniformly continuous.
:::

::: solution exr:dnkc-union
Let $\mathcal{H} = \mathcal{F} \cup \mathcal{G}$. The union of the two countable subclasses gives the rule for suprema for $\mathcal{H}$, and the sum of the two envelopes is a square integrable envelope.

Let $\rho_1$ and $\rho_2$ be the distances for $\mathcal{F}$ and $\mathcal{G}$ from @def:dnkc-donsker. On $\mathcal{H}$ let $\rho$ be $\min(\rho_1, 1)$ for two points of $\mathcal{F}$, $\min(\rho_2, 1)$ for two points of $\mathcal{G} \setminus \mathcal{F}$, and $1$ otherwise. This is a distance: if the three points of a triangle inequality do not lie in one part, then one term on the right is $1$, and the left side is at most $1$. For $\rho$ the set $\mathcal{H}$ is totally bounded, since both parts are.

By the converse after @thm:dnkc-criterion $G_n$ is asymptotically equicontinuous on $\mathcal{F}$ for $\rho_1$ and on $\mathcal{G}$ for $\rho_2$. For $\delta < 1$ two points with $\rho < \delta$ lie in the same part. So the largest change on $\mathcal{H}$ is at most the larger one of the two largest changes, and $G_n$ is asymptotically equicontinuous on $\mathcal{H}$. The vectors converge by @thm:lind-multivariate. By @thm:dnkc-criterion $G_n \Rightarrow G_P$ in $\ell^\infty(\mathcal{H})$, and $G_P$ has its paths in $UC_\rho(\mathcal{H})$.
:::

::: solution exr:dnkc-one-side
1. In the proof of @thm:dnkc-two-samples the event is that the path touches the line at the height $k$. This is the set $A_1$. Reflect the part of the path after the first touch. This gives a one-to-one map onto the paths from $0$ to $2k$, and there are $\binom{2n}{n+k}$ of them.
2. Take uniform data and two samples of the same size $n$. As in the proof of @thm:dnkc-kolmogorov, $\sqrt{n/2} \, D^+ \Rightarrow \sup B$, since $z \mapsto \sup_t z(t)$ is continuous. For $x > 0$ let $k = \lceil x \sqrt{2n} \rceil$. Then $k^2/n \to 2 x^2$, and by @eq:dnkc-ratio and the line after it
$$ P \big( \sqrt{n/2} \, D^+ \ge x \big) = \binom{2n}{n+k} \Big/ \binom{2n}{n} \to e^{-2x^2} . $$
By @thm:wconv-portmanteau $P(\sup B \ge x) \ge e^{-2x^2}$ for the closed half-line, and for the open one $P(\sup B > y) \le e^{-2 y^2}$ for each $y > 0$. For $y < x$ we get $P(\sup B \ge x) \le P(\sup B > y) \le e^{-2y^2}$, and $y \to x$ gives $P(\sup B \ge x) = e^{-2x^2}$ for every $x > 0$. This is continuous in $x$, so also $P(\sup B > x) = e^{-2x^2}$.
:::

::: solution exr:dnkc-discs
*The dimension.* The complement of the disc with the center $c$ and the radius $r$ is the set where $\lvert x \rvert^2 - 2 \langle c, x \rangle + \lvert c \rvert^2 - r^2 > 0$. These functions lie in the linear space of dimension $4$ that $1$, $x_1$, $x_2$ and $\lvert x \rvert^2$ span. By @prop:vcu-linear the class of the complements has a VC dimension of at most $4$, and a class of sets and the class of the complements shatter the same points. By part 1 of @ex:dnkc-vc-classes the subgraphs of the indicators have a dimension of at most $4$.

*The rule for suprema.* Let a disc have the center $c$ and the radius $r \ge 0$. Choose rational centers $c_k$ with $\lvert c_k - c \rvert \le \frac1k$ and rational radii $r_k$ in $[r + \frac1k, r + \frac3k]$. The disc with $c_k$ and $r_k$ contains the given one. A point outside the given disc has a distance $r + \eta$ from $c$ with $\eta > 0$, so it lies outside the new discs for $\frac4k < \eta$. So the indicators converge at every point.

The envelope is $1$. @cor:dnkc-vc-donsker gives the claim.
:::

::: solution exr:dnkc-cramer-mises
Since $F$ is continuous, the variables $F(X_i)$ are uniform on $[0, 1]$. Let $U_n$ be their empirical distribution function. Almost surely $F_n = U_n \circ F$. So $C_n = \int_0^1 Z_n(t)^2 \, dt$ with $Z_n(t) = \sqrt n \, (U_n(t) - t)$. The bounded measurable functions form a closed subspace $\mathbb{D}$ of $\ell^\infty([0, 1])$ that contains all paths of $Z_n$ and $B$. The convergence $Z_n \Rightarrow B$ holds in $\mathbb{D}$ too, by part 3 of @lem:dnkc-portmanteau. On $\mathbb{D}$ the map $z \mapsto \int_0^1 z(t)^2 \, dt$ is continuous, since
$$ \Big\lvert \int_0^1 (y^2 - z^2) \, dt \Big\rvert \le \lVert y - z \rVert \, ( \lVert y \rVert + \lVert z \rVert ) . $$
@prop:dnkc-mapping gives the limit. For each $t$ the variable $n U_n(t)$ is binomial, so $E Z_n(t)^2 = t (1 - t)$. By Tonelli's theorem $E \, C_n = \int_0^1 t (1 - t) \, dt = \frac12 - \frac13 = \frac16$ for every $n$. The limit has the same mean, since $E B(t)^2 = t (1 - t)$.
:::

::: solution exr:dnkc-trimmed-mean
Let $\varphi$ be the quantile map of @lem:dnkc-quantile with $a = \alpha$ and $b = 1 - \alpha$, and let $\Lambda(g) = \frac{1}{1 - 2\alpha} \int_\alpha^{1-\alpha} g(u) \, du$. This is a continuous linear map on the measurable functions in $\ell^\infty([\alpha, 1 - \alpha])$, and $T = \Lambda \circ \varphi$. Since $\Lambda$ is linear and continuous, we may apply it to the quotient in @eq:dnkc-hadamard. So $T$ has the derivative $\Lambda \circ \varphi_F'$. With $u = F(y)$, $q = F^{-1}(\alpha)$ and $q' = F^{-1}(1 - \alpha)$
$$ T_F'(h) = - \frac{1}{1 - 2\alpha} \int_\alpha^{1 - \alpha} \frac{h(F^{-1}(u))}{f(F^{-1}(u))} \, du = - \frac{1}{1 - 2\alpha} \int_q^{q'} h(y) \, dy . $$
By @thm:dnkc-functional-delta the limit is $T_F'(B \circ F)$, and $\sqrt n \, (T(F_n) - T(F)) - T_F'(\sqrt n \, (F_n - F)) \to 0$ in probability. For one observation $x$ we have $\int_q^{q'} \mathbf{1}\{x \le y\} \, dy = q' - c(x)$, where $c(x) = \max(q, \min(q', x))$. So
$$ T_F' \big( \sqrt n \, (F_n - F) \big) = \frac{1}{1 - 2\alpha} \, \frac{1}{\sqrt n} \sum_{i=1}^n \big( c(X_i) - E c(X_1) \big) . $$
The limit law is $N(0, \sigma^2)$ with $\sigma^2 = \operatorname{Var} c(X_1) / (1 - 2\alpha)^2$, the variance of the data moved into $[q, q']$, over the square of the share that stays.

For $N(0, 1)$ and $\alpha = 0.1$ we have $q' = -q = 1.2816$, and with the density $\varphi_0$ of $N(0, 1)$ the variance is
$$ \sigma^2 = \frac{1 - 2\alpha - 2 q' \varphi_0(q') + 2 \alpha q'^2}{(1 - 2\alpha)^2} = 1.0604 . $$
The mean has the variance $1$, and the median $1.5708$.
:::

::: solution exr:dnkc-lipschitz-functions
Let $0 < \varepsilon \le 1$, $m = \lfloor 1/\varepsilon \rfloor$ and $t_i = i \varepsilon$ for $0 \le i \le m$. For $f \in \mathcal{F}$ let $k_i = \lfloor f(t_i)/\varepsilon \rfloor$. Then $k_0 = 0$. The numbers $f(t_i)/\varepsilon$ and $f(t_{i+1})/\varepsilon$ differ by at most $1$, so $\lvert k_{i+1} - k_i \rvert \le 1$. So there are at most $3^m \le 3^{1/\varepsilon}$ sequences $(k_0, \ldots, k_m)$.

For each sequence that occurs choose one $g \in \mathcal{F}$ that has it. Let $f$ have the same sequence as $g$. Then $\lvert f(t_i) - g(t_i) \rvert < \varepsilon$ for all $i$. Each $t \in [0, 1]$ has a $t_i \le t$ with $t - t_i \le \varepsilon$, so
$$ \lvert f(t) - g(t) \rvert \le \lvert f(t) - f(t_i) \rvert + \lvert f(t_i) - g(t_i) \rvert + \lvert g(t_i) - g(t) \rvert < 3 \varepsilon . $$
So $3^{1/\varepsilon}$ balls of radius $3 \varepsilon$ cover $\mathcal{F}$.

The class has the envelope $1$, since $\lvert f(t) \rvert \le t \le 1$. For every law $Q$ on $[0, 1]$ we have $\lVert f - g \rVert_{Q,2} \le \sup \lvert f - g \rvert$. So $H(\varepsilon) \le \frac{3 \ln 3}{\varepsilon}$ for $0 < \varepsilon \le 1$, and
$$ J(1) \le \sqrt{3 \ln 3} \int_0^1 \varepsilon^{-1/2} \, d\varepsilon = 2 \sqrt{3 \ln 3} < \infty . $$
The chosen functions for $\varepsilon = 1, \frac12, \frac13, \ldots$ form a countable subclass, and each $f \in \mathcal{F}$ is a uniform limit of them. So the rule for suprema holds, and @thm:dnkc-donsker applies. The VC dimension of the subgraphs is infinite here, so @cor:dnkc-vc-donsker does not help.
:::

::: solution exr:dnkc-jump
Here $F(t) = 0$ for $t < 0$ and $F(t) = \frac{1 + t}{2}$ for $0 \le t \le 1$. By @eq:dnkc-donsker-line and the continuous map $z \mapsto \sup_t z(t)$ the limit is $S = \sup_t B(F(t))$. The values of $F$ are $0$ and all points of $[\frac12, 1]$. Since $B(0) = B(1) = 0$, the limit is $S = \max_{1/2 \le u \le 1} B(u) \ge 0$. At the jump $t = 0$ the limit process has the value $B(\frac12)$ with the law $N(0, \frac14)$.

*A Brownian motion.* The process $(1 - u) \, W(u/(1-u))$ on $[0, 1)$ is Gaussian with continuous paths, and for $s \le u$ its covariance is $(1 - s)(1 - u) \frac{s}{1-s} = s (1 - u)$. So it has the law of $B$ on $[0, 1)$. With $r = \frac{u}{1-u}$ and $1 - u = \frac{1}{1 + r}$
$$ \begin{aligned} P(S \le x) &= P \big( W(r) \le x (1 + r) \text{ for all } r \ge 1 \big) , \\ P(\sup B > x) &= P \big( W(r) > x (1 + r) \text{ for some } r \ge 0 \big) . \end{aligned} $$

*A line.* For $a, x > 0$ the process $W(a r / x) \sqrt{x/a}$ is a Brownian motion too. So with $r = a r'/x$ and @exr:dnkc-one-side
$$ \begin{aligned} & P \big( W(r) > a + x r \text{ for some } r \ge 0 \big) \\ & \quad = P \big( W(r') > \sqrt{a x} \, (1 + r') \text{ for some } r' \ge 0 \big) = e^{-2 a x} . \end{aligned} $$

*The law.* Let $w = W(1)$, with the law $N(0, 1)$. After the time $1$ the process $W(1 + r) - w$ is a Brownian motion that does not depend on $w$. It must stay below $x (2 + r) - w = (2x - w) + x r$. For $w < 2x$ the chance is $1 - e^{-2x(2x - w)}$, and for $w \ge 2x$ it is $0$. With the density $\varphi_0$ of $N(0, 1)$
$$ \begin{aligned} P(S \le x) &= \int_{-\infty}^{2x} \varphi_0(w) \big( 1 - e^{-4x^2 + 2xw} \big) \, dw \\ &= \Phi(2x) - e^{-2x^2} \int_{-\infty}^{2x} \varphi_0(w - 2x) \, dw , \end{aligned} $$
since $\varphi_0(w) e^{2xw} = \varphi_0(w - 2x) e^{2x^2}$. The last integral is $\frac12$. So $P(S \le x) = \Phi(2x) - \frac12 e^{-2x^2}$.

For a continuous $F$ the chance above $x = 1.2239$ is $e^{-2x^2} = 0.05$. Here it is $1 - \Phi(2x) + \frac12 e^{-2x^2} = 0.0322$. The table for continuous laws gives a chance that is too large.
:::

::: solution exr:dnkc-regression-jump
Let $m_\theta(x, y) = - (y - \mathbf{1}\{x > \theta\})^2$. The estimator maximizes $P_n m_\theta$.

*The mean.* For $\theta > \theta_0$ the two criteria differ only for $\theta_0 < x \le \theta$. There $y = 1 + e$, and
$$ m_\theta - m_{\theta_0} = - (1 + e)^2 + e^2 = - (1 + 2e) . $$
For $\theta < \theta_0$ they differ only for $\theta < x \le \theta_0$. There $y = e$, and $m_\theta - m_{\theta_0} = - (e - 1)^2 + e^2 = - (1 - 2 e)$. Since $e$ does not depend on $X$ and has the mean $0$, in both cases $P(m_\theta - m_{\theta_0}) = - \lvert \theta - \theta_0 \rvert = - d(\theta)^2$. So condition 1 of @thm:dnkc-rate holds with $c = 1$ on all of $[0, 1]$, and we may take $\delta_0 = 1$.

*The process.* The set $d(\theta) \le \delta$ is $\lvert \theta - \theta_0 \rvert \le \delta^2$. Take first $\theta > \theta_0$. The functions are $g \, \mathbf{1}_{I_\theta}$ with $g = -(1 + 2e)$ and $I_\theta = (\theta_0, \theta]$. The envelope is $F_\delta = \lvert g \rvert \, \mathbf{1}_A$ with $A = (\theta_0, \theta_0 + \delta^2]$. Let $Q$ have $\lVert F_\delta \rVert_{Q,2} > 0$, and let $R$ be the law with the density $F_\delta^2 / Q F_\delta^2$ for $Q$. Then
$$ \lVert g \mathbf{1}_{I_\theta} - g \mathbf{1}_{I_{\theta'}} \rVert_{Q,2} = \lVert F_\delta \rVert_{Q,2} \, \lVert \mathbf{1}_{I_\theta} - \mathbf{1}_{I_{\theta'}} \rVert_{R,2} . $$
Of two intervals $I_\theta$ one contains the other, so their VC dimension is at most $1$, and by @eq:dnkc-subgraph-bound $H(\varepsilon) \le 7 \ln(4/\varepsilon)$ for $\varepsilon < 1$. By @eq:dnkc-size the mean of the supremum of $\lvert G_n(m_\theta - m_{\theta_0}) \rvert$ is at most a constant times $\lVert F_\delta \rVert_{P,2} \le \delta \, (E (1 + 2e)^2)^{1/2}$. The other side is the same with $1 - 2e$. So condition 2 holds with $\omega_n(\delta) = C \delta$ and $\alpha = 1$. Rational $\theta$ that go down to their limit give the rule for suprema.

*The rate.* Condition 3 holds for $r_n = \sqrt n / C$ with $C \ge 1$ and $n \ge C^2$. For condition 4, $P_n m_{\hat\theta_n} \ge P_n m_{\theta_0}$. For the consistency use $\delta = 1$: the mean of $\sup_\theta \lvert (P_n - P)(m_\theta - m_{\theta_0}) \rvert$ is at most $C / \sqrt n$. At $\hat\theta_n$ this supremum is at least $d(\hat\theta_n)^2$, so $d(\hat\theta_n) \to 0$ in probability. The theorem gives $\sqrt n \, \lvert \hat\theta_n - \theta_0 \rvert^{1/2} = O_P(1)$, that is, $n (\hat\theta_n - \theta_0) = O_P(1)$.
:::

::: solution exr:dnkc-bridge-eigenvalues
1. Let $g(t)$ be the left side. Then
$$ g(t) = (1 - t) \int_0^t s \sin(\pi j s) \, ds + t \int_t^1 (1 - s) \sin(\pi j s) \, ds . $$
So $g(0) = g(1) = 0$. We differentiate twice. In $g'$ the two terms from the ends of the integrals cancel, and $g''(t) = - t \sin(\pi j t) - (1 - t) \sin(\pi j t) = - \sin(\pi j t)$. The function $\frac{1}{\pi^2 j^2} \sin(\pi j t)$ has the same second derivative and the same values at $0$ and $1$. So the two are equal.
2. Let $\phi_j(t) = \sqrt2 \sin(\pi j t)$ and $Z_j = \pi j \int_0^1 B(t) \phi_j(t) \, dt$. The integrals are limits of Riemann sums, so the $Z_j$ are jointly normal with the mean $0$. By part 1
$$ E Z_i Z_j = \pi^2 i j \int_0^1 \! \int_0^1 (\min(s, t) - s t) \, \phi_i(s) \phi_j(t) \, ds \, dt = \frac{j}{i} \int_0^1 \phi_i(t) \phi_j(t) \, dt . $$
This is $1$ for $i = j$ and $0$ otherwise, so the $Z_j$ are independent with the law $N(0, 1)$. The functions $\phi_j$ are a complete orthonormal system of $L_2([0, 1])$: extend a function to $[-1, 1]$ as an odd function, and use its Fourier series. The equality of Parseval for the path of $B$ is $\int_0^1 B^2 \, dt = \sum_j \big( \int B \phi_j \, dt \big)^2 = \sum_j Z_j^2 / (\pi^2 j^2)$.
3. Since $\sum_j j^{-2} = \frac{\pi^2}{6}$ and $\sum_j j^{-4} = \frac{\pi^4}{90}$, the mean is $\frac16$, and the variance is $\sum_j \frac{2}{\pi^4 j^4} = \frac{1}{45}$. For $\lambda \ge 0$ we have $E e^{-\lambda a Z^2} = (1 + 2 \lambda a)^{-1/2}$ for $Z$ with the law $N(0, 1)$. By dominated convergence and Euler's product $\sinh z = z \prod_j \big( 1 + \frac{z^2}{\pi^2 j^2} \big)$
$$ E \exp \Big( - \lambda \int_0^1 B^2 \, dt \Big) = \prod_{j=1}^\infty \Big( 1 + \frac{2 \lambda}{\pi^2 j^2} \Big)^{-1/2} = \Big( \frac{\sqrt{2\lambda}}{\sinh \sqrt{2 \lambda}} \Big)^{1/2} . $$

Anderson and Darling treat such statistics with weights in this way [@andersondarling1952].
:::

::: solution exr:dnkc-normality-table
Take $N(0, 1)$ data, as in @ex:dnkc-normality. In $100{,}000$ simulated samples of the size $20$ (seed $20$, $7$, `TestNormalityExercise`) we find the points in the second row. The third row is a published table [@abdimolin2007].

| | 10 percent | 5 percent | 1 percent |
| --- | --- | --- | --- |
| simulation | $0.1765$ | $0.1920$ | $0.2225$ |
| published | $0.1764$ | $0.1920$ | $0.2226$ |

The program takes the normal and the exponential samples in turn from one stream of random numbers. So after the first one the normal samples are not those of the example, although the seed is the same. The 5 percent point differs from $0.1918$ by less than one standard error. With the cut $0.1918$ of the text the test rejects $58.3$ percent of the samples from an exponential law.
:::

::: solution exr:dnkc-lean
Use the brackets for $\frac\varepsilon2$. For all large $n$ the finitely many ends have means that differ by less than $\frac\varepsilon2$ from their integrals. This is `Filter.eventually_all_finset`. The rest is monotonicity and `linarith`.

```lean
open MeasureTheory Filter Topology

example {S : Type*} [MeasurableSpace S] {P : Measure S} (E : ℕ → (S → ℝ) → ℝ)
    (hE : ∀ n, Monotone (E n)) (F : Set (S → ℝ)) (hF : ∀ f ∈ F, Integrable f P)
    (hB : ∀ ε > 0, ∃ B : Finset ((S → ℝ) × (S → ℝ)),
      (∀ b ∈ B, Integrable b.1 P ∧ Integrable b.2 P ∧ ∫ x, b.2 x ∂P < ∫ x, b.1 x ∂P + ε ∧
        Tendsto (E · b.1) atTop (𝓝 (∫ x, b.1 x ∂P)) ∧
        Tendsto (E · b.2) atTop (𝓝 (∫ x, b.2 x ∂P))) ∧
      ∀ f ∈ F, ∃ b ∈ B, b.1 ≤ f ∧ f ≤ b.2) :
    ∀ ε > 0, ∀ᶠ n in atTop, ∀ f ∈ F, |E n f - ∫ x, f x ∂P| < ε := by
  intro ε hε
  obtain ⟨B, hB₁, hB₂⟩ := hB (ε / 2) (by positivity)
  have h : ∀ᶠ n in atTop, ∀ b ∈ B,
      ∫ x, b.1 x ∂P - ε / 2 < E n b.1 ∧ E n b.2 < ∫ x, b.2 x ∂P + ε / 2 := by
    rw [Filter.eventually_all_finset]
    intro b hb
    obtain ⟨-, -, -, h₁, h₂⟩ := hB₁ b hb
    exact (h₁.eventually_const_lt (by linarith)).and (h₂.eventually_lt_const (by linarith))
  filter_upwards [h] with n hn f hf
  obtain ⟨b, hb, hl, hu⟩ := hB₂ f hf
  obtain ⟨i₁, i₂, hw, -, -⟩ := hB₁ b hb
  have a₁ := integral_mono i₁ (hF f hf) hl
  have a₂ := integral_mono (hF f hf) i₂ hu
  have c₁ := hE n hl
  have c₂ := hE n hu
  have := hn b hb
  rw [abs_lt]
  constructor <;> linarith
```
:::
