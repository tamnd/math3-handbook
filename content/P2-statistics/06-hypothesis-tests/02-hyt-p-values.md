---
title: P-values
---

A test at the level 0.05 gives one bit: reject or not. Two studies may both reject, one with the statistic barely past the critical value and the other far past it. The p-value keeps that information. It is the smallest level at which the data reject.

Throughout the section, large values of the test statistic $T$ speak against $H_0$, and the tests have the regions $R_c = \{T \ge c\}$.

::: definition def:hyt-p-value (P-value)
Let $t$ be the observed value of $T$. The **p-value** of the data is
$$ p(t) = \sup_{\theta \in \Theta_0} P_\theta(T \ge t) . $$
For a simple null $\Theta_0 = \{\theta_0\}$, it is the chance under $H_0$ of a value of $T$ at least as extreme as the one observed.
:::

::: lean def:hyt-p-value
:::

S22 met the p-value as the chance of a result as extreme as the observed one, if the null is true. The definition here adds the supremum, which handles a composite null.

The p-value is the smallest level at which the data reject. The test with the region $R_c$ has the size $\alpha(c) = \sup_{\Theta_0} P_\theta(T \ge c)$, a nonincreasing function of $c$. The data reject at the level $\alpha$ when $t \ge c$ for some $c$ with $\alpha(c) \le \alpha$. The choice $c = t$ is the largest one that still rejects, and its size is $\alpha(t) = p(t)$. So the data reject at the level $\alpha$ exactly when $p(t) \le \alpha$.

::: example ex:hyt-coin (A coin)
A coin falls heads 15 times in 20 tosses. Is it biased towards heads? Let $X$ be the number of heads, binomial with the parameters 20 and $p$, and test $H_0 : p \le \frac12$ against $H_1 : p > \frac12$. For each $c$, $P_p(X \ge c)$ increases in $p$, so the supremum over $p \le \frac12$ is at $p = \frac12$:
$$ p(15) = \sum_{k=15}^{20} \binom{20}{k} 2^{-20} = \frac{21700}{1048576} = 0.0207 . $$
The data reject at 5 percent but not at 1 percent. If the question had been "is the coin fair?", values far below 10 would count against $H_0$ as well. The two-sided p-value doubles the tail, $0.0414$, because the law is symmetric under $p = \frac12$.
:::

The function `BinomialUpper` of `examples/P2/hypothesis` computes $P(X \ge k)$ from the regularized incomplete beta function, with no sum over $k$.

## The law of a p-value

The p-value is a statistic, a function of the data, so it has a law. When the null holds, the law is uniform, or more spread towards 1 than uniform.

::: theorem thm:hyt-p-uniform (P-values under the null)
For each $\theta \in \Theta_0$ and each $u \in [0, 1]$,
$$ P_\theta\bigl(p(T) \le u\bigr) \le u . $$
If $\Theta_0 = \{\theta_0\}$ and $T$ has a continuous distribution function under $\theta_0$, then $p(T)$ has the uniform law on $[0, 1]$ under $\theta_0$.
:::

::: proof
Fix $\theta \in \Theta_0$, and let $G(t) = P_\theta(T \ge t)$. Since $p(t) \ge G(t)$ for each $t$, the event $\{p(T) \le u\}$ lies in $\{G(T) \le u\}$, and it suffices to show $P_\theta(G(T) \le u) \le u$. For $u = 1$ there is nothing to prove, so let $u < 1$.

The function $G$ is nonincreasing, and $G(t) \to 1$ as $t \to -\infty$. So the set $A = \{t : G(t) \le u\}$ is either empty or a half line to the right with the end point $t^* = \inf A$. If $A$ is empty, the probability is 0. If $t^* \in A$, then $A = [t^*, \infty)$ and $P_\theta(T \in A) = G(t^*) \le u$. If $t^* \notin A$, then $A = (t^*, \infty)$, and $P_\theta(T > t^*)$ is the limit of $G(s)$ as $s$ decreases to $t^*$ within $A$, a limit of numbers at most $u$.

Now let $T$ have a continuous distribution function $F$ under $\theta_0$, and let $0 < u < 1$. Then $G = 1 - F$ is continuous, with the limits 1 and 0 at $-\infty$ and $+\infty$. So $A$ is not empty, $A = [t^*, \infty)$ is closed, and continuity gives $G(t^*) = u$, since $G > u$ to the left of $t^*$. Hence $P_{\theta_0}(p(T) \le u) = G(t^*) = u$ for all $u \in (0, 1)$, which is the uniform law.
:::

::: lean thm:hyt-p-uniform
:::

The second part is the quantile transform of P1 in another form: $F(T)$ is uniform when $F$ is continuous (@thm:quantile-transform), and $p(T) = 1 - F(T)$. The first part says that a test that rejects when $p \le \alpha$ has the level $\alpha$ in every model, discrete or not. @fig:hyt-p-uniform shows the law of the p-value under the null and under an alternative.

::: figure fig:hyt-p-uniform {fig=p2-hyt-p-uniform width=1}
Histograms of 10,000 p-values of the one-sided z test, simulated with a fixed seed. Left: $Z \sim \mathcal N(0, 1)$, the null; the histogram is flat. Right: $Z \sim \mathcal N(2, 1)$; the p-values pile up near 0, and 64 percent of them are below 0.05, the power $\Phi(2 - 1.645) = 0.639$.
:::

Under an alternative, the law of the p-value moves towards 0, and the chance that $p \le 0.05$ is the power of the test at the level 0.05.

For a discrete statistic the inequality is strict for most $u$. Let $X$ be binomial with the parameters 10 and $\frac12$. The p-values $P(X \ge k)$ take only eleven values, and the largest of them that is at most 0.05 is $P(X \ge 9) = 0.0107$. So a test that rejects when $p \le 0.05$ has the size 0.0107, far below its level. @sec:hyt-neyman-pearson returns to this gap.

## What a p-value does not say

In 2016 the American Statistical Association issued a statement on p-values with six principles [@wasserstein2016]. The second says that a p-value does not measure the probability that the studied hypothesis is true. It also does not measure the probability that the data came from chance. The third says that decisions "should not be based only on whether a p-value passes a specific threshold," in its words. The fifth says that a p-value does not measure the size of an effect or the importance of a result. The sixth says: "By itself, a p-value does not provide a good measure of evidence regarding a model or hypothesis."

These principles follow from the definition. The p-value is a probability about the data, computed under $H_0$, not a probability about $H_0$. The same effect gives a smaller p-value with more data.

::: pitfall pit:hyt-p-not-probability (A p-value is not the chance that the null is true)
Suppose that a field tests 1000 hypotheses, of which 900 are true nulls and 100 are false, with tests of the level 0.05 and the power 0.5. About 45 true nulls and 50 false nulls are rejected. So 45 of the 95 rejections, 47 percent, are false, although each one has $p \le 0.05$. The chance that a rejected null is true depends on how many nulls are true to begin with, which the p-value does not know. Chapter 7 computes such probabilities with a prior.
:::

::: check chk:hyt-p-values
1. A die falls 6 in 9 of 30 throws. Write the p-value for $H_0 : p = \frac16$ against $p > \frac16$ as a sum, and say which tail it uses.
2. Under $H_0$ the statistic $T$ has the law $\mathcal N(0, 1)$, and the test rejects for large $T$. Give the p-value of $t = 2.1$, and the law of $p(T)$ when $T \sim \mathcal N(1, 1)$, as a distribution function.
3. Ten independent studies each test a true null at the level 0.05. What is the chance that at least one of them reports $p \le 0.05$?
:::
