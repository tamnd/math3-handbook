---
title: Comparing estimators
---

The opening of the chapter showed three estimators of a coin's $p$ whose error curves cross. This is the normal situation, not an accident. Here is a second example. Let $\bar X$ be the mean of a normal sample with $\operatorname{Var} \bar X = 1$, so that $\bar X \sim \mathcal{N}(\theta, 1)$, and let $0 < c < 1$. The shrunken estimator $c\bar X$ pulls the mean toward 0. It has the bias $(c - 1)\theta$ and the variance $c^2$, so
$$ \operatorname{MSE}_{c\bar X}(\theta) = c^2 + (1 - c)^2 \theta^2 . $$
At $\theta = 0$ this is $c^2 < 1$, better than $\bar X$. For large $|\theta|$ it grows without bound. The curve crosses the flat line at 1 where $(1 - c)^2\theta^2 = 1 - c^2$, that is at $|\theta| = \sqrt{\frac{1 + c}{1 - c}}$: at $|\theta| = 3$ for $c = 0.8$, and at $|\theta| = \sqrt3 \approx 1.73$ for $c = 0.5$. @fig:pest-mse-crossing shows the three curves.

::: figure fig:pest-mse-crossing {fig=p2-pest-mse-crossing width=0.75}
The mean squared errors of $\bar X$, $0.8 \bar X$ and $0.5 \bar X$ as estimators of a normal mean $\theta$, when $\operatorname{Var} \bar X = 1$. Each shrunken estimator beats $\bar X$ near $\theta = 0$ and loses for large $|\theta|$. The curve of $0.8\bar X$ meets the line at $\theta = \pm 3$.
:::

## No estimator is best everywhere

Could some estimator $T^*$ have the smallest mean squared error at every $\theta$ at once? Compare it with the constant estimator $T = \theta_0$, whose error is 0 at $\theta_0$. Then $\operatorname{MSE}_{T^*}(\theta_0) = 0$, so $T^* = \theta_0$ with probability 1 under $P_{\theta_0}$. In the normal model, every $P_\theta$ gives the probability 0 to the same sets, because all the densities are positive everywhere. So $T^* = \theta_0$ with probability 1 under every $P_\theta$. The same argument with another value $\theta_1 \ne \theta_0$ gives $T^* = \theta_1$, which is a contradiction. So in this model no estimator is best at every $\theta$.

There are three ways out, and each one leads to a part of statistics.

1. Restrict the class of estimators. Among unbiased estimators, a best one often exists, as @thm:pest-lehmann-scheffe showed. The constant $\theta_0$ is excluded, because it is biased.
2. Compare the worst cases. An estimator is minimax when its largest mean squared error over $\Theta$ is the smallest possible. The third estimator of the opening, $\frac{X + \sqrt n / 2}{n + \sqrt n}$, has the constant error $\frac{1}{4(\sqrt n + 1)^2} \approx 0.0144$ for $n = 10$, below the largest error $\frac{1}{4n} = 0.025$ of $\frac Xn$. It is in fact minimax, and P7 gives the tools for the proof.
3. Compare averages. Give each $\theta$ a weight and minimize the weighted mean of $\operatorname{MSE}(\theta)$. This leads to Bayes estimators, which Chapter 7 meets with conjugate priors, and P7 treats in general.

There is also a weaker comparison that does not need a choice. An estimator $T$ is inadmissible when another estimator $T'$ has $\operatorname{MSE}_{T'}(\theta) \le \operatorname{MSE}_T(\theta)$ for all $\theta$, with strict inequality for some $\theta$. There is no reason to use an inadmissible estimator. By @prop:pest-s2-mse, $S_n^2$ is inadmissible for a normal variance under the mean squared error, because $\hat\sigma_n^2$ is better at every $\sigma^2$.

## Relative efficiency

When two consistent estimators both have errors of the order $\frac{1}{\sqrt n}$, we compare their variances for large $n$. Suppose that $\operatorname{Var}_\theta T_{1,n} \approx \frac{v_1(\theta)}{n}$ and $\operatorname{Var}_\theta T_{2,n} \approx \frac{v_2(\theta)}{n}$, with small biases. The relative efficiency of $T_2$ to $T_1$ is
$$ e(T_2, T_1) = \frac{v_1(\theta)}{v_2(\theta)} . $$
It has a direct meaning. $T_1$ with $n$ observations has about the same variance as $T_2$ with $\frac{v_2}{v_1} n$ observations. If $e = 0.5$, then $T_2$ needs twice as much data as $T_1$ for the same accuracy.

The classic case is the mean against the median for a law symmetric about $\theta$. Both estimate the centre $\theta$. The mean has the variance $\frac{\sigma^2}{n}$. The [[median|median]] needs a limit theorem. We use the convergence in distribution of P1 (@def:convergence-in-distribution).

::: proposition prop:pest-median-efficiency (The median against the mean)
Let $X_1, X_2, \dots$ be independent with the distribution function $F(x - \theta)$, where $F$ has a density $f$ that is continuous and positive at 0, and $F(0) = \frac12$. Let $\operatorname{Med}_n$ be the sample median for odd $n$. Then
$$ \sqrt n (\operatorname{Med}_n - \theta) \to \mathcal{N}\Big( 0, \frac{1}{4 f(0)^2} \Big) \quad \text{in distribution.} $$
If the law also has the variance $\sigma^2$, the relative efficiency of the median to the mean is $4 f(0)^2 \sigma^2$. It is $\frac2\pi \approx 0.64$ for the normal law and 2 for the Laplace law with the density $\frac{1}{2b} e^{-|x|/b}$.
:::

::: proof
We may take $\theta = 0$. Let $n = 2m + 1$ and fix $x$. The median is at most $\frac{x}{\sqrt n}$ exactly when at least $m + 1$ observations are at most $\frac{x}{\sqrt n}$. The number $B_n$ of such observations has the law $\operatorname{Bin}(n, p_n)$ with $p_n = F(\frac{x}{\sqrt n})$, so
$$ P\big( \sqrt n \operatorname{Med}_n \le x \big) = P(B_n \ge m + 1) = 1 - P(B_n \le m) . $$
Since $f$ is continuous at 0, $p_n = \frac12 + \frac{x}{\sqrt n}\big( f(0) + \varepsilon_n \big)$ with $\varepsilon_n \to 0$. Standardize $B_n$ with its mean $np_n$ and its standard deviation $s_n = \sqrt{n p_n (1 - p_n)}$, and put
$$ z_n = \frac{m - np_n}{s_n} = \frac{-\frac12 - x\sqrt n \, (f(0) + \varepsilon_n)}{s_n} , $$
so that $P(B_n \le m)$ is the probability that the standardized sum is at most $z_n$.

Since $\frac{s_n}{\sqrt n} \to \frac12$, we get $z_n \to -2 f(0) x$. The Berry-Esseen bound (@prop:berry-esseen) applies to the $n$ Bernoulli summands of $B_n$ for each $n$. Their ratio $\frac{\rho}{\sigma^3} = \frac{p_n^2 + (1 - p_n)^2}{\sqrt{p_n(1 - p_n)}}$ stays below 3 for large $n$, because $p_n \to \frac12$. So
$$ \big| P(B_n \le m) - \Phi(z_n) \big| \le \frac{0.4748 \cdot 3}{\sqrt n} \to 0 . $$
Hence $P(\sqrt n \operatorname{Med}_n \le x) \to 1 - \Phi(-2f(0)x) = \Phi(2 f(0) x)$, the distribution function of $\mathcal{N}(0, \frac{1}{4f(0)^2})$ at $x$.

The ratio of the variances $\frac{\sigma^2}{n}$ and $\frac{1}{4 f(0)^2 n}$ is $4 f(0)^2 \sigma^2$. For $\mathcal{N}(0, \sigma^2)$, $f(0) = \frac{1}{\sqrt{2\pi}\sigma}$ and the efficiency is $\frac{4\sigma^2}{2\pi\sigma^2} = \frac2\pi$. For the Laplace law, $f(0) = \frac{1}{2b}$ and $\sigma^2 = 2b^2$, so the efficiency is $4 \cdot \frac{1}{4b^2} \cdot 2b^2 = 2$.
:::

At the normal law, the median needs about $\frac{\pi}{2} \approx 1.57$ times as many observations as the mean. At the Laplace law, with heavier tails, it needs only half as many. @fig:pest-mean-median shows the efficiency for Student's $t$ laws with $\nu$ degrees of freedom, which Chapter 2 defines. For $\nu = 3$ the median is better, with the efficiency about 1.62. The two estimators are equally good between $\nu = 4$ and $\nu = 5$. For the Cauchy law, the $t$ law with $\nu = 1$, the mean has no variance at all: $\bar X_n$ has the same Cauchy law as one observation, and it is not consistent, while the median is.

::: figure fig:pest-mean-median {fig=p2-pest-mean-median width=0.75}
The relative efficiency $4 f(0)^2 \sigma^2$ of the median to the mean for Student's $t$ laws with $\nu = 3, \dots, 30$ degrees of freedom. Above the line at 1 the median is better. The dots fall from about 1.62 at $\nu = 3$ toward the normal value $\frac2\pi \approx 0.64$ (dashed).
:::

## Efficient or resistant

The mean is the best unbiased estimator of a normal centre (@ex:pest-umvu-cases). The median uses only the order of the observations. It loses about a third of the information at the normal law, but it is resistant. One wild value can move the mean as far as it likes, but it moves the median at most to a neighbouring observation. When the tails are heavy, or a few values may be wrong, the median wins. The [[trimmed-mean|trimmed mean]] of Chapter 1 (@def:desc-trimmed-mean) lies between the two.

The choice depends on what we believe about the data, which is again the question of the model (@pit:pest-model-assumption). When the model is in doubt, we want estimators that keep a high efficiency over a whole range of models and do not fail badly in any of them. P7 and the later chapters of P2 return to this idea.

::: pitfall pit:pest-efficiency-asymptotic (Relative efficiency is a large sample measure)
The efficiency $\frac2\pi$ is a limit as $n \to \infty$. For small samples the exact ratio of the variances differs. For normal samples of size 3, the median has the variance $0.449\,\sigma^2$ and the mean $0.333\,\sigma^2$, so the ratio is $0.74$, not $0.64$. For size 11 the ratio is $0.66$. For small samples, simulate with `MonteCarlo` and the estimator `Median` of the Go package.
:::

::: check chk:pest-comparison
1. For $\bar X \sim \mathcal{N}(\theta, 1)$, at which $\theta$ does $0.9\bar X$ have a smaller mean squared error than $\bar X$?
2. The median of a sample of 101 normal observations has about the same variance as the mean of how many?
3. Find the relative efficiency of the median to the mean for the logistic law with $F(x) = \frac{1}{1 + e^{-x}}$, whose variance is $\frac{\pi^2}{3}$.
:::
