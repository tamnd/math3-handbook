---
title: Sufficiency
---

Lan tosses a coin 5 times and records the sequence 0, 1, 0, 0, 1, where 1 is a head. Does the order of the results tell her anything about $p$, or is the number of heads enough? The probability of the sequence is $p^2(1 - p)^3$. Each of the $\binom52 = 10$ sequences with two heads has the same probability, and @fig:pest-sufficiency shows them all. So, given that there are two heads, each of the 10 sequences has the conditional probability
$$ \frac{p^2 (1 - p)^3}{10 \, p^2 (1 - p)^3} = \frac{1}{10} , $$
whatever $p$ is. Once Lan knows the count, the order is pure chance with a known law. It cannot carry information about $p$.

::: figure fig:pest-sufficiency {fig=p2-pest-sufficiency width=0.75}
The ten sequences of five Bernoulli trials with the sum 2. A filled square is a 1. Each sequence has the probability $p^2(1 - p)^3$, so given the sum, the ten sequences are equally likely for every $p$.
:::

## Sufficient statistics

::: definition def:pest-sufficient (Sufficient statistic)
Let $\{P_\theta : \theta \in \Theta\}$ be a model for the data $X$. A statistic $T = t(X)$ is **sufficient** for $\theta$ when the conditional law of $X$ given $T$ is the same for all $\theta$. For a discrete model this means that
$$ P_\theta(X = x \mid T = s) \quad \text{does not depend on } \theta , $$
for all $x$ and all $s$ with $P_\theta(T = s) > 0$. In general it means that for each event $B$ there is one function $q_B$ with $P_\theta(X \in B \mid T) = q_B(T)$ for every $\theta$ (@def:conditional-expectation).
:::

Fisher gave the name in the same paper of 1922. His criterion of sufficiency asks that "no other statistic which can be calculated from the same sample provides any additional information as to the value of the parameter to be estimated" [@fisher1922, p. 310].

Here is one way to see what the definition gives. Suppose Minh keeps only the value $T = s$ and throws the data away. Because the conditional law of $X$ given $T = s$ does not depend on $\theta$, he can draw a new data set $X'$ from it with a computer, without knowing $\theta$. Then $X'$ has the same joint law as $X$, for every $\theta$:
$$ P_\theta(X' = x) = \sum_s P_\theta(T = s) \, P(X = x \mid T = s) = P_\theta(X = x) . $$
Any estimator computed from $X$ has the same law when it is computed from $X'$. So nothing of value for inference about $\theta$ was lost. @sec:pest-rao-blackwell turns this into a method to improve estimators.

The full data $X$ is always sufficient, with $T = X$. The interest is in statistics that reduce the data, such as a sum in place of $n$ values. If $T$ is sufficient and $T = \phi(T')$ for another statistic $T'$, then $T'$ is sufficient too. In particular a one to one function of a sufficient statistic is sufficient: $\bar X_n$ is as good as $\sum_i X_i$.

::: example ex:pest-poisson-sufficient
Let $X_1, \dots, X_n$ be independent with the law $\operatorname{Poisson}(\lambda)$, and $T = X_1 + \dots + X_n$. By @thm:jd-poisson-sum, $T$ has the law $\operatorname{Poisson}(n\lambda)$. For $x_1 + \dots + x_n = s$,
$$ P_\lambda(X = x \mid T = s) = \frac{\prod_i e^{-\lambda} \lambda^{x_i} / x_i!}{e^{-n\lambda} (n\lambda)^s / s!} = \frac{s!}{x_1! \cdots x_n!} \Big( \frac1n \Big)^s . $$
This does not depend on $\lambda$, so $T$ is sufficient. Given the total, the counts are spread over the $n$ observations like $s$ balls dropped at random into $n$ boxes.
:::

## The factorization theorem

Computing a conditional law takes work. The next theorem finds sufficient statistics by inspection of the joint mass or density function.

::: theorem thm:pest-factorization (Factorization theorem)
Let the model have the mass functions $f(x; \theta)$ on a countable sample space. A statistic $T = t(X)$ is sufficient for $\theta$ if and only if there are functions $g$ and $h$ with
$$ f(x; \theta) = g\big(t(x); \theta\big) \, h(x) \qquad \text{for all } x \text{ and all } \theta . $$
The same holds for a model with densities $f(x; \theta)$ on $\mathbb{R}^n$, with the condition for almost all $x$.
:::

::: proof
We prove the discrete case. Suppose that $f$ factors. Fix $s$ and $\theta$ with $P_\theta(T = s) > 0$. For $x$ with $t(x) \ne s$ the conditional probability is 0. For $x$ with $t(x) = s$,
$$ P_\theta(X = x \mid T = s) = \frac{f(x; \theta)}{\sum_{y : t(y) = s} f(y; \theta)} = \frac{g(s; \theta) h(x)}{g(s; \theta) \sum_{y : t(y) = s} h(y)} = \frac{h(x)}{\sum_{y : t(y) = s} h(y)} , $$
which does not depend on $\theta$. So $T$ is sufficient.

Conversely, suppose that $T$ is sufficient, and let $q(x) = P_\theta(X = x \mid T = t(x))$, the same for all $\theta$ for which $P_\theta(T = t(x)) > 0$. Put $g(s; \theta) = P_\theta(T = s)$ and $h(x) = q(x)$, with $h(x) = 0$ when $P_\theta(T = t(x)) = 0$ for all $\theta$. If $P_\theta(T = t(x)) > 0$, then
$$ f(x; \theta) = P_\theta(X = x, \ T = t(x)) = P_\theta(T = t(x)) \, q(x) = g(t(x); \theta) \, h(x) . $$
If $P_\theta(T = t(x)) = 0$, then $f(x; \theta) = 0$ and $g(t(x); \theta) = 0$, so both sides are 0.
:::

For densities the proof needs conditional laws given events of probability 0, and we do not give it. Lehmann and Casella treat the general case [@lehmann1998, Section 1.6], and P7 proves it. The factorization lets us read sufficient statistics from the formula for the joint density.

::: example ex:pest-factorization-cases
Write the joint mass or density function of a sample as a product, and collect the factors that contain $\theta$.

1. Bernoulli: $\prod_i p^{x_i} (1 - p)^{1 - x_i} = p^s (1 - p)^{n - s}$ with $s = \sum_i x_i$. So $T = \sum_i X_i$ is sufficient, with $h = 1$.
2. Normal with both parameters unknown:
$$ \prod_i \frac{1}{\sqrt{2\pi}\sigma} e^{-(x_i - \mu)^2/(2\sigma^2)} = (2\pi\sigma^2)^{-n/2} \exp\Big( -\frac{\sum_i x_i^2 - 2\mu \sum_i x_i + n\mu^2}{2\sigma^2} \Big) . $$
This depends on the data only through $(\sum_i x_i, \sum_i x_i^2)$, which is sufficient. The pair $(\bar X_n, S_n^2)$ is a one to one function of it, so it is sufficient too.
3. Uniform on $(0, \theta)$: $\prod_i \theta^{-1} 1\{0 < x_i < \theta\} = \theta^{-n} \, 1\{\max_i x_i < \theta\} \cdot 1\{\min_i x_i > 0\}$. The first two factors depend on $x$ only through the maximum, so $M_n$ is sufficient. The [[indicator-variable|indicator]] of the event $\{\max_i x_i < \theta\}$ carries the information that $\theta$ must exceed every observation.
4. Exponential: $\prod_i \lambda e^{-\lambda x_i} = \lambda^n e^{-\lambda \sum_i x_i}$ for $x_i > 0$, so $\sum_i X_i$ is sufficient.
:::

The third case explains the result of @prop:pest-uniform-max. The estimator $2\bar X_n$ uses the sum, which is not sufficient in the uniform model, and it pays with a larger error. The estimator from the maximum uses the sufficient statistic.

Different models for the same data can have different sufficient statistics. The sample mean is sufficient for a normal mean with a known variance, but not for the centre of a Cauchy law (@def:cauchy-law). For the Cauchy centre, no reduction of the data below the sorted sample is sufficient [@lehmann1998]. The sorted sample is sufficient in every such model (@exr:pest-order-sufficient).

::: pitfall pit:pest-sufficiency-model (Sufficiency holds only inside the model)
"The pair $(\bar X_n, S_n^2)$ is sufficient" is a statement about the normal model. If the data have an outlier, a skew or a second peak, the pair hides it, and a test of the model needs the full data. Reduce the data to a sufficient statistic only after you trust the model, and keep the raw data for the checks of @pit:pest-model-assumption.
:::

::: check chk:pest-sufficiency
1. Let $X_1, X_2$ be Bernoulli with the parameter $p$. Show that $X_1$ by itself is not sufficient: find $P_p(X = (1, 0) \mid X_1 = 1)$.
2. Use the factorization theorem to find a sufficient statistic for the geometric model $P_p(X = k) = (1 - p)^{k-1}p$.
3. For a normal sample with known $\mu$, find a sufficient statistic for $\sigma^2$ with one component.
:::
