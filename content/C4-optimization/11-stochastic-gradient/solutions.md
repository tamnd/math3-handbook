---
title: Solutions
---

## Check yourself

::: answer chk:sgd-finite-sums
The mean is $\bar a = 2$ and $\sigma^2 = \frac13 (4 + 1 + 9) = \frac{14}{3}$. At $x = 1$ the stochastic gradients $x - a_i$ are $1$, $0$ and $-4$. Their mean is $-1 = x - \bar a = \nabla f(1)$, as @prop:sgd-unbiased says. The mean of their squares is $\frac{17}{3}$, and $\frac{17}{3} - (-1)^2 = \frac{14}{3}$, as @eq:sgd-variance-shortcut says. At $x = \bar a = 2$ the gradients are $2$, $1$ and $-3$, with the mean $0$. The term with $a_i = 5$ pulls the hardest, toward $5$.
:::

::: answer chk:sgd-logistic
The margin is $m = y \langle a, x \rangle = -1$, and the loss is $\log(1 + e) = 1.3133$. By @eq:sgd-logistic-gradient the gradient is $-y\, a/(1 + e^{-1}) = 0.7311\, a = (0.7311, 1.4621)$. A step $-t \nabla f_1(x)$ changes the margin by $-t y \langle a, \nabla f_1(x) \rangle = 0.7311\, t \lVert a \rVert^2 = 3.655\, t > 0$, so it raises the margin, toward the right label.
:::

::: answer chk:sgd-method
With $\alpha_k = 1/(k + 1)$: $x_1 = 5$, $x_2 = \frac12 (5 + 0) = 2.5$ and $x_3 = \frac13 (2 \cdot 2.5 + 5) = 3.3333$, the mean of $5, 0, 5$. With $\alpha = \frac12$: $x_1 = 7.5$, $x_2 = 3.75$ and $x_3 = 4.375$. The decreasing steps end nearer to $\bar a$, at the distance $1.33$ against $2.38$. The floor is $F = \frac12 \cdot \frac{14}{3} / \frac32 = \frac{14}{9} = 1.556$.
:::

::: answer chk:sgd-rates
The bound $RG/\sqrt{K} = 10/\sqrt{K}$ is $0.01$ for $K = 10^6$ steps, with the step $\alpha = R/(G\sqrt{K}) = 10^{-4}$. For $k_0 = 1$, @eq:sgd-strong-rate gives $G^2/(\mu^2 k) = 100/k$, which is at most $0.01$ for $k \ge 10^4$. The step $\alpha = 1/(2\mu)$ makes $1 - 2\alpha\mu = 0$, so @eq:sgd-constant-step gives $\mathbb{E} \lVert x_k - x^* \rVert^2 \le \alpha G^2/(2\mu) = G^2/(4\mu^2) = 25$ for every $k \ge 1$. The start is forgotten after one step, but the floor is high.
:::

::: answer chk:sgd-minibatch
With replacement the variance is $\sigma^2/b = 1$. Without replacement it is $1 \cdot \frac{5 - 2}{5 - 1} = 0.75$, and for $b = 5$ it is $0$, since the batch is the whole sum. For $b = n = 1000$ there is one step, so $q = (1 - 0.1)^2 = 0.81$. The noise part is $\frac{0.1 \sigma^2}{1000 \cdot 1.9} \cdot 0.19 = 10^{-5} \sigma^2$, so the error is that of one step of gradient descent, $0.81 \cdot 9.2187 = 7.467$ in @fig:sgd-minibatch.
:::

::: answer chk:sgd-svrg
Here $\mu \eta (1 - 2L\eta) m = 0.01 \cdot 0.1 \cdot 0.8 \cdot 5000 = 4$ and $2L\eta/(1 - 2L\eta) = 0.2/0.8$, so $\rho = \frac14 + \frac14 = \frac12$. Since $2^{-20} = 9.5 \cdot 10^{-7}$, SVRG needs $20$ epochs of $n + 2m = 1.1 \cdot 10^5$ gradients, or $2.2 \cdot 10^6$ gradients of terms. Gradient descent needs $(0.99)^k \le 10^{-6}$, that is $k \ge 1375$ steps of $10^5$ gradients each, or $1.4 \cdot 10^8$ gradients of terms: about $60$ times more.
:::

::: answer chk:sgd-adaptive
For AdaGrad, $G_{0,j} = g_{0,j}^2$, so the step is $-\eta\, g_{0,j}/\lvert g_{0,j} \rvert = -\eta \operatorname{sign}(g_{0,j})$. For Adam, $m_{1,j} = (1 - \beta_1) g_{1,j}$ and $v_{1,j} = (1 - \beta_2) g_{1,j}^2$, so the corrected numbers are $g_{1,j}$ and $g_{1,j}^2$. The step is $-\alpha\, g_{1,j}/\lvert g_{1,j} \rvert = -\alpha \operatorname{sign}(g_{1,j})$. In both methods the first step has the same length in all coordinates, whatever the scale of the gradient.
:::

## Exercises

::: solution exr:sgd-mean-step
The step is $4 - \frac12 (4 - a_i)$, which gives $2$, $2.5$ and $4.5$ for $a_i = 0, 1, 5$. Their mean is $3$, and the step of gradient descent is $4 - \frac12 (4 - \bar a) = 3$. The deviations from $3$ are $-1$, $-0.5$ and $1.5$, so the variance is $\frac13 (1 + 0.25 + 2.25) = \frac76$. This equals $\alpha^2 \sigma^2 = \frac14 \cdot \frac{14}{3}$.
:::

::: solution exr:sgd-row-unbiased
At $x = 0$ the residuals $\langle a_i, x \rangle - b_i$ are $-1$, $-1$ and $-3$, so the stochastic gradients are $(-1, 0)$, $(0, -1)$ and $(-3, -3)$, with the mean $(-\frac43, -\frac43)$. Also $\nabla f(0) = -A^{\mathsf T} b/3 = -\frac13 (4, 4)$, which agrees. The normal equations $A^{\mathsf T} A x = A^{\mathsf T} b$ read $2x_1 + x_2 = 4$ and $x_1 + 2x_2 = 4$, so $x^* = (\frac43, \frac43)$. There the residuals are $\frac13$, $\frac13$ and $-\frac13$, the gradients of the terms are $(\frac13, 0)$, $(0, \frac13)$ and $(-\frac13, -\frac13)$ with the mean $0$, and $\sigma^2(x^*) = \frac13 (\frac19 + \frac19 + \frac29) = \frac{4}{27}$. It is not $0$, because no $x$ satisfies the three equations $x_1 = 1$, $x_2 = 1$ and $x_1 + x_2 = 3$ together.
:::

::: solution exr:sgd-robbins-monro-steps
The steps $1/(k + 1)$ satisfy both conditions. The steps $1/\sqrt{k + 1}$ fail the second, since $\sum 1/(k + 1) = \infty$. The steps $(k + 1)^{-0.6}$ satisfy both, since the exponent $0.6 \le 1$ gives a divergent sum and $1.2 > 1$ a convergent one. The steps $1/\big((k + 1) \log(k + 2)\big)$ satisfy both: the sum diverges like $\log \log k$, by comparison with $\int dx/(x \log x)$, and the squares are at most $1/\big((k + 1)^2 (\log 2)^2\big)$. The constant $0.01$ fails the second, and $1/(k + 1)^2$ fails the first.
:::

::: solution exr:sgd-running-means
1. The step $\alpha_0 = 1$ gives $x_1 = a_{i_0}$, with $w_0 = 1$. If the claim holds for $k$, then $x_{k+1} = \frac{k}{k+2} x_k + \frac{2}{k+2} a_{i_k}$. The old weights become $\frac{k}{k+2} \cdot \frac{2(j + 1)}{k(k + 1)} = \frac{2(j + 1)}{(k + 1)(k + 2)}$, and the new weight $\frac{2}{k+2}$ is this formula for $j = k$. The weights add up to $\frac{2}{k(k + 1)} \cdot \frac{k(k + 1)}{2} = 1$.
2. The numbers are independent with the variance $\sigma^2$, so the variance of $x_k$ is $\sigma^2 \sum_j w_j^2 = \frac{4 \sigma^2}{k^2 (k + 1)^2} \cdot \frac{k(k + 1)(2k + 1)}{6} = \frac{2(2k + 1)}{3k(k + 1)} \sigma^2$. The ratio to $\sigma^2/k$ is $\frac{2(2k + 1)}{3(k + 1)}$, which is $1$ for $k = 1$ and tends to $\frac43$. So these steps are a little worse on the mean example.
3. On the mean example all numbers are equally good, and equal weights are best. On a general problem the early iterates are far from $x^*$, and their errors do not have the mean $0$. Weights that grow with $j$ forget them faster.
:::

::: solution exr:sgd-minibatch-small
At $x = \bar a = 2$ the gradients of the terms are $2$, $1$ and $-3$, and $\nabla f(2) = 0$. With replacement there are $9$ ordered batches. The batches $(1, 1)$, $(2, 2)$ and $(3, 3)$ give $2$, $1$ and $-3$, and each other pair occurs twice and gives $1.5$, $-0.5$ or $-1$. The mean square is $\frac19 (4 + 1 + 9 + 2 \cdot 2.25 + 2 \cdot 0.25 + 2 \cdot 1) = \frac{21}{9} = \frac73$, which is $\sigma^2/2$. Without replacement there are $6$ ordered batches, two for each pair, with the gradients $1.5$, $-0.5$ and $-1$. The mean square is $\frac13 (2.25 + 0.25 + 1) = \frac76$, which is $\frac{\sigma^2}{2} \cdot \frac{3 - 2}{3 - 1}$, as @eq:sgd-minibatch-without says.
:::

::: solution exr:sgd-logistic
1. By @eq:sgd-logistic-gradient, $\nabla f_i(x) = -\frac{y_i}{1 + e^{m_i}} a_i + \lambda x$, and $0 < 1/(1 + e^{m_i}) < 1$.
2. With $m_i = y_i \langle a_i, w \rangle > 0$, $f(tw) = \frac1n \sum_i \log(1 + e^{-t m_i}) \to 0$ as $t \to \infty$. Every term is positive, so $f(x) > 0$ for all $x$. The infimum $0$ is not attained, and $f$ has no minimizer.
3. All losses are at $\log 2$ at $x = 0$, so $f(x^*) \le f(0) = \log 2$. The losses are nonnegative, so $f(x^*) \ge \frac{\lambda}{2} \lVert x^* \rVert^2$. Together, $\lVert x^* \rVert^2 \le 2 \log 2 / \lambda$. For $\lambda = 10^{-3}$ the bound is $1386$, so $\lVert x^* \rVert \le 37.2$. The actual $9.91$ is about four times smaller.
:::

::: solution exr:sgd-floor
1. Take logarithms: $k = \log(e_0/F) / \big( -2 \log(1 - \alpha) \big)$. For small $\alpha$, $-\log(1 - \alpha) \approx \alpha$, and $k \approx \frac{1}{2\alpha} \log(e_0/F)$.
2. The floors are $F = 0.0173028$, $0.00165203$ and $0.000164459$, and the formula gives $k = 29.8$, $429.2$ and $5464.3$.
3. The ratios are $429.2/29.8 = 14.4$ and $5464.3/429.2 = 12.7$. The factor $1/(2\alpha)$ gives $10$, and the logarithm grows by $\log 10 = 2.3$ because the floor is lower.
:::

::: solution exr:sgd-svrg-unbiased
The index is uniform, so $\mathbb{E}\, \nabla f_i(x) = \nabla f(x)$ and $\mathbb{E}\, \nabla f_i(\tilde x) = \nabla f(\tilde x)$ by @prop:sgd-unbiased, and $\mathbb{E}\, v = \nabla f(x) - \nabla f(\tilde x) + \nabla f(\tilde x)$. On the mean example, $v = (x - a_i) - (\tilde x - a_i) + (\tilde x - \bar a) = x - \bar a = \nabla f(x)$ for every $i$. So each inner step is a step of gradient descent, at the cost of two gradients of terms. For least squares, $\nabla f_i(x) = a_i (\langle a_i, x \rangle - b_i)$, so $\nabla f_i(x) - \nabla f_i(\tilde x) = a_i a_i^{\mathsf T} (x - \tilde x)$, and $\nabla f(x) - \nabla f(\tilde x) = H(x - \tilde x)$. Subtract the second from $v - \nabla f(\tilde x)$. The noise is linear in $x - \tilde x$ and vanishes at the snapshot.
:::

::: solution exr:sgd-fragile-steps
1. Here $\alpha_k \le \theta < 1$, and the proof of @prop:sgd-mean-example gives $\mathbb{E}\, d_{k+1}^2 = (1 - \alpha_k)^2 \mathbb{E}\, d_k^2 + \alpha_k^2 \sigma^2 \ge (1 - \alpha_k)^2 \mathbb{E}\, d_k^2$. Induction gives the claim.
2. With $u = \theta/(j + 1) \le \theta < \frac12$, $\sum_{j=0}^{k-1} \log\big( 1 - \frac{\theta}{j + 1} \big) \ge -\theta \sum_{j=1}^k \frac1j - \theta^2 \sum_{j=1}^k \frac{1}{j^2} \ge -\theta (1 + \log k) - \frac{\theta^2 \pi^2}{6}$. Double and take the exponential: the product of the squares is at least $c\, k^{-2\theta}$ with $c = e^{-2\theta - \theta^2 \pi^2/3}$.
3. For $\theta = 0.1$ the part from the start falls like $k^{-0.2}$, so a factor $100$ needs about $k = 100^5 = 10^{10}$ steps. For $\theta = 1$, the step $\alpha_0 = 1$ forgets the start at once, and the error is $\sigma^2/k$.
:::

::: solution exr:sgd-convex-rate-proof
Sum @eq:sgd-one-step over $k = 0, \dots, K - 1$ with $\alpha_k = \alpha$. The distances telescope:
$$ \mathbb{E} \lVert x_K - x^* \rVert^2 \le \lVert x_0 - x^* \rVert^2 - 2\alpha \sum_{k=0}^{K-1} \big( \mathbb{E} f(x_k) - f^* \big) + K \alpha^2 G^2 . $$
The left side is nonnegative and $\lVert x_0 - x^* \rVert \le R$, so $\frac1K \sum_k (\mathbb{E} f(x_k) - f^*) \le \frac{R^2}{2\alpha K} + \frac{\alpha G^2}{2}$. With $\alpha = R/(G\sqrt{K})$ both terms equal $RG/(2\sqrt{K})$. The function $f$ is convex, so Jensen's inequality @eq:cvxf-jensen gives $f(\bar x_K) \le \frac1K \sum_k f(x_k)$ in each run. Take the mean over the runs and subtract $f^*$.
:::

::: solution exr:sgd-strong-rate-proof
Let $E_k = \mathbb{E} \lVert x_k - x^* \rVert^2$ and $t = k + k_0 \ge 1$. With $\alpha_k = 1/(\mu t)$, @eq:sgd-one-step-strong reads $E_{k+1} \le (1 - 2/t) E_k + G^2/(\mu^2 t^2)$. We show $E_{k+1} \le C/t$ for each $k \ge 0$, which is @eq:sgd-strong-rate for $k + 1$.

If $t < 2$, then $k = 0$ and $1 - 2/t < 0$, so $E_1 \le G^2/(\mu^2 t^2) \le G^2/(\mu^2 t) \le C/t$, since $t \ge 1$. If $t \ge 2$, then $E_k \le C/(t - 1)$: for $k = 0$ this is $(k_0 - 1) E_0 \le C$, and for $k \ge 1$ it is the claim for $k - 1$. Since $1 - 2/t \ge 0$ and $G^2/\mu^2 \le C$,
$$ E_{k+1} \le \frac{(t - 2) C}{t (t - 1)} + \frac{C}{t^2} = \frac{C}{t} \Big( \frac{t - 2}{t - 1} + \frac1t \Big) \le \frac{C}{t} , $$
because $\frac1t \le \frac{1}{t - 1}$. Induction on $k$ completes the proof. For $k_0 = 1$, $C = G^2/\mu^2$. If $f$ is L-smooth, @eq:cvxf-descent at $x^*$ with $\nabla f(x^*) = 0$ gives $f(x_k) - f^* \le \frac{L}{2} \lVert x_k - x^* \rVert^2$ in each run. Take the mean.
:::

::: solution exr:sgd-constant-step-proof
Let $E_k = \mathbb{E} \lVert x_k - x^* \rVert^2$, $q = 1 - 2\alpha\mu$ and $F = \alpha G^2/(2\mu)$. Then $qF + \alpha^2 G^2 = F - \alpha^2 G^2 + \alpha^2 G^2 = F$. Subtract this from @eq:sgd-one-step-strong: $E_{k+1} - F \le q (E_k - F)$. The step satisfies $0 < \alpha \le 1/(2\mu)$, so $0 \le q < 1$, and multiplication by $q$ keeps an inequality. Induction gives $E_k - F \le q^k (E_0 - F) \le q^k E_0$, which is @eq:sgd-constant-step.
:::

::: solution exr:sgd-svrg-rate-proof
Fix an epoch with the snapshot $\tilde x$, and let $\mathbb{E}$ be the mean over its inner indices. The inner step gives
$$ \lVert x_{t+1} - x^* \rVert^2 = \lVert x_t - x^* \rVert^2 - 2\eta \langle v_t, x_t - x^* \rangle + \eta^2 \lVert v_t \rVert^2 . $$
The point $x_t$ depends on the earlier indices only. Sum over the last index first, as in @eq:sgd-last-index: by @prop:sgd-svrg-variance the middle term has the mean $-2\eta\, \mathbb{E} \langle \nabla f(x_t), x_t - x^* \rangle$, and the last term is at most $4L\eta^2 \big( \mathbb{E} f(x_t) - f^* + f(\tilde x) - f^* \big)$. Convexity gives $\langle \nabla f(x_t), x_t - x^* \rangle \ge f(x_t) - f^*$. So
$$ \mathbb{E} \lVert x_{t+1} - x^* \rVert^2 \le \mathbb{E} \lVert x_t - x^* \rVert^2 - 2\eta (1 - 2L\eta) \big( \mathbb{E} f(x_t) - f^* \big) + 4L\eta^2 \big( f(\tilde x) - f^* \big) . $$
Sum over $t = 0, \dots, m - 1$, with $x_0 = \tilde x$, and drop $\mathbb{E} \lVert x_m - x^* \rVert^2 \ge 0$:
$$ 2\eta (1 - 2L\eta) \sum_{t=0}^{m-1} \big( \mathbb{E} f(x_t) - f^* \big) \le \lVert \tilde x - x^* \rVert^2 + 4Lm\eta^2 \big( f(\tilde x) - f^* \big) . $$
The new snapshot $\tilde x^+$ is $x_t$ for a uniform $t$, so the sum on the left is $m\, (\mathbb{E} f(\tilde x^+) - f^*)$. By @eq:cvxf-strong-lower at $x^*$, where $\nabla f(x^*) = 0$, $\lVert \tilde x - x^* \rVert^2 \le \frac{2}{\mu} (f(\tilde x) - f^*)$. The step satisfies $1 - 2L\eta > 0$, and division by $2\eta (1 - 2L\eta) m$ gives $\mathbb{E} f(\tilde x^+) - f^* \le \rho\, (f(\tilde x) - f^*)$. Take the mean over the earlier epochs and use induction on $s$.
:::

::: solution exr:sgd-robbins-monro-paper
1. SGD on the mean example sets $x_{k+1} = x_k + \alpha_k \big( 0 - (x_k - a_{i_k}) \big)$, and the measurement $y_k = x_k - a_{i_k}$ has the mean $x_k - \bar a = M(x_k)$. The root of $M(x) = 0$ is $\bar a$.
2. The proof of @prop:sgd-mean-example gives $u_{k+1} = (1 - \alpha_k)^2 u_k + \alpha_k^2 \sigma^2$, and $(1 - \alpha_k)^2 \le 1 - \alpha_k$ for $0 \le \alpha_k \le 1$. Let $\varepsilon > 0$, and choose $K$ with $\sigma^2 \sum_{k \ge K} \alpha_k^2 < \varepsilon$. For $k > K$, unrolling the inequality gives $u_k \le u_K \prod_{j=K}^{k-1} (1 - \alpha_j) + \varepsilon$, since all factors are at most $1$. The product is at most $\exp\big( -\sum_{j=K}^{k-1} \alpha_j \big)$, which tends to $0$. So $\limsup u_k \le \varepsilon$ for every $\varepsilon > 0$, and $u_k \to 0$.
3. Drop the noise term: $u_k \ge e_0 \prod_{j<k} (1 - \alpha_j)^2$. All factors are positive, and $\alpha_j \to 0$, so $\log(1 - \alpha_j) \ge -2\alpha_j$ when $\alpha_j \le \frac12$. Since $\sum \alpha_j < \infty$, the product has a positive limit, and $u_k$ stays above a positive number.
:::

::: solution exr:sgd-polyak-paper
1. Let $d_j = x_j - \bar a$. The step gives $d_{j+1} = (1 - \alpha) d_j + \alpha z_j$, and induction on $j$ gives the formula.
2. Sum over $j = 1, \dots, k$ and divide by $k$. The noise $z_s$ enters the terms with $j \ge s + 1$, with the total weight $\alpha \sum_{r=0}^{k-s-1} (1 - \alpha)^r = 1 - (1 - \alpha)^{k-s}$.
3. The numbers $z_s$ are independent with the mean $0$ and the variance $\sigma^2$, and $d_0$ is fixed. So the cross terms have the mean $0$, and
$$ \mathbb{E}(\bar x_k - \bar a)^2 = \Big( \frac{(1 - \alpha)(1 - (1 - \alpha)^k)}{\alpha k} d_0 \Big)^2 + \frac{\sigma^2}{k^2} \sum_{r=1}^{k} \big( 1 - (1 - \alpha)^r \big)^2 . $$
The first term is at most the first term of the bound, and each square in the sum is at most $1$. The sum is at least $k - 2 \sum_r (1 - \alpha)^r \ge k - 2/\alpha$, so the noise part lies between $\frac{\sigma^2}{k} - \frac{2\sigma^2}{\alpha k^2}$ and $\frac{\sigma^2}{k}$, and both sides are $\frac{\sigma^2}{k} + O(1/k^2)$. The last iterate stays near the floor $F = \alpha\sigma^2/(2 - \alpha)$, but the average has the error $\sigma^2/k$ of the sample mean, the error of the steps $1/(k + 1)$. The average reaches it without a decreasing step.
:::

::: solution exr:sgd-compute-passes
The problem has $L = 0.0844376$, $L_{\max} = 0.584083$ and $f^* = 0.2883285$. Gradient descent reaches $10^{-4}$ after $86$ passes and $10^{-8}$ after $221$. SVRG, with epochs of five passes, reaches $10^{-4}$ after $15$ passes and $10^{-8}$ after $25$. SGD with the step $0.1$ does not reach $10^{-4}$ in $50$ passes: after pass $10$ its gap lies between $2.79 \cdot 10^{-4}$ and $3.61 \cdot 10^{-3}$. The step $0.01$ reaches $10^{-4}$ first at pass $25$, and after pass $10$ its gap lies between $3.13 \cdot 10^{-5}$ and $4.09 \cdot 10^{-4}$ (`TestPassesExercise`). For $n = 1000$ the counts were $87$ and $222$ for gradient descent and $15$ and $40$ for SVRG. The passes of gradient descent depend on $L/\mu$ and not on $n$. SVRG needs a little less, since each epoch has more inner steps. The floor of SGD depends on its step and on $\sigma^2$, not on $n$, and a pass makes $n$ steps, so the floor comes in fewer passes when $n$ is larger.
:::

::: solution exr:sgd-compute-floor
The time means and the floors $F = \alpha\sigma^2/(2 - \alpha)$ with $\sigma^2 = 0.328754$ are (`TestFloorExercise`):

| $\alpha$ | time mean | $F$ |
| --- | --- | --- |
| $0.2$ | $0.036295$ | $0.036528$ |
| $0.1$ | $0.017152$ | $0.017303$ |
| $0.05$ | $0.0083213$ | $0.0084296$ |
| $0.02$ | $0.0032519$ | $0.0033207$ |
| $0.01$ | $0.0016048$ | $0.0016520$ |

They agree to within $3\%$. After about $1/(2\alpha)$ steps the iterate forgets its state, so the error of the start has gone before $k = 20000$, and the steps from $20000$ to $200000$ contain about $180000 \cdot 2\alpha$ pieces that are close to independent. Their mean behaves like the mean of independent samples, as in the law of large numbers. The error of the estimate grows as $\alpha$ falls, since there are fewer independent pieces.
:::

::: solution exr:sgd-lean-mean
`Finset.mul_sum` states $a \sum_i f(i) = \sum_i a f(i)$, which is the goal.

```lean
import Mathlib

theorem sgd_mean_sum (n : ℕ) (g : Fin n → ℝ) :
    (1 / (n : ℝ)) * ∑ i, g i = ∑ i, (1 / (n : ℝ)) * g i := by
  rw [Finset.mul_sum]
```
:::
