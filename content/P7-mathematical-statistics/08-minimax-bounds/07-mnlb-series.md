---
title: Series and ellipsoids
---

In an orthonormal basis a function is a sequence of coefficients. Then the estimation of a function becomes the estimation of many normal means.

## From regression to a sequence

Take the regression model @eq:mnlb-regression with errors from $N(0, \sigma^2)$ and an odd $n$. The functions $\varphi_1 = 1$ and, for $k \ge 1$,
$$ \varphi_{2k}(x) = \sqrt2 \cos 2\pi k x , \qquad \varphi_{2k+1}(x) = \sqrt2 \sin 2\pi k x $$ {#eq:mnlb-basis}
are orthonormal in $L^2[0, 1]$. For $j, k \le n$ we also have $\frac1n \sum_i \varphi_j(x_i) \varphi_k(x_i) = \mathbf{1}_{j = k}$. Indeed the products are sums of cosines and sines with frequencies $q$, $\lvert q \rvert < n$. And $\sum_i e^{2\pi \mathrm{i} q i/n} = 0$ for $0 < \lvert q \rvert < n$. So the numbers $y_j = \frac1n \sum_i Y_i \varphi_j(x_i)$ are independent and normal, with the variance $\varepsilon^2 = \frac{\sigma^2}{n}$. Their means $\frac1n \sum_i g(x_i) \varphi_j(x_i)$ are nearly the coefficients $\theta_j = \int_0^1 g \varphi_j$. We do not study this small difference. From here on we take the model
$$ y_j = \theta_j + \varepsilon \xi_j , \qquad j = 1, 2, \ldots , $$ {#eq:mnlb-sequence}
with independent $\xi_j \sim N(0, 1)$ and a known noise level $\varepsilon > 0$. For $\hat g = \sum_j \hat\theta_j \varphi_j$ the integrated squared error is $\sum_j (\hat\theta_j - \theta_j)^2$. An estimate $\hat g = \sum_j c_j y_j \varphi_j$ with fixed numbers $c_j$ is an **orthogonal series estimator**.

A smooth function has small coefficients for large $j$. For $\beta > 0$ and $Q > 0$ the **Sobolev ellipsoid** is
$$ \Theta(\beta, Q) = \Big\{ \theta : \sum_{j=1}^\infty j^{2\beta} \theta_j^2 \le Q \Big\} . $$ {#eq:mnlb-ellipsoid}
If $\beta$ is a whole number and $g$ is a smooth function with the period $1$, then $\int (g^{(\beta)})^2 = \sum_k (2\pi k)^{2\beta} (\theta_{2k}^2 + \theta_{2k+1}^2)$. Since $2k \le 2k + 1 \le 3k$, a bound for this integral and for $\theta_1$ puts $\theta$ into an ellipsoid.

::: theorem thm:mnlb-projection (Projection on the first coefficients) {lean="none: Mathlib has no sequence model"}
Let $\varepsilon^2 \le Q$, let $N$ be the integer part of $(Q/\varepsilon^2)^{1/(2\beta + 1)}$, and let $r = Q^{1/(2\beta + 1)} \varepsilon^{4\beta/(2\beta + 1)}$. The projection estimator, $\hat\theta_j = y_j$ for $j \le N$ and $\hat\theta_j = 0$ for $j > N$, satisfies
$$ \sup_{\theta \in \Theta(\beta, Q)} E \sum_{j=1}^\infty (\hat\theta_j - \theta_j)^2 \le 2 r . $$ {#eq:mnlb-projection}
For each estimator the supremum is at least $\frac{r}{13}$.
:::

::: proof
*Upper bound.* The risk is $N \varepsilon^2 + \sum_{j > N} \theta_j^2$. The first term is at most $(Q/\varepsilon^2)^{1/(2\beta + 1)} \varepsilon^2 = r$. The second one is at most $(N + 1)^{-2\beta} \sum_{j > N} j^{2\beta} \theta_j^2 \le (\varepsilon^2/Q)^{2\beta/(2\beta + 1)} Q = r$.

*Lower bound.* Take the $2^N$ points with $\theta_j = \pm \varepsilon$ for $j \le N$ and $\theta_j = 0$ for $j > N$. They lie in the ellipsoid, since $\sum_{j \le N} j^{2\beta} \varepsilon^2 \le N^{2\beta + 1} \varepsilon^2 \le Q$. The squared distance of two of them is $4 \varepsilon^2$ times the number of different signs. The laws of two neighbours differ only in one coordinate, $N(\varepsilon, \varepsilon^2)$ against $N(-\varepsilon, \varepsilon^2)$, so $1 - d_{TV} = 2 \Phi(-1) = 0.3173$. By @thm:mnlb-assouad with $s = \varepsilon$ the worst risk is at least $\frac N2 \varepsilon^2 \cdot 0.3173$. For a number $t \ge 1$ the integer part is at least $\frac t2$. So the bound is at least $0.0793 \, r > \frac{r}{13}$.
:::

So $r$ is the minimax rate for small $\varepsilon$, in the same sense as for large $n$. With $\varepsilon^2 = \frac{\sigma^2}{n}$ this rate is $n^{-2\beta/(2\beta + 1)}$ once more. The two bounds differ by a factor of $26$. Can we find the exact constant?

## The best linear rule

It is better to shrink the coefficients step by step than to keep or drop them. Let $t_+ = \max(t, 0)$.

::: proposition prop:mnlb-linear-minimax (Linear minimax rule for an ellipsoid) {lean="none: Mathlib has no sequence model"}
Let $0 < a_1 \le a_2 \le \cdots$ with $a_j \to \infty$, and let $\Theta = \{\theta : \sum_j a_j^2 \theta_j^2 \le Q\}$. There is one number $\mu > 0$ with
$$ \varepsilon^2 \sum_{j=1}^\infty a_j \Big( \frac1\mu - a_j \Big)_+ = Q . $$ {#eq:mnlb-mu}
Let $c_j = (1 - \mu a_j)_+$. The rule $\hat\theta_j = c_j y_j$ has the least worst risk over $\Theta$ among all linear rules $\hat\theta = C y$, where $C$ is an infinite matrix with $\sum_k C_{jk}^2 < \infty$ for each $j$, so that the sums converge. This risk is
$$ \varepsilon^2 \sum_{j=1}^\infty (1 - \mu a_j)_+ . $$ {#eq:mnlb-linear-risk}
:::

::: proof
The left side of @eq:mnlb-mu is a finite sum. As a function of $t = \frac1\mu$ it is $0$ for $t \le a_1$, and after that it is continuous and increases to $\infty$. So there is one solution.

*The worst point for this rule.* The risk of the rule is $\varepsilon^2 \sum_j c_j^2 + \sum_j (1 - c_j)^2 \theta_j^2$, and $1 - c_j = \min(1, \mu a_j)$. So for $\theta \in \Theta$ it is at most
$$ \varepsilon^2 \sum_j c_j^2 + \mu^2 Q = \varepsilon^2 \sum_j c_j^2 + \varepsilon^2 \sum_j \mu a_j (1 - \mu a_j)_+ = \varepsilon^2 \sum_j c_j . $$ {#eq:mnlb-linear-upper}
The first step uses @eq:mnlb-mu, and the last one $\mu a_j = 1 - c_j$ for $c_j > 0$.

*No linear rule is better.* Let $\theta_j^{*2} = \varepsilon^2 \big( \frac{1}{\mu a_j} - 1 \big)_+$. By @eq:mnlb-mu $\sum_j a_j^2 \theta_j^{*2} = Q$. All points $(\eta_j \theta^*_j)$ with signs $\eta_j = \pm 1$ are in $\Theta$. Since $\theta^*_j = 0$ when $\mu a_j \ge 1$, there are finitely many of them, and the worst risk of $Cy$ is at least the mean of the risks over these points. In this mean the products $\eta_j \eta_k$ with $j \ne k$ vanish. So the coordinate $j$ contributes
$$ \begin{aligned} & \sum_k C_{jk}^2 (\theta_k^{*2} + \varepsilon^2) - 2 C_{jj} \theta_j^{*2} + \theta_j^{*2} \\ & \qquad \ge C_{jj}^2 (\theta_j^{*2} + \varepsilon^2) - 2 C_{jj} \theta_j^{*2} + \theta_j^{*2} \ge \frac{\varepsilon^2 \theta_j^{*2}}{\theta_j^{*2} + \varepsilon^2} . \end{aligned} $$
The last step takes the least value over $C_{jj}$, which is reached at $\theta_j^{*2}/(\theta_j^{*2} + \varepsilon^2)$. For the chosen $\theta^*$ this ratio is $1 - \mu a_j$ if $\mu a_j < 1$, and $0$ otherwise. So the sum over $j$ is $\varepsilon^2 \sum_j c_j$.
:::

For $a_j = j^\beta$ one can compute the limit for $\varepsilon \to 0$, by integrals in place of sums. The risk of the best linear rule is $(1 + o(1)) P_\beta \, r$ with $r$ from @thm:mnlb-projection and
$$ P_\beta = \Big( \frac{\beta}{\beta + 1} \Big)^{2\beta/(2\beta + 1)} (2\beta + 1)^{1/(2\beta + 1)} . $$ {#eq:mnlb-pinsker-constant}
@exr:mnlb-pinsker does this. In 1980 Mark Pinsker proved that nonlinear rules do not help in the limit. We state his theorem without a proof.

::: theorem thm:mnlb-pinsker (Pinsker's theorem) {lean="none: not in Mathlib"}
In the model @eq:mnlb-sequence let $a_j$, $\Theta$ and $\mu$ be as in @prop:mnlb-linear-minimax. For $\varepsilon \to 0$ the minimax risk over $\Theta$ among all estimators is $(1 + o(1)) \, \varepsilon^2 \sum_j (1 - \mu a_j)_+$. So for $\Theta(\beta, Q)$ it is $(1 + o(1)) P_\beta \, r$.
:::

The number $P_\beta$ is **Pinsker's constant** for this ellipsoid [@pinsker1980; @nussbaum1999]. We have $P_1 = \big( \frac34 \big)^{1/3} = 0.9086$, $P_2 = 0.9975$ and $P_3 = 1.0319$. The limit comes fast. For $\beta = Q = 1$ the risk of the best linear rule divided by $r$ is $0.8855$ for $\varepsilon = 0.01$ and $0.9036$ for $\varepsilon = 0.001$. The best projection has the limit $3 \cdot 2^{-2/3} = 1.890$ for $\beta = 1$, so it loses a factor of $2.08$.

::: check chk:mnlb-series
1. Let $\varepsilon = 0.01$, $Q = 1$ and $\beta = 1$. Find $N$ and the two bounds of @thm:mnlb-projection.
2. Which coefficients does the best linear rule set to $0$?
3. Is a minimax rule for the ellipsoid $\Theta(1, 1)$ also good for $\Theta(2, 1)$?
:::
