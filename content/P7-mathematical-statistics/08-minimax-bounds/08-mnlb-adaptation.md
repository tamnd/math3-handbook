---
title: A rule that does not know the smoothness
---

The projection of Section 8.7 needs $\beta$ and $Q$, and nobody knows them. An estimator is **adaptive** for a family of classes if it does not use the class and its worst risk over each of them has the minimax rate. We build a rule that comes near to this aim. It decides for each coefficient by itself.

## Soft thresholds

Let $y_j = \theta_j + \xi_j$ for $j = 1, \ldots, d$, with independent $\xi_j \sim N(0, 1)$. A *soft threshold* moves each number by $\lambda$ towards $0$ and stops there:
$$ s_\lambda(y) = \operatorname{sgn}(y) \, (\lvert y \rvert - \lambda)_+ . $$ {#eq:mnlb-soft}

Suppose that somebody, an *oracle*, tells us for each $j$ whether to keep $y_j$ or to put $0$. The errors of the two choices are $1$ and $\theta_j^2$. So with this help the risk is $\sum_j \min(\theta_j^2, 1)$. An **oracle inequality** compares the risk of a real rule with the risk that has such help.

::: theorem thm:mnlb-oracle (Oracle inequality for soft thresholds) {lean="none: Mathlib has the normal law, but not this risk"}
Let $d \ge 2$ and $\lambda = \sqrt{2 \ln d}$. Then for each $\theta \in \mathbb{R}^d$
$$ E \sum_{j=1}^d \big( s_\lambda(y_j) - \theta_j \big)^2 \le (2 \ln d + 1) \Big( 1 + \sum_{j=1}^d \min(\theta_j^2, 1) \Big) . $$ {#eq:mnlb-oracle}
:::

::: proof
Let $r(\theta) = E(s_\lambda(\theta + \xi) - \theta)^2$ for one coordinate. By symmetry let $\theta \ge 0$. We show $r(\theta) \le (\lambda^2 + 1) \big( \frac1d + \min(\theta^2, 1) \big)$, and the sum over $j$ gives the claim.

*The risk increases, but not faster than $\theta^2$.* With the density $\varphi$ of $N(0, 1)$ we have
$$ \begin{aligned} r(\theta) = {} & \int_{\lambda - \theta}^\infty (\xi - \lambda)^2 \varphi(\xi) \, d\xi + \int_{-\infty}^{-\lambda - \theta} (\xi + \lambda)^2 \varphi(\xi) \, d\xi \\ & + \theta^2 P(\lvert \theta + \xi \rvert \le \lambda) . \end{aligned} $$ {#eq:mnlb-soft-risk}
At both ends the integrands are equal to $\theta^2 \varphi$. So in the derivative all terms from the moving ends cancel, and
$$ r'(\theta) = 2 \theta \, P(\lvert \theta + \xi \rvert \le \lambda) \in [0, 2\theta] . $$
Hence $r(\theta) \le r(0) + \theta^2$. And $r(\theta)$ is at most its limit for $\theta \to \infty$, which is $E(\xi - \lambda)^2 = 1 + \lambda^2$.

*The risk at 0.* With $\xi = \lambda + t$ and $\varphi(\lambda + t) \le e^{-\lambda^2/2} \varphi(t)$ for $t \ge 0$
$$ r(0) = 2 \int_0^\infty t^2 \varphi(\lambda + t) \, dt \le 2 e^{-\lambda^2/2} \int_0^\infty t^2 \varphi(t) \, dt = e^{-\lambda^2/2} = \frac1d . $$
So for $\theta^2 \le 1$ we have $r(\theta) \le \frac1d + \theta^2$, and for $\theta^2 > 1$ we have $r(\theta) \le 1 + \lambda^2$. Both are at most $(\lambda^2 + 1) \big( \frac1d + \min(\theta^2, 1) \big)$.
:::

For $d = 1024$ the threshold is $\lambda = 3.723$ (@fig:mnlb-threshold). Of $1024$ values of pure noise only one in five samples has a value beyond it.

::: figure fig:mnlb-threshold {fig=p7-mnlb-threshold width=0.95 panels=2}
The soft threshold for $d = 1024$, with $\lambda = 3.723$. (a) The function $s_\lambda(y)$ (solid) and the line $y$ (dotted). (b) The exact risk $r(\theta)$ for one coordinate (solid) and the risk $\min(\theta^2, 1)$ of the oracle (dashed). The risk goes to the limit $1 + \lambda^2 = 14.86$ (dotted).
:::

## Nearly the rate of every ellipsoid

::: corollary cor:mnlb-adaptive (One rule for all ellipsoids) {lean="none: Mathlib has no sequence model"}
In the model @eq:mnlb-sequence let $0 < \varepsilon < 1$, and let $d$ be the least integer with $d \ge \varepsilon^{-2}$. Let $\hat\theta_j = \varepsilon s_\lambda(y_j/\varepsilon)$ with $\lambda = \sqrt{2 \ln d}$ for $j \le d$, and $\hat\theta_j = 0$ for $j > d$. Then for all $\beta > 0$ and all $Q \ge \varepsilon^2$
$$ \sup_{\theta \in \Theta(\beta, Q)} E \sum_{j=1}^\infty (\hat\theta_j - \theta_j)^2 \le 3 (2 \ln d + 1) \, r + Q \varepsilon^{4\beta} , $$ {#eq:mnlb-adaptive}
with $r = Q^{1/(2\beta + 1)} \varepsilon^{4\beta/(2\beta + 1)}$ from @thm:mnlb-projection.
:::

::: proof
For $j > d$ the loss is $\sum_{j > d} \theta_j^2 \le d^{-2\beta} Q \le Q \varepsilon^{4\beta}$. For $j \le d$ divide by $\varepsilon$ and use @thm:mnlb-oracle. This part of the risk is at most $(2 \ln d + 1) \big( \varepsilon^2 + \sum_{j \le d} \min(\theta_j^2, \varepsilon^2) \big)$. With $N$ from @thm:mnlb-projection the sum is at most $N \varepsilon^2 + \sum_{j > N} \theta_j^2$, and the proof there bounds this by $2r$. Finally $\varepsilon^2 \le N \varepsilon^2 \le r$.
:::

The rule uses neither $\beta$ nor $Q$. For fixed $\beta$ and $Q$ the last term is small against $r$. So the rule has the minimax rate up to the factor $2 \ln d + 1$, which is about $4 \ln \frac1\varepsilon$. This is what "nearly" means here. The projection with a random $N$ from the data avoids the logarithm for these classes (@exr:mnlb-unbiased-risk).

::: example ex:mnlb-two-signals (Two signals)
Let $\varepsilon = 0.001$ and $d = 10^6$, so $\lambda = 5.257$. The smooth signal is $\theta_j = j^{-3/2}$. The other signal has $\theta_j = j^{-1/2}$ if $j$ is a power of $2$, and $\theta_j = 0$ otherwise. The table has exact risks, divided by $\varepsilon^2$. The projection uses the best $N$ for the signal.

| Signal | Best projection | Soft threshold | Oracle |
| --- | --- | --- | --- |
| $j^{-3/2}$ | $149.5$, $N = 99$ | $1367.8$ | $149.5$ |
| powers of $2$ | $1998.7$, $N = 1024$ | $483.0$ | $20.0$ |

For the smooth signal the threshold pays for its ignorance. For the second signal, with only $20$ coefficients that are not $0$, it is better than every projection.
:::

For the value of a function at one point the price is real. Consider two Hölder classes with different exponents, and an estimator that must be good for both. At one point its risk must miss the minimax rate of one of the classes by a power of $\ln n$. This goes back to Oleg Lepskii [@lepskii1991] and to Lawrence Brown and Mark Low [@brownlow1996]. We state it without a proof.

::: check chk:mnlb-adaptation
1. Which bound does @thm:mnlb-oracle give for $\theta = 0$, and which one does its proof give?
2. Why does the proof need $r(0) \le \frac1d$ and not only $r(0) \le 1$?
3. Compute $s_\lambda(y)$ for $\lambda = 2$ and $y = -3.5$, $1$, $2.5$.
:::
