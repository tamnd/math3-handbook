---
title: Consistency
---

An estimator computed from a small sample can be far from the truth, whatever its quality. But more data should help. If Lan keeps adding observations, the estimate should settle down near the true value, and it should do so whatever the true value is. @fig:pest-consistency shows three runs of the variance estimator $\hat\sigma_n^2$ for exponential data with the variance 1. As $n$ grows, they close in on 1 inside a funnel of width proportional to $\frac{1}{\sqrt n}$.

::: figure fig:pest-consistency {fig=p2-pest-consistency width=0.75}
Three paths of $\hat\sigma_n^2$, the variance with the divisor $n$, for $n = 2, \dots, 1000$, from independent exponential observations with the rate 1, so that $\sigma^2 = 1$. The grey curves $1 \pm 2\sqrt{8/n}$, drawn from $n = 50$, mark about two standard errors, because $\operatorname{Var} \hat\sigma_n^2 \approx \frac{8}{n}$ for this law.
:::

## Consistent estimators

An estimator is now a sequence $T_n = t_n(X_1, \dots, X_n)$, one for each sample size. We use the [[convergence-in-probability|convergence in probability]] of P1 (@def:convergence-in-probability), under each law of the model.

::: definition def:pest-consistent (Consistent estimator)
A sequence of estimators $T_n$ of $g(\theta)$ is a **consistent estimator** of $g(\theta)$, or consistent, when, for every $\theta \in \Theta$ and every $\varepsilon > 0$,
$$ \lim_{n \to \infty} P_\theta \big( |T_n - g(\theta)| > \varepsilon \big) = 0 . $$
It is **strongly consistent** when $T_n \to g(\theta)$ almost surely under $P_\theta$, for every $\theta$ (@def:almost-sure-convergence).
:::

Strong consistency implies consistency (@prop:as-implies-probability). In this book "consistent" without a qualifier means the first kind. The condition must hold for every $\theta$, as for unbiasedness, because we do not know which $\theta$ is true. Consistency is a weak demand: it says nothing about the size of the error for a given $n$. The estimator $T_n = 7$ for $n \le 10^6$ and $T_n = \bar X_n$ for larger $n$ is consistent for the mean, and useless.

## Consistency from the mean squared error

The first method uses Chebyshev's idea: a small mean squared error leaves little room for large errors.

::: proposition prop:pest-mse-consistent (Mean squared error and consistency)
If $\operatorname{MSE}_{T_n}(\theta) \to 0$ as $n \to \infty$ for every $\theta \in \Theta$, then $T_n$ is consistent for $g(\theta)$. The condition holds exactly when the bias and the variance of $T_n$ both tend to 0, for every $\theta$.
:::

::: proof
Fix $\theta$ and $\varepsilon > 0$. Markov's inequality (@thm:markov-inequality) applied to $(T_n - g(\theta))^2$ gives
$$ P_\theta \big( |T_n - g(\theta)| > \varepsilon \big) \le P_\theta \big( (T_n - g(\theta))^2 \ge \varepsilon^2 \big) \le \frac{\operatorname{MSE}_{T_n}(\theta)}{\varepsilon^2} \to 0 . $$
By @thm:pest-bias-variance the mean squared error is the sum of the two terms $\operatorname{Var}_\theta T_n \ge 0$ and $b_{T_n}(\theta)^2 \ge 0$, and a sum of two terms that are not negative tends to 0 exactly when both terms do.
:::

::: example ex:pest-mse-consistent-cases
1. If the $X_i$ have the variance $\sigma^2 < \infty$, then $\bar X_n$ is unbiased with the variance $\frac{\sigma^2}{n} \to 0$, so it is consistent for the mean. This is the weak law of large numbers (@thm:weak-law) for laws with a finite variance.
2. For a normal sample, $S_n^2$ has the mean squared error $\frac{2\sigma^4}{n-1}$, and $\hat\sigma_n^2$ has $\frac{2n-1}{n^2}\sigma^4$ (@prop:pest-s2-mse). Both tend to 0, so both estimators are consistent.
3. In the uniform model, $M_n$ has the bias $-\frac{\theta}{n+1}$ and the variance $\frac{n\theta^2}{(n+1)^2(n+2)}$, so it is consistent for $\theta$, even though it is biased for each $n$.
:::

The third case shows that a biased estimator can be consistent. The bias only needs to vanish in the limit. Such an estimator is called asymptotically unbiased.

## Consistency from the law of large numbers

The second method does not need any variance. By the strong law of large numbers (@thm:strong-law), if $E_\theta |X_1|^k < \infty$, then the $k$th sample moment converges:
$$ \hat m_k = \frac1n \sum_{i=1}^n X_i^k \to E_\theta X_1^k \quad \text{almost surely.} $$
So each sample [[moment|moment]] is a strongly consistent estimator of the matching moment of the law. Most estimators are functions of several sample moments, and the next lemma passes consistency through such functions.

::: lemma lem:pest-continuous-map (Continuous maps keep consistency)
Let $U_n$ and $V_n$ be random variables with $U_n \to a$ and $V_n \to b$ in probability, for numbers $a$ and $b$. If $h$ is a function on $\mathbb{R}^2$ that is continuous at $(a, b)$, then $h(U_n, V_n) \to h(a, b)$ in probability. The same holds for almost sure convergence, and for any finite number of sequences.
:::

::: proof
Let $\varepsilon > 0$. By continuity there is a $\delta > 0$ such that $|h(u, v) - h(a, b)| \le \varepsilon$ whenever $|u - a| < \delta$ and $|v - b| < \delta$. So the event $\{|h(U_n, V_n) - h(a, b)| > \varepsilon\}$ is contained in $\{|U_n - a| \ge \delta\} \cup \{|V_n - b| \ge \delta\}$, and
$$ \mathbb{P} \big( |h(U_n, V_n) - h(a, b)| > \varepsilon \big) \le \mathbb{P}(|U_n - a| \ge \delta) + \mathbb{P}(|V_n - b| \ge \delta) \to 0 . $$
For almost sure convergence, fix an outcome $\omega$ with $U_n(\omega) \to a$ and $V_n(\omega) \to b$. Then $h(U_n(\omega), V_n(\omega)) \to h(a, b)$ by continuity, and such outcomes have the probability 1. More sequences need only more terms in the union.
:::

::: example ex:pest-variance-consistent
Let $X_1, X_2, \dots$ be a sample from any law with a finite variance $\sigma^2$. Then $\hat\sigma_n^2 = \frac1n \sum_i X_i^2 - \bar X_n^2 = \hat m_2 - \hat m_1^2$. Here $\hat m_2 \to \sigma^2 + \mu^2$ and $\hat m_1 \to \mu$ almost surely, and $h(u, v) = u - v^2$ is continuous, so $\hat\sigma_n^2 \to \sigma^2$ almost surely. Then $S_n^2 = \frac{n}{n-1} \hat\sigma_n^2 \to \sigma^2$ too, and $S_n = \sqrt{S_n^2} \to \sigma$ because the square root is continuous. This proof needs only $E X_1^2 < \infty$. The proof by the mean squared error needs the variance of $\hat\sigma_n^2$, and hence the fourth moment. For the exponential law with the rate 1, the fourth central moment is 9, and $\operatorname{Var} \hat\sigma_n^2$ is about $\frac{9 - 1}{n} = \frac{8}{n}$, the width of the funnel in @fig:pest-consistency.
:::

## Consistency needs identifiability

Suppose that $\theta \ne \theta'$ have the same law, $P_\theta = P_{\theta'}$, and that $g(\theta) \ne g(\theta')$. Then no estimator of $g$ is consistent. Indeed, put $\varepsilon = \frac13 |g(\theta) - g(\theta')|$. The two events $A_n = \{|T_n - g(\theta)| \le \varepsilon\}$ and $B_n = \{|T_n - g(\theta')| \le \varepsilon\}$ are disjoint, and each has the same probability under $P_\theta$ as under $P_{\theta'}$. Consistency would give $P_\theta(A_n) \to 1$ and $P_{\theta'}(B_n) = P_\theta(B_n) \to 1$, so $P_\theta(A_n \cup B_n) \to 2$, which is impossible. In the fish model of Tom's mixture (@ex:pest-mixture-labels), no estimator can consistently estimate $\lambda$ on the whole of $(0, 1) \times \mathbb{R}^2$.

::: pitfall pit:pest-fisher-consistency (Two meanings of consistency)
R. A. Fisher introduced the word in 1922 with a different meaning. In his words, "A statistic satisfies the criterion of consistency, if, when it is calculated from the whole population, it is equal to the required parameter" [@fisher1922, p. 309]. This is a condition on the rule applied to the law itself, now called Fisher consistency. P2 uses the definition of this section. For functions of sample moments the two agree, by @lem:pest-continuous-map. In general they are different conditions, so check which one a text means.
:::

::: check chk:pest-consistency
1. Is the first observation $X_1$ a consistent estimator of the mean $\mu$? Why or why not?
2. Let $X_1, X_2, \dots$ be Bernoulli with the parameter $p$. Show that $\bar X_n (1 - \bar X_n)$ is consistent for $p(1 - p)$.
3. Show that $\frac{n}{n+3}\bar X_n + \frac{5}{n}$ is consistent for $\mu$ when the variance is finite.
:::
