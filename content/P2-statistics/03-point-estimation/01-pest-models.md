---
title: Statistical models
---

Minh wants to know how many fish live in a small lake. He cannot count them, but he can catch some. He catches $M = 50$ fish, puts a tag on each one and releases them. A week later he catches $n = 40$ fish, and $k = 8$ of them carry a tag. The tagged fish are a fraction $\frac{50}{N}$ of the lake, where $N$ is the unknown number of fish. In the second catch the fraction is $\frac{8}{40}$. If the two fractions are equal, then $N = \frac{40 \cdot 50}{8} = 250$.

This argument hides a model. It assumes that the second catch is a random sample of the lake, so that each set of 40 fish has the same chance. Then the number $K$ of tagged fish in the catch has the hypergeometric law (@def:hypergeometric):
$$ P_N(K = k) = \frac{\binom{M}{k} \binom{N - M}{n - k}}{\binom{N}{n}} , \qquad E_N K = \frac{nM}{N} $$
by @prop:dl-hypergeometric-mean-variance. The law depends on the unknown $N$, and the data tell us something about $N$ because different values of $N$ make the value $k = 8$ more or less probable. The guess $\hat N = \frac{nM}{k}$ solves the equation $E_N K = k$. @fig:pest-capture shows both sides of the problem: the law of $K$ for one value of $N$, and the probability of the observed $k = 8$ for each $N$.

::: figure fig:pest-capture {fig=p2-pest-capture width=1}
The capture model with $M = 50$ tagged fish and a second catch of $n = 40$. (a) The hypergeometric law of the number $K$ of tagged fish in the catch when $N = 250$, with the mean 8. (b) The probability $P_N(K = 8)$ of the observed count as a function of $N$. It is largest at $N = 249$ and $N = 250$, which tie, and it falls slowly for large $N$.
:::

## Models and parameters

The fish problem has the shape of every problem in this book. The data are a value of a random object. The law of that object is not known, but we assume that it belongs to a known family.

::: definition def:pest-model (Statistical model)
Let $X$ be a random object with values in a set $\mathcal{X}$, the sample space. A **statistical model** for $X$ is a family $\{P_\theta : \theta \in \Theta\}$ of laws on $\mathcal{X}$. The index $\theta$ is the parameter, and the set $\Theta$ is the parameter space. The model is parametric when $\Theta$ is a subset of $\mathbb{R}^k$ for some $k$. We assume that $X$ has the law $P_\theta$ for one value of $\theta$, the true value, which is not known.
:::

We write $P_\theta(X \in B)$ for a probability, and $E_\theta$ and $\operatorname{Var}_\theta$ for the mean and the variance, when $X$ has the law $P_\theta$. The subscript reminds us that each of these numbers is a function of $\theta$.

::: example ex:pest-models-list
These models come back many times in the chapter.

1. The normal model. $X = (X_1, \dots, X_n)$, where the $X_i$ are independent with the law $\mathcal{N}(\mu, \sigma^2)$ (@def:normal-law). The parameter is $\theta = (\mu, \sigma^2)$, and $\Theta = \mathbb{R} \times (0, \infty)$.
2. The Bernoulli model. The $X_i$ are independent with the law $\operatorname{Bernoulli}(p)$ (@def:bernoulli), and $\Theta = [0, 1]$. Ana's coin is this model with $n = 10$.
3. The Poisson and exponential models. The $X_i$ are independent with the law $\operatorname{Poisson}(\lambda)$ (@def:poisson), or with the exponential law with the rate $\lambda$ (@def:exponential-law). In both, $\Theta = (0, \infty)$.
4. The uniform model. The $X_i$ are independent and uniform on $(0, \theta)$ (@def:uniform-law), and $\Theta = (0, \infty)$.
5. The serial number model. A factory numbers its machines $1, 2, \dots, N$. We see $n$ of the numbers, chosen at random without replacement. The parameter is $N$, and $\Theta = \{n, n + 1, \dots\}$.
6. The capture model. The data are the count $K$, with the hypergeometric law above. $M$ and $n$ are known, and the parameter is $N \ge \max(M, n)$.
:::

In the first four models the data are an [[iid-sample|i.i.d. sample]] (@def:desc-iid-sample): independent random variables $X_1, \dots, X_n$ with a common law. In the language of probability, they are independent and identically distributed (@def:independent-random-variables). Most of the chapter works with such samples. When the common law of one observation has a density or a mass function $f(x; \theta)$, the sample $X = (X_1, \dots, X_n)$ has the joint density or mass function
$$ f(x_1, \dots, x_n; \theta) = \prod_{i=1}^n f(x_i; \theta) , $$
because the observations are independent. In the serial number and capture models the observations are not independent, because each fish or machine can appear only once.

Often we want a number that depends on $\theta$, not $\theta$ itself. In the normal model we may want the standard deviation $\sigma$, or the probability $P_\theta(X_1 > 0) = \Phi(\mu/\sigma)$. In general we want $g(\theta)$ for a known function $g$. The function $g$ need not be one to one, and it can forget a part of $\theta$. For example $g(\mu, \sigma^2) = \mu$ forgets $\sigma^2$.

## Identifiable models

A model can have two parameter values with the same law. Then no amount of data can tell them apart.

::: definition def:pest-identifiable (Identifiable model)
A model $\{P_\theta : \theta \in \Theta\}$ is **identifiable** when the map $\theta \mapsto P_\theta$ is one to one: if $\theta \ne \theta'$, then $P_\theta \ne P_{\theta'}$, so some event $B$ has $P_\theta(X \in B) \ne P_{\theta'}(X \in B)$.
:::

The six models of @ex:pest-models-list are identifiable. For the normal model, the law $\mathcal{N}(\mu, \sigma^2)$ has the mean $\mu$ and the variance $\sigma^2$, so two different pairs give two laws with different moments. For the capture model, the mean $\frac{nM}{N}$ of $K$ changes with $N$.

::: example ex:pest-mixture-labels
Tom measures the lengths of fish from two kinds. A fraction $\lambda$ of the fish belongs to the first kind, with lengths $\mathcal{N}(\mu, 1)$, and the rest have lengths $\mathcal{N}(\nu, 1)$. One length has the density
$$ f(x; \lambda, \mu, \nu) = \lambda \varphi(x - \mu) + (1 - \lambda) \varphi(x - \nu) , $$
where $\varphi$ is the standard normal density. The parameter $(\lambda, \mu, \nu)$ and the parameter $(1 - \lambda, \nu, \mu)$ give the same density: we only exchange the names of the two kinds. So the model with $\Theta = (0, 1) \times \mathbb{R}^2$ is not identifiable. We can repair it with a smaller parameter space, for example with the condition $\mu < \nu$. With this condition, the model is identifiable, but the proof needs more than the mean and the variance. @sec:pest-moments meets an early fit of this model.
:::

If $P_\theta = P_{\theta'}$, each statistic has the same law under $\theta$ and under $\theta'$, so no estimator can tell them apart (@sec:pest-consistency).

## The capture model again

We return to the fish. For which $N$ is the observed count $k$ most probable? Compare the probabilities at $N$ and $N - 1$. The binomial coefficients give
$$ \frac{P_N(K = k)}{P_{N-1}(K = k)} = \frac{\binom{N-M}{n-k}}{\binom{N-1-M}{n-k}} \cdot \frac{\binom{N-1}{n}}{\binom{N}{n}} = \frac{(N - M)(N - n)}{N (N - M - n + k)} . $$
This ratio is at least 1 exactly when $(N - M)(N - n) \ge N(N - M - n + k)$. Expand both sides. The terms $N^2$, $-NM$ and $-Nn$ cancel, and the condition becomes $Mn \ge Nk$, that is $N \le \frac{nM}{k}$. So the probability rises while $N \le \frac{nM}{k}$ and falls after. Its largest value is at the integer part of $\frac{nM}{k}$. When $\frac{nM}{k}$ is a whole number, the ratio is exactly 1 there, and the two values $N = \frac{nM}{k} - 1$ and $N = \frac{nM}{k}$ tie. With Minh's numbers, $\frac{nM}{k} = 250$, and @fig:pest-capture (b) shows the tie at 249 and 250.

So two different ideas, "match the mean" and "make the data most probable", give the same answer here. Chapter 4 studies the second idea in general. This chapter asks a different question: once we have a rule such as $\hat N = \frac{nM}{K}$, how good is it?

::: pitfall pit:pest-model-assumption (The model can be wrong)
Every result about an estimator holds under the model. In the fish problem, tagged fish may learn to avoid the net, fish may die or be born between the two catches, or the second catch may come from one bay only. Then $K$ does not have the hypergeometric law, and $\frac{nM}{K}$ can be far from $N$ even with large catches. No formula in this chapter detects these faults. Check the model with knowledge of the problem and, where possible, with the data.
:::

A model can also be too large: if each of $n$ observations has its own mean, the data fit perfectly and say nothing.

::: check chk:pest-models
1. Write a statistical model for the number of heads in 20 tosses of a coin. What are $\mathcal{X}$, $\theta$ and $\Theta$?
2. Is the model $\{\mathcal{N}(\theta^2, 1) : \theta \in \mathbb{R}\}$ identifiable? What about $\theta \in [0, \infty)$?
3. In the capture model with $M = 30$, $n = 20$ and $k = 7$, find the value of $N$ that makes $k$ most probable.
:::
