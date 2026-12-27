---
title: Rates by peeling
---

In Step 2 of Section 7.7 the process on a ball of radius $\delta$ had the size $C \delta$, and the rate was $\sqrt n$. The same cut into shells works for any size.

## The general theorem

Let $\Theta$ be a set, let $\theta_0 \in \Theta$, and let $d : \Theta \to [0, \infty)$ be any function with $d(\theta_0) = 0$. We read $d(\theta)$ as a distance from $\theta_0$.

::: theorem thm:dnkc-rate (Rate of convergence) {lean="none: Mathlib has no asymptotic theory of estimators"}
Let $m_\theta - m_{\theta_0}$ be integrable for all $\theta \in \Theta$. Let $c, \delta_0 > 0$, $\alpha < 2$ and $r_n > 0$. Suppose the following.

1. $P(m_\theta - m_{\theta_0}) \le - c \, d(\theta)^2$ if $d(\theta) \le \delta_0$.
2. For $0 < \delta \le \delta_0$ there are numbers $\omega_n(\delta)$ with
$$ E^* \sup_{d(\theta) \le \delta} \lvert G_n(m_\theta - m_{\theta_0}) \rvert \le \omega_n(\delta) , $$ {#eq:dnkc-size-function}
and $\delta \mapsto \delta^{-\alpha} \omega_n(\delta)$ does not increase.
3. $r_n^2 \, \omega_n(1/r_n) \le \sqrt n$ and $1/r_n \le \delta_0$.
4. $d(\hat\theta_n) \to 0$ in outer probability, and $P_n m_{\hat\theta_n} \ge P_n m_{\theta_0} - O_P(r_n^{-2})$.

Then $r_n \, d(\hat\theta_n) = O_P(1)$, in outer probability.
:::

::: proof
We may take $\alpha \ge 0$, since a larger $\alpha$ keeps condition 2. Let $A > 0$, and suppose that the error in condition 4 is at most $A r_n^{-2}$ and that $d(\hat\theta_n) \le \delta_0$. For a large $A$ the chance of this is near $1$ for all large $n$. Let $\hat\theta_n$ lie in the shell $2^{j-1} < r_n d(\theta) \le 2^j$ (@fig:dnkc-shells) with $c \, 4^{j-1} \ge 2A$. Then
$$ \frac1{\sqrt n} \, G_n (m_{\hat\theta_n} - m_{\theta_0}) \ge - P(m_{\hat\theta_n} - m_{\theta_0}) - \frac{A}{r_n^2} \ge \frac{c \, 4^{j-1} - A}{r_n^2} \ge \frac{c \, 4^j}{8 r_n^2} . $$
Let $\delta = \min(2^j/r_n, \delta_0)$. Then $1/r_n \le \delta \le 2^j / r_n$, so condition 2 gives $\omega_n(\delta) \le 2^{\alpha j} \omega_n(1/r_n)$. By Markov's inequality and condition 3 the outer probability of this shell is at most
$$ \frac{8 r_n^2}{c \, 4^j \sqrt n} \, 2^{\alpha j} \, \omega_n(1/r_n) \le \frac8c \, 2^{(\alpha - 2) j} . $$ {#eq:dnkc-shell}
Since $\alpha < 2$, the sum over $j > j_0$ goes to $0$ for $j_0 \to \infty$, uniformly in $n$.
:::

::: figure fig:dnkc-shells {fig=p7-dnkc-shells width=0.85}
The proof for $d(\theta) = \lvert \theta - \theta_0 \rvert$. The vertical lines cut the parameter set into shells at the distances $1/r_n$, $2/r_n$, $4/r_n$ and $8/r_n$ from $\theta_0$. The solid curve is $c \, d^2$, the loss of the mean, and the dashed curve is $\omega_n(d)/\sqrt n$ with $\omega_n(\delta) = \sqrt\delta$, the size of the noise. From the first line on the loss is larger.
:::

This cut into shells is a **peeling argument**. Balance the loss $\delta^2$ with the noise $\omega_n(\delta)/\sqrt n$ to find the rate. If $\omega_n(\delta) = C \delta^\beta$ with $\beta < 2$, then up to a constant $r_n = n^{1/(4 - 2\beta)}$. For $\beta = 1$ this is $\sqrt n$, and for $\beta = \frac12$ it is $n^{1/3}$. Birgé and Massart [@birgemassart1993] get rates from the entropy of large models in this way.

## The best interval

Where is the interval of length $2$ with the most observations? Let $m_\theta = \mathbf{1}_{(\theta - 1, \theta + 1]}$, and let $\hat\theta_n$ be the center of the best interval.

::: proposition prop:dnkc-cube-root (The center of the best interval) {lean="none: it rests on thm:dnkc-rate"}
Let $P$ have a density $p$ on $\mathbb{R}$. Let $\theta_0$ be the unique maximum of $\theta \mapsto P m_\theta = P(\theta - 1 < X \le \theta + 1)$. Let $p$ be continuous near $\theta_0 - 1$ and $\theta_0 + 1$ and have derivatives there with
$$ V = p'(\theta_0 - 1) - p'(\theta_0 + 1) > 0 . $$ {#eq:dnkc-cube-v}
If $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - O_P(n^{-2/3})$, then $\hat\theta_n - \theta_0 = O_P(n^{-1/3})$.
:::

::: proof
*Consistency.* The intervals $(\theta - 1, \theta + 1]$ with rational $\theta$ give the rule for suprema: let $\theta$ go down to its limit. Intervals have the VC dimension $2$. So $\sup_\theta \lvert (P_n - P) m_\theta \rvert \to 0$ almost surely by @thm:dnkc-gc-vc. The function $M(\theta) = P m_\theta$ is continuous, goes to $0$ for $\lvert \theta \rvert \to \infty$, and $M(\theta_0) > 0$. So its unique maximum is separated, and @thm:mzes-argmax applies.

*Condition 1.* Near $\theta_0$ we have $M'(\theta) = p(\theta + 1) - p(\theta - 1)$. This is $0$ at the maximum, so $M'(\theta) = - V (\theta - \theta_0) + o(\lvert \theta - \theta_0 \rvert)$ and $M(\theta) = M(\theta_0) - \frac12 V (\theta - \theta_0)^2 + o((\theta - \theta_0)^2)$. Condition 1 holds with $d(\theta) = \lvert \theta - \theta_0 \rvert$ and $c = \frac V4$.

*Condition 2.* Let $\delta \le \delta_0 < 1$. For $\theta_0 < \theta \le \theta_0 + \delta$ we have
$$ m_\theta - m_{\theta_0} = \mathbf{1}_{(\theta_0 + 1, \, \theta + 1]} - \mathbf{1}_{(\theta_0 - 1, \, \theta - 1]} , $$
and for $\theta < \theta_0$ it is a difference of the same form. So these functions come from four classes of intervals. In each class one of two intervals always contains the other, so its VC dimension is at most $1$. All these intervals lie in the set $A_\delta$ of the points at a distance at most $\delta$ from $\theta_0 - 1$ or $\theta_0 + 1$. With the envelope $\mathbf{1}_{A_\delta}$ the bounds @eq:dnkc-subgraph-bound and @eq:dnkc-size give for each class at most a constant times $P(A_\delta)^{1/2}$. Since $p$ is bounded near the two points, $P(A_\delta) \le C_1 \delta$. The sum of the four bounds is $\omega_n(\delta) = C \sqrt\delta$, and $\alpha = \frac12$.

*The rate.* Condition 3 holds for $r_n = (n / C^2)^{1/3}$ and large $n$.
:::

The process on small balls is larger here because $m_\theta$ jumps. A change of $\theta$ by $\delta$ moves $m_\theta$ by $1$ on a set of mass of order $\delta$, so the standard deviation is of order $\sqrt\delta$. For the Lipschitz criteria it was of order $\delta$.

::: theorem thm:dnkc-kim-pollard (The limit law of the best interval, stated) {lean="none: Mathlib has no weak convergence of processes on the line"}
In @prop:dnkc-cube-root let $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - o_P(n^{-2/3})$, and let $a = p(\theta_0 - 1) + p(\theta_0 + 1) > 0$. Let $W$ be a Brownian motion on $\mathbb{R}$ with $W(0) = 0$, one independent copy for each side. Then
$$ n^{1/3} (\hat\theta_n - \theta_0) \Rightarrow \operatorname*{arg\,max}_{t \in \mathbb{R}} \Big( \sqrt a \, W(t) - \tfrac12 V t^2 \Big) . $$ {#eq:dnkc-chernoff}
:::

Limit laws of this form are called **cube-root asymptotics**. Chernoff [@chernoff1964] found the law for this estimator, and Kim and Pollard [@kimpollard1990] proved a general theorem. We do not prove it. The usual bootstrap, which draws from $P_n$, does not give this limit law, and Cattaneo, Jansson and Nagasawa give a changed criterion that does [@cattaneo2020]. The reason is that $\theta \mapsto P_n m_\theta$ has jumps and no second derivative, so the parabola is wrong.

::: example ex:dnkc-best-interval (Centers for normal data)
For $N(0, 1)$ we have $\theta_0 = 0$ and $a = V = 2 p(1) = 0.4839$. The table has the root of the mean square of the error in $500$ simulated samples, for the center of the best interval and for the median.

| $n$ | $100$ | $1000$ | $10{,}000$ |
| --- | --- | --- | --- |
| best interval | $0.225$ | $0.107$ | $0.049$ |
| median | $0.124$ | $0.037$ | $0.013$ |

For $100$ times as many data the first error falls by the factor $4.6$, near $100^{1/3} = 4.64$, and the second one by $9.7$, near $100^{1/2} = 10$ (@fig:dnkc-cube-root).
:::

::: figure fig:dnkc-cube-root {fig=p7-dnkc-cube-root width=0.8}
Errors in $500$ simulated samples from $N(0, 1)$, on logarithmic scales: the center of the best interval (filled points) and the median (open points). The solid line falls with the slope $-\frac13$ and the dashed line with $-\frac12$.
:::

::: check chk:dnkc-rates
1. Where does the proof of @thm:dnkc-rate use $\alpha < 2$?
2. Find the rate for $\omega_n(\delta) = \sqrt{\delta}$ if condition 1 has $c \, d(\theta)$ in place of $c \, d(\theta)^2$.
3. In @prop:dnkc-cube-root let $p$ be uniform on $[-1, 1]$. Why does the proposition not apply, and what is $\theta_0$?
:::
