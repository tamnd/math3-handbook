---
title: How many samples
---

The variance @eq:imps-variance tells how fast the error falls once $n$ is large. It can be infinite, or so large that it says nothing useful at the $n$ we can afford. Chatterjee and Diaconis found a sharper answer: the sample size must be about $e^L$, where $L$ is the relative entropy of the target with respect to the proposal [@chatterjee2018, Theorem 1.1]. This section proves their two bounds.

## The relative entropy

Let $q > 0$ wherever $\pi > 0$, and let $Y$ have the density $\pi$. Then $\pi$ has the density $w$ with respect to $q$, and the [[relative-entropy|relative entropy]] of $\pi$ with respect to $q$ is

$$ L = H(\pi \mid q) = \int \pi \log \frac{\pi}{q} \, d\lambda = \mathbb{E} \log w(Y) , $$

as in @def:ldev-relative-entropy. We assume that $L$ is finite. By Jensen's inequality for the concave logarithm, $L \le \log \mathbb{E} w(Y) = \log \mathbb{E}_q w^2$. So $e^L \le \mathbb{E}_q w^2$, and the variance $\operatorname{Var}_q w = \mathbb{E}_q w^2 - 1$ can be much larger than $e^L$.

Chatterjee and Diaconis write $\mu$ for the proposal, $\nu$ for the target and $\rho = d\nu/d\mu$ for the weight. Below, $I_n(f) = \hat{\theta}_n$ is the estimator of @def:imps-estimator, $I_n(1) = \frac{1}{n}\sum_i w(X_i)$ estimates $\pi(1) = 1$, and $\lVert f \rVert = \pi(f^2)^{1/2}$.

::: theorem thm:imps-chatterjee-diaconis (The sample size of Chatterjee and Diaconis) {lean="none: the relative entropy is InformationTheory.klDiv; the theorem is not in Mathlib"}
Let $q > 0$ wherever $\pi > 0$, let $L = H(\pi \mid q)$ be finite, let $n \ge 1$, and let $t = \log n - L$.

1. If $t \ge 0$ and $\pi(f^2) < \infty$, then

   $$ \mathbb{E} \lvert I_n(f) - \pi(f) \rvert \le \lVert f \rVert \Big( e^{-t/4} + 2 \sqrt{\mathbb{P}\big(\log w(Y) > L + t/2\big)} \Big) . $$

2. If $s = -t \ge 0$, then for every $\delta \in (0, 1)$,

   $$ \mathbb{P}\big( I_n(1) \ge 1 - \delta \big) \le e^{-s/2} + \frac{\mathbb{P}\big(\log w(Y) \le L - s/2\big)}{1 - \delta} . $$
:::

So $n = e^{L + t}$. The first bound says that $e^{L + t}$ samples are enough when $\log w(Y)$ rarely exceeds $L + t/2$. The second says that $e^{L - s}$ samples are too few when $\log w(Y)$ is rarely below $L - s/2$: then $I_n(1)$ falls far below 1 with high probability, and so the estimate of any mean is off. Both need $\log w(Y)$ to be concentrated near its mean $L$.

::: proof
*Plan.* For the upper bound, cut $f$ where the weight is large. The cut part has a small variance, and the rest has a small mean. For the lower bound, Markov's inequality shows that no large weight appears, and the small weights sum to little.

*Part 1, the cut.* Let $a = e^{L + t/2}$ and $h = f \mathbf{1}\{w \le a\}$. Then

$$ \mathbb{E} \lvert I_n(f) - \pi(f) \rvert \le \mathbb{E} \lvert I_n(f) - I_n(h) \rvert + \mathbb{E} \lvert I_n(h) - \pi(h) \rvert + \lvert \pi(h) - \pi(f) \rvert . $$

Let $\varepsilon = \mathbb{P}(w(Y) > a) = \mathbb{P}(\log w(Y) > L + t/2)$.

*The large weights.* By Cauchy and Schwarz under $\pi$, $\lvert \pi(f) - \pi(h) \rvert = \lvert \pi(f \mathbf{1}\{w > a\}) \rvert \le \lVert f \rVert \sqrt{\varepsilon}$. For the first term, apply @prop:imps-unbiased to $\lvert f \rvert \mathbf{1}\{w > a\}$:

$$ \mathbb{E} \lvert I_n(f) - I_n(h) \rvert \le \mathbb{E}\big[ w(X_1) \lvert f(X_1) \rvert \mathbf{1}\{w(X_1) > a\} \big] = \pi\big( \lvert f \rvert \mathbf{1}\{w > a\} \big) \le \lVert f \rVert \sqrt{\varepsilon} . $$

*The cut part.* $I_n(h)$ is unbiased for $\pi(h)$, so the mean absolute error is at most the standard deviation. Since $w \le a$ where $h \ne 0$,

$$ \mathbb{E} \lvert I_n(h) - \pi(h) \rvert \le \Big( \frac{\mathbb{E}_q[w^2 h^2]}{n} \Big)^{1/2} \le \Big( \frac{a \, \mathbb{E}_q[w f^2]}{n} \Big)^{1/2} = \lVert f \rVert \sqrt{a/n} . $$

Here $\mathbb{E}_q[w f^2] = \pi(f^2)$ by @prop:imps-unbiased. Finally $a/n = e^{L + t/2 - L - t} = e^{-t/2}$. Adding the three terms gives part 1.

*Part 2.* Let $a = e^{L - s/2}$. If $I_n(1) \ge 1 - \delta$, then either some $w(X_i) > a$, or all $w(X_i) \le a$ and $\frac{1}{n}\sum_i w(X_i)\mathbf{1}\{w(X_i) \le a\} \ge 1 - \delta$. By Markov's inequality and $\mathbb{E}_q w = 1$, each $\mathbb{P}(w(X_i) > a) \le 1/a$, so the first event has a probability of at most $n/a = e^{-s/2}$. By Markov's inequality again, the second has a probability of at most

$$ \frac{\mathbb{E}_q[w \mathbf{1}\{w \le a\}]}{1 - \delta} = \frac{\mathbb{P}(w(Y) \le a)}{1 - \delta} = \frac{\mathbb{P}(\log w(Y) \le L - s/2)}{1 - \delta} . $$
:::

The proof follows [@chatterjee2018, Section 4]. The cut at $a = e^{L + t/2}$ is the main step: it trades a variance that may be infinite for a tail probability of $\log w(Y)$.

## A Gaussian shift

Let the target be $\mathcal{N}(a, 1)$ and the proposal $\mathcal{N}(0, 1)$, with $a > 0$. Then $w(x) = e^{ax - a^2/2}$. For $Y \sim \mathcal{N}(a, 1)$, $\log w(Y) = aY - a^2/2$ has the law $\mathcal{N}(a^2/2, a^2)$, so $L = a^2/2$. In $\mathbb{R}^d$ with the shift vector $a$ the same computation gives $L = \lvert a \rvert^2/2$. The variance is far larger: $\mathbb{E}_q w^2 = e^{a^2} = (e^L)^2$.

Take $a = 3$ and $f = 1$, so $\theta = 1$, $L = 4.5$ and $e^L = 90$. Then $\mathbb{P}(\log w(Y) > L + t/2) = \mathbb{P}(Z > t/6)$, and the bound of part 1 is $e^{-t/4} + 2\sqrt{\mathbb{P}(Z > t/6)}$. The program ran 200 copies of $I_n(1)$, with the seeds $(2026, 100 + k)$ for $k = 0, \dots, 199$.

| $n$ | $\log n$ | mean of $\lvert I_n(1) - 1 \rvert$ | $\sqrt{\operatorname{Var}_q w/n}$ | bound of part 1 |
| --- | --- | --- | --- | --- |
| $10$ | $2.30$ | $1.06$ | $28.5$ | none, $t < 0$ |
| $10^2$ | $4.61$ | $0.696$ | $9.00$ | $2.38$ |
| $10^3$ | $6.91$ | $0.451$ | $2.85$ | $1.72$ |
| $10^4$ | $9.21$ | $0.209$ | $0.900$ | $1.24$ |
| $10^5$ | $11.51$ | $0.129$ | $0.285$ | $0.870$ |
| $10^6$ | $13.82$ | $0.044$ | $0.090$ | $0.588$ |

The standard deviation $\sqrt{\operatorname{Var}_q w/n}$ is far above the observed error until $n$ passes $e^{a^2} = 8103$. The error starts to fall near $n = e^L = 90$. Here $\log w(Y)$ has the standard deviation $a = 3$, against the mean $L = 4.5$, so it is not concentrated, and the bound is loose. For larger $a$ the ratio $a/L = 2/a$ is smaller, and the threshold is sharper; for $a = 4$, $e^L = 2981$, and the mean error stayed above $0.5$ up to $n = 10^5$ and fell to $0.24$ at $n = 10^6$. @fig:imps-sample-size shows the threshold, and @exr:imps-cd-sharp proves that it is sharp as $a \to \infty$.

::: figure fig:imps-sample-size {fig=c13-imps-sample-size width=0.85}
The mean of $\lvert I_n(1) - 1 \rvert$ over 100 runs, against $\log n$, for the Gaussian shifts $a = 2$, $3$ and $4$. The short vertical lines mark $\log n = L = a^2/2$. Each curve starts above 1, falls slowly while $\log n < L$, and falls steadily after $\log n$ passes $L$. These 100 runs are not the runs of the table, and with weights this heavy their means differ a little.
:::

::: pitfall pit:imps-small-error-bar (A small sample hides a large variance)
Below $n = e^L$ the sample usually contains no large weight. The run then shows a small sample variance of the terms, and an error bar that is far too small. The estimate $I_n(1)$ of 1 is the best check: a value far below 1 warns that $n$ is too small.
:::

::: check chk:imps-sample-size

1. For the Gaussian shift in $\mathbb{R}^{10}$ with $a = (1, \dots, 1)$, what is $L$, and about how many samples are needed?
2. Why is $\mathbb{E} \lvert I_n(h) - \pi(h) \rvert$ at most the standard deviation of $I_n(h)$?
3. Show that $L \ge 0$, with equality only when $\pi = q$ almost everywhere.
:::
