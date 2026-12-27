---
title: Rates by peeling
---

In Step 2 of Section 7.7 the process on a ball had the size $C \delta$. The same cut into shells works for any size.

## The general theorem

Let $\Theta$ be a set with $\theta_0 \in \Theta$, and let $d : \Theta \to [0, \infty)$ be any function with $d(\theta_0) = 0$, read as a distance from $\theta_0$.

::: theorem thm:dnkc-rate (Rate of convergence) {lean="none: no theory of estimators"}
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
Shells for $d(\theta) = \lvert \theta - \theta_0 \rvert$, with vertical lines at the distances $1/r_n$, $2/r_n$, $4/r_n$ and $8/r_n$. The solid curve is the loss $c \, d^2$ of the mean, and the dashed curve is the noise $\omega_n(d)/\sqrt n$ for $\omega_n(\delta) = \sqrt\delta$. From the first line on the loss is larger.
:::

This cut into shells is a **peeling argument**. Balance the loss $\delta^2$ with the noise $\omega_n(\delta)/\sqrt n$ to find the rate. If $\omega_n(\delta) = C \delta^\beta$ with $\beta < 2$, then up to a constant $r_n = n^{1/(4 - 2\beta)}$. For $\beta = 1$ this is $\sqrt n$, and for $\beta = \frac12$ it is $n^{1/3}$. Birgé and Massart get rates from the entropy of models in this way [@birgemassart1993].

## The best interval

Where is the interval of length $2$ with the most observations? Let $m_\theta = \mathbf{1}_{(\theta - 1, \theta + 1]}$, and let $\hat\theta_n$ be the center of the best interval.

::: proposition prop:dnkc-cube-root (The center of the best interval) {lean="none: it rests on chaining"}
Let $P$ have a density $p$ on $\mathbb{R}$. Let $\theta_0$ be the unique maximum of $\theta \mapsto P m_\theta = P(\theta - 1 < X \le \theta + 1)$. Let $p$ be continuous near $\theta_0 - 1$ and $\theta_0 + 1$ and have derivatives there with
$$ V = p'(\theta_0 - 1) - p'(\theta_0 + 1) > 0 . $$ {#eq:dnkc-cube-v}
If $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - O_P(n^{-2/3})$, then $\hat\theta_n - \theta_0 = O_P(n^{-1/3})$.
:::

::: proof
*Consistency.* The intervals $(\theta - 1, \theta + 1]$ with rational $\theta$ give the rule for suprema: let $\theta$ go down to its limit. So $\sup_\theta \lvert (P_n - P) m_\theta \rvert \to 0$ almost surely by @thm:dnkc-gc-vc. The function $M(\theta) = P m_\theta$ is continuous, goes to $0$ for $\lvert \theta \rvert \to \infty$, and $M(\theta_0) > 0$. So its unique maximum is separated, and @thm:mzes-argmax applies.

*Condition 1.* Near $\theta_0$ we have $M'(\theta) = p(\theta + 1) - p(\theta - 1)$. This is $0$ at the maximum and has the derivative $-V$ there, so $M(\theta) = M(\theta_0) - \frac12 V (\theta - \theta_0)^2 + o((\theta - \theta_0)^2)$. Condition 1 holds with $d(\theta) = \lvert \theta - \theta_0 \rvert$ and $c = \frac V4$.

*Condition 2.* Let $\delta \le \delta_0 < 1$. For $\theta_0 < \theta \le \theta_0 + \delta$ we have
$$ m_\theta - m_{\theta_0} = \mathbf{1}_{(\theta_0 + 1, \, \theta + 1]} - \mathbf{1}_{(\theta_0 - 1, \, \theta - 1]} , $$
and for $\theta < \theta_0$ it is a difference of the same form. So these functions come from four classes of intervals. In each class one of two intervals always contains the other, so its VC dimension is at most $1$. All these intervals lie in the set $A_\delta$ of the points within $\delta$ of $\theta_0 - 1$ or $\theta_0 + 1$. With the envelope $\mathbf{1}_{A_\delta}$ the bounds @eq:dnkc-subgraph-bound and @eq:dnkc-size give for each class at most a constant times $P(A_\delta)^{1/2}$. Since $p$ is bounded near the two points, $P(A_\delta) \le C_1 \delta$. The sum of the four bounds is $\omega_n(\delta) = C \sqrt\delta$, and $\alpha = \frac12$.

*The rate.* Condition 3 holds for $r_n = (n / C^2)^{1/3}$ and large $n$.
:::

The process on small balls is larger here because $m_\theta$ jumps: it changes by $1$ on a set with a mass of order $\delta$.

::: theorem thm:dnkc-kim-pollard (The limit law of the best interval, stated) {lean="none: no such weak convergence"}
In @prop:dnkc-cube-root let $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - o_P(n^{-2/3})$, and let $a = p(\theta_0 - 1) + p(\theta_0 + 1) > 0$. Let $W$ be a Brownian motion on $\mathbb{R}$ with $W(0) = 0$, one independent copy for each side. Then
$$ n^{1/3} (\hat\theta_n - \theta_0) \Rightarrow \operatorname*{arg\,max}_{t \in \mathbb{R}} \Big( \sqrt a \, W(t) - \tfrac12 V t^2 \Big) . $$ {#eq:dnkc-chernoff}
:::

Limit laws of this form are called **cube-root asymptotics**. Chernoff [@chernoff1964] found the law for this estimator, and Kim and Pollard [@kimpollard1990] proved a general theorem. The usual bootstrap, which draws from $P_n$, does not give this limit law, and Cattaneo, Jansson and Nagasawa give a changed criterion that does [@cattaneo2020].

::: example ex:dnkc-best-interval (Centers for normal data)
For $N(0, 1)$ we have $\theta_0 = 0$ and $a = V = 2 p(1) = 0.4839$. The table has the root of the mean square of the error in $500$ simulated samples, for the center of the best interval and for the median.

| $n$ | $100$ | $1000$ | $10{,}000$ |
| --- | --- | --- | --- |
| best interval | $0.225$ | $0.107$ | $0.049$ |
| median | $0.124$ | $0.037$ | $0.013$ |

For $100$ times as many data the first error falls by the factor $4.6$, near $100^{1/3} = 4.64$, and the second one by $9.7$, near $100^{1/2} = 10$ (@fig:dnkc-cube-root).
:::

::: figure fig:dnkc-cube-root {fig=p7-dnkc-cube-root width=0.8}
Errors in $500$ simulated samples from $N(0, 1)$, on logarithmic scales: the center of the best interval (filled) and the median (open). The solid line has the slope $-\frac13$ and the dashed one $-\frac12$.
:::

::: check chk:dnkc-rates
1. Where does the proof of @thm:dnkc-rate use $\alpha < 2$?
2. Find the rate for $\omega_n(\delta) = \sqrt{\delta}$ if condition 1 has $c \, d(\theta)$ in place of $c \, d(\theta)^2$.
3. In @prop:dnkc-cube-root let $p$ be uniform on $[-1, 1]$. Why does the proposition not apply, and what is $\theta_0$?
:::
