---
title: A bound for all estimators
---

An estimator with a bias can be better than the Cramér-Rao bound at some points. The constant $\theta_0$ has the error $0$ at $\theta_0$, but it pays for this at other points. For the mean of the error over a prior law there is a bound for all estimators.

## The inequality of van Trees

In this section $\theta$ is real, so $k = 1$. Let $w$ be a prior density on a compact interval $[\alpha, \beta]$. Suppose that $w$ is absolutely continuous on $[\alpha, \beta]$ with
$$ w(\alpha) = w(\beta) = 0 , \qquad J(w) = \int_{\{w > 0\}} \frac{w'(\theta)^2}{w(\theta)} \, d\theta < \infty . $$ {#eq:unbi-prior-information}
The number $J(w)$ is called the information in the prior.

::: theorem thm:unbi-van-trees (Van Trees inequality) {lean="none: Mathlib has no Fisher information"}
Let $\Theta \subseteq \mathbb{R}$ be an open interval, and let the model satisfy the information conditions. Let $w$ be a prior density on $[\alpha, \beta] \subset \Theta$ with @eq:unbi-prior-information, and let $\psi \colon \Theta \to \mathbb{R}$ be continuously differentiable. Then for every statistic $T \colon \mathcal{X} \to \mathbb{R}$
$$ \int_\alpha^\beta E_\theta (T - \psi(\theta))^2 \, w(\theta) \, d\theta \ge \frac{\Big( \int_\alpha^\beta \psi' \, w \, d\theta \Big)^2}{\int_\alpha^\beta I \, w \, d\theta + J(w)} . $$ {#eq:unbi-van-trees}
:::

::: proof
The denominator is finite, because $I$ is continuous on $[\alpha, \beta]$. It is positive, because $w$ is not constant and so $J(w) > 0$. If the left side is infinite, there is nothing to prove. Let it be finite.

*Integrate over $\theta$.* Fix $x \in \mathcal{X}_0$. The function $\theta \mapsto p_\theta(x) w(\theta)$ is absolutely continuous on $[\alpha, \beta]$ and $0$ at both ends. The same is true after multiplication by $T(x) - \psi(\theta)$. So the integral of the derivative of the product is $0$ (@thm:ldiff-ftc):
$$ \int_\alpha^\beta \big( T(x) - \psi(\theta) \big) \, \frac{\partial}{\partial\theta} \big( p_\theta(x) w(\theta) \big) \, d\theta = \int_\alpha^\beta \psi'(\theta) \, p_\theta(x) \, w(\theta) \, d\theta . $$ {#eq:unbi-parts}

*Rewrite the derivative.* At a point with $w(\theta) = 0$ the function $w \ge 0$ has a minimum. So there $w'(\theta) = 0$ if the derivative exists. Hence for almost every $\theta$
$$ \frac{\partial}{\partial\theta} \big( p_\theta(x) w(\theta) \big) = D_\theta(x) \, p_\theta(x) \, w(\theta) , \qquad D_\theta(x) = s_\theta(x) + \frac{w'(\theta)}{w(\theta)} , $$
where the last quotient is $0$ if $w(\theta) = 0$.

*Integrate over $x$.* Let $Q$ be the joint law of $\theta$ and $X$, with the density $p_\theta(x) w(\theta)$. The left side of @eq:unbi-van-trees is the mean of $(T - \psi)^2$ under $Q$. Since $E_\theta s_\theta = 0$,
$$ \int D^2 \, dQ = \int_\alpha^\beta \Big( I(\theta) + \frac{w'(\theta)^2}{w(\theta)^2} \Big) w(\theta) \, d\theta = \int_\alpha^\beta I \, w \, d\theta + J(w) . $$ {#eq:unbi-total-information}
So $T - \psi$ and $D$ are square integrable under $Q$, and their product is integrable. The function $\psi'$ is bounded on $[\alpha, \beta]$. So we may integrate @eq:unbi-parts over $x$ and change the order (@thm:fub-fubini). The result is $\int (T - \psi) D \, dQ = \int_\alpha^\beta \psi' \, w \, d\theta$. The square is at most $\int (T - \psi)^2 \, dQ \cdot \int D^2 \, dQ$, by the Cauchy-Schwarz inequality.
:::

The inequality is called the **van Trees inequality** [@vantrees1968]. It looks like the Cramér-Rao bound, but the information and the slope are averaged, and the prior adds its own information. For $n$ independent observations replace $I$ by $nI$.

::: example ex:unbi-cosine (The cosine prior)
For $m > 0$ let $w(\theta) = \frac1m \cos^2 \frac{\pi \theta}{2m}$ on $[-m, m]$. Then $w' = -\frac{\pi}{m^2} \cos \frac{\pi\theta}{2m} \sin \frac{\pi\theta}{2m}$, and
$$ J(w) = \int_{-m}^m \frac{\pi^2}{m^3} \sin^2 \frac{\pi\theta}{2m} \, d\theta = \frac{\pi^2}{m^2} . $$ {#eq:unbi-cosine}
Let $X$ have the law $N(\theta, 1)$. The mean of a function is at most its largest value, so every estimator $T$ of $\theta$ satisfies
$$ \sup_{\lvert \theta \rvert \le m} E_\theta (T - \theta)^2 \ge \frac{1}{1 + \pi^2/m^2} = \frac{m^2}{m^2 + \pi^2} . $$ {#eq:unbi-bounded-mean}

| $m$ | bound @eq:unbi-bounded-mean | largest risk of the best rule $cX$ |
| --- | --- | --- |
| $1$ | $0.092$ | $0.500$ |
| $3$ | $0.477$ | $0.900$ |
| $5$ | $0.717$ | $0.962$ |
| $10$ | $0.910$ | $0.990$ |

The third column is $\frac{m^2}{1 + m^2}$ from @sec:dcsn-computing. The minimax value lies between the two columns. For $m = 1$ it is $0.4496$ by that section, so the bound is weak there. For large $m$ it is good (@fig:unbi-van-trees).
:::

::: figure fig:unbi-van-trees {fig=p7-unbi-van-trees width=1.0 panels=2}
(a) The cosine prior for $m = 1$ (accent), $m = 3$ (black) and $m = 5$ (gray). (b) The bound @eq:unbi-bounded-mean against $m$ (black, with dots for the table), the largest risk of the best rule $cX$ (dashed), and the risk $1$ of $X$ (gray).
:::

## The bound near one point

For large $n$ we take a prior on an interval of the order $\frac{1}{\sqrt n}$ around $\theta_0$. Then $nI$ and $J(w)$ have the same order.

::: corollary cor:unbi-local (A local bound for the largest risk) {lean="none: it rests on the van Trees inequality"}
Let $\Theta \subseteq \mathbb{R}$ be an open interval, and let the model of one observation satisfy the information conditions. Let $\psi \colon \Theta \to \mathbb{R}$ be continuously differentiable, $\theta_0 \in \Theta$ and $c > 0$. For each $n$ let $T_n$ be any real statistic of $n$ independent observations. Then
$$ \liminf_{n \to \infty} \; \sup_{\lvert \theta - \theta_0 \rvert \le c/\sqrt n} n \, E_\theta (T_n - \psi(\theta))^2 \ge \frac{\psi'(\theta_0)^2}{I(\theta_0) + \pi^2/c^2} . $$ {#eq:unbi-local}
:::

::: proof
Let $n$ be so large that the interval $U_n$ of the $\theta$ with $\lvert \theta - \theta_0 \rvert \le c/\sqrt n$ lies in $\Theta$. Let $w_n$ be the cosine prior of @ex:unbi-cosine with $m = c/\sqrt n$, moved to the center $\theta_0$. Then $J(w_n) = n \pi^2/c^2$. The supremum over $U_n$ is at least the mean for $w_n$, so @thm:unbi-van-trees with the information $nI$ gives
$$ \sup_{U_n} n \, E_\theta (T_n - \psi(\theta))^2 \ge \frac{n \, \big( \int \psi' w_n \, d\theta \big)^2}{n \int I \, w_n \, d\theta + n \pi^2/c^2} . $$
Cancel $n$. Since $\psi'$ and $I$ are continuous at $\theta_0$, their means for $w_n$ tend to $\psi'(\theta_0)$ and $I(\theta_0)$.
:::

If $I(\theta_0) > 0$, the right side tends to $\psi'(\theta_0)^2/I(\theta_0)$ for $c \to \infty$. So the Cramér-Rao bound returns for all estimators, if we look at the largest risk in small intervals. Section 12.7 has estimators that reach it.

::: check chk:unbi-van-trees
1. Let the data tell nothing, so $I = 0$. Which inequality for the variance of a prior do you get with $\psi(\theta) = \theta$?
2. Where does the proof fail for the uniform prior on $[-m, m]$?
3. Let $X_1, \ldots, X_n$ be independent with the law $N(\theta, 1)$, $\lvert \theta \rvert \le m$. For which $m$ is the bound for the largest risk at least $\frac{0.9}{n}$?
:::
