---
title: Mini-batches and averaging
---

The floor of a constant step is proportional to the variance of the stochastic gradient. Two ways lower it without a smaller step: average several gradients in each step, or average the iterates.

## Mini-batches

::: definition def:sgd-minibatch (Mini-batch)
A **mini-batch** of size $b$ is a list of indices $i_1, \dots, i_b$ from $\{1, \dots, n\}$. With replacement, the indices are independent and uniform. Without replacement, they are $b$ distinct indices, and all lists of $b$ distinct indices have the same probability. The mini-batch gradient at $x$ is
$$ g = \frac1b \sum_{l=1}^b \nabla f_{i_l}(x) . $$ {#eq:sgd-minibatch}
Mini-batch SGD is @eq:sgd-step with $g$ in place of $\nabla f_{i_k}(x_k)$, with a new mini-batch at each step.
:::

::: lean def:sgd-minibatch
:::

::: algorithm alg:sgd-minibatch (Mini-batch SGD) {lean="none: the routine draws random indices, so its output is random and has no exact value to prove"}
Input: the terms $f_1, \dots, f_n$, a start $x_0$, the steps $\alpha_k$, the size $b$, a count of steps $K$, and the choice with or without replacement.
1. set $x = x_0$
2. for $k = 0, 1, \dots, K - 1$:
3. | draw a mini-batch $i_1, \dots, i_b$
4. | set $g = \frac1b \sum_{l=1}^b \nabla f_{i_l}(x)$
5. | set $x = x - \alpha_k g$
6. return $x$
:::

The function `Minibatch` in `examples/C4/stochastic/` draws the indices without replacement by the first $b$ steps of a random shuffle.

::: proposition prop:sgd-minibatch-variance (Variance of a mini-batch) {lean="none: the variance formulas need sums over all mini batches with and without replacement, which are long to prove in Lean"}
The mini-batch gradient @eq:sgd-minibatch satisfies $\mathbb{E}\, g = \nabla f(x)$ in both cases. With replacement,
$$ \mathbb{E} \lVert g - \nabla f(x) \rVert^2 = \frac{\sigma^2(x)}{b} , $$ {#eq:sgd-minibatch-variance}
and without replacement, for $b \le n$,
$$ \mathbb{E} \lVert g - \nabla f(x) \rVert^2 = \frac{\sigma^2(x)}{b} \cdot \frac{n - b}{n - 1} . $$ {#eq:sgd-minibatch-without}
:::

::: proof
In both cases each index $i_l$ is uniform, so each term of @eq:sgd-minibatch has the mean $\frac1b \nabla f(x)$ by @prop:sgd-unbiased, and $\mathbb{E}\, g = \nabla f(x)$ by linearity. Let $z_l = \nabla f_{i_l}(x) - \nabla f(x)$, so that $g - \nabla f(x) = \frac1b \sum_l z_l$ and
$$ \Big\lVert \sum_{l=1}^b z_l \Big\rVert^2 = \sum_{l=1}^b \lVert z_l \rVert^2 + \sum_{l \ne m} \langle z_l, z_m \rangle . $$
Each $\mathbb{E} \lVert z_l \rVert^2$ is $\sigma^2(x)$. With replacement, $z_l$ and $z_m$ are independent with the mean $0$, so each cross term has the mean $0$ by @thm:rvr-independent, applied to each entry. This gives $b \sigma^2(x)/b^2$. Without replacement, the pair $(i_l, i_m)$ is uniform on the $n(n-1)$ pairs of distinct indices. Write $w_i = \nabla f_i(x) - \nabla f(x)$, so that $\sum_i w_i = 0$. Then
$$ \mathbb{E} \langle z_l, z_m \rangle = \frac{1}{n(n-1)} \sum_{i \ne j} \langle w_i, w_j \rangle = \frac{1}{n(n-1)} \Big( \Big\lVert \sum_i w_i \Big\rVert^2 - \sum_i \lVert w_i \rVert^2 \Big) = -\frac{\sigma^2(x)}{n - 1} . $$
There are $b(b-1)$ cross terms, so $\mathbb{E} \lVert g - \nabla f(x) \rVert^2 = \frac{\sigma^2(x)}{b} \big( 1 - \frac{b - 1}{n - 1} \big)$, which is @eq:sgd-minibatch-without.
:::

A mini-batch of size $b$ divides the variance by $b$ and costs $b$ gradients of terms. The two effects cancel in the noisy phase: one step with $b$ gradients and the step $\alpha$ does about as well as $b$ steps with one gradient each and the step $\alpha/b$. Without replacement the variance is a little smaller, and it is $0$ for $b = n$, where $g = \nabla f(x)$.

The gain from mini-batches is elsewhere. The $b$ gradients of a batch can be computed in parallel, so a step takes about the time of one gradient on a machine with $b$ processors. And a less noisy gradient allows a longer step, up to the step of gradient descent when $b = n$.

The trade-off is exact on the mean example. Fix the work at one pass, $n$ gradients of terms, and use $n/b$ steps with batches of size $b$ and the step $\alpha$. The noise has the variance $\sigma^2/b$, so @eq:sgd-mean-floor with $\sigma^2/b$ and $k = n/b$ gives the error
$$ \mathbb{E}(x - \bar a)^2 = q e_0 + \frac{\alpha \sigma^2}{b (2 - \alpha)} (1 - q) , \qquad q = (1 - \alpha)^{2n/b} . $$ {#eq:sgd-batch-tradeoff}
The first term, from the start, grows with $b$, since there are fewer steps. The second, from the noise, falls like $1/b$. @fig:sgd-minibatch plots the error for the numbers of @fig:sgd-mean with $\alpha = 0.1$.

::: figure fig:sgd-minibatch {fig=c4-sgd-minibatch width=1}
The error @eq:sgd-batch-tradeoff after one pass of mini-batch SGD on the mean of $1000$ numbers, with the step $0.1$ from $x_0 = 3$, against the batch size $b$ over the divisors of $1000$, on logarithmic scales. The dashed lines are the part from the start and the part from the noise, and the circles are means over $1000$ runs at $b = 1, 5, 20, 50, 200$. The error is $0.0173$ for $b = 1$ and $7.47$ for $b = 1000$, and it is least at $b = 20$, with $0.00111$.
:::

Batches drawn without replacement change the best error, at $b = 20$, to $0.00109$, since $(n - b)/(n - 1) = 0.98$.

In practice the indices are often shuffled at the start of each pass, called an epoch, and used in order. This often works better than independent draws, but the steps of an epoch are then not independent, and the analysis is harder.

## Averaging the iterates

On least squares, SGD with a constant step is right on average. The gradient $\nabla f(x) = H(x - x^*)$ with $H = A^{\mathsf T} A/n$ is linear in $x$, so @eq:sgd-last-index gives
$$ \mathbb{E} x_{k+1} - x^* = (I - \alpha H)(\mathbb{E} x_k - x^*) , $$
and $\mathbb{E} x_k \to x^*$ for $0 < \alpha < 2/L$. The iterates move at random around $x^*$, with no bias. Their mean over time cancels much of this motion.

::: definition def:sgd-average (Iterate averaging)
**Iterate averaging** returns, in place of the last iterate $x_k$ of SGD, the average
$$ \bar x_k = \frac1k \sum_{j=1}^k x_j , \qquad \text{computed as} \quad \bar x_k = \bar x_{k-1} + \frac1k (x_k - \bar x_{k-1}) . $$ {#eq:sgd-average}
:::

::: lean def:sgd-average
:::

::: algorithm alg:sgd-average (SGD with iterate averaging) {lean="none: the routine draws random indices, so its output is random and has no exact value to prove"}
Input: as in @alg:sgd-basic.
1. set $x = x_0$ and $\bar x = 0$
2. for $k = 1, \dots, K$:
3. | draw $i$ uniformly from $\{1, \dots, n\}$
4. | set $x = x - \alpha_{k-1} \nabla f_i(x)$ and $\bar x = \bar x + \frac1k (x - \bar x)$
5. return $\bar x$
:::

The average costs one update of a vector per step and does not change the run. The function `Average` in `examples/C4/stochastic/` returns both $x_K$ and $\bar x_K$.

@fig:sgd-averaging compares the last iterate with the average on the least squares problem of @fig:sgd-opening, with the constant step $0.1$. The average falls by a factor $26$ from $k = 10^4$ to $k = 10^5$. At first the average is worse, since it still remembers the early iterates far from $x^*$, a part that falls like $1/k^2$.

::: figure fig:sgd-averaging {fig=c4-sgd-averaging width=1}
The mean gap over $100$ runs of SGD with the constant step $0.1$ on the least squares problem of @fig:sgd-opening, against $k$ on logarithmic scales. The two curves are for the last iterate $x_k$ and for the average $\bar x_k$ of @eq:sgd-average. The last iterate stays near $2 \cdot 10^{-3}$ and is at $2.13 \cdot 10^{-3}$ for $k = 10^5$. The average is at $9.97 \cdot 10^{-3}$, $1.49 \cdot 10^{-4}$ and $5.75 \cdot 10^{-6}$ for $k = 10^3$, $10^4$ and $10^5$. It passes the last iterate between $k = 10^3$ and $k = 10^4$.
:::

For steps that decrease more slowly than $1/k$, averaging is optimal in a precise sense. Polyak and Juditsky proved it under conditions of smoothness, for steps such as $\alpha_k = c k^{-\gamma}$ with $\frac12 < \gamma < 1$ [@polyak1992]. Then $\sqrt{k} (\bar x_k - x^*)$ tends in distribution to a normal law with the covariance $H^{-1} S H^{-1}$. Here $H = \nabla^2 f(x^*)$, and $S$ is the covariance of the stochastic gradient at $x^*$. No estimate that uses $k$ samples has a smaller asymptotic covariance, and the method reaches this without knowing $H$ or $\mu$.

In practice a constant step often runs until the gap stops falling, at its floor, and is then divided by a factor such as $2$ or $10$. Each stage lowers the floor by that factor.

::: check chk:sgd-minibatch
Let $\sigma^2(x) = 2$ and $n = 5$. Compute the variance of a mini-batch gradient with $b = 2$ with and without replacement, and with $b = 5$ without replacement. In @eq:sgd-batch-tradeoff with $n = 1000$, $\alpha = 0.1$ and $b = 1000$, compute $q$, and explain why the error is near $0.81 e_0$.
:::
