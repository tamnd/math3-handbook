---
title: Minimax rules
---

The third way looks at the largest risk $\sup_\theta R(\theta, \delta)$ and needs no prior. A **minimax rule** is a rule $\delta$ whose largest risk is as small as possible: $\sup_\theta R(\theta, \delta) \le \sup_\theta R(\theta, \delta')$ for every rule $\delta'$, randomized or not. To prove that a rule is minimax we need a lower bound for the largest risk of every rule. Priors give it, because a mean is at most the largest value:
$$ \sup_{\theta \in \Theta} R(\theta, \delta') \ge \int_\Theta R(\theta, \delta') \, \pi(d\theta) = r(\pi, \delta') \ge r(\pi) \qquad \text{for each rule } \delta' \text{ and each prior } \pi . $$ {#eq:dcsn-prior-bound}
We take the hypotheses on $\Theta$ and $L$ from @sec:dcsn-bayes.

## One prior

The best lower bound comes from a prior with the largest $r(\pi)$. A prior $\pi$ is a **least favorable prior** if $r(\pi') \le r(\pi)$ for every prior $\pi'$.

::: theorem thm:dcsn-minimax (A Bayes rule that is minimax) {lean="none: Mathlib has the inequality ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk, but no minimax rules"}
Let $\delta_\pi$ be a Bayes rule for the prior $\pi$, and let $R(\theta, \delta_\pi) \le r(\pi, \delta_\pi)$ for all $\theta \in \Theta$.

1. The rule $\delta_\pi$ is minimax, and $\pi$ is least favorable.
2. If each Bayes rule for $\pi$ agrees with $\delta_\pi$ outside a set that is null under every $P_\theta$, then $\delta_\pi$ is the only minimax rule, up to such sets.
:::

::: proof
By the hypothesis $\sup_\theta R(\theta, \delta_\pi) \le r(\pi)$, and by @eq:dcsn-prior-bound every rule has a largest risk of at least $r(\pi)$. So $\delta_\pi$ is minimax. For another prior $\pi'$ we have $r(\pi') \le r(\pi', \delta_\pi) \le \sup_\theta R(\theta, \delta_\pi) \le r(\pi)$.

Let $\delta'$ be minimax too. Then $r(\pi, \delta') \le \sup_\theta R(\theta, \delta') \le r(\pi)$, so $\delta'$ is a Bayes rule for $\pi$, and part 2 follows.
:::

The hypothesis holds in particular when the risk of $\delta_\pi$ is constant. It also holds when $\pi$ has all its mass on the points where the risk of $\delta_\pi$ is largest.

::: proposition prop:dcsn-binomial-minimax (The minimax estimate of a proportion) {lean="none: Mathlib has no minimax estimators for binomial data"}
Let $X$ be binomial with $n \ge 1$ trials and the chance $p \in [0, 1]$. For the squared loss, with $A = \mathbb{R}$ or $A = [0, 1]$,
$$ \delta_n(X) = \frac{X + \frac12 \sqrt n}{n + \sqrt n} $$ {#eq:dcsn-binomial-rule}
has the constant risk $\frac{1}{4(\sqrt n + 1)^2}$. It is the only minimax rule, and $\operatorname{Beta}(\frac12 \sqrt n, \frac12 \sqrt n)$ is least favorable.
:::

::: proof
By @thm:conj-beta-binomial the posterior law for the prior $\operatorname{Beta}(a, a)$ with $a = \frac12 \sqrt n$ is $\operatorname{Beta}(a + X, a + n - X)$, with the mean $\frac{a + X}{2a + n} = \delta_n(X)$. So $\delta_n$ is the Bayes rule for the squared loss. The numerator of $\delta_n - p$ is $(X - np) + \sqrt n (\frac12 - p)$. So
$$ R(p, \delta_n) = \frac{n \, p(1 - p) + n \, (\frac12 - p)^2}{(n + \sqrt n)^2} = \frac{\frac14 n}{n (\sqrt n + 1)^2} = \frac{1}{4 (\sqrt n + 1)^2} . $$
Its Bayes risk is the same number, and @thm:dcsn-minimax applies. Each $x \in \{0, \ldots, n\}$ has a positive chance under $M$, so the Bayes rule is unique for every $x$, and $\delta_n$ is the only minimax rule.
:::

This proves the statement that P2 made for $n = 10$. @fig:dcsn-beta-priors shows the least favorable priors. They come closer to $p = \frac12$ as $n$ grows, since the largest risk of the share $X/n$ is there.

::: figure fig:dcsn-beta-priors {fig=p7-dcsn-beta-priors width=0.75}
The densities of the least favorable priors $\operatorname{Beta}(\frac12 \sqrt n, \frac12 \sqrt n)$ for a proportion after $n = 4$, $16$ and $100$ tosses. For $n = 4$ the prior is uniform. For $n = 100$ it is $\operatorname{Beta}(5, 5)$.
:::

A minimax rule can be a bad choice in practice. For $n = 100$ the constant risk is $0.002066$, only a little below the largest risk $0.0025$ of $X/n$. In return, $\delta_n$ has the larger risk for all $p$ outside the interval $(0.29, 0.71)$.

The coin has only two results. The rule serves for all data in $[0, 1]$.

::: corollary cor:dcsn-bounded-laws (The mean of an unknown law on the unit interval) {lean="none: Mathlib has no minimax estimators for binomial data"}
Let $Y_1, \ldots, Y_n$ be a sample from an unknown law $Q$ on $[0, 1]$, and let $S = Y_1 + \cdots + Y_n$. For the squared loss the rule $\delta_n(S)$ is minimax for the mean of $Q$ over the class of all laws $Q$ on $[0, 1]$.
:::

::: proof
Let $p$ be the mean of $Q$. Since $0 \le Y_1 \le 1$, we have $Y_1^2 \le Y_1$, so $\operatorname{Var} Y_1 \le p - p^2$, with equality exactly for the law on $\{0, 1\}$ with the mean $p$. The numerator of $\delta_n(S) - p$ is $(S - np) + \sqrt n (\frac12 - p)$, and
$$ E \, (\delta_n(S) - p)^2 = \frac{n \operatorname{Var} Y_1 + n (\frac12 - p)^2}{(n + \sqrt n)^2} \le \frac{1}{4 (\sqrt n + 1)^2} . $$
On the other side, the laws on $\{0, 1\}$ belong to the class. For them the data are $n$ single tosses, $S$ is sufficient, and by @prop:dcsn-sufficient-rules each rule has the risk function of a rule that uses only $S$. By @prop:dcsn-binomial-minimax its largest risk is at least $\frac{1}{4(\sqrt n + 1)^2}$, already over these laws.
:::

## A sequence of priors

For a parameter in all of $\mathbb{R}$ there is often no least favorable prior. Then a sequence of priors does the work.

::: theorem thm:dcsn-minimax-limit (Minimax rules from a sequence of priors) {lean="none: Mathlib has the inequality ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk, but no minimax rules"}
Let $\delta$ be a rule, and let $\pi_1, \pi_2, \ldots$ be priors with $\lim_j r(\pi_j) = \sup_\theta R(\theta, \delta)$. Then $\delta$ is minimax.
:::

::: proof
For every rule $\delta'$ and every $j$, @eq:dcsn-prior-bound gives $\sup_\theta R(\theta, \delta') \ge r(\pi_j)$. Let $j \to \infty$.
:::

::: proposition prop:dcsn-mean-minimax (The mean of normal data) {lean="none: Mathlib has no minimax estimators for the normal mean"}
Let $X_1, \ldots, X_n$ be a sample from $N(\theta, \sigma^2 \mathbf{1}_d)$ with $\theta \in \mathbb{R}^d$ and a known $\sigma^2 > 0$. For the loss $\lvert a - \theta \rvert^2$ the mean $\bar X$ is minimax, for every dimension $d$. Its risk is $d \sigma^2/n$ for all $\theta$.
:::

::: proof
Each coordinate of $\bar X - \theta$ has the variance $\sigma^2/n$, which gives the risk. For $\tau > 0$ let $\pi_\tau$ be the prior $N(0, \tau^2 \mathbf{1}_d)$. Then the pairs (coordinate $i$ of $\vartheta$, coordinate $i$ of the data) are independent for $i = 1, \ldots, d$. By @thm:conj-normal-normal the posterior law of coordinate $i$ has the variance $\big( \frac{1}{\tau^2} + \frac{n}{\sigma^2} \big)^{-1}$ for all data. The posterior mean is the Bayes rule, and its Bayes risk is the sum of the posterior variances,
$$ r(\pi_\tau) = d \, \Big( \frac{1}{\tau^2} + \frac{n}{\sigma^2} \Big)^{-1} . $$ {#eq:dcsn-normal-bayes-risk}
For $\tau \to \infty$ this tends to $d \sigma^2/n$, the risk of $\bar X$. Now use @thm:dcsn-minimax-limit.
:::

The theorem says that no rule has a largest risk below $d\sigma^2/n$. It does not say that $\bar X$ is admissible or that it is the only minimax rule. For $d \ge 3$ both are false, as we shall see in @sec:dcsn-stein.

::: check chk:dcsn-minimax
1. Let $p$ be known to lie in $[0, \frac14]$. Is the largest risk of $X/n$ still $\frac{1}{4n}$? Is $\delta_n$ still a minimax rule by our proof?
2. A Bayes rule for $\pi$ has the risk $0.3$ at two points with all the prior mass, and at most $0.3$ elsewhere. What follows?
3. Compute the risk of $c \bar X$ for a real number $c$ in @prop:dcsn-mean-minimax. For which $c$ is this rule minimax?
:::
