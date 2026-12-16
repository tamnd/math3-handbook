---
title: The method of moments
---

The estimators so far came from good guesses. We now want a recipe that works in any model with a few parameters. The oldest general recipe is to match moments. A model with $k$ parameters predicts the first $k$ moments of the data as functions of the parameters. The sample gives the first $k$ sample moments. Set the two lists equal, and solve for the parameters.

Karl Pearson introduced this method in 1894 [@pearson1894]. He had measurements of crabs from the Bay of Naples, and he thought that they came from two populations. So he fitted a mixture of two normal laws, as in @ex:pest-mixture-labels but with two unknown variances. That model has five parameters. Pearson matched the first five moments and reduced the equations to one polynomial equation of degree 9. Two of its solutions made sense, and he chose between them with the sixth moment [@amendola2016]. Today the same idea gives quick estimates in many models, and starting values for better methods.

## The method

Let $X_1, \dots, X_n$ be a sample from a model with $\theta \in \Theta \subseteq \mathbb{R}^k$, and suppose $E_\theta |X_1|^k < \infty$. Write
$$ \mu_j(\theta) = E_\theta X_1^j \quad \text{and} \quad \hat m_j = \frac1n \sum_{i=1}^n X_i^j , \qquad j = 1, \dots, k , $$
for the moments of the model and the sample moments. The map $\mu(\theta) = (\mu_1(\theta), \dots, \mu_k(\theta))$ is the moment map of the model.

::: definition def:pest-method-of-moments (Method of moments)
Suppose that the moment map $\mu$ is one to one on $\Theta$, with the image $U \subseteq \mathbb{R}^k$. When the vector $\hat m = (\hat m_1, \dots, \hat m_k)$ lies in $U$, the **method of moments** estimator is the unique $\hat\theta \in \Theta$ with $\mu(\hat\theta) = \hat m$, that is $\hat\theta = \mu^{-1}(\hat m)$. When $\hat m$ lies outside $U$, the estimator takes some fixed value in $\Theta$.
:::

We can also match the mean and the central moments, such as the variance, in place of $\mu_2, \dots, \mu_k$. These carry the same information, because $E X^2 = \operatorname{Var} X + (E X)^2$ and so on, and the answers agree. The sample variance that matches $\operatorname{Var}_\theta X$ is then $\hat\sigma_n^2 = \hat m_2 - \hat m_1^2$, with the divisor $n$.

::: example ex:pest-moments-simple
1. Exponential model. $E_\lambda X = \frac1\lambda$ (@prop:cl-exponential-moments), so $\frac{1}{\hat\lambda} = \bar X_n$ and $\hat\lambda = \frac{1}{\bar X_n}$.
2. Normal model. Matching the mean and the variance gives $\hat\mu = \bar X_n$ and $\hat\sigma^2 = \hat\sigma_n^2$. The method gives the biased divisor $n$, which @prop:pest-s2-mse favours anyway.
3. Uniform model on $(0, \theta)$. $E_\theta X = \frac\theta2$, so $\hat\theta = 2\bar X_n$. Its mean squared error is $\frac{\theta^2}{3n}$ (@prop:pest-uniform-max), much larger than the error $\frac{\theta^2}{n(n+2)}$ of $\frac{n+1}{n} M_n$.
4. Serial number model. The mean of one number is $\frac{N+1}{2}$, so $\hat N = 2\bar X - 1$, the second estimator of @sec:pest-estimators.
:::

::: example ex:pest-gamma-moments
Kenji models the daily rain on wet days in his town, in millimetres, by the gamma law with the shape $\alpha$ and the rate $\beta$ (@def:gamma-law). By @thm:gamma-mean-variance,
$$ E X = \frac{\alpha}{\beta} , \qquad \operatorname{Var} X = \frac{\alpha}{\beta^2} . $$
Divide the first equation by the second to get $\beta = \frac{E X}{\operatorname{Var} X}$, and then $\alpha = \beta \, E X = \frac{(E X)^2}{\operatorname{Var} X}$. So the method of moments gives
$$ \hat\alpha = \frac{\bar X_n^2}{\hat\sigma_n^2} , \qquad \hat\beta = \frac{\bar X_n}{\hat\sigma_n^2} . $$
If 60 wet days have the mean 2.4 mm and $\hat\sigma_n^2 = 1.8$, then $\hat\alpha = \frac{5.76}{1.8} = 3.2$ and $\hat\beta = \frac{2.4}{1.8} \approx 1.33$ per millimetre. @fig:pest-moments shows the map from $(\alpha, \beta)$ to the mean and the variance, and its inverse, which the method uses.
:::

::: figure fig:pest-moments {fig=p2-pest-moments width=1}
The moment map of the gamma model. (a) A grid of lines of constant shape $\alpha$ and constant rate $\beta$ in the parameter plane. (b) Its image in the plane of the mean $m = \alpha/\beta$ and the variance $v = \alpha/\beta^2$: a line of constant $\alpha$ goes to the parabola $v = m^2/\alpha$, and a line of constant $\beta$ goes to the line $v = m/\beta$. The marked point $(2, 1)$ goes to $(2, 2)$. The method of moments reads the grid backwards, from $(m, v)$ to $(\alpha, \beta) = (m^2/v, m/v)$.
:::

## Consistency of the method

The method of moments is consistent under mild conditions. The sample moments converge by the law of large numbers, and the inverse of the moment map passes the convergence on.

::: theorem thm:pest-moments-consistent (The method of moments is consistent)
Suppose that $E_\theta |X_1|^k < \infty$ for every $\theta$, that the moment map $\mu$ is one to one from $\Theta$ onto an open set $U \subseteq \mathbb{R}^k$, and that its inverse $\mu^{-1} : U \to \Theta$ is continuous. Then the method of moments estimator $\hat\theta_n$ is strongly consistent for $\theta$.
:::

::: proof
Fix $\theta \in \Theta$, and let $\hat m^{(n)}$ be the vector of the first $k$ sample moments of $X_1, \dots, X_n$. Since $E_\theta |X_1|^j < \infty$ for $j \le k$, the strong law (@thm:strong-law) gives $\hat m_j^{(n)} \to \mu_j(\theta)$ almost surely for each $j$. So there is an event $A$ with $P_\theta(A) = 1$ on which $\hat m^{(n)} \to \mu(\theta)$.

Fix an outcome in $A$. The point $\mu(\theta)$ lies in the open set $U$, so some ball around it lies in $U$, and $\hat m^{(n)}$ is in this ball for all large $n$. For these $n$ the estimator is $\hat\theta_n = \mu^{-1}(\hat m^{(n)})$, by @def:pest-method-of-moments. Since $\mu^{-1}$ is continuous at $\mu(\theta)$, we get $\hat\theta_n \to \mu^{-1}(\mu(\theta)) = \theta$, as in the proof of @lem:pest-continuous-map. This holds on $A$, so $\hat\theta_n \to \theta$ almost surely.
:::

For the gamma model, the moment map in terms of the mean and the variance is $(\alpha, \beta) \mapsto (\frac\alpha\beta, \frac{\alpha}{\beta^2})$, from $(0, \infty)^2$ onto $(0, \infty)^2$, with the continuous inverse $(m, v) \mapsto (\frac{m^2}{v}, \frac mv)$. In terms of raw moments, the image is the open set $U = \{(m_1, m_2) : m_1 > 0, \ m_2 > m_1^2\}$. So $\hat\alpha$ and $\hat\beta$ are strongly consistent. A sample from a continuous law falls outside $U$ only when all the $X_i$ are equal, which has the probability 0.

The theorem says nothing about the size of the error. In the uniform model, both $2\bar X_n$ and $\frac{n+1}{n} M_n$ are consistent, but the first one has an error of the order $\frac{1}{\sqrt n}$ and the second of the order $\frac1n$. The method uses the data only through sample moments, and it wastes the information in the maximum (@sec:pest-sufficiency).

::: pitfall pit:pest-moments-outside (A moment estimate can contradict the data)
In the uniform model on $(0, \theta)$, Ana observes 0.2, 0.3 and 2.0. The method of moments gives $\hat\theta = 2\bar X_3 = 2 \cdot \frac{2.5}{3} \approx 1.67$. But one observation is 2.0, so $\theta \ge 2$ for certain. The estimate is impossible under the model. The method matches averages and ignores the support of the law. In the same way, moment estimates of a variance can come out negative in models where a variance is a difference of moments. Always check that an estimate is a possible value of the parameter, and consistent with the data.
:::

The method also needs the moment map to be one to one. For Tom's mixture with $\Theta = (0, 1) \times \mathbb{R}^2$, the map is not one to one, because the labels can be exchanged. Pearson's mixture had a similar problem: his equation had more than one admissible solution, and he needed an extra moment to choose.

::: check chk:pest-moments
1. Find the method of moments estimator of $p$ in the geometric model $P_p(X = k) = (1 - p)^{k-1} p$, $k = 1, 2, \dots$, where $E_p X = \frac1p$.
2. In the beta model with $\beta = 1$, the density is $\alpha x^{\alpha - 1}$ on $(0, 1)$ and $E X = \frac{\alpha}{\alpha + 1}$. Find $\hat\alpha$.
3. Rain data have the mean 3 mm and $\hat\sigma_n^2 = 4.5$. Find the gamma estimates $\hat\alpha$ and $\hat\beta$.
:::
