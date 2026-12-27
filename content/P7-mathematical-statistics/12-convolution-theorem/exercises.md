---
title: Exercises
---

::: exercise exr:cvlm-median {level=1}
Let $P_\theta = N(\theta, 1)$. Show with @prop:sdist-quantile-asymptotic that the sample median is regular for $\theta$ at every $\theta_0$. Which property of the family do you use?
:::

::: exercise exr:cvlm-constant {level=1}
Let $T_n = \psi(\theta_0)$ for every $n$. Find the limit law of the scaled error under $\theta_0 + h/\sqrt n$. When is $T_n$ regular at $\theta_0$?
:::

::: exercise exr:cvlm-square {level=1}
Let $P_\theta = N(\theta, 1)$ and $\psi(\theta) = \theta^2$. Find $\Sigma$ at $\theta_0 = 0$. Find the limit law of $\sqrt n \, (\bar X^2 - \theta^2)$ and that of $n (\bar X^2 - \theta^2)$ under $h/\sqrt n$. What does the bound say about this target?
:::

::: exercise exr:cvlm-poisson {level=1}
Compute the bound of @thm:cvlm-minimax for the mean $\theta$ of a Poisson law and the loss $\lvert x \rvert$. What is it for $\theta_0 = 2$?
:::

::: exercise exr:cvlm-weights {level=2}
Let $\bar X$ be asymptotically efficient for $\theta$ at $\theta_0$. Show that the sum $T_n$ of all data with the weights $\frac1n + \frac{1}{n^2}$ is asymptotically efficient too. What happens with the weights $\frac1n + n^{-3/2}$?
:::

::: exercise exr:cvlm-half {level=2}
Let $P_\theta = N(\theta, 1)$, let $n$ be even, and let $T_n$ be the mean of the first $\frac n2$ data. Find $L$ and $M$ in @eq:cvlm-convolution. Write the noise $R$ as a function of the two means of the halves, and check that it is independent of $\Delta_n$.
:::

::: exercise exr:cvlm-log-concave {level=2}
Let $Z$ have a density $p$ on $\mathbb{R}^m$ with $p(-x) = p(x)$ and $p(\frac{x + y}{2}) \ge \sqrt{p(x) p(y)}$.

1. Show that @eq:cvlm-anderson holds for $Z$.
2. Compute $P(\lvert Z + \theta \rvert \le 1)$ for the density $\frac12 e^{-\lvert x \rvert}$ and $\theta = 0, 1, 2$.
3. Find a symmetric density on $\mathbb{R}$ for which @eq:cvlm-anderson is false.
:::

::: exercise exr:cvlm-losses {level=2}
Which functions are bowl-shaped, and which of these are convex?

1. $\min \{x^2, 1\}$ on $\mathbb{R}$;
2. $\sqrt{\lvert x \rvert}$ on $\mathbb{R}$;
3. $\sqrt{\lvert x_1 \rvert} + \sqrt{\lvert x_2 \rvert}$ on $\mathbb{R}^2$;
4. $\lvert x - 1 \rvert$ on $\mathbb{R}$.
:::

::: exercise exr:cvlm-cut-zero {level=2}
Let $P_\theta = N(\theta, 1)$ and $T_n = \max \{\bar X, 0\}$.

1. Show that $T_n$ is not regular at $\theta_0 = 0$, and find its limit law at a point $\theta_0 > 0$.
2. Compute $n E_{n,h} (T_n - h/\sqrt n)^2$ for $\theta_0 = 0$ as a function of $h$. Compare its supremum over $h \ge 0$ and over $h < 0$ with $1$.
3. It is known that $\theta \ge 0$. Does @thm:cvlm-minimax apply at $\theta_0 = 0$?
:::

::: exercise exr:cvlm-correlation {level=2}
Let $P$ be a law of a pair $(X, Y)$ with finite fourth moments, means $0$, variances $1$ and the correlation $\rho$. Along the curves $dP_{t,g} = (1 + t g) \, dP$ find the derivative of the correlation at $t = 0$, and write it as $E_P [a g]$. Find the bound without a model, and the bound if $P$ is a normal law. Which estimator is regular and reaches it?
:::

::: exercise exr:cvlm-not-symmetric {level=3}
Let $Z \sim N(0, \Sigma)$, and let $C \subseteq \mathbb{R}^m$ be closed and convex, but not symmetric. Let $F(\theta) = P(Z + \theta \in C)$.

1. Show that $F((1 - \lambda) \theta + \lambda \theta') \ge F(\theta)^{1 - \lambda} F(\theta')^\lambda$ for $0 < \lambda < 1$.
2. Let $m = 1$, $\Sigma = 1$ and $C = [0, 2]$. Where is $F$ largest? Compare with $F(0)$. So the condition that $C$ contains $0$ is not enough for @eq:cvlm-anderson.
3. Now let $C$ be symmetric. Show that $t \mapsto F(t \theta)$ does not increase for $t \ge 0$.
:::

::: exercise exr:cvlm-uniform {level=3}
Let $P_\theta$ be the uniform law on $(0, \theta)$, and let $\theta_0 > 0$. Call $T_n$ regular with the rate $n$ if there is a law $L$ with $n (T_n - \theta_0 + \frac hn) \Rightarrow L$ under $\theta_0 - \frac hn$ for every $h \ge 0$.

1. Let $E$ be exponential with the mean $\theta_0$. Use @prop:cgla-uniform and the third lemma to show that along a subsequence $E \big[ e^{iuS} \mathbf{1}\{E > h\} \big] = e^{-iuh - h/\theta_0} \varphi_L(u)$ for a pair $(S, E)$ with $S \sim L$ and all $h \ge 0$.
2. Show that $S + E$ and $E$ are independent. So $L$ is the law of $- E$ convolved with a law $M$.
3. Find $M$ for the largest value $\max X_i$ and for $\frac{n + 1}{n} \max X_i$. Which has the smaller mean square of $L$?
:::

::: exercise exr:cvlm-ball {level=3}
Let $X \sim N(h, 1)$ with $\lvert h \rvert \le c$ for a known $c$.

1. Show that a rule $b X$ with a suitable number $b$ has a largest squared risk of $\frac{c^2}{1 + c^2}$. So the minimax risk over this ball is at most this number.
2. Which estimator of a normal mean $\theta$ has $n E_{n,h} (T_n - \frac{h}{\sqrt n})^2 \le \frac{c^2}{1 + c^2}$ for all $\lvert h \rvert \le c$ and all $n$? Why does this not contradict @thm:cvlm-minimax?
:::

::: exercise exr:cvlm-van-trees {level=3}
Let $\psi \colon \Theta \to \mathbb{R}$ be continuously differentiable on an open set $\Theta \subseteq \mathbb{R}^k$, let the model satisfy the information conditions, and let $I = I(\theta_0)$ be invertible.

1. For a vector $v$ look at the model $t \mapsto P_{\theta_0 + t v}$ with one parameter. Which lower bound does @cor:unbi-local give for the squared loss as its radius $c$ goes to $\infty$?
2. Show that the best $v$ gives $\dot\psi I^{-1} \dot\psi^{\mathsf T}$.
3. Compare the result with @thm:cvlm-minimax: the conditions, the losses and the set of parameters.
:::

::: exercise exr:cvlm-almost-all {level=4 source=vandervaart1998}
Prove @thm:cvlm-almost-all for $k = m = 1$ and $\psi(\theta) = \theta$. Fix a compact interval $K \subset \Theta$ and let $g_n(\theta) = E_\theta \, e^{iu \sqrt n (T_n - \theta)}$ and $g(\theta) = \varphi_{L_\theta}(u)$.

1. Show that $\int_K \lvert g_n(\theta + \frac{h}{\sqrt n}) - g(\theta) \rvert \, d\theta \to 0$ for all real $u$ and $h$.
2. Find one subsequence such that for almost every $\theta \in K$ and all rational $u$ and $h$ the integrand goes to $0$.
3. Finish with the proof of @thm:cvlm-convolution.
:::

::: exercise exr:cvlm-cut-third {level=2 compute=true}
Change the cut of Hodges's estimator to $n^{-1/3}$. Compute the value of $n E T_n^2$ at $\theta = 0$ and the largest value of $n E_\theta (T_n - \theta)^2$ for $n = 100$, $10^4$ and $10^6$. Compare the last one with the cut $n^{-1/4}$ for $n = 10^4$, and explain what you see. Is the new estimator superefficient at $0$?
:::

::: exercise exr:cvlm-interval-lean {level=3 lean=true}
Prove @eq:cvlm-anderson for intervals on the line: for $c \ge 0$ the interval $[t - c, t + c]$ has at most the mass of $[-c, c]$ under $N(0, 1)$.

```lean
import Mathlib

open ProbabilityTheory MeasureTheory Set

example (c t : ℝ) (hc : 0 ≤ c) :
    gaussianReal 0 1 (Icc (t - c) (t + c)) ≤ gaussianReal 0 1 (Icc (-c) c) := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:cvlm-hodges why a limit for each fixed $\theta$ says little about the worst $\theta$ for a given $n$.
- **Discuss.** A colleague reports estimates of many effects and sets every estimate below a cut to $0$. For which questions is this useful, and what should the report say about errors near the cut?
- **Project.** Choose a model with two parameters, for example the Weibull laws. Compute the efficient score of one of them, and check two estimators with @alg:cvlm-efficiency.
