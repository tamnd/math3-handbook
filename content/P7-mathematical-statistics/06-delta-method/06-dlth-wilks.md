---
title: Wilks's theorem
---

Section 6.1 had one curve and three distances. Now the curve is a function of $k$ parameters, and the hypothesis is a surface.

## The log-likelihood is nearly quadratic

Let $X_1, X_2, \ldots$ be independent with a law from the model $\{P_\theta : \theta \in \Theta\}$, $\Theta \subseteq \mathbb{R}^k$, with the score $s_\theta$ and the information $I(\theta)$. Let $\ell_n(\theta) = \sum_i \ln p_\theta(X_i)$. In this section $\theta_0$ is the true parameter, and the model satisfies the conditions of @cor:mzes-mle at $\theta_0$: the information conditions on a ball around $\theta_0$, and the classical conditions for the score. So $\theta_0$ is an inner point, and $I = I(\theta_0)$ is invertible.

::: lemma lem:dlth-quadratic (Quadratic expansion) {lean="none: Mathlib has no differentiable statistical models"}
For $h \in \mathbb{R}^k$ with $\theta_0 + h/\sqrt n$ near $\theta_0$ let
$$ \ell_n \big( \theta_0 + \tfrac{h}{\sqrt n} \big) - \ell_n(\theta_0) = h^{\mathsf T} G_n s_{\theta_0} - \tfrac12 h^{\mathsf T} I h + \varrho_n(h) . $$ {#eq:dlth-quadratic}
If $h_n$ are random vectors with $h_n/\sqrt n = o_P(1)$, then $\varrho_n(h_n) = o_P(\lvert h_n \rvert^2)$. In particular $\sup_{\lvert h \rvert \le M} \lvert \varrho_n(h) \rvert \to 0$ in probability for each $M$.
:::

::: proof
Let $u = h/\sqrt n$ and $\lvert u \rvert \le \delta$. For each datum Taylor's formula with the integral of the rest gives $\ln p_{\theta_0 + u} - \ln p_{\theta_0} = u^{\mathsf T} s_{\theta_0} + \int_0^1 (1 - t) \, u^{\mathsf T} \dot s_{\theta_0 + tu} u \, dt$. We add over the data. Since $P s_{\theta_0} = 0$, the first terms give $h^{\mathsf T} G_n s_{\theta_0}$. Let $q_\delta = \sup \{ \lvert \dot s_\theta - \dot s_{\theta_0} \rvert : \lvert \theta - \theta_0 \rvert \le \delta \}$. Then
$$ \lvert \varrho_n(h) \rvert \le \tfrac12 \lvert h \rvert^2 \big( \lvert P_n \dot s_{\theta_0} + I \rvert + P_n q_\delta \big) . $$
The first term in the bracket goes to $0$ in probability by the law of large numbers and $V = I$ in @cor:mzes-mle. The mean $P q_\delta$ is small for a small $\delta$, as in the proof of @eq:mzes-local-lln, and $P_n q_\delta$ is small with a large chance by Markov's inequality.
:::

## Three statistics

The hypothesis is $\theta \in \Theta_0$ with $\theta_0 \in \Theta_0 \subseteq \Theta$. It *sets $r$ conditions* if there is a map $g = (g_1, \ldots, g_k)$ of a neighbourhood of $\theta_0$ onto an open set of $\mathbb{R}^k$, with an inverse map, both twice continuously differentiable, such that $\Theta_0$ is near $\theta_0$ the set where $g_1 = \cdots = g_r = 0$. So after a change of parameters the hypothesis fixes $r$ of the $k$ parameters. Let $\gamma = (g_1, \ldots, g_r)$, with the $r \times k$ derivative $\dot\gamma$.

Let $\hat\theta$ and $\hat\theta^0$ be estimators with values in $\Theta$ and $\Theta_0$. We need two properties:

1. *consistency*: $\hat\theta \to \theta_0$ and $\hat\theta^0 \to \theta_0$ in probability;
2. *near maxima*: for some ball $B$ around $\theta_0$ we have $\ell_n(\hat\theta) \ge \sup_B \ell_n - o_P(1)$ and $\ell_n(\hat\theta^0) \ge \sup_{B \cap \Theta_0} \ell_n - o_P(1)$.

Consistent maximum likelihood estimators over $\Theta$ and $\Theta_0$ have both. The three statistics are
$$ \begin{aligned} Q_n^{L} &= 2 \big( \ell_n(\hat\theta) - \ell_n(\hat\theta^0) \big) , \\ Q_n^{W} &= n \, \gamma(\hat\theta)^{\mathsf T} \big( \dot\gamma \, I^{-1} \dot\gamma^{\mathsf T} \big)^{-1} \gamma(\hat\theta) , \\ Q_n^{S} &= n \, \big( P_n s_{\hat\theta^0} \big)^{\mathsf T} I(\hat\theta^0)^{-1} \, P_n s_{\hat\theta^0} . \end{aligned} $$ {#eq:dlth-three}
In the second line $\dot\gamma$ and $I$ are taken at $\hat\theta$. The first statistic belongs to the likelihood ratio test (@def:hyt-lrt). The **Wald test** rejects if $Q_n^W$ is large. By @thm:dlth-delta the matrix in its bracket estimates the covariance of the limit law of $\sqrt n \, \gamma(\hat\theta)$. It needs only the estimate in the full model. The **score test** rejects if $Q_n^S$ is large. It needs only the estimate under the hypothesis: the score there would be $0$ if $\hat\theta^0$ were the best point of the full model.

::: theorem thm:dlth-wilks (Wilks, Wald, Rao) {lean="none: Mathlib has no asymptotic theory of estimators"}
Let the model satisfy the conditions of @cor:mzes-mle at $\theta_0$. Let the hypothesis be true and set $r$ conditions, $1 \le r \le k$. Let $\hat\theta$ and $\hat\theta^0$ be consistent near maxima as above. Then the three statistics in @eq:dlth-three differ from each other by $o_P(1)$, and each converges in law to $\chi^2_r$.
:::

*Plan of the proof.*

1. We change the parameters, so that the hypothesis is a linear subspace. No statistic changes.
2. Consistency and the quadratic expansion show that both errors are $O_P(1/\sqrt n)$.
3. In the coordinates $w = I^{1/2} h$ the log-likelihood is $-\frac12 \lvert Z_n - w \rvert^2$ up to a constant and an error. So $\hat\theta$ belongs to $Z_n$, and $\hat\theta^0$ to the projection of $Z_n$ on a subspace (@fig:dlth-wilks-geometry).
4. All three statistics are the squared distance of $Z_n$ from the subspace, and @thm:nlm-idempotent-chi-squared gives its law.

::: figure fig:dlth-wilks-geometry {fig=p7-dlth-wilks-geometry width=0.95 panels=2}
The geometry of the proof for $k = 2$ and $r = 1$. (a) The point $\hat h = \sqrt n \, (\hat\theta - \theta_0)$, the line of the hypothesis, and two level curves of the quadratic log-likelihood around $\hat h$. The point $\hat h^0$ is where a level curve touches the line. (b) The same picture in the coordinates $w = I^{1/2} h$. The level curves are circles, $\hat h^0$ becomes the foot of the perpendicular, and $Q_n^L$ is nearly the square of the dashed segment.
:::

::: proof
*Step 1.* Let $\kappa$ be the inverse of $g$ with $\lambda = g(\theta)$; we may take $g(\theta_0) = 0$. By @prop:unbi-information-rules the model $P_{\kappa(\lambda)}$ has the score $\tilde s_\lambda = \dot\kappa^{\mathsf T} s_{\kappa(\lambda)}$ and the information $\tilde I = \dot\kappa^{\mathsf T} I \dot\kappa$. The derivative of $\tilde s_\lambda$ consists of $\dot\kappa^{\mathsf T} \dot s \, \dot\kappa$ and of second derivatives of $\kappa$ times entries of $s$. Near $0$ it is continuous in $\lambda$. It is bounded by a constant times $M + \lvert s_{\theta_0} \rvert$, which has a finite mean, since $\lvert s_\theta - s_{\theta_0} \rvert \le M \lvert \theta - \theta_0 \rvert$. So the new model satisfies the conditions too. The value of $Q_n^L$ is the same. For $Q_n^S$ we have $s^{\mathsf T} \dot\kappa \, (\dot\kappa^{\mathsf T} I \dot\kappa)^{-1} \dot\kappa^{\mathsf T} s = s^{\mathsf T} I^{-1} s$. For $Q_n^W$ let $E = (\mathbf{1}_r \;\, 0)$ be the $r \times k$ matrix that takes the first $r$ coordinates. The conditions are now $E \lambda = 0$, and $E \tilde I^{-1} E^{\mathsf T} = E \dot g \, I^{-1} \dot g^{\mathsf T} E^{\mathsf T} = \dot\gamma \, I^{-1} \dot\gamma^{\mathsf T}$. So from now on $\theta_0 = 0$, and near $0$ the set $\Theta_0$ is the subspace $H = \{ h : Eh = 0 \}$ of the dimension $k - r$.

*Step 2.* Let $\hat h = \sqrt n \, \hat\theta$ and $\hat h^0 = \sqrt n \, \hat\theta^0$, let $\Delta_n = G_n s_0 \Rightarrow N(0, I)$, and let $c > 0$ be the least eigenvalue of $I$. The point $0$ is in $\Theta_0$, so $\ell_n(\hat\theta) - \ell_n(0) \ge - o_P(1)$. With @lem:dlth-quadratic
$$ - o_P(1) \le \lvert \hat h \rvert \, \lvert \Delta_n \rvert - \tfrac12 \big( c - o_P(1) \big) \lvert \hat h \rvert^2 . $$
With a chance that goes to $1$ this gives $\frac c4 \lvert \hat h \rvert^2 \le \lvert \hat h \rvert \lvert \Delta_n \rvert + 1$. Since $\Delta_n = O_P(1)$, we get $\hat h = O_P(1)$. The same argument gives $\hat h^0 = O_P(1)$.

*Step 3.* Let $Z_n = I^{-1/2} \Delta_n$, so $Z_n \Rightarrow Z \sim N(0, \mathbf{1}_k)$. For $h_n = O_P(1)$ and $w_n = I^{1/2} h_n$ the expansion @eq:dlth-quadratic is
$$ \ell_n \big( \tfrac{h_n}{\sqrt n} \big) - \ell_n(0) = \tfrac12 \lvert Z_n \rvert^2 - \tfrac12 \lvert Z_n - w_n \rvert^2 + o_P(1) . $$ {#eq:dlth-square}
Let $\hat w = I^{1/2} \hat h$ and $\hat w^0 = I^{1/2} \hat h^0$. We compare $\hat w$ with the point $w_n = Z_n$. As $\hat\theta$ is a near maximum, $\lvert Z_n - \hat w \rvert^2 \le o_P(1)$. Now let $\Pi$ be the orthogonal projection onto $I^{1/2} H$. With a chance that goes to $1$ $\hat w^0 \in I^{1/2} H$. We compare it with $\Pi Z_n$, which belongs to a point of $\Theta_0$. So
$$ \lvert Z_n - \Pi Z_n \rvert^2 + \lvert \Pi Z_n - \hat w^0 \rvert^2 = \lvert Z_n - \hat w^0 \rvert^2 \le \lvert Z_n - \Pi Z_n \rvert^2 + o_P(1) . $$
Hence
$$ \hat w = Z_n + o_P(1) , \qquad \hat w^0 = \Pi Z_n + o_P(1) . $$ {#eq:dlth-argmax}

*Step 4.* By @eq:dlth-square and @eq:dlth-argmax
$$ Q_n^L = \lvert Z_n - \hat w^0 \rvert^2 - \lvert Z_n - \hat w \rvert^2 + o_P(1) = \lvert (\mathbf{1}_k - \Pi) Z_n \rvert^2 + o_P(1) . $$ {#eq:dlth-lr-projection}
*The score.* By @eq:mzes-segment $\sqrt n \, P_n s_{\hat\theta^0} = \Delta_n - W_n \hat h^0$ with $W_n \to I$ in probability. This is $I^{1/2} (Z_n - \hat w^0) + o_P(1) = I^{1/2} (\mathbf{1}_k - \Pi) Z_n + o_P(1)$. The information is continuous, so $I(\hat\theta^0)^{-1} \to I^{-1}$, and $Q_n^S = \lvert (\mathbf{1}_k - \Pi) Z_n \rvert^2 + o_P(1)$. *Wald.* Let $K = I^{-1/2} E^{\mathsf T}$, a $k \times r$ matrix of the rank $r$. Then $E \hat h = K^{\mathsf T} \hat w = K^{\mathsf T} Z_n + o_P(1)$, and
$$ Q_n^W = (E \hat h)^{\mathsf T} \big( E I(\hat\theta)^{-1} E^{\mathsf T} \big)^{-1} E \hat h = Z_n^{\mathsf T} K (K^{\mathsf T} K)^{-1} K^{\mathsf T} Z_n + o_P(1) . $$
The matrix $K (K^{\mathsf T} K)^{-1} K^{\mathsf T}$ is the orthogonal projection onto the range of $K$. This range has the dimension $r$, and it is orthogonal to $I^{1/2} H$, since $K^{\mathsf T} I^{1/2} h = E h = 0$ for $h \in H$. So the matrix is $\mathbf{1}_k - \Pi$.

*The law.* The map $z \mapsto \lvert (\mathbf{1}_k - \Pi) z \rvert^2$ is continuous, and $\mathbf{1}_k - \Pi$ is symmetric and idempotent with the rank $r$. By @thm:wconv-mapping and @thm:nlm-idempotent-chi-squared the limit law is $\chi^2_r$.
:::

The information may be estimated at any point that converges to $\theta_0$, so each test uses the point that it has. Also $- P_n \dot s$ at this point may replace $I$, by @eq:mzes-local-lln. The theorem speaks about the limit under the hypothesis, for one fixed $\theta_0$. Section 10.7 treats alternatives. P2 describes the hypothesis by $r$ equations with independent gradients (@thm:hyt-wilks). @exr:dlth-equations shows that this is the same.

## Two examples

::: example ex:dlth-table (The table again)
Take the $20$ pairs of one treated patient and one control as $20$ observations of two independent variables with the values $0$ and $1$. Here $k = 2$, and the hypothesis $p_1 = p_2$ sets one condition. Then $Q^L = G = 5.134$. At the common estimate $\hat p = 0.425$ the information is the matrix $\mathbf{1}_2/(\hat p (1 - \hat p))$, and
$$ Q^S = \frac{20 \big( (0.6 - 0.425)^2 + (0.25 - 0.425)^2 \big)}{0.425 \cdot 0.575} = 5.013 . $$
So Pearson's statistic is the score statistic. Wald's statistic depends on the way in which we write the hypothesis. For $\gamma = p_1 - p_2$ it is $0.35^2$ divided by $\frac{0.6 \cdot 0.4}{20} + \frac{0.25 \cdot 0.75}{20}$, which is $5.731$. For the log odds ratio it is $4.763$. The limit law is the same, the statistic is not. The other two statistics do not change with the parameters.
:::

::: example ex:dlth-gamma (One of two gamma parameters)
Are the times between failures exponential? Take the gamma law with the shape $a$ and the mean $\mu$, both unknown, and the hypothesis $a = 1$. For each $a$ the best $\mu$ is $\bar x$. With $D = \ln \bar x - \frac1n \sum_i \ln x_i$ and $\psi = (\ln \Gamma)'$ the rest is a problem in one variable:
$$ \tfrac1n Q^L = 2 \big( \hat a \ln \hat a - \ln \Gamma(\hat a) - (\hat a - 1)(D + 1) \big) , \qquad \ln \hat a - \psi(\hat a) = D . $$
The information is a diagonal matrix with the entry $\psi'(a) - \frac1a$ for the shape. So $Q^W = n (\hat a - 1)^2 (\psi'(\hat a) - 1/\hat a)$. The score for the shape at $a = 1$ is $-\psi(1) - D$, where $-\psi(1) = 0.5772$ is Euler's constant, and $\psi'(1) = \frac{\pi^2}{6}$. So $Q^S = n (0.5772 - D)^2/(\frac{\pi^2}{6} - 1)$. For $n = 50$ and $D = 0.40$ we get $\hat a = 1.393$, $Q^L = 3.07$, $Q^W = 2.43$ and $Q^S = 2.43$. The p-values with $\chi^2_1$ are $0.080$, $0.119$ and $0.119$. No test rejects at $5$ percent.
:::

*Confidence sets.* Let $\gamma(\theta) \in \mathbb{R}^r$ be the parameter of interest. For each value $c$ test the hypothesis $\gamma(\theta) = c$ with $Q_n^L$. By @thm:hyt-duality the values $c$ that are not rejected form a confidence set, and its coverage goes to $1 - \alpha$. This set does not change if the parameters are changed.

::: check chk:dlth-wilks
1. A model has $5$ parameters. The hypothesis says that three means are equal. How many degrees of freedom are there?
2. For the simple hypothesis $\theta = \theta_0$ write the three statistics.
3. Where does the proof use that the hypothesis is true?
:::
