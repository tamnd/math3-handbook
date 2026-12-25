---
title: Rates of convergence
---

The mean example has exact formulas. For a general convex finite sum we prove bounds, with the same tool as for the subgradient method of Chapter 10: one step changes the squared distance to $x^*$ by a controlled amount.

## One step

We assume a bound on the mean square of the stochastic gradients along the run,
$$ \mathbb{E} \lVert \nabla f_{i_k}(x_k) \rVert^2 \le G^2 \quad \text{for all } k . $$ {#eq:sgd-bounded}
By @eq:sgd-variance-shortcut, the left side is $\mathbb{E} \lVert \nabla f(x_k) \rVert^2 + \mathbb{E}\, \sigma^2(x_k)$: the bound covers the gradient and the noise. A strongly convex $f$ has $\lVert \nabla f(x) \rVert \ge \mu \lVert x - x^* \rVert$, so @eq:sgd-bounded cannot hold for all points of $\mathbb{R}^d$. It holds when the iterates stay in a bounded set, for example when each iterate is projected onto a ball that contains $x^*$. The projection does not increase the distance to $x^*$ (@prop:cvxs-nonexpansive), so the proofs below hold with it.

::: proposition prop:sgd-one-step (One step of SGD) {lean="none: the claim is about expected values over random index sequences, which needs probability that is long to set up in Lean"}
Let $f$ be a finite sum @eq:sgd-finite-sum with a minimizer $x^*$, and run SGD @eq:sgd-step. Then
$$ \mathbb{E} \lVert x_{k+1} - x^* \rVert^2 = \mathbb{E} \lVert x_k - x^* \rVert^2 - 2 \alpha_k \mathbb{E} \langle \nabla f(x_k), x_k - x^* \rangle + \alpha_k^2 \mathbb{E} \lVert \nabla f_{i_k}(x_k) \rVert^2 . $$ {#eq:sgd-one-step-identity}
If $f$ is convex and @eq:sgd-bounded holds, then
$$ \mathbb{E} \lVert x_{k+1} - x^* \rVert^2 \le \mathbb{E} \lVert x_k - x^* \rVert^2 - 2 \alpha_k \big( \mathbb{E} f(x_k) - f^* \big) + \alpha_k^2 G^2 . $$ {#eq:sgd-one-step}
If $f$ is strongly convex with the modulus $\mu$ and @eq:sgd-bounded holds, then
$$ \mathbb{E} \lVert x_{k+1} - x^* \rVert^2 \le (1 - 2 \alpha_k \mu) \, \mathbb{E} \lVert x_k - x^* \rVert^2 + \alpha_k^2 G^2 . $$ {#eq:sgd-one-step-strong}
:::

::: proof
Expand $\lVert x_k - \alpha_k g_k - x^* \rVert^2$ with $g_k = \nabla f_{i_k}(x_k)$:
$$ \lVert x_{k+1} - x^* \rVert^2 = \lVert x_k - x^* \rVert^2 - 2 \alpha_k \langle g_k, x_k - x^* \rangle + \alpha_k^2 \lVert g_k \rVert^2 . $$
Take the mean. The vector $x_k - x^*$ depends on $i_0, \dots, i_{k-1}$ only, so @eq:sgd-last-index replaces $g_k$ by $\nabla f(x_k)$ in the middle term. This gives @eq:sgd-one-step-identity. For a convex $f$, the first-order condition @eq:cvxf-first-order at $x_k$ with the point $x^*$ gives $\langle \nabla f(x_k), x_k - x^* \rangle \ge f(x_k) - f^*$, and this gives @eq:sgd-one-step. For a strongly convex $f$, write @eq:cvxf-strong-lower at $x$ with the point $x^*$ and at $x^*$ with the point $x$, and add. Since $\nabla f(x^*) = 0$, this gives $\langle \nabla f(x), x - x^* \rangle \ge \mu \lVert x - x^* \rVert^2$, and @eq:sgd-one-step-strong follows.
:::

The inequality @eq:sgd-one-step is @eq:prox-subgradient-one-step of the subgradient method with means in place of numbers. The middle term pulls the iterate toward $x^*$ in proportion to $\alpha_k$, and the last term pushes it away in proportion to $\alpha_k^2$.

## Convex functions

::: theorem thm:sgd-convex-rate (Rate of SGD for convex functions) {lean="none: Mathlib has no convergence rates for stochastic gradient descent"}
Let $f$ be a convex finite sum with a minimizer $x^*$, let $\lVert x_0 - x^* \rVert \le R$, and let @eq:sgd-bounded hold. Fix a count $K$ of steps, run SGD with the constant step $\alpha = R/(G \sqrt{K})$, and let $\bar x_K = \frac1K (x_0 + \dots + x_{K-1})$. Then
$$ \mathbb{E} f(\bar x_K) - f^* \le \frac{RG}{\sqrt{K}} . $$ {#eq:sgd-convex-rate}
:::

The plan of the proof has two steps, and @exr:sgd-convex-rate-proof asks for the details.

1. Sum @eq:sgd-one-step over $k = 0, \dots, K - 1$. The distances telescope, and with $\mathbb{E} \lVert x_K - x^* \rVert^2 \ge 0$ the sum gives $\frac1K \sum_k (\mathbb{E} f(x_k) - f^*) \le R^2/(2 \alpha K) + \alpha G^2/2$. The step $\alpha$ makes both terms equal to $RG/(2\sqrt{K})$.
2. By Jensen's inequality @eq:cvxf-jensen, $f(\bar x_K) \le \frac1K \sum_k f(x_k)$ for each run. Take the mean over the runs.

The bound is that of @thm:prox-subgradient-rate. The method returns the mean of its iterates and not the best one, since the values $f(x_k)$ are as costly to compute as the gradient of $f$. Nemirovski and Yudin showed that no method that sees only stochastic gradients can beat the order $RG/\sqrt{K}$ on this class of problems [@nemirovski1983].

The difference from Chapter 10 is in the cost. To reach the gap $\varepsilon$, SGD needs $(RG/\varepsilon)^2$ gradients of terms, a number that does not depend on $n$. Gradient descent on an L-smooth $f$ needs $LR^2/(2\varepsilon)$ steps (@thm:gdes-convex-rate) of $n$ gradients of terms each. When $n$ is large and $\varepsilon$ is moderate, SGD is cheaper. This is the case in learning: the empirical risk is an estimate of the mean loss over all data, with an error of the order $1/\sqrt{n}$, and a smaller $\varepsilon$ buys little [@bottou2018].

## Strongly convex functions

For a strongly convex $f$ the steps can shrink like $1/k$, as in the mean example.

::: theorem thm:sgd-strong-rate (Rate of SGD for strongly convex functions) {lean="none: Mathlib has no convergence rates for stochastic gradient descent"}
Let $f$ be a finite sum that is strongly convex with the modulus $\mu$, with the minimizer $x^*$, and let @eq:sgd-bounded hold. Run SGD with the steps $\alpha_k = 1/\big(\mu (k + k_0)\big)$ for a number $k_0 \ge 1$. Then for each $k \ge 1$
$$ \mathbb{E} \lVert x_k - x^* \rVert^2 \le \frac{C}{k + k_0 - 1} , \qquad C = \max\Big( (k_0 - 1) \lVert x_0 - x^* \rVert^2 , \frac{G^2}{\mu^2} \Big) . $$ {#eq:sgd-strong-rate}
For $k_0 = 1$ the bound is $G^2/(\mu^2 k)$. If $f$ is also L-smooth, then $\mathbb{E} f(x_k) - f^* \le \frac{L}{2} \mathbb{E} \lVert x_k - x^* \rVert^2$.
:::

The plan of the proof (details in @exr:sgd-strong-rate-proof):

1. Let $E_k = \mathbb{E} \lVert x_k - x^* \rVert^2$ and $t = k + k_0$. Then @eq:sgd-one-step-strong reads $E_{k+1} \le (1 - 2/t) E_k + G^2/(\mu^2 t^2)$. For $t < 2$ the first coefficient is negative, and the bound $E_{k+1} \le G^2/(\mu^2 t^2) \le C/t$ follows. This covers the first step when $k_0 < 2$.
2. For $t \ge 2$, assume $E_k \le C/(t - 1)$, which holds for $k = 0$ when $k_0 > 1$. Then $E_{k+1} \le C \big( \frac{t-2}{t(t-1)} + \frac{1}{t^2} \big)$, and $\frac{t-2}{t-1} + \frac1t \le 1$ gives $E_{k+1} \le C/t$. The bound on the gap follows from @eq:cvxf-descent at $x^*$, where $\nabla f(x^*) = 0$.

The rate $1/k$ is better than the $1/\sqrt{k}$ of the convex case, but it needs $\mu$. A step $\theta/(k + 1)$ with $\theta \mu < \frac12$ can give an error that falls only like $k^{-2\theta\mu}$. Longer steps with averaging, as in @sec:sgd-minibatch, avoid this [@nemirovski2009]. @exr:sgd-fragile-steps computes the slow rate on the mean example.

## Constant steps

A constant step does not converge, but it is the common choice in practice.

::: theorem thm:sgd-constant-step (SGD with a constant step) {lean="none: Mathlib has no convergence rates for stochastic gradient descent"}
Let $f$ be a finite sum that is strongly convex with the modulus $\mu$, with the minimizer $x^*$, and let @eq:sgd-bounded hold. Run SGD with a constant step $0 < \alpha \le 1/(2\mu)$. Then for each $k \ge 0$
$$ \mathbb{E} \lVert x_k - x^* \rVert^2 \le (1 - 2 \alpha \mu)^k \lVert x_0 - x^* \rVert^2 + \frac{\alpha G^2}{2 \mu} . $$ {#eq:sgd-constant-step}
:::

The plan of the proof (details in @exr:sgd-constant-step-proof):

1. The number $\alpha G^2/(2\mu)$ is the fixed point of the map $E \mapsto (1 - 2\alpha\mu) E + \alpha^2 G^2$. Subtract it on both sides of @eq:sgd-one-step-strong.
2. The coefficient $1 - 2\alpha\mu$ lies in $[0, 1)$, so the difference shrinks by this factor at each step. Induction gives @eq:sgd-constant-step.

This is the picture of the mean example: a linear phase, then a floor proportional to $\alpha$. @fig:sgd-rates shows it on the least squares problem of @fig:sgd-opening. The smaller constant step reaches its floor about ten times later, and the steps $1/\big(\mu (k + 480)\big)$, which start at $0.1$, follow the rate $1/k$ of @thm:sgd-strong-rate.

::: figure fig:sgd-rates {fig=c4-sgd-rates width=1}
The mean gap $\mathbb{E} f(x_k) - f^*$ over $100$ runs of SGD on the least squares problem of @fig:sgd-opening, against $k$ on logarithmic scales. The constant step $0.1$ stops near $2.0 \cdot 10^{-3}$ and the step $0.01$ near $2.0 \cdot 10^{-4}$. The steps $\alpha_k = 1/\big(\mu (k + 480)\big)$ give the gaps $3.8 \cdot 10^{-3}$, $1.34 \cdot 10^{-4}$ and $1.19 \cdot 10^{-5}$ at $k = 10^3$, $10^4$ and $10^5$. The dashed line has the slope $-1$ of the rate $1/k$.
:::

To reach $\mathbb{E} \lVert x_k - x^* \rVert^2 \le \varepsilon$ with a constant step, choose $\alpha = \varepsilon \mu/G^2$, so that the floor is $\varepsilon/2$. This takes about $\frac{G^2}{2\mu^2 \varepsilon} \log \frac{2 \lVert x_0 - x^* \rVert^2}{\varepsilon}$ steps. Gradient descent needs about $\frac{L}{\mu} \log \frac{1}{\varepsilon}$ steps of $n$ gradients each (@thm:gdes-strong-rate). For a small $\varepsilon$ its logarithm wins against the $1/\varepsilon$ of SGD, as in @fig:sgd-opening.

::: check chk:sgd-rates
In @thm:sgd-convex-rate, let $R = 1$ and $G = 10$. How many steps give the bound $0.01$, and what is the step? In @thm:sgd-strong-rate with $k_0 = 1$, let $\mu = 0.1$ and $G = 1$. After how many steps is $\mathbb{E} \lVert x_k - x^* \rVert^2 \le 0.01$? What does @thm:sgd-constant-step give for the step $\alpha = 1/(2\mu)$?
:::
