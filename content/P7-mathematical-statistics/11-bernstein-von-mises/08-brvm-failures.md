---
title: Where it fails
---

@thm:brvm-main needs a smooth model, an inner point and a fixed finite dimension. Without one of them the posterior law can have another limit, or a normal limit that says nothing on the truth.

## A density with a jump

::: proposition prop:brvm-uniform (The end of a uniform law) {lean="none: Mathlib has no limit theorems for posterior laws"}
Let $P_\theta$ be the uniform law on $(0, \theta)$, $\Theta = (0, \infty)$, and let the prior have near $\theta_0$ a density that is continuous at $\theta_0$ with $\pi(\theta_0) > 0$. Let $M_n = \max(X_1, \ldots, X_n)$, and let $E_0$ be the exponential law with the mean $\theta_0$. If $\theta$ has the law $\Pi_n$, then the distance $d_{TV}$ of the law of $t = n (\theta - M_n)$ and $E_0$ goes to $0$ with the chance $1$ under $P_{\theta_0}$.
:::

::: proof
The likelihood is $L_n(\theta) = \theta^{-n}$ for $\theta > M_n$ and $0$ for $\theta < M_n$. For $0 < \varepsilon < \theta_0$ we have $P(M_n \le \theta_0 - \varepsilon) = (1 - \frac{\varepsilon}{\theta_0})^n$. So $M_n \to \theta_0$ with the chance $1$ by @thm:borel-cantelli-first. Fix data with $M_n \to \theta_0$ and $M_n < \theta_0$ for all $n$. Let $\varrho > 0$ be such that $\pi(\theta) \le 2 \pi(\theta_0)$ for $\lvert \theta - \theta_0 \rvert \le \varrho$, and let $n$ be so large that $M_n > \theta_0 - \varrho$.

*Near $M_n$.* For $M_n < \theta < M_n + \varrho$ the density of $t$ is proportional to
$$ w_n(t) = \frac{\pi(M_n + t/n)}{\pi(\theta_0)} \Big( 1 + \frac{t}{n M_n} \Big)^{-n} , \qquad 0 < t < n \varrho . $$
We put $w_n(t) = 0$ for $t \ge n \varrho$. For each $t > 0$ we have $w_n(t) \to v(t) = e^{-t/\theta_0}$. For $x \ge 0$ the numbers $(1 + \frac xn)^n$ grow with $n$, and $M_n < \theta_0$. So $w_n(t) \le 2 (1 + \frac{t}{2 \theta_0})^{-2}$ for $n \ge 2$, and this function has a finite integral. By dominated convergence $\int_0^\infty \lvert w_n - v \rvert \, dt \to 0$, and $W_n = \int_0^\infty w_n \, dt \to \theta_0$. By @eq:brvm-weights the posterior law of $t$, restricted to $\theta < M_n + \varrho$ and normalized, has a distance from $E_0$ that goes to $0$.

*Far from $M_n$.* In the same units the rest of the integral of the likelihood is
$$ r_n = \frac{n}{\pi(\theta_0)} \int_{\{\theta \ge M_n + \varrho\}} \Big( \frac{M_n}{\theta} \Big)^n \pi(d\theta) \le \frac{n}{\pi(\theta_0)} \Big( \frac{\theta_0}{\theta_0 + \varrho} \Big)^n \to 0 . $$
So $\Pi_n \{ \theta \ge M_n + \varrho \} = \frac{r_n}{W_n + r_n} \to 0$. By @eq:brvm-condition the restriction changes the posterior law by this distance.
:::

The posterior law has the width $\frac1n$ and not $\frac{1}{\sqrt n}$, and it is not normal. But the prior is lost here too (@fig:brvm-uniform). Credible intervals are still right in the limit. Indeed $n (\theta_0 - M_n) \Rightarrow E_0$, and the $(1 - \alpha)$-quantile of $t$ goes to $\theta_0 \ln \frac1\alpha$. So the interval from $M_n$ to the $(1 - \alpha)$-quantile of $\theta$ contains $\theta_0$ with a chance that goes to $1 - \alpha$.

::: example ex:brvm-uniform-ten (Ten values with the maximum $0.9$)
Take the prior density $\frac1\theta$. It has no finite integral, but the posterior law is a probability law: $\Pi_n \{ \theta > x \} = (M_n/x)^n$ for $x \ge M_n$. Let $n = 10$ and $M_n = 0.9$. Then $\Pi_n \{ \theta > 1 \} = 0.9^{10} = 0.3487$, and the exponential law with the mean $0.9$ for $t$ gives $e^{-1/0.9} = 0.3292$. The interval with the posterior mass $0.95$ is $(0.9, 1.214)$, and by the exponential law $(0.9, 1.170)$. For this prior the interval $(M_n, M_n \alpha^{-1/n})$ has the coverage $1 - \alpha$ for each $n$, since $(M_n/\theta_0)^n$ has the uniform law on $(0, 1)$.
:::

::: figure fig:brvm-uniform {fig=p7-brvm-uniform width=0.98 panels=2}
The density of $t = n (\theta - M_n)$ under the posterior law of a uniform law on $(0, \theta)$, for $M_n = 0.9$: with the prior density $\frac1\theta$ (solid) and with a gamma prior with the mean $2$ and the variance $0.2$ (dotted). The exponential density with the mean $0.9$ is dashed. (a) $n = 10$. (b) $n = 100$.
:::

## The edge, and more parameters

*A boundary point.* Let $P_\theta = N(\theta, 1)$ with $\Theta = [0, \infty)$ and $\theta_0 = 0$. The logarithm of the likelihood is still a parabola, but the posterior law lives on the half-line. For a prior density that is continuous and positive near $0$ the law of $\sqrt n \, \theta$ is close to $N(\sqrt n \, \bar X, 1)$ restricted to $[0, \infty)$. The interval between two quantiles never contains $0$, so its coverage at the truth is $0$. @exr:brvm-boundary has the proof and a better interval.

*Infinitely many parameters.* Let $X_i = \theta_i + n^{-1/2} e_i$ for $i = 1, 2, \ldots$ with independent errors $e_i \sim N(0, 1)$, and let the prior make the $\theta_i$ independent with the laws $N(0, i^{-\kappa})$, $\kappa > 1$. All posterior laws are normal and the truth is found. But the balls around the posterior mean with the posterior mass $1 - \alpha$ need not be confidence sets. We state two results without proof.

- Dennis Cox studied an unknown function with a normal prior. For truths that the prior itself draws, with the prior chance $1$, the coverage of many regions with the posterior mass $1 - \alpha$ is less than any $\varepsilon > 0$ infinitely often as $n \to \infty$ [@cox1993].
- David Freedman studied the sequence model above and the squared distance of the truth and the posterior mean. Its law under a fixed truth and its law under the posterior have different centers and different variances, for almost all truths from the prior [@freedman1999].

@exr:brvm-sequence has a simpler case with a full proof: one fixed truth that is rougher than the prior expects.

*A dimension that grows.* If $k$ grows with $n$, the sum of $k$ small errors can be large. Anya Katsevich has shown, up to a coefficient that depends on the model, that $n \gg k^2$ is enough for the theorem in generalized linear models and for multinomial data [@katsevich2024]. A second paper studies the normal law of Laplace's method, and there $n \gg k^2$ is in general necessary (version of November 2026, [@katsevich2023]).

::: check chk:brvm-failures
1. Which condition of @thm:brvm-main does the uniform family violate?
2. In @ex:brvm-uniform-ten let $n = 20$ and $M_n = 0.9$. Find the exact posterior chance of $\theta > 1$.
3. Let $k = \sqrt n$. Is $n \gg k^2$?
:::
