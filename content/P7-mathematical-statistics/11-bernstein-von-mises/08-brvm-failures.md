---
title: Where it fails
---

@thm:brvm-main needs a smooth model, an inner point and a fixed finite dimension.

## A density with a jump

::: proposition prop:brvm-uniform (The end of a uniform law) {lean="none: not in Mathlib"}
Let $P_\theta$ be the uniform law on $(0, \theta)$, $\Theta = (0, \infty)$, and let the prior have near $\theta_0$ a density that is continuous at $\theta_0$ with $\pi(\theta_0) > 0$. Let $M_n = \max(X_1, \ldots, X_n)$, and let $\mathcal{E}_0$ be the exponential law with the mean $\theta_0$. If $\theta$ has the law $\Pi_n$, then the distance $d_{TV}$ of the law of $t = n (\theta - M_n)$ and $\mathcal{E}_0$ goes to $0$ with the chance $1$ under $P_{\theta_0}$.
:::

::: proof
The likelihood is $L_n(\theta) = \theta^{-n}$ for $\theta > M_n$ and $0$ for $\theta < M_n$. Since $P(M_n \le \theta_0 - \varepsilon) = (1 - \frac{\varepsilon}{\theta_0})^n$ for $0 < \varepsilon < \theta_0$, we have $M_n \to \theta_0$ with the chance $1$ (@thm:borel-cantelli-first). Fix such data with $M_n < \theta_0$ for all $n$. Let $\varrho > 0$ be such that $\pi(\theta) \le 2 \pi(\theta_0)$ for $\lvert \theta - \theta_0 \rvert \le \varrho$, and let $n$ be so large that $M_n > \theta_0 - \varrho$.

*Near $M_n$.* For $M_n < \theta < M_n + \varrho$ the density of $t$ is proportional to
$$ w_n(t) = \frac{\pi(M_n + t/n)}{\pi(\theta_0)} \Big( 1 + \frac{t}{n M_n} \Big)^{-n} , \qquad 0 < t < n \varrho , $$
and we put $w_n(t) = 0$ for $t \ge n \varrho$. Then $w_n(t) \to v(t) = e^{-t/\theta_0}$. For $x \ge 0$ the numbers $(1 + \frac xn)^n$ grow with $n$, and $M_n < \theta_0$. So $w_n(t) \le 2 (1 + \frac{t}{2 \theta_0})^{-2}$ for $n \ge 2$, and this function has a finite integral. By dominated convergence $\int_0^\infty \lvert w_n - v \rvert \, dt \to 0$, and $W_n = \int_0^\infty w_n \, dt \to \theta_0$. By @eq:brvm-weights the posterior law of $t$, restricted to $\theta < M_n + \varrho$ and normalized, has a distance from $\mathcal{E}_0$ that goes to $0$.

*Far from $M_n$.* In the same units the rest of the integral of the likelihood is
$$ r_n = \frac{n}{\pi(\theta_0)} \int_{\{\theta \ge M_n + \varrho\}} \Big( \frac{M_n}{\theta} \Big)^n \pi(d\theta) \le \frac{n}{\pi(\theta_0)} \Big( \frac{\theta_0}{\theta_0 + \varrho} \Big)^n \to 0 . $$
So $\Pi_n \{ \theta \ge M_n + \varrho \} = \frac{r_n}{W_n + r_n} \to 0$. By @eq:brvm-condition the restriction changes the posterior law by this distance.
:::

The width is $\frac1n$, and the limit is not normal (@fig:brvm-uniform). Since also $n (\theta_0 - M_n) \Rightarrow \mathcal{E}_0$, the interval from $M_n$ to the $(1 - \alpha)$-quantile of $\theta$ contains $\theta_0$ with a chance that goes to $1 - \alpha$.

::: example ex:brvm-uniform-ten (Ten values with the maximum $0.9$)
Take the prior density $\frac1\theta$. It has no finite integral, but the posterior law is a probability law: $\Pi_n \{ \theta > x \} = (M_n/x)^n$ for $x \ge M_n$. Here $\Pi_n \{ \theta > 1 \} = 0.9^{10} = 0.3487$, and the exponential law with the mean $0.9$ gives $e^{-1/0.9} = 0.3292$. The interval with the posterior mass $0.95$ is $(0.9, 1.214)$, and by the exponential law $(0.9, 1.170)$.
:::

::: figure fig:brvm-uniform {fig=p7-brvm-uniform width=0.98 panels=2}
The posterior density of $t = n (\theta - M_n)$ for $M_n = 0.9$: for the prior density $\frac1\theta$ (solid) and for a gamma prior with the mean $2$ and the variance $0.2$ (dotted). The exponential density with the mean $0.9$ is dashed. (a) $n = 10$. (b) $n = 100$.
:::

## The edge, and more parameters

*A boundary point.* Let $P_\theta = N(\theta, 1)$ with $\Theta = [0, \infty)$ and $\theta_0 = 0$. For large $n$ the law of $\sqrt n \, \theta$ is close to $N(\sqrt n \, \bar X, 1)$ restricted to $[0, \infty)$. The interval between two quantiles never contains $0$, so its coverage at the truth is $0$ (@exr:brvm-boundary).

*Infinitely many parameters.* Then sets with the posterior mass $1 - \alpha$ need not be confidence sets. We state two results without proof.

- Dennis Cox studied an unknown function with a normal prior. With the prior chance $1$ the coverage of many such regions is less than any $\varepsilon > 0$ infinitely often as $n \to \infty$ [@cox1993].
- David Freedman studied $X_i = \theta_i + n^{-1/2} e_i$ for $i \ge 1$ with independent normal $e_i$ and $\theta_i$, where the variance of $\theta_i$ falls like $i^{-\alpha}$ with $\alpha > 1$. Take almost any truth from the prior. For large $n$ the squared distance of the truth and the posterior mean has a smaller variance under the fixed truth than under the posterior. And along a sequence of $n$ the difference of the two centers, in standard deviations, goes to infinity [@freedman1999]. A simpler case is @exr:brvm-sequence.

*A dimension that grows.* Let $k$ grow with $n$. Anya Katsevich has shown, up to a coefficient that depends on the model, that $n \gg k^2$ is enough for the theorem in generalized linear models and for multinomial data [@katsevich2024]. A second paper studies the normal law of Laplace's method, and there $n \gg k^2$ is in general necessary (version of November 2026, [@katsevich2023]).

::: check chk:brvm-failures
1. Which condition of @thm:brvm-main does the uniform family violate?
2. In @ex:brvm-uniform-ten let $n = 20$ and $M_n = 0.9$. Find the exact posterior chance of $\theta > 1$.
:::
