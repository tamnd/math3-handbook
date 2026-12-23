---
title: Likelihood ratio tests
---

The Neyman-Pearson lemma rejects when the ratio of two likelihoods is large. When both hypotheses are composite, each likelihood is a function of $\theta$, not a number. The natural step is to compare the best fit under $H_0$ with the best fit over all of $\Theta$.

::: definition def:hyt-lrt (Likelihood ratio test)
Let $L_n$ be the [[likelihood-function|likelihood]] of the data (@def:mle-likelihood). The likelihood ratio statistic for $H_0 : \theta \in \Theta_0$ is
$$ \Lambda_n = \frac{\sup_{\theta \in \Theta_0} L_n(\theta)}{\sup_{\theta \in \Theta} L_n(\theta)} . $$
The **likelihood ratio test** rejects $H_0$ when $\Lambda_n$ is small, that is, when $-2 \ln \Lambda_n$ is larger than a critical value.
:::

::: lean def:hyt-lrt
:::

Always $0 \le \Lambda_n \le 1$, because the supremum over the larger set is at least as large. If $\hat\theta_n$ maximizes $L_n$ over $\Theta$ and $\hat\theta_{0}$ maximizes it over $\Theta_0$, then
$$ -2 \ln \Lambda_n = 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\hat\theta_0)\bigr) , $$
twice the drop in the [[log-likelihood]] that the null forces. For a simple null and a simple alternative, the test is the test of the Neyman-Pearson lemma. In general it is not always best, but it is defined in every model with a likelihood, and its level is known for large samples.

## The t test is a likelihood ratio test

::: proposition prop:hyt-t-test-lrt (The t test as a likelihood ratio test)
Let $X_1, \ldots, X_n$ be independent with the law $\mathcal N(\mu, \sigma^2)$, both parameters unknown, and let $H_0 : \mu = \mu_0$. Then
$$ \Lambda_n^{2/n} = \Bigl(1 + \frac{T^2}{n - 1}\Bigr)^{-1} , $$
where $T$ is the statistic of the t test. So the likelihood ratio test is the two-sided t test.
:::

::: proof
For fixed $\mu$, the log-likelihood $-\frac n2 \ln(2\pi\sigma^2) - \frac{1}{2\sigma^2} \sum_i (x_i - \mu)^2$ is largest at $\sigma^2 = \frac1n \sum_i (x_i - \mu)^2$, and its maximum value is $-\frac n2 \ln\bigl(\frac{2\pi}{n}\sum_i (x_i - \mu)^2\bigr) - \frac n2$. Over $\Theta$ the best $\mu$ is $\bar x$; under $H_0$ it is $\mu_0$. So
$$ \Lambda_n = \Bigl(\frac{\sum_i (x_i - \bar x)^2}{\sum_i (x_i - \mu_0)^2}\Bigr)^{n/2} . $$
Now $\sum_i (x_i - \mu_0)^2 = \sum_i (x_i - \bar x)^2 + n(\bar x - \mu_0)^2$, and $\sum_i (x_i - \bar x)^2 = (n - 1) s^2$. Hence
$$ \Lambda_n^{-2/n} = 1 + \frac{n (\bar x - \mu_0)^2}{(n - 1) s^2} = 1 + \frac{T^2}{n - 1} . $$
Since $\Lambda_n$ decreases in $|T|$, rejecting for small $\Lambda_n$ is rejecting for large $|T|$.
:::

::: lean prop:hyt-t-test-lrt
:::

So the t test, which Student found from the law of his statistic, also comes out of a general rule. The two-sample t test and the F test of @sec:hyt-t-tests are likelihood ratio tests in the same way (@exr:hyt-t-lrt).

## Wilks's theorem

In the t test the law of $\Lambda_n$ is exact. In most models it is not, but for large $n$ the law of $-2 \ln \Lambda_n$ under $H_0$ does not depend on the model.

::: theorem thm:hyt-wilks (Wilks) {lean="none: rests on thm:mle-asymptotic-normal"}
1. Let $\Theta \subseteq \mathbb R$ be an open interval, let the model satisfy the conditions of @thm:mle-asymptotic-normal, and let $H_0 : \theta = \theta_0$. Under $\theta_0$, $-2 \ln \Lambda_n$ converges in law to $\chi^2(1)$.
2. Let $\Theta \subseteq \mathbb R^k$ be open, and let $\Theta_0$ be the set where $r$ smooth functions of $\theta$ vanish, with independent gradients. Under regularity conditions and for $\theta_0 \in \Theta_0$, $-2 \ln \Lambda_n$ converges in law to $\chi^2(r)$ under $\theta_0$.
:::

::: proof
We prove part 1. Here $\Theta_0 = \{\theta_0\}$, so $-2 \ln \Lambda_n = 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\theta_0)\bigr)$, the statistic of @prop:cint-likelihood-asymptotic. The proof there gives events $B_n$ with $P(B_n) \to 1$ and variables $W_n$ with $W_n \to \mathcal N(0, 1)$ in law, such that $-2 \ln \Lambda_n = W_n^2$ on $B_n$. The map $w \mapsto w^2$ is continuous, so $W_n^2 \to \chi^2(1)$ in law. The difference $-2 \ln \Lambda_n - W_n^2$ is 0 on $B_n$, so it tends to 0 in probability, and Slutsky's theorem (@thm:sdist-slutsky) gives the limit.
:::

This is **Wilks's theorem**. S. S. Wilks published the general case in 1938, for composite hypotheses [@wilks1938]; Neyman and Pearson had used the likelihood ratio in their test theory since 1928 [@miller2026l]. Part 2 is proved in P7 for a Taylor expansion in $k$ variables. The degrees of freedom count the parameters that $H_0$ fixes: $r = \dim \Theta - \dim \Theta_0$. The test that rejects when $-2 \ln \Lambda_n > \chi^2_{r, \alpha}$ has a size close to $\alpha$ for large $n$.

The likelihood interval of Chapter 5 is the set of $\theta_0$ that this test accepts, with $\chi^2_{1, 0.05} = 3.841$. @sec:hyt-duality makes the link between tests and intervals general.

::: example ex:hyt-kenji-lrt (Kenji's cars again)
Test $H_0 : \lambda = 0.8$ against $\lambda \ne 0.8$, with 12 cars in ten minutes. With $\ell(\lambda) = 12 \ln \lambda - 10 \lambda$ and $\hat\lambda = 1.2$,
$$ -2 \ln \Lambda = 2\Bigl(12 \ln \frac{1.2}{0.8} - 10\,(1.2 - 0.8)\Bigr) = 1.731 . $$
The p-value from $\chi^2(1)$ is $P(\chi^2(1) > 1.731) = 0.188$. The exact one-sided p-value of @ex:hyt-kenji-ump was 0.112, so doubling it gives 0.224 for a two-sided question. With twelve counts, the approximation is rough, but both agree that the data do not reject 0.8.
:::

How large must $n$ be? @fig:hyt-wilks tests the rate of an exponential sample. For $H_0 : \lambda = 1$, the log-likelihood $n \ln \lambda - \lambda n \bar x$ has its maximum at $\hat\lambda = \frac{1}{\bar x}$, and
$$ -2 \ln \Lambda_n = 2n\,(\bar x - 1 - \ln \bar x) . $$
With $n = 10$, the simulated law is already close to $\chi^2(1)$.

::: figure fig:hyt-wilks {fig=p2-hyt-wilks width=1}
The histogram of $-2 \ln \Lambda_n = 2n(\bar x - 1 - \ln \bar x)$ from 20,000 simulated exponential samples of size $n = 10$ with the rate 1, fixed seed, against the $\chi^2(1)$ density. The fraction above $\chi^2_{1, 0.05} = 3.841$ is 0.053, close to 0.05.
:::

::: pitfall pit:hyt-wilks-boundary (Wilks's theorem fails on the boundary)
The theorem needs $\theta_0$ inside $\Theta$. Let $X_1, \ldots, X_n$ have the law $\mathcal N(\mu, 1)$ with $\mu \ge 0$ known, and test $\mu = 0$. The estimate is $\hat\mu = \max(\bar x, 0)$, and $-2 \ln \Lambda_n = n \max(\bar x, 0)^2$. Under $H_0$ this is 0 with probability $\frac12$, and has the law $\chi^2(1)$ given $\bar x > 0$. The limit is half a point mass at 0 and half $\chi^2(1)$. The test with $\chi^2_{1, 0.05}$ has the size 0.025, not 0.05. The same happens when $H_0$ says that a variance is 0.
:::

::: check chk:hyt-likelihood-ratio
1. For a binomial count $x$ in $n$ trials and $H_0 : p = p_0$, write $-2 \ln \Lambda$ as a function of $x$, $n$ and $p_0$.
2. A model has 5 parameters, and $H_0$ fixes two of them and sets a third equal to a fourth. How many degrees of freedom does the limit law of $-2 \ln \Lambda_n$ have?
3. In the t test with $n = 10$, find the value of $\Lambda_n$ that corresponds to $|T| = t_{9, 0.025} = 2.262$.
:::
