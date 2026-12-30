---
title: Rare events in practice
---

Large deviations answer practical questions. How many runs does a simulation of a rare event need? How much capital keeps an insurance company safe? How many observations tell two hypotheses apart? This section gives one answer to each, with the rate function as the common tool.

## Importance sampling

Look again at the table at the end of @sec:ldev-tilting. The tilted estimate had a relative error of a few percent with $10^4$ runs, for $n = 100$ and for $n = 1000$, while $p$ fell by a factor of $10^8$. The next proposition explains this. It bounds the variance of one record by the rate function. Write $W = e^{-\theta S_n + n\Lambda(\theta)}$ as in part 3 of @prop:ldev-tilted-mean, so that $\mathbb{E}_\theta[W \mathbf{1}_A] = \mathbb{P}(A)$ for each event $A$ given by $X_1, \ldots, X_n$.

::: proposition prop:ldev-importance (The error of the tilted estimate)
Let $\Lambda$ be finite near $\theta \ge 0$, let $x = \Lambda'(\theta)$, let $A = \{S_n \ge nx\}$ and let $p = \mathbb{P}(A) > 0$. The record $R = W \mathbf{1}_A$ under $\mathbb{P}_\theta$ has the mean $p$ and
$$ \frac{\operatorname{Var}_\theta(R)}{p^2} \le \frac{e^{-n I(x)}}{p} - 1 . $$ {#eq:ldev-importance}
The mean of $N$ independent records has the relative standard deviation $\sqrt{\operatorname{Var}_\theta(R)/N}/p$.
:::

::: proof
By part 2 of @prop:ldev-tilted-mean, $\mathbb{P}_\theta$ has the density $1/W$ with respect to $\mathbb{P}$. So $\mathbb{E}_\theta[R^2] = \mathbb{E}_\theta[W \cdot W \mathbf{1}_A] = \mathbb{E}[W \mathbf{1}_A]$. On $A$, $-\theta S_n \le -\theta n x$, so $W \le e^{-n(\theta x - \Lambda(\theta))} = e^{-nI(x)}$, since $\theta$ attains the supremum in @eq:ldev-rate when $\Lambda'(\theta) = x$. So $\mathbb{E}_\theta[R^2] \le e^{-nI(x)} \mathbb{P}(A) = e^{-nI(x)} p$, and $\operatorname{Var}_\theta(R) = \mathbb{E}_\theta[R^2] - p^2$. The last claim is the variance of a mean of i.i.d. variables.
:::

::: lean prop:ldev-importance
:::

For the plain estimate, a record is $\mathbf{1}_A$ under $\mathbb{P}$, and the ratio is $(1 - p)/p$. This grows like $e^{nI(x)}$. For the tilted record, the lower bound of @eq:ldev-coin-bounds gives $e^{-nI(x)}/p \le n + 1$ for the coin when $nx$ is an integer. So the ratio grows at most like $n$, not exponentially. With $N = 10^4$ and $x = 0.6$, @eq:ldev-importance gives:

| $n$ | $e^{-nI(x)}/p$ | bound on the tilted error | observed | plain error |
| --- | --- | --- | --- | --- |
| $100$ | $4.694$ | $0.0192$ | $0.015$ | $0.058$ |
| $500$ | $9.49$ | $0.0291$ | $0.022$ | $4.7$ |
| $1000$ | $13.19$ | $0.0349$ | $0.026$ | $856$ |

The plain error is $\sqrt{(1 - p)/(Np)}$. The observed errors are the estimates of the Go program, and they stay below the bound. @fig:ldev-importance draws the two errors for $n$ from $10$ to $1000$.

::: figure fig:ldev-importance {fig=p3-ldev-importance width=1.0 panels=2}
Importance sampling of $\mathbb{P}(S_n \ge 0.6n)$ for the fair coin, with $N = 10^4$ runs. (a) The relative error on a log scale: plain Monte Carlo (dashed, from the formula $\sqrt{(1-p)/(Np)}$), the bound of @eq:ldev-importance (solid), and the estimated errors of tilted runs (dots, numpy seed $3$). (b) The tilted estimates divided by the exact $p$ (dots), with the band $1 \pm 2b$ (shaded), where $b$ is the bound on the relative error.
:::

The tilt with $\Lambda'(\theta) = x$ is the best tilt on the exponential scale. With another tilt $\eta$, the second moment is $\mathbb{E}[W_\eta \mathbf{1}_A]$, with $W_\eta = e^{-\eta S_n + n\Lambda(\eta)}$. On the window $nx \le S_n < n(x + \delta)$ of @sec:ldev-cramer, $W_\eta$ is about $e^{-n(\eta x - \Lambda(\eta))}$. So the second moment decays at most like $e^{-n(I(x) + \eta x - \Lambda(\eta))}$. Since $\theta$ is the only maximum point of $\eta x - \Lambda(\eta)$, this exponent is smaller than $2I(x)$, and the relative variance grows exponentially. @exr:ldev-tilted-sim checks this by simulation. The same idea appears in @exr:sim-importance, where the tilt of a normal law is a shift.

## Ruin of an insurance company

An insurance company starts with the capital $u$. Premiums arrive at the rate $c$ per unit time. Claims arrive at the times of a Poisson process with the rate $\lambda$, and the sizes $Y_1, Y_2, \ldots$ are i.i.d., positive, and independent of the arrival times. The capital at time $t$ is
$$ U(t) = u + ct - \sum_{j \le N(t)} Y_j , $$
where $N(t)$ is the number of claims up to time $t$. Ruin is the event that $U(t) < 0$ for some $t$, and $\psi(u)$ is its probability. This is the Cramér-Lundberg model [@lundberg1903].

Panel (a) of @fig:ldev-ruin shows paths for claims with the law $\operatorname{Exp}(1)$, $\lambda = 1$ and $c = 1.2$. The premiums exceed the mean claim per unit time by $20\%$. Most paths drift upward. A few fall below $0$ early, before the drift helps.

::: figure fig:ldev-ruin {fig=p3-ldev-ruin width=1.0 panels=2}
The Cramér-Lundberg model with claims $\operatorname{Exp}(1)$, $\lambda = 1$ and $c = 1.2$. (a) Ten paths of the capital $U(t)$ from $u = 5$ (numpy seed $11$); the paths that reach a negative capital are drawn in the second colour and stop there, at a dot. (b) The ruin probability $\psi(u)$ on a log scale: simulated (dots, from the maxima of $20\,000$ walks of $2000$ steps, numpy seed $12$), the exact value $\frac{\lambda}{c} e^{-Ru}$ (solid) and Lundberg's bound $e^{-Ru}$ (dashed), with $R = \frac16$.
:::

The capital decreases only at the claims, so ruin can occur only at a claim. Let $T_j$ be the time between the claims $j - 1$ and $j$, so the $T_j$ are i.i.d. $\operatorname{Exp}(\lambda)$. Right after the claim $k$, the capital is $u - (Z_1 + \cdots + Z_k)$ with $Z_j = Y_j - cT_j$. So ruin is the event that the random walk with the steps $Z_j$ ever goes above $u$. When $c/\lambda > \mathbb{E}[Y_1]$, the steps have a negative mean, and this is a large deviation of the walk.

::: proposition prop:ldev-lundberg (Lundberg's inequality)
In the Cramér-Lundberg model, let $R > 0$ satisfy
$$ \lambda \big( \mathbb{E}[e^{R Y_1}] - 1 \big) = cR . $$ {#eq:ldev-lundberg}
Then $\psi(u) \le e^{-Ru}$ for each $u \ge 0$.
:::

::: proof
The steps $Z_j$ are i.i.d., and
$$ \mathbb{E}[e^{RZ_1}] = \mathbb{E}[e^{RY_1}] \, \mathbb{E}[e^{-RcT_1}] = \mathbb{E}[e^{RY_1}] \frac{\lambda}{\lambda + cR} = 1 $$
by @eq:ldev-lundberg. Let $\psi_k(u)$ be the probability that the walk goes above $u$ within its first $k$ steps. We show $\psi_k(u) \le e^{-Ru}$ for all $u$ by induction on $k$. For $k = 0$, $\psi_0 = 0$. After the first step, the walk $Z_2, Z_2 + Z_3, \ldots$ is independent of $Z_1$ and has the same law as the whole walk. So
$$ \psi_{k+1}(u) = \mathbb{P}(Z_1 > u) + \mathbb{E}\big[ \psi_k(u - Z_1) \mathbf{1}\{Z_1 \le u\} \big] . $$
On $\{Z_1 > u\}$, $1 \le e^{-R(u - Z_1)}$. On $\{Z_1 \le u\}$, $\psi_k(u - Z_1) \le e^{-R(u - Z_1)}$ by the induction hypothesis. So $\psi_{k+1}(u) \le \mathbb{E}[e^{-R(u - Z_1)}] = e^{-Ru}$. The events increase with $k$, so $\psi(u) = \lim_k \psi_k(u) \le e^{-Ru}$ by the continuity of $\mathbb{P}$.
:::

::: lean prop:ldev-lundberg
:::

The equation @eq:ldev-lundberg says $\Lambda_Z(R) = 0$, where $\Lambda_Z$ is the cumulant generating function of a step. It is convex with $\Lambda_Z(0) = 0$ and $\Lambda_Z'(0) = \mathbb{E}[Z_1] < 0$, so it has at most one positive root. For the claims $\operatorname{Exp}(1)$, $\mathbb{E}[e^{RY_1}] = 1/(1 - R)$, and the equation becomes $\lambda/(1 - R) = c$, that is $R = 1 - \lambda/c$. For $c = 1.2$ this is $R = \frac16$. For exponential claims the exact value is $\psi(u) = \frac{\lambda}{c} e^{-Ru}$ [@feller1971], so the bound is off only by the constant factor $\frac{\lambda}{c}$. The Go function `Ruined` simulates the walk with the seed $7$:

| $u$ | simulated | exact | Lundberg's bound |
| --- | --- | --- | --- |
| $0$ | $0.8304$ | $0.8333$ | $1$ |
| $5$ | $0.3615$ | $0.3622$ | $0.4346$ |
| $10$ | $0.1575$ | $0.1574$ | $0.1889$ |
| $20$ | $0.0289$ | $0.0297$ | $0.0357$ |

The simulation stops a path when its capital exceeds $u + 150$, because from there the ruin probability is below $e^{-25}$. To make $\psi(u) \le 10^{-3}$, the bound asks for $u \ge 6 \log 1000 = 41.4$ mean claims of capital. Chapter 10 proves Lundberg's inequality again with a martingale and the optional stopping theorem.

## Telling two coins apart

A coin has the head probability $0.5$ or $0.6$, and we observe $n$ tosses. The likelihood ratio test chooses $0.6$ when the likelihood under $0.6$ is at least the likelihood under $0.5$. Let $\mu_0 = (0.5, 0.5)$ and $\mu_1 = (0.4, 0.6)$ be the two laws on $\{\text{tails}, \text{heads}\}$. Under $\mu_0$, the log of the likelihood ratio is $S_n = \sum_i X_i$ with $X_i = \log(\mu_1(\xi_i)/\mu_0(\xi_i))$, where $\xi_i$ is the outcome of the toss $i$. The cumulant generating function of $X_1$ under $\mu_0$ is
$$ \Lambda(t) = \log \sum_a \mu_0(a)^{1 - t} \mu_1(a)^t . $$
The error under $\mu_0$ is $\{S_n \ge 0\}$. The mean of each term is $\mathbb{E}_0[X_1] = -H(\mu_0 \mid \mu_1) < 0$, so this is a large deviation. By the Chernoff bound and @thm:ldev-cramer, its probability is $e^{-nC + o(n)}$, where
$$ C = I(0) = -\min_{0 \le t \le 1} \log \sum_a \mu_0(a)^{1 - t} \mu_1(a)^t . $$ {#eq:ldev-chernoff-information}
The number $C$ is the Chernoff information of the two laws [@chernoff1952]. The error under $\mu_1$ has the same exponent, since the sum in @eq:ldev-chernoff-information is symmetric under the exchange of $\mu_0$ with $\mu_1$ and of $t$ with $1 - t$. The minimum lies in $[0, 1]$ because $\Lambda(0) = \Lambda(1) = 0$ and $\Lambda$ is convex. The Go function `ChernoffInformation` gives $C = 0.005077$ at $t = 0.4983$. So both errors are at most $e^{-0.005077 n}$, and $n = 908$ tosses make both at most $1\%$. Volume P5 on information theory takes this further.

::: check chk:ldev-uses
1. In @prop:ldev-importance, what is the bound on the relative error of the tilted mean for $n = 100$ with $N = 10^6$ runs?
2. Find $R$ in @eq:ldev-lundberg for claims of the fixed size $1$, with $\lambda = 1$ and $c = 2$, to three digits.
3. Why is $C$ at most $H(\mu_0 \mid \mu_1)$ and at most $H(\mu_1 \mid \mu_0)$?
:::

## Relative entropy in statistics {#sec:ldev-link-p2 link=P2}

In P2, the relative entropy is the [[kullback-leibler-divergence|Kullback-Leibler divergence]]. The [[maximum-likelihood-estimator|maximum likelihood estimator]] maximizes $\frac1n \sum_i \log p_\vartheta(X_i)$, and by the strong law this tends to $-H(\mu \mid p_\vartheta) - h(\mu)$ when the data have the law $\mu$. So the estimator looks for the model law closest to $\mu$ in relative entropy. When the parameter set is finite and $\mu = p_{\vartheta_0}$, a wrong parameter wins only on a large deviation, and @eq:ldev-chernoff-information bounds its probability. Such an estimator is a [[consistent-estimator|consistent estimator]], and its probability of error decays exponentially. The [[neyman-pearson-lemma|Neyman-Pearson lemma]] says that the likelihood ratio test of this section is the best test of its size, and the [[likelihood-ratio-test|likelihood ratio test]] of P2 extends it to composite hypotheses.
