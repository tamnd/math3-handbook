---
title: Le Cam's first lemma
---

How can we see from the likelihood ratio, under one law only, that two sequences are contiguous?

## Limit laws of the ratios

Let $P_n$ and $Q_n$ be laws on the same space, for each $n$. We look at two random variables: the ratio $dQ_n/dP_n$ under $P_n$, and the ratio $dP_n/dQ_n$ under $Q_n$. Both are finite and nonnegative with chance $1$. By @eq:cgla-mean-ratio both have a mean of at most $1$. So Markov's inequality gives, for all $n$ and $K > 0$,
$$ P_n \Big( \frac{dQ_n}{dP_n} > K \Big) \le \frac1K , \qquad Q_n \Big( \frac{dP_n}{dQ_n} > K \Big) \le \frac1K . $$ {#eq:cgla-tight}
The two sequences of laws on $[0, \infty)$ are tight. By @thm:wconv-prokhorov every subsequence has a further subsequence along which the ratios converge in law. The ratios need not converge along the full sequence. A *limit law* of the ratios is a limit in law along some subsequence.

What can go wrong in the limit? The mean of $dQ_n/dP_n$ can be $1$ for every $n$, and the mean of a limit law can still be smaller. Then a part of $Q_n$ lives where the ratio is larger and larger. This part has a $P_n$-chance that goes to $0$, but its $Q_n$-chance does not.

::: example ex:cgla-lost-mass (Half of the mass runs away)
Let $P_n = N(0, 1)$ and let $Q_n$ be the law with the density $\frac12 \varphi_0(x - 1) + \frac12 \varphi_0(x - n)$. The ratio is
$$ \frac{dQ_n}{dP_n}(x) = \tfrac12 e^{x - 1/2} + \tfrac12 e^{n x - n^2/2} . $$
Under $P_n$ the second term goes to $0$ for every $x$. So the ratio converges in law to $V = \frac12 e^{X - 1/2}$ with $X \sim N(0, 1)$, and $E V = \frac12$. The other half of the mass of $Q_n$ lies near $x = n$ (@fig:cgla-first-lemma). There $P_n$ has nearly no mass. The sets $A_n = \{x > \frac n2\}$ show that $Q_n$ is not contiguous to $P_n$.
:::

::: figure fig:cgla-first-lemma {fig=p7-cgla-first-lemma width=0.98 panels=2}
The lost mass of @ex:cgla-lost-mass. (a) The density of $P_n$ (solid) and that of $Q_n$ for $n = 5$ (dashed). (b) The $Q_n$-chance that $dQ_n/dP_n$ is at most $K$, against $\ln K$, for $n = 3$ (dotted) and $n = 5$ (dashed). The solid curve is the limit for $n \to \infty$. It stays below $\frac12$, the mean of the limit law $V$.
:::

## The lemma

The next theorem is **Le Cam's first lemma**.

::: theorem thm:cgla-first-lemma (Le Cam's first lemma) {lean="none: not in Mathlib; contiguity has no definition there"}
The following statements are equivalent.

1. $Q_n$ is contiguous to $P_n$.
2. Each limit law $U$ of $dP_n/dQ_n$ under $Q_n$ has no mass at $0$: $P(U = 0) = 0$.
3. Each limit law $V$ of $dQ_n/dP_n$ under $P_n$ has the mean $E V = 1$.
4. For every $m$ and all statistics $T_n$ with values in $\mathbb{R}^m$: if $T_n \to 0$ in probability under $P_n$, then $T_n \to 0$ in probability under $Q_n$.
:::

*Plan of the proof.* We show $1 \Rightarrow 2 \Rightarrow 3 \Rightarrow 1$ and then $1 \Leftrightarrow 4$.

1. Where $dP_n/dQ_n$ is small, $P_n$ has little mass. So contiguity takes this mass from $Q_n$ too.
2. The mass of $Q_n$ at large values of $dQ_n/dP_n$ is the mass at small values of $dP_n/dQ_n$. If it is small, the means converge.
3. If the mean of the limit law is $1$, then the ratios below a large $K$ carry nearly all the mass of $Q_n$, and there $Q_n(A) \le K P_n(A)$.

::: proof
Let $p_n$ and $q_n$ be densities of $P_n$ and $Q_n$ with respect to $P_n + Q_n$, and let $L_n = dQ_n/dP_n$ and $M_n = dP_n/dQ_n$.

$1 \Rightarrow 2$. Let $M_n \Rightarrow U$ under $Q_n$ along a subsequence. For $j = 1, 2, \ldots$ the set $[0, \frac1j)$ is open in $[0, \infty)$. So by @thm:wconv-portmanteau there are numbers $n_1 < n_2 < \cdots$ with $Q_n(M_n < \frac1j) \ge P(U = 0) - \frac1j$ for all $n \ge n_j$ in the subsequence. For $n$ in the subsequence with $n_j \le n < n_{j + 1}$ let $A_n = \{ q_n > 0, \, p_n < \frac1j q_n \}$. For all other $n$ let $A_n = \emptyset$. Then $P_n(A_n) \le \frac1j Q_n(A_n) \le \frac1j$, so $P_n(A_n) \to 0$. By contiguity $Q_n(A_n) \to 0$. But $Q_n(A_n) \ge P(U = 0) - \frac1j$ for $n$ in the subsequence. So $P(U = 0) = 0$.

$2 \Rightarrow 3$. Let $L_n \Rightarrow V$ under $P_n$ along a subsequence. We take a further subsequence along which also $M_n \Rightarrow U$ under $Q_n$. By @eq:cgla-split the part of the mean of $L_n$ at large values is
$$ E_{P_n} \big[ L_n \, \mathbf{1} \{ L_n > K \} \big] = Q_n \big( 0 < M_n < \tfrac1K \big) \le Q_n \big( M_n \le \tfrac1K \big) . $$
The set $[0, \frac1K]$ is closed. So the upper limit of the right side is at most $P(U \le \frac1K)$. For $K \to \infty$ this goes to $P(U = 0) = 0$. Each single $L_n$ is integrable, so the $L_n$ in the subsequence are uniformly integrable. In the same way $E_{P_n} L_n = 1 - Q_n(M_n = 0) \to 1$. By @prop:wconv-ui-means $E V = \lim E_{P_n} L_n = 1$.

$3 \Rightarrow 1$. Suppose that $P_n(A_n) \to 0$, but $Q_n(A_n)$ does not go to $0$. Then there are $\varepsilon > 0$ and a subsequence with $Q_n(A_n) \ge \varepsilon$, and a further one along which $L_n \Rightarrow V$ under $P_n$. For every $K > 0$ @eq:cgla-split gives
$$ \begin{aligned} Q_n(A_n) &= 1 - Q_n(A_n^c) \le 1 - E_{P_n} \big[ \mathbf{1}_{A_n^c} \min(L_n, K) \big] \\ &\le 1 - E_{P_n} \min(L_n, K) + K P_n(A_n) . \end{aligned} $$
The function $\min(x, K)$ is bounded and continuous. So the right side goes to $1 - E \min(V, K)$. For $K \to \infty$ this number goes to $1 - E V = 0$ by monotone convergence. This contradicts $Q_n(A_n) \ge \varepsilon$.

$1 \Leftrightarrow 4$. If $Q_n$ is contiguous to $P_n$ and $P_n(\lvert T_n \rvert > \varepsilon) \to 0$, then $Q_n(\lvert T_n \rvert > \varepsilon) \to 0$. For the converse let $P_n(A_n) \to 0$ and $T_n = \mathbf{1}_{A_n}$. Then $T_n \to 0$ in probability under $P_n$, so also under $Q_n$, that is, $Q_n(A_n) \to 0$.
:::

In practice one computes one limit law, that of $dQ_n/dP_n$ under $P_n$. It answers the question in both directions. If $dQ_n/dP_n \Rightarrow V$ under $P_n$, then statement 3, and statement 2 with the roles of the sequences exchanged, say:

- $Q_n$ is contiguous to $P_n$ if and only if $E V = 1$;
- $P_n$ is contiguous to $Q_n$ if and only if $P(V > 0) = 1$.

In @ex:cgla-lost-mass we have $V > 0$, but $E V = \frac12$. So $P_n$ is contiguous to $Q_n$, and the converse is false. For the uniform laws of @ex:cgla-not-contiguous the ratio is the constant $(1 + \frac hn)^{-n}$ under $P_n$, so $V = e^{-h}$.

Statement 4 is the one that we use most often. It says that an error of the kind $o_P(1)$ under $P_n$ is also an $o_P(1)$ under $Q_n$. Here $o_P(1)$ stands for any random vector that goes to $0$ in probability.

## The normal case

For large samples the logarithm of the ratio is often nearly normal. We write $\ln 0 = - \infty$. If $\ln (dQ_n/dP_n)$ converges in law to a random variable with finite values, then the $P_n$-chance of $dQ_n/dP_n = 0$ goes to $0$.

::: corollary cor:cgla-log-normal (Normal logarithm) {lean="none: rests on thm:cgla-first-lemma"}
Let $\ln \frac{dQ_n}{dP_n} \Rightarrow N(\mu, \sigma^2)$ under $P_n$, with $\sigma \ge 0$.

1. $P_n$ is contiguous to $Q_n$, and $\mu \le - \frac12 \sigma^2$.
2. $Q_n$ is contiguous to $P_n$ if and only if $\mu = - \frac12 \sigma^2$. In this case the sequences are mutually contiguous.
:::

::: proof
The exponential function is continuous, so $dQ_n/dP_n \Rightarrow V = e^W$ with $W \sim N(\mu, \sigma^2)$. Since $V > 0$, $P_n$ is contiguous to $Q_n$. The mean is $E V = e^{\mu + \sigma^2/2}$, also for $\sigma = 0$. We have $E \min(V, K) = \lim_n E_{P_n} \min(L_n, K) \le 1$ for every $K$, so $E V \le 1$. This is the inequality in part 1. And $E V = 1$ holds if and only if $\mu = - \frac12 \sigma^2$.
:::

For the normal shift in @eq:cgla-normal-ratio the logarithm $h Z_n - \frac12 h^2$ has the law $N(-\frac12 h^2, h^2)$ for every $n$. The coin has it in the limit.

::: example ex:cgla-coin (The logarithm for the coin)
Let $P_n$ be the law of $n$ tosses of a fair coin, and $Q_n$ that of $n$ tosses with the chance $\frac12 + \frac{h}{\sqrt n}$. With the number $S$ of heads and $Z_n = (S - \frac n2)/(\frac12 \sqrt n)$ the logarithm of the ratio is
$$ \begin{aligned} \ln \frac{dQ_n}{dP_n} &= S \ln \Big( 1 + \frac{2h}{\sqrt n} \Big) + (n - S) \ln \Big( 1 - \frac{2h}{\sqrt n} \Big) \\ &= \frac n2 \ln \Big( 1 - \frac{4 h^2}{n} \Big) + \frac{\sqrt n}{2} Z_n \ln \frac{1 + 2h/\sqrt n}{1 - 2h/\sqrt n} . \end{aligned} $$
The first term goes to $-2 h^2$. The factor of $Z_n$ goes to $2h$. By the central limit theorem and @thm:wconv-slutsky the logarithm converges in law to $2 h Z - 2 h^2$ with $Z \sim N(0, 1)$. This is $N(-2h^2, 4h^2)$, and $-2 h^2 = -\frac12 \cdot 4 h^2$. So the sequences are mutually contiguous. For $n = 100$ and $h = 1$ the logarithm has the mean $-2.041$ and the standard deviation $2.027$, near the limits $-2$ and $2$.
:::

::: check chk:cgla-first-lemma
1. Let $dQ_n/dP_n \Rightarrow V$ under $P_n$, where $V$ is $0$ or $2$ with the chance $\frac12$ each. In which directions are the sequences contiguous?
2. Let $\ln (dQ_n/dP_n) \Rightarrow N(-1, 1)$ under $P_n$. How much mass is lost in the limit?
3. Where does the step $2 \Rightarrow 3$ use statement 2?
:::
