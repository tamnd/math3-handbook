---
title: Le Cam's third lemma
---

We know the limit law of a statistic under $P_n$. What is its limit law under $Q_n$?

## The general formula

For two fixed laws with $Q$ absolutely continuous with respect to $P$ the answer is @eq:cgla-split: $Q(X \in B) = E_P [ \mathbf{1}_B(X) \frac{dQ}{dP} ]$. So we need the joint law of $X$ and the ratio. **Le Cam's third lemma** says that the same formula holds in the limit.

::: theorem thm:cgla-third-lemma (Le Cam's third lemma) {lean="none: not in Mathlib"}
Let $Q_n$ be contiguous to $P_n$. Let $X_n$ be statistics with values in $\mathbb{R}^m$, and let $(X_n, \frac{dQ_n}{dP_n}) \Rightarrow (X, V)$ under $P_n$. Then
$$ R(B) = E \big[ \mathbf{1}_B(X) \, V \big] , \qquad B \subseteq \mathbb{R}^m \text{ Borel} , $$ {#eq:cgla-third}
is a probability law, and $X_n \Rightarrow R$ under $Q_n$.
:::

::: proof
By @thm:cgla-first-lemma $E V = 1$, and $V \ge 0$. So $R$ is a probability law, by monotone convergence. For every bounded Borel function $f$ we have $\int f \, dR = E [f(X) V]$. This holds for indicators, then for simple functions and their uniform limits.

Let $f$ be bounded and continuous with $\lvert f \rvert \le C$, and let $L_n = dQ_n/dP_n$, with the density $p_n$ of $P_n$. By @eq:cgla-split
$$ E_{Q_n} f(X_n) = E_{P_n} \big[ f(X_n) L_n \big] + E_{Q_n} \big[ f(X_n) \, \mathbf{1} \{ p_n = 0 \} \big] . $$
The sets $\{p_n = 0\}$ have the $P_n$-chance $0$. By contiguity their $Q_n$-chance goes to $0$, and so does the last term.

The function $(x, v) \mapsto f(x) v$ is continuous. So $f(X_n) L_n \Rightarrow f(X) V$ under $P_n$. These variables are uniformly integrable. To see it, let $\varepsilon > 0$ and take $\delta$ and $n_0$ from @lem:cgla-epsilon. By @eq:cgla-tight $P_n(L_n > K) < \delta$ for $K > \frac1\delta$. Hence
$$ E_{P_n} \big[ L_n \, \mathbf{1} \{ L_n > K \} \big] \le Q_n(L_n > K) < \varepsilon \qquad \text{for } n \ge n_0 , $$
where we give $L_n$ the value $0$ on $\{p_n = 0\}$. The finitely many other $L_n$ are integrable, and $\lvert f(X_n) L_n \rvert \le C L_n$. By @prop:wconv-ui-means $E_{P_n} [f(X_n) L_n] \to E[f(X) V] = \int f \, dR$.
:::

The theorem also holds along a subsequence: apply it to the laws in the subsequence. We use this in @sec:cgla-representation.

## The normal case

::: corollary cor:cgla-shift (The mean moves by the covariance) {lean="none: rests on thm:cgla-third-lemma"}
Let $X_n$ be statistics with values in $\mathbb{R}^m$, and let under $P_n$
$$ \begin{pmatrix} X_n \\ \ln \frac{dQ_n}{dP_n} \end{pmatrix} \Rightarrow N \bigg( \begin{pmatrix} \mu \\ -\frac12 \sigma^2 \end{pmatrix} , \begin{pmatrix} \Sigma & \tau \\ \tau^{\mathsf T} & \sigma^2 \end{pmatrix} \bigg) . $$ {#eq:cgla-joint}
Then the sequences are mutually contiguous, and under $Q_n$
$$ X_n \Rightarrow N(\mu + \tau, \Sigma) . $$ {#eq:cgla-shift}
The joint normal law may be singular.
:::

::: proof
By @cor:cgla-log-normal the sequences are mutually contiguous. Let $(X, W)$ have the limit law in @eq:cgla-joint. By the mapping theorem $(X_n, \frac{dQ_n}{dP_n}) \Rightarrow (X, e^W)$. So under $Q_n$ the limit law is $R(B) = E[\mathbf{1}_B(X) e^W]$.

If $\sigma = 0$, then $W = 0$ and $\tau = 0$, and $R$ is the law of $X$. Let $\sigma > 0$. Then
$$ X = \mu + \frac{\tau}{\sigma^2} \big( W + \tfrac12 \sigma^2 \big) + Y , \qquad Y \sim N \Big( 0, \, \Sigma - \frac{\tau \tau^{\mathsf T}}{\sigma^2} \Big) , $$
where $Y$ is independent of $W$, because $Y$ and $W$ are jointly normal with the covariance $0$. The weight $e^W$ has the mean $1$ and depends only on $W$. So it does not change the law of $Y$, and $Y$ and $W$ stay independent. It changes the density of $W$ from that of $N(-\frac12 \sigma^2, \sigma^2)$ to
$$ e^w \cdot \frac{1}{\sigma \sqrt{2 \pi}} \exp \Big( - \frac{(w + \frac12 \sigma^2)^2}{2 \sigma^2} \Big) = \frac{1}{\sigma \sqrt{2 \pi}} \exp \Big( - \frac{(w - \frac12 \sigma^2)^2}{2 \sigma^2} \Big) . $$
This is the density of $N(\frac12 \sigma^2, \sigma^2)$. So under $R$ the first part of the sum, $\mu + \frac{\tau}{\sigma^2}(W + \frac12 \sigma^2)$, has the mean $\mu + \tau$ and the covariance matrix $\tau \tau^{\mathsf T}/\sigma^2$. Together with $Y$ this is $N(\mu + \tau, \Sigma)$.
:::

The covariance matrix $\Sigma$ stays, and only the mean moves. The shift $\tau$ is the covariance of the statistic with the logarithm of the ratio. A statistic that is asymptotically uncorrelated with it has the same limit law under both sequences. For such a statistic the alternative cannot be seen.

If we take the pair $(X_n, \ln \frac{dQ_n}{dP_n})$ as the statistic, the covariance is $(\tau, \sigma^2)$. So under $Q_n$ the logarithm converges to $N(+\frac12 \sigma^2, \sigma^2)$, and it is still jointly normal with $X_n$.

::: example ex:cgla-coin-shift (The coin again)
In @ex:cgla-coin let $X_n = Z_n$. Under $P_n$ the pair $(Z_n, \ln \frac{dQ_n}{dP_n})$ converges to $(Z, 2hZ - 2h^2)$. This law is singular, with $\Sigma = 1$, $\sigma^2 = 4h^2$ and $\tau = 2h$. So $Z_n \Rightarrow N(2h, 1)$ under $Q_n$. This is the limit law of @sec:cgla-opening, now without a new central limit theorem.
:::

::: example ex:cgla-sign (Signs of normal data)
Let $P_n$ and $Q_n$ be the laws of $n$ values from $N(0, 1)$ and from $N(h/\sqrt n, 1)$. Let $X_n = \sqrt n \, (\hat p - \frac12)$, where $\hat p$ is the share of positive values. By @eq:cgla-normal-ratio
$$ \Big( X_n , \, \ln \frac{dQ_n}{dP_n} \Big) = \frac{1}{\sqrt n} \sum_{i=1}^n \big( \mathbf{1} \{ X_i > 0 \} - \tfrac12 , \; h X_i \big) - \big( 0 , \tfrac12 h^2 \big) . $$
By the central limit theorem for vectors (@thm:lind-multivariate) this converges to a normal law with $\Sigma = \frac14$, $\sigma^2 = h^2$ and
$$ \tau = h \, E \big[ X_1 \mathbf{1} \{ X_1 > 0 \} \big] = h \, \varphi_0(0) = 0.3989 \, h . $$
So under $Q_n$ we have $\sqrt n \, (\hat p - \frac12) \Rightarrow N(0.3989 \, h, \frac14)$. In units of the standard deviation $\frac12$ the mean is $0.7979 \, h$. The mean $\sqrt n \, \bar X$ of the data moves by $h$ and has the standard deviation $1$. So the signs keep about $80$ percent of the shift. @fig:cgla-third-lemma shows the lemma as a change of weights.
:::

::: figure fig:cgla-third-lemma {fig=p7-cgla-third-lemma width=0.98 panels=2}
The pairs of @ex:cgla-sign for $300$ samples of $100$ values from $N(0, 1)$, with $h = 1$. The horizontal axis is $\sqrt n \, (\hat p - \frac12)$, the vertical one $\ln (dQ_n/dP_n)$. (a) Each sample has the same weight. (b) The area of each point is proportional to the likelihood ratio. The cross marks the mean of the points in (a) and the weighted mean in (b). It moves from near $0$ to near the shift $\tau = 0.399$.
:::

::: check chk:cgla-third-lemma
1. Under $P_n$ let $(X_n, \ln \frac{dQ_n}{dP_n})$ converge to a normal law with the means $0$ and $-2$, the variances $1$ and $4$ and the correlation $\frac12$. Find the limit law of $X_n$ under $Q_n$.
2. In @ex:cgla-sign, what is the limit of the $Q_n$-chance that $\hat p$ is larger than $\frac12$?
3. Why is @thm:cgla-third-lemma false without contiguity?
:::
