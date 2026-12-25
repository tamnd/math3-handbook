---
title: The logic of a test
---

A test starts from a [[statistical-model]] $\{P_\theta : \theta \in \Theta\}$ for the data $X$, as in Chapter 3. A question about the data becomes a question about $\theta$: is it in one part of $\Theta$ or in the other?

::: definition def:hyt-hypotheses (Hypotheses)
A **statistical hypothesis** is a statement that the true parameter lies in a given subset of $\Theta$. A test compares two hypotheses on disjoint sets $\Theta_0$ and $\Theta_1$ with $\Theta_0 \cup \Theta_1 = \Theta$:
$$ H_0 : \theta \in \Theta_0 , \qquad H_1 : \theta \in \Theta_1 . $$
The **null hypothesis** $H_0$ is the hypothesis that the test may reject. The **alternative hypothesis** $H_1$ is the hypothesis that the test accepts when it rejects $H_0$. A hypothesis is simple when its set has one point, and composite otherwise.
:::

::: lean def:hyt-hypotheses
:::

S22 met the null and the alternative as statements about a population, together with the test statistic and the significance level of a school test. Here the hypotheses are sets of parameter values in a model, and the model can be any family of laws.

The two hypotheses do not play equal parts. The null is the statement that we keep unless the data speak against it. In the sleep study, $\Theta$ is the set of means $\mu$ of the gain, and the null is $\mu = 0$: the second drug adds nothing. The alternative $\mu > 0$ is the claim that a researcher wants to support.

::: definition def:hyt-test (Test)
A **test statistic** is a [[statistic]] $T = T(X)$ chosen to measure how far the data lie from $H_0$. A test rejects $H_0$ when $T$ falls in a set $R$, the **rejection region**, fixed before the data are seen. When large values of $T$ speak against $H_0$, the region has the form $R = \{t : t > c\}$, and $c$ is the critical value. The test is the function $\phi(x) = 1$ if $T(x) \in R$ and $\phi(x) = 0$ otherwise.
:::

::: lean def:hyt-test
:::

The test does not "accept" $H_0$ in a strong sense. When $T \notin R$, it says that the data do not give enough reason to reject $H_0$. @pit:hyt-accept returns to this point.

::: example ex:hyt-tea (The lady tasting tea)
R. A. Fisher opened his book on experiments with a lady who said she could taste whether the milk or the tea had been poured first into a cup [@fisher1935]. The experiment gives her eight cups, four of each kind, in a random order, and she must name the four with the milk first.

Let $T$ be the number of milk-first cups among the four she names. Under $H_0$, she cannot tell the kinds apart. Then her choice of four cups out of eight is a random choice, and $T$ has the [[hypergeometric-distribution|hypergeometric law]]:
$$ P_0(T = t) = \frac{\binom4t \binom4{4-t}}{\binom84} , \qquad t = 0, 1, 2, 3, 4 . $$
The numerators are 1, 16, 36, 16 and 1, out of $\binom84 = 70$. The test that rejects $H_0$ only when $T = 4$ wrongly rejects with probability $\frac1{70} = 0.0143$. The region $\{3, 4\}$ would reject with probability $\frac{17}{70} = 0.243$ under $H_0$, which is too often for a convincing proof of skill.
:::

## The two errors

A test can go wrong in two ways. It may reject $H_0$ when $H_0$ is true; S22 called this a type I error. It may fail to reject $H_0$ when $H_1$ is true; S22 called this a type II error. Jerzy Neyman and Egon Pearson named the two errors in 1933, as errors of the first and the second kind [@neyman1933]. @fig:hyt-opening shows the chances of both as areas under two densities.

::: definition def:hyt-size (Size and level)
The **size** of a test with the rejection region $R$ is the largest chance of a type I error,
$$ \alpha^* = \sup_{\theta \in \Theta_0} P_\theta(T \in R) . $$
A test has the **significance level** $\alpha$ when its size is at most $\alpha$.
:::

::: lean def:hyt-size
:::

For a simple null, the size is the single number $P_{\theta_0}(T \in R)$. For a composite null, the size is the worst case over $\Theta_0$. The usual levels are 0.05 and 0.01; they are habits, not laws of nature.

::: definition def:hyt-power-function (Power function)
The **power function** of a test with the rejection region $R$ is
$$ \beta(\theta) = P_\theta(T \in R) , \qquad \theta \in \Theta . $$
:::

::: lean def:hyt-power-function
:::

The power function holds both errors. On $\Theta_0$ it is the chance of a type I error, and the size is its supremum there. On $\Theta_1$ it is the power of the test at $\theta$, the chance of a correct rejection, and $1 - \beta(\theta)$ is the chance of a type II error. A good test has $\beta$ small on $\Theta_0$ and large on $\Theta_1$.

## The z test

The simplest case shows the trade between the two errors.

::: proposition prop:hyt-power-normal (Power of the one-sided z test)
Let $X_1, \ldots, X_n$ be an [[iid-sample]] from $\mathcal N(\mu, \sigma^2)$ with $\sigma$ known. The test of $H_0 : \mu \le \mu_0$ against $H_1 : \mu > \mu_0$ that rejects when
$$ Z = \frac{\sqrt n (\bar X_n - \mu_0)}{\sigma} > z_\alpha $$
has the power function $\beta(\mu) = \Phi\bigl(\sqrt n\, d - z_\alpha\bigr)$, where $d = \frac{\mu - \mu_0}{\sigma}$. The function $\beta$ is increasing, and the test has the size $\alpha$.
:::

::: proof
Under $P_\mu$, $\bar X_n \sim \mathcal N(\mu, \frac{\sigma^2}{n})$, so $Z = \sqrt n\, d + W$ with $W \sim \mathcal N(0, 1)$. Then
$$ \beta(\mu) = P(W > z_\alpha - \sqrt n\, d) = 1 - \Phi(z_\alpha - \sqrt n\, d) = \Phi(\sqrt n\, d - z_\alpha) , $$
by the symmetry of $\Phi$. Since $\Phi$ is increasing, so is $\beta$ in $\mu$. The supremum of $\beta$ over $\mu \le \mu_0$ is $\beta(\mu_0) = \Phi(-z_\alpha) = \alpha$.
:::

::: lean prop:hyt-power-normal
:::

The number $d$ is the effect in units of $\sigma$. The power depends on $\mu$, $\mu_0$, $\sigma$ and $n$ only through $\sqrt n\, d$. @fig:hyt-power draws $\beta$ for three sample sizes.

::: figure fig:hyt-power {fig=p2-hyt-power width=1}
The power functions $\Phi(\sqrt n\, d - 1.645)$ of the one-sided z test of size 0.05 for $n = 10$, 40 and 160, against the effect $d$. All three pass through 0.05 at $d = 0$. Each fourfold increase of $n$ halves the effect that the test detects with a given power.
:::

A smaller $\alpha$ moves each curve to the right: a test that wrongly rejects less often also detects less often. With $n$ fixed, the two errors trade against each other. Only more data lower both.

The formula gives the sample size for a chosen power. For the power $1 - b$ at the effect $d$, we need $\sqrt n\, d - z_\alpha \ge z_b$, so
$$ n \ge \Bigl(\frac{z_\alpha + z_b}{d}\Bigr)^2 . $$
For $\alpha = 0.05$, the power 0.9 and $d = 0.5$, this gives $n \ge \bigl(\frac{1.645 + 1.282}{0.5}\bigr)^2 = 34.3$, so 35 observations. Halving $d$ multiplies $n$ by four.

::: pitfall pit:hyt-accept (Not rejecting is not proving the null)
A test that does not reject $H_0$ has not shown that $H_0$ is true. With $n = 10$ and the effect $d = 0.25$, the z test of size 0.05 has the power $\Phi(\sqrt{10} \cdot 0.25 - 1.645) = 0.196$, and it misses the effect with probability 0.804. A study too small to detect an effect says little about its absence. Fisher put it this way: the null hypothesis is never proved or established, but is possibly disproved [@fisher1935; @miller2026h]. Report the power of the test, or a confidence interval for the effect, together with the verdict.
:::

::: check chk:hyt-logic
1. In the tea experiment, give the size of the test that rejects when $T \ge 3$, and explain why Fisher used the region $\{4\}$.
2. For the z test with $n = 25$, $\sigma = 2$ and $\alpha = 0.05$, give the power at $\mu = \mu_0 + 1$.
3. How many observations does the z test of size 0.01 need for the power 0.9 at $d = 0.5$? Use $z_{0.01} = 2.326$.
:::
