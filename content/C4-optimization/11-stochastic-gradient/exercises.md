---
title: Exercises
---

::: exercise exr:sgd-mean-step {level=1}
Take the mean example with the numbers $0, 1, 5$ and the point $x = 4$. Compute the step of SGD with $\alpha = \frac12$ for each of the three indices. Show that the mean of the three new points is the step of gradient descent with the same $\alpha$, and that their variance is $\alpha^2 \sigma^2$.
:::

::: exercise exr:sgd-row-unbiased {level=1}
Let $f(x) = \frac{1}{2n} \lVert Ax - b \rVert^2$ with the rows $a_1 = (1, 0)$, $a_2 = (0, 1)$, $a_3 = (1, 1)$ and $b = (1, 1, 3)$. Compute the three stochastic gradients and $\nabla f$ at $x = 0$, and check @prop:sgd-unbiased. Find the minimizer $x^*$ and $\sigma^2(x^*)$. Why is $\sigma^2(x^*)$ not $0$?
:::

::: exercise exr:sgd-robbins-monro-steps {level=1}
Which of these steps satisfy the Robbins-Monro conditions @eq:sgd-robbins-monro: $1/(k + 1)$, $1/\sqrt{k + 1}$, $(k + 1)^{-0.6}$, $1/\big((k + 1) \log(k + 2)\big)$, the constant $0.01$, and $1/(k + 1)^2$?
:::

::: exercise exr:sgd-running-means {level=2}
Run SGD on the mean example with the steps $\alpha_k = 2/(k + 2)$.

1. Show that for $k \ge 1$, $x_k = \sum_{j=0}^{k-1} w_j a_{i_j}$ with the weights $w_j = 2(j + 1)/\big(k(k + 1)\big)$, which add up to $1$.
2. Show that $\mathbb{E}(x_k - \bar a)^2 = \frac{2(2k + 1)}{3k(k + 1)} \sigma^2$, and compare with the steps $1/(k + 1)$ of @prop:sgd-mean-example.
3. The later numbers get larger weights. When can this help?
:::

::: exercise exr:sgd-minibatch-small {level=2}
Take the mean example with the numbers $0, 1, 5$ and $b = 2$. List all mini-batches with replacement and all without replacement, with their gradients at $x = \bar a$, and compute the variance of the mini-batch gradient in each case. Compare with @prop:sgd-minibatch-variance.
:::

::: exercise exr:sgd-logistic {level=2}
Consider logistic regression @eq:sgd-logistic.

1. Show that $\lVert \nabla f_i(x) \rVert \le \lVert a_i \rVert + \lambda \lVert x \rVert$.
2. Let $\lambda = 0$, and let some $w$ give every sample a positive margin $y_i \langle a_i, w \rangle > 0$. Show that $f(tw) \to 0$ as $t \to \infty$ and that $f$ has no minimizer.
3. Let $\lambda > 0$. Show that the minimizer satisfies $\lVert x^* \rVert^2 \le 2 \log 2 / \lambda$. Compute the bound for $\lambda = 10^{-3}$ and compare it with $\lVert x^* \rVert = 9.91$ for the problem of @fig:sgd-svrg.
:::

::: exercise exr:sgd-floor {level=2}
In @eq:sgd-mean-floor, the part from the start reaches the floor when $(1 - \alpha)^{2k} e_0 = F$.

1. Solve for $k$, and show that $k \approx \frac{1}{2\alpha} \log(e_0/F)$ for small $\alpha$.
2. Compute $k$ for the data of @fig:sgd-mean, with $\sigma^2 = 0.328754$ and $e_0 = 9.21870$, and for $\alpha = 0.1$, $0.01$ and $0.001$.
3. A step ten times smaller gives a floor about ten times lower. How much longer does it take to reach it?
:::

::: exercise exr:sgd-svrg-unbiased {level=2}
Show from @eq:sgd-svrg-gradient that $\mathbb{E}\, v = \nabla f(x)$. Then show that on the mean example $v = x - \bar a$ for every index, so that SVRG makes the steps of gradient descent. For least squares, show that $v - \nabla f(x) = (a_i a_i^{\mathsf T} - H)(x - \tilde x)$ with $H = A^{\mathsf T} A / n$.
:::

::: exercise exr:sgd-fragile-steps {level=2}
Run SGD on the mean example, where $\mu = 1$, with the steps $\alpha_k = \theta/(k + 1)$ for a number $0 < \theta < \frac12$.

1. Show that $\mathbb{E}(x_k - \bar a)^2 \ge e_0 \prod_{j=0}^{k-1} \big( 1 - \frac{\theta}{j + 1} \big)^2$.
2. Use $\log(1 - u) \ge -u - u^2$ for $0 \le u \le \frac12$ to show that this is at least $c\, e_0 k^{-2\theta}$ for a number $c > 0$ that depends on $\theta$ only.
3. For $\theta = 0.1$, about how many steps reduce the part from the start by a factor $100$? Compare with $\theta = 1$.
:::

::: exercise exr:sgd-convex-rate-proof {level=3}
Prove @thm:sgd-convex-rate.
:::

::: exercise exr:sgd-strong-rate-proof {level=3}
Prove @thm:sgd-strong-rate.
:::

::: exercise exr:sgd-constant-step-proof {level=3}
Prove @thm:sgd-constant-step.
:::

::: exercise exr:sgd-svrg-rate-proof {level=3}
Prove @thm:sgd-svrg-rate.
:::

::: exercise exr:sgd-robbins-monro-paper {level=4 source=robbins1951}
H. Robbins and S. Monro looked for the point $\theta$ where an increasing function $M$ takes a given value $c$, when $M$ can be measured only with noise [@robbins1951]. Their method sets $x_{k+1} = x_k + a_k (c - y_k)$, where $y_k$ is a measurement with the mean $M(x_k)$.

1. Show that SGD on the mean example is their method for $M(x) = x - \bar a$, $c = 0$ and $a_k = \alpha_k$.
2. Let $0 \le \alpha_k \le 1$ satisfy @eq:sgd-robbins-monro, and let $u_k = \mathbb{E}(x_k - \bar a)^2$. Show that $u_{k+1} \le (1 - \alpha_k) u_k + \alpha_k^2 \sigma^2$, and deduce that $u_k \to 0$.
3. Show that if $\sum_k \alpha_k < \infty$ and all $\alpha_k < 1$, then $u_k$ does not tend to $0$ when $e_0 > 0$.
:::

::: exercise exr:sgd-polyak-paper {level=4 source=polyak1992}
B. Polyak and A. Juditsky proved that averaging makes SGD optimal [@polyak1992]. On a quadratic function the result holds also with a constant step. Take the mean example with the constant step $0 < \alpha < 1$, let $d_0 = x_0 - \bar a$ and $z_s = a_{i_s} - \bar a$, and let $\bar x_k$ be the average @eq:sgd-average.

1. Show that $x_j - \bar a = (1 - \alpha)^j d_0 + \alpha \sum_{s=0}^{j-1} (1 - \alpha)^{j-1-s} z_s$.
2. Show that $\bar x_k - \bar a = \frac1k \sum_{j=1}^k (1 - \alpha)^j d_0 + \frac1k \sum_{s=0}^{k-1} \big( 1 - (1 - \alpha)^{k-s} \big) z_s$.
3. Deduce that $\mathbb{E}(\bar x_k - \bar a)^2 \le \Big( \frac{(1 - \alpha) \lvert d_0 \rvert}{\alpha k} \Big)^2 + \frac{\sigma^2}{k}$, and that the ratio of the two sides tends to $1$ as $k \to \infty$. Compare with the floor $F$ of the last iterate.
:::

::: exercise exr:sgd-compute-passes {level=2 compute=true}
Build logistic regression with $n = 10000$ samples in $\mathbb{R}^{10}$ and $\lambda = 10^{-3}$, with the function `RandomLogistic` of `examples/C4/stochastic/`, the column scales `Scales(10)`, $w^\circ = (1, \dots, 1)$, the noise $0.5$ and the seed $5$. Compute $L$, $L_{\max}$ and $f^*$. From $x_0 = 0$, count the passes that gradient descent with the step $1/L$ and SVRG with $\eta = 1/(10 L_{\max})$ and $m = 2n$ need to reach the gaps $10^{-4}$ and $10^{-8}$. Run SGD with the constant steps $0.1$ and $0.01$ for $50$ passes. Compare with @fig:sgd-svrg, where $n = 1000$. Which counts depend on $n$?
:::

::: exercise exr:sgd-compute-floor {level=2 compute=true}
Take the $1000$ numbers of @fig:sgd-mean, made by `MeanData(1000, 1)` in `examples/C4/stochastic/`. Run SGD with the constant steps $\alpha = 0.2$, $0.1$, $0.05$, $0.02$ and $0.01$ for $200000$ steps, and compute the mean of $(x_k - \bar a)^2$ over the steps $20000 \le k \le 200000$ of one run. Compare with the floor $F$ of @eq:sgd-mean-floor. Why can one long run replace many short runs here?
:::

::: exercise exr:sgd-lean-mean {level=2 lean=true}
The mean of the stochastic gradients is the sum of the gradients, each with the weight $1/n$. Prove it in Lean with `Finset.mul_sum`.
```lean
import Mathlib
theorem sgd_mean_sum (n : ℕ) (g : Fin n → ℝ) :
    (1 / (n : ℝ)) * ∑ i, g i = ∑ i, (1 / (n : ℝ)) * g i := by
  sorry
```
:::

::: lean exr:sgd-lean-mean
:::
