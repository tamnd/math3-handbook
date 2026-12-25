---
title: Bayes rules
---

The second way to choose a rule is a mean of the risk with weights. Let $\Theta$ be a Borel subset of a Euclidean space, let the loss $L$ be measurable on $\Theta \times A$, and let $P_\theta(B)$ be measurable in $\theta$ for each measurable $B \subseteq \mathcal{X}$. For a [[prior-distribution|prior]] $\pi$, a probability measure on $\Theta$, the [[bayes-risk|Bayes risk]] of a rule $\delta$ is
$$ r(\pi, \delta) = \int_\Theta R(\theta, \delta) \, \pi(d\theta) , \qquad r(\pi) = \inf_\delta r(\pi, \delta) , $$ {#eq:dcsn-bayes-risk}
where the infimum is over all rules, randomized or not. A **Bayes rule** for $\pi$ is a rule $\delta$ with $r(\pi, \delta) = r(\pi) < \infty$.

## The rule that minimizes the posterior loss

Let $\vartheta$ be a random parameter with the law $\pi$, and let $X$ have the law $P_\theta$ given $\vartheta = \theta$. Write $M$ for the law of $X$ in this experiment, $M(B) = \int P_\theta(B) \, \pi(d\theta)$. By @lem:smod-regular-vector there is a regular conditional law of $\vartheta$ given $X$, a probability $\Pi(d\theta \mid x)$ on $\Theta$ for each $x$. This is the [[posterior-distribution|posterior law]]. If the laws $P_\theta$ have densities $p_\theta$ with respect to a σ-finite measure $\mu$, and $(\theta, x) \mapsto p_\theta(x)$ is measurable, then
$$ \Pi(d\theta \mid x) = \frac{p_\theta(x) \, \pi(d\theta)}{m(x)} , \qquad m(x) = \int_\Theta p_\theta(x) \, \pi(d\theta) , $$ {#eq:dcsn-posterior}
for $M$-almost every $x$. Indeed $m$ is a density of $M$, so $0 < m(X) < \infty$ almost surely, and Tonelli's theorem gives $\mathbb{P}(\vartheta \in D, X \in B) = \int_B \Pi(D \mid x) \, M(dx)$. The *posterior loss* of the action $a$ is
$$ \rho(a \mid x) = \int_\Theta L(\theta, a) \, \Pi(d\theta \mid x) . $$ {#eq:dcsn-posterior-loss}

::: theorem thm:dcsn-bayes (Bayes rules minimize the posterior loss) {lean="none: Mathlib has ProbabilityTheory.IsBayesEstimator for nonrandomized estimators, but not the converse"}
Let some rule have a finite Bayes risk for $\pi$. Let $\delta_\pi$ be a decision rule, so a measurable map from $\mathcal{X}$ to $A$, with
$$ \rho(\delta_\pi(x) \mid x) = \inf_{a \in A} \rho(a \mid x) \qquad \text{for } M\text{-almost every } x . $$ {#eq:dcsn-minimizer}
Then $\delta_\pi$ is a Bayes rule for $\pi$. A rule $\delta$ is a Bayes rule for $\pi$ if and only if $\delta(x, \cdot)$ has all its mass on the points $a$ where $\rho(\cdot \mid x)$ is smallest, for $M$-almost every $x$.
:::

::: proof
Let $\delta$ be any rule. Everything is nonnegative, so Tonelli's theorem and @thm:cexp-disintegration give
$$ r(\pi, \delta) = \mathbb{E} \int_A L(\vartheta, a) \, \delta(X, da) = \int_{\mathcal{X}} \int_A \rho(a \mid x) \, \delta(x, da) \, M(dx) . $$ {#eq:dcsn-bayes-exchange}
Let $\rho^*(x) = \rho(\delta_\pi(x) \mid x)$. The inner integral is at least $\rho^*(x)$ for almost every $x$, and it is $\rho^*(x)$ for the rule $\delta_\pi$. So $r(\pi, \delta) \ge r(\pi, \delta_\pi)$, and the right side is finite by the hypothesis. This shows that $\delta_\pi$ is a Bayes rule.

The difference $r(\pi, \delta) - r(\pi, \delta_\pi)$ is the integral of $\int_A (\rho(a \mid x) - \rho^*(x)) \, \delta(x, da) \ge 0$. It is $0$ exactly when this function is $0$ for $M$-almost every $x$. That is the condition in the last statement.
:::

The theorem assumes that a measurable minimizer exists. For a finite set $A$ it does: take the first action in a list for which $\rho(a \mid x)$ is smallest. In the three examples that follow the minimizer is a formula.

::: example ex:dcsn-three-losses (Mean, median, cut)
*Squared loss.* Let $A = \mathbb{R}^k \supseteq \Theta$ and $L(\theta, a) = \lvert a - \theta \rvert^2$. If some rule has a finite Bayes risk, then by @eq:dcsn-bayes-exchange $\rho(a \mid x) < \infty$ for some $a$, for almost every $x$. So the posterior law has a finite second moment and a mean $\bar\theta(x)$, and
$$ \rho(a \mid x) = \lvert a - \bar\theta(x) \rvert^2 + \rho(\bar\theta(x) \mid x) . $$ {#eq:dcsn-posterior-mean}
The posterior mean is the only minimizer. All Bayes rules agree with it for $M$-almost every $x$.

*Absolute loss.* For $A = \mathbb{R}$ and $L(\theta, a) = \lvert a - \theta \rvert$ each median of the posterior law is a minimizer (@prop:conj-posterior-median). The smallest median is a measurable function of $x$.

*A test.* Let the loss be $c_0$ for the rejection of $\Theta_0$ when $\theta \in \Theta_0$, and $c_1$ for the other wrong decision. Then $\rho(1 \mid x) = c_0 \, \Pi(\Theta_0 \mid x)$ and $\rho(0 \mid x) = c_1 (1 - \Pi(\Theta_0 \mid x))$. A Bayes rule rejects if
$$ \Pi(\Theta_0 \mid x) < \frac{c_1}{c_0 + c_1} , $$
and it does not reject if the opposite strict inequality holds. At equality it may do anything.
:::

@fig:dcsn-posterior-loss shows the three decisions for one posterior law. A coin shows $2$ heads in $10$ tosses, and the prior of $p$ is uniform. The posterior law is $\operatorname{Beta}(3, 9)$. Its mean is $0.25$ and its median is $0.236$. The posterior chance of $p \ge \frac12$ is $0.033$.

::: figure fig:dcsn-posterior-loss {fig=p7-dcsn-posterior-loss width=1.0 panels=2}
(a) The posterior density of $p$ after $2$ heads in $10$ tosses, for the uniform prior. The solid vertical line is the mean, and the dashed one is the median. The shaded area to the right of $\frac12$ is the posterior chance $0.033$ of the hypothesis $p \ge \frac12$. A test with equal costs rejects this hypothesis. (b) The posterior loss of the estimate $a$: the squared loss (solid), which is smallest at the mean, and the absolute loss (dashed), which is smallest at the median.
:::

## When is a Bayes rule admissible?

A rule that is better than a Bayes rule has a Bayes risk that is not larger, so it is a Bayes rule too. Two hypotheses rule this out.

::: proposition prop:dcsn-bayes-admissible (Admissible Bayes rules) {lean="none: Mathlib has no admissible rules"}
Let $\delta_\pi$ be a Bayes rule for the prior $\pi$.

1. Suppose that each Bayes rule $\delta$ for $\pi$ has $\delta(x, \cdot) = \delta_\pi(x, \cdot)$ for all $x$ outside a set that is null under every $P_\theta$, $\theta \in \Theta$. Then $\delta_\pi$ is admissible.
2. Suppose that $\delta_\pi$ has a finite risk function, that each rule with a finite risk function has a continuous one, and that $\pi(U) > 0$ for each nonempty open subset $U$ of $\Theta$. Then $\delta_\pi$ is admissible.
:::

::: proof
Let $\delta$ be better than $\delta_\pi$. Then $r(\pi, \delta) \le r(\pi, \delta_\pi) = r(\pi)$, so $\delta$ is a Bayes rule. In part 1 the two rules agree outside a set that is null under every $P_\theta$. So they have the same risk function, and $\delta$ is not better. In part 2 both risk functions are finite and hence continuous. At some $\theta_0$ the difference $R(\theta_0, \delta_\pi) - R(\theta_0, \delta)$ is $2\varepsilon > 0$, so it is at least $\varepsilon$ on an open set $U$ around $\theta_0$ in $\Theta$. It is nowhere negative. So $r(\pi, \delta_\pi) - r(\pi, \delta) \ge \varepsilon \, \pi(U) > 0$, which contradicts that $\delta_\pi$ is a Bayes rule.
:::

For part 1 it is not enough that the Bayes rule is unique up to $M$-null sets. A set can be null for $M$ and have a positive chance under a $P_\theta$ that the prior does not see. For example, let the prior have mass only at $p = 0$. After a toss with heads the posterior law is not determined, since heads have the chance $0$ under $M$. If the null sets of $M$ are null for every $P_\theta$, the two conditions are the same. This holds for the normal laws and each prior. For binomial data it holds for each prior that has some mass inside $(0, 1)$. So for the squared loss the posterior means $\frac{a + X}{a + b + n}$ for the priors $\operatorname{Beta}(a, b)$ are all admissible. In particular the estimate $(X + 1.58)/13.16$ of @sec:dcsn-opening, with exact constants, is admissible.

## Measures of infinite mass

Formula @eq:dcsn-posterior makes sense for some measures that are not probabilities. Let $\pi$ be a σ-finite measure on $\Theta$ with $\pi(\Theta) = \infty$ and
$$ 0 < m(x) = \int_\Theta p_\theta(x) \, \pi(d\theta) < \infty $$ {#eq:dcsn-improper}
for all $x$ outside a set that is null for every $P_\theta$. Then @eq:dcsn-posterior defines a probability for these $x$. A **generalized Bayes rule** for $\pi$ is a rule that minimizes the posterior loss of @eq:dcsn-posterior-loss for this law, again outside a null set of the model. For $X$ with the law $N(\theta, 1)$ and Lebesgue measure $\pi$ on $\mathbb{R}$ we get $m(x) = 1$, and the posterior law is $N(x, 1)$. So $X$ is a generalized Bayes rule for the squared loss.

The proof of @prop:dcsn-bayes-admissible says nothing about such rules, since their Bayes risk can be infinite. In fact $X$ is admissible in dimension $1$ (@sec:dcsn-admissibility) and not in dimension $3$ (@sec:dcsn-stein), although it is the generalized Bayes rule of Lebesgue measure in both cases.

The estimator $X$ is not a Bayes rule for a prior with a finite second moment. No unbiased estimator with a positive Bayes risk is. If $\delta(X)$ is the posterior mean and $E_\theta \, \delta(X) = \theta$ for all $\theta$, then $\mathbb{E} \, \vartheta \delta(X)$ is both $\mathbb{E} \, \delta(X)^2$ and $\mathbb{E} \, \vartheta^2$. So $\mathbb{E}(\delta(X) - \vartheta)^2 = 0$ (@exr:conj-unbiased-bayes).

::: check chk:dcsn-bayes
1. A coin has the chance $\frac13$ or $\frac23$ of heads, each with the prior mass $\frac12$. One toss shows heads. Find the posterior law, and a Bayes rule for the squared loss and for the test with $c_0 = c_1$.
2. Let $\Theta = \{0, 1\}$, and let the prior have the mass $1$ at $0$. Describe all Bayes rules for the squared loss if $P_0$ and $P_1$ have the same null sets. Are they admissible?
3. Which Bayes rule do we get for the absolute loss if the posterior law is $N(\bar\theta, v)$? And which one for the loss $\lvert a - \theta \rvert^2 + 5$?
:::
