---
title: The bootstrap
---

The [[bootstrap]] replaces the unknown law $P$ by the empirical law $P_n$ and computes the law of an error there. P2 proved for a mean that this works in the limit, if the third moment is finite (@thm:boot-mean-consistent). Now we treat functions of means, with two moments.

Let $X_1, X_2, \ldots$ be independent vectors in $\mathbb{R}^d$ with one law, finite second moments, the mean $\mu$ and the covariance matrix $\Sigma$. Given the data, let $X_1^*, \ldots, X_n^*$ be independent draws from $P_n$, with the mean $\bar X^*$. We write $P^*$ for chances given the data. They are finite sums over the $n^n$ possible samples. For a measurable $\varphi \colon \mathbb{R}^d \to \mathbb{R}$ let
$$ \begin{aligned} H_n(x) &= P \big( \sqrt n \, (\varphi(\bar X) - \varphi(\mu)) \le x \big) , \\ \hat H_n(x) &= P^* \big( \sqrt n \, (\varphi(\bar X^*) - \varphi(\bar X)) \le x \big) . \end{aligned} $$ {#eq:dlth-boot-laws}
The **consistency of the bootstrap** means that $\sup_x \lvert \hat H_n(x) - H_n(x) \rvert \to 0$ in probability.

::: theorem thm:dlth-bootstrap (Consistency for smooth functions of means) {lean="none: Mathlib has no bootstrap and no central limit theorem for triangular arrays"}
Let $\varphi$ have the derivative $\dot\varphi$ at $\mu$, and let $\tau^2 = \dot\varphi \, \Sigma \, \dot\varphi^{\mathsf T} > 0$.

1. $\sup_x \lvert \hat H_n(x) - H_n(x) \rvert \to 0$ in probability.
2. If $\varphi$ is continuously differentiable near $\mu$, then this holds almost surely.
:::

::: proof
*The mean.* By the strong law of large numbers there is an event of the probability $1$ on which $P_n \lvert x \rvert^2 \mathbf{1} \{ \lvert x \rvert > K \} \to P \lvert x \rvert^2 \mathbf{1} \{ \lvert x \rvert > K \}$ for $K = 0, 1, 2, \ldots$, the mean $\bar X$ converges to $\mu$, and the covariance matrix $\Sigma_n$ of $P_n$ converges to $\Sigma$. We fix data from this event. Let $t \in \mathbb{R}^d$. Given the data, the variables $t^{\mathsf T} (X_i^* - \bar X)/\sqrt n$ are independent with the mean $0$, and their variances have the sum $t^{\mathsf T} \Sigma_n t$. For large $n$ the inequality $\lvert t^{\mathsf T} (x - \bar X) \rvert > \varepsilon \sqrt n$ implies $\lvert x \rvert > K$. So Lindeberg's sum is at most
$$ 2 \lvert t \rvert^2 \, P_n \big( \lvert x \rvert^2 + \lvert \bar X \rvert^2 \big) \mathbf{1} \{ \lvert x \rvert > K \} . $$
Its limit for $n \to \infty$ is small for large $K$. By @thm:lind-lindeberg-feller and @thm:chf-cramer-wold, given the data, $\sqrt n \, (\bar X^* - \bar X) \Rightarrow N(0, \Sigma)$. If $t^{\mathsf T} \Sigma t = 0$, then the variance goes to $0$ and the claim for $t$ is clear.

*Uniform distance.* Let $\Phi_\tau$ be the distribution function of $N(0, \tau^2)$. If distribution functions converge to $\Phi_\tau$ at each point, then they converge uniformly. For they are monotone, and finitely many points cut $\Phi_\tau$ into steps smaller than $\varepsilon$. By @thm:dlth-delta $\sup_x \lvert H_n - \Phi_\tau \rvert \to 0$. So it is enough to compare $\hat H_n$ with $\Phi_\tau$. Let $L_n(x) = P^* ( \dot\varphi \sqrt n \, (\bar X^* - \bar X) \le x )$. By the first step $\sup_x \lvert L_n - \Phi_\tau \rvert \to 0$ almost surely.

*Part 1.* Let $R(h) = \varphi(\mu + h) - \varphi(\mu) - \dot\varphi h$ and $D_n = \sqrt n \, R(\bar X^* - \mu) - \sqrt n \, R(\bar X - \mu)$. Then
$$ \sqrt n \, \big( \varphi(\bar X^*) - \varphi(\bar X) \big) = \dot\varphi \sqrt n \, (\bar X^* - \bar X) + D_n . $$ {#eq:dlth-boot-split}
Now we look at the data and the draws together. We have $E \lvert \sqrt n \, (\bar X^* - \bar X) \rvert^2 = E \operatorname{tr} \Sigma_n \le \operatorname{tr} \Sigma$. So $\sqrt n \, (\bar X^* - \mu)$ and $\sqrt n \, (\bar X - \mu)$ are $O_P(1)$, and $D_n = o_P(1)$ by rule 4 of @lem:dlth-rules. The random variable $P^*(\lvert D_n \rvert > \varepsilon)$ has the mean $P(\lvert D_n \rvert > \varepsilon) \to 0$, so it goes to $0$ in probability. By @eq:dlth-boot-split
$$ \begin{aligned} \sup_x \lvert \hat H_n - \Phi_\tau \rvert \le{}& \sup_x \lvert L_n - \Phi_\tau \rvert + P^*(\lvert D_n \rvert > \varepsilon) \\ &+ \sup_x \big( \Phi_\tau(x + \varepsilon) - \Phi_\tau(x - \varepsilon) \big) . \end{aligned} $$
The last term is at most $\varepsilon/\tau$, and $\varepsilon > 0$ is free.

*Part 2.* Fix data as in the first step. Given the data, $\bar X^* \to \mu$ in probability. With a chance that goes to $1$ the segment from $\bar X$ to $\bar X^*$ lies in the set where $\dot\varphi$ is continuous. Then $\varphi(\bar X^*) - \varphi(\bar X) = \dot\varphi_\xi (\bar X^* - \bar X)$ with a point $\xi$ of the segment, and $\dot\varphi_\xi \to \dot\varphi_\mu$. By rule 3 of @lem:dlth-rules $\hat H_n(x) \to \Phi_\tau(x)$ for every $x$.
:::

::: figure fig:dlth-bootstrap {fig=p7-dlth-bootstrap width=0.85}
Distribution functions of the studentized mean $\sqrt n \, (\bar X - \mu)/S$ for $n = 20$ exponential variables: the true one from simulation (solid), the one of $N(0, 1)$ (dashed), and the bootstrap one from a single sample (dotted). The bootstrap sees that the law is skew.
:::

## Where it fails

The condition $\tau^2 > 0$ is needed. Let $\mu = 0$ and $\varphi(x) = x^2$. The error $\varphi(\bar X) - \varphi(\mu) = \bar X^2$ is never negative. But $\bar X^{*2} - \bar X^2$ is negative for a share of the samples that does not go to $0$, see @exr:dlth-boot-square. The largest value of a sample is another failure (@thm:boot-max-fails), and a mean without a finite variance is a third one [@athreya1987].

Consistency is a statement about laws, not about variances. Take $\varphi(x) = 1/x$ and the data $-1, 1, 2, 6$. The draws $-1, -1, 1, 1$ in any order have the mean $0$. So $1/\bar X^*$ is not defined with the chance $\frac{6}{256}$, and the bootstrap standard error does not exist. For the convergence of standard errors one needs more moments.

## Why the bootstrap-t interval is better

The central limit theorem has an error of the order $1/\sqrt n$, and its main part comes from the skewness.

::: theorem thm:dlth-edgeworth (Edgeworth expansion with one term) {lean="none: Mathlib has no expansion of Edgeworth"}
Let $X_1, X_2, \ldots$ be independent with one law, the variance $\sigma^2 > 0$, a finite third moment and the skewness $\gamma = E(X_1 - \mu)^3/\sigma^3$. Let the law not lie on a lattice $a + b \mathbb{Z}$. Then, uniformly in $x$,
$$ P \Big( \frac{\sqrt n \, (\bar X - \mu)}{\sigma} \le x \Big) = \Phi(x) - \frac{\gamma \, (x^2 - 1)}{6 \sqrt n} \, \varphi_0(x) + o \big( n^{-1/2} \big) . $$ {#eq:dlth-edgeworth}
:::

This is the **Edgeworth expansion** with one term. We state it without a proof [@feller1971]. More terms need more moments and Cramér's condition, that the characteristic function stays away from $1$ in absolute value at infinity.

::: example ex:dlth-exponential (Ten exponential variables)
For the exponential law $\gamma = 2$. The chance that the mean of $10$ values is at most the true mean is $0.54207$, by the gamma law. The normal law gives $0.5$, and @eq:dlth-edgeworth at $x = 0$ gives $0.5 + \frac{2 \cdot 0.39894}{6 \sqrt{10}} = 0.54205$.
:::

A studentized mean has a similar expansion with another polynomial, whose coefficients are moments. The bootstrap of the studentized mean has the same expansion with the moments of the sample. So it gets the term of the order $1/\sqrt n$ right, up to an error of the order $1/n$. The [[bootstrap-t-interval|bootstrap-t interval]] uses this law. For smooth functions of means, with enough moments and Cramér's condition, the following is known [@hall1992; @dasgupta2008]. We state it without a proof.

- One-sided bounds have a coverage error of the order $1/n$ for the bootstrap-t method, and $1/\sqrt n$ for the percentile method and for the normal law.
- Two-sided intervals with equal tails have an error of the order $1/n$ for all three.

::: check chk:dlth-bootstrap
1. In @eq:dlth-edgeworth, for which $x$ does the skewness not matter? What does this say about two-sided intervals?
2. Where does the proof of part 1 use $\tau > 0$?
3. Which law has $\sqrt n \, (\bar X^* - \bar X)$, given the data, if all data are equal?
:::
