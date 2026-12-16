---
title: Exponential families
---

In @ex:pest-factorization-cases the Bernoulli, normal and exponential models had sufficient statistics of a fixed dimension: one or two sums, whatever the size of the sample. In each case the logarithm of the density is a sum of products of a function of $\theta$ and a function of $x$. Models of this shape are called exponential families, and they include most of the classic laws of P1.

## The definition

::: definition def:pest-exponential-family (Exponential family)
A model $\{P_\theta : \theta \in \Theta\}$ with mass or density functions $f(x; \theta)$ is a $k$-parameter **exponential family** when
$$ f(x; \theta) = h(x) \exp\Big( \sum_{j=1}^k \eta_j(\theta) \, T_j(x) - B(\theta) \Big) $$
for all $x$ and $\theta$, for some functions $h \ge 0$, $T_1, \dots, T_k$ of $x$ and $\eta_1, \dots, \eta_k$, $B$ of $\theta$. When we use $\eta = (\eta_1, \dots, \eta_k)$ itself as the parameter, the family is in its natural form
$$ f(x; \eta) = h(x) \exp\big( \eta \cdot T(x) - A(\eta) \big) , \qquad A(\eta) = \log \int h(x) \, e^{\eta \cdot T(x)} \, dx , $$
with a sum in place of the integral for mass functions. Then $\eta$ is the **natural parameter**, and $A$ is the **log-normalizer**. The natural parameter space is the set of $\eta$ with $A(\eta) < \infty$.
:::

The function $A$ is not a free choice. It is the logarithm of the constant that makes $f$ a mass or density function, so it is fixed by $h$ and $T$. The set where $h(x) > 0$ is the same for all parameters. This is a strong restriction, and we return to it in @pit:pest-expfam-support.

::: example ex:pest-expfam-cases
1. Bernoulli. $p^x (1 - p)^{1 - x} = \exp\big( x \log \frac{p}{1 - p} + \log(1 - p) \big)$ for $x \in \{0, 1\}$ and $0 < p < 1$. So $T(x) = x$, $h = 1$, and the natural parameter is the log odds $\eta = \log \frac{p}{1-p}$. Then $1 - p = \frac{1}{1 + e^\eta}$ and $A(\eta) = \log(1 + e^\eta)$.
2. Poisson. $e^{-\lambda} \frac{\lambda^x}{x!} = \frac{1}{x!} \exp(x \log \lambda - \lambda)$. So $T(x) = x$, $h(x) = \frac{1}{x!}$, $\eta = \log \lambda$ and $A(\eta) = e^\eta$.
3. Exponential. $\lambda e^{-\lambda x} = \exp(-\lambda x + \log \lambda)$ for $x > 0$. So $T(x) = x$, $\eta = -\lambda$ and $A(\eta) = -\log(-\eta)$ for $\eta < 0$.
4. Normal.
$$ \frac{1}{\sqrt{2\pi}\sigma} e^{-(x - \mu)^2 / (2\sigma^2)} = \frac{1}{\sqrt{2\pi}} \exp\Big( \frac{\mu}{\sigma^2} x - \frac{1}{2\sigma^2} x^2 - \frac{\mu^2}{2\sigma^2} - \log \sigma \Big) . $$
So $k = 2$, $T(x) = (x, x^2)$ and $\eta = \big( \frac{\mu}{\sigma^2}, -\frac{1}{2\sigma^2} \big)$.
5. Gamma. $\frac{\beta^\alpha}{\Gamma(\alpha)} x^{\alpha - 1} e^{-\beta x} = \frac1x \exp\big( \alpha \log x - \beta x + \alpha \log\beta - \log \Gamma(\alpha) \big)$ for $x > 0$, with $T(x) = (\log x, x)$ and $\eta = (\alpha, -\beta)$.
:::

The binomial model with a known number of trials is a one-parameter family in the same way as the Bernoulli model. The beta law is a two-parameter family with $T(x) = (\log x, \log(1 - x))$ (@exr:pest-beta-family).

## Sufficient statistics and moments

A sample from an exponential family is again an exponential family, and the factorization theorem reads off its sufficient statistic.

::: proposition prop:pest-expfam-sufficient (Sufficient statistics of an exponential family)
Let $X_1, \dots, X_n$ be a sample from a $k$-parameter exponential family as in @def:pest-exponential-family. Then the sample has the joint function
$$ \prod_{i=1}^n f(x_i; \theta) = \Big( \prod_{i=1}^n h(x_i) \Big) \exp\Big( \sum_{j=1}^k \eta_j(\theta) \sum_{i=1}^n T_j(x_i) - n B(\theta) \Big) , $$
and the vector of sums $\big( \sum_i T_1(X_i), \dots, \sum_i T_k(X_i) \big)$ is sufficient for $\theta$.
:::

::: proof
The product of the exponentials is the exponential of the sum, which gives the formula. It has the form $g(t(x); \theta) \, h_n(x)$ of @thm:pest-factorization, with $t(x)$ the vector of sums, $h_n(x) = \prod_i h(x_i)$ and $g(t; \theta) = \exp\big( \sum_j \eta_j(\theta) t_j - n B(\theta) \big)$.
:::

So for any $n$ the data reduce to $k$ numbers: $\sum_i X_i$ for the Bernoulli, Poisson and exponential models, $(\sum_i X_i, \sum_i X_i^2)$ for the normal model, and $(\sum_i \log X_i, \sum_i X_i)$ for the gamma model. Under some conditions on the support, a converse holds: a model with continuous densities whose sufficient statistic has a fixed dimension for every $n$ is an exponential family. This is the theorem of Darmois, Koopman and Pitman [@lehmann1998].

The log-normalizer carries the moments of $T$. @fig:pest-expfam shows it for the Poisson model.

::: proposition prop:pest-expfam-moments (Moments from the log-normalizer)
Let $f(x; \eta) = h(x) \exp(\eta \, T(x) - A(\eta))$ be a one-parameter family in natural form, and let $\eta$ be an interior point of the natural parameter space. Then $T$ has a moment generating function near 0, and
$$ E_\eta T = A'(\eta) , \qquad \operatorname{Var}_\eta T = A''(\eta) . $$
In particular $A$ is convex on the interior of the natural parameter space.
:::

::: proof
We write the proof for densities; for mass functions replace the integrals by sums. For $s$ so small that $\eta + s$ is in the natural parameter space,
$$ E_\eta e^{sT} = \int h(x) \, e^{(\eta + s) T(x) - A(\eta)} \, dx = e^{A(\eta + s) - A(\eta)} \int h(x) \, e^{(\eta + s) T(x) - A(\eta + s)} \, dx = e^{A(\eta + s) - A(\eta)} , $$
because the last integral is the total mass of the law with the parameter $\eta + s$. So the moment generating function $M(s) = e^{A(\eta + s) - A(\eta)}$ of $T$ is finite near $s = 0$ (@def:mgf). Then $M$ has derivatives of all orders at 0, and so does $A(\eta + s) = A(\eta) + \log M(s)$. By @thm:mgf-moments, $E_\eta T = M'(0) = A'(\eta)$ and $E_\eta T^2 = M''(0) = A''(\eta) + A'(\eta)^2$. So $\operatorname{Var}_\eta T = A''(\eta) \ge 0$, and $A$ is convex.
:::

::: figure fig:pest-expfam {fig=p2-pest-expfam width=0.75}
The log-normalizer $A(\eta) = e^\eta$ of the Poisson model in natural form. At $\eta = \log 2$, the parameter of $\operatorname{Poisson}(2)$, the tangent line has the slope $A'(\log 2) = 2$, the mean of the law. The curvature $A''(\log 2) = 2$ is the variance.
:::

For the Poisson model, $A(\eta) = e^\eta$, so $A'(\eta) = A''(\eta) = e^\eta = \lambda$: the mean and the variance are both $\lambda$, as in @thm:poisson-mean-variance. For the Bernoulli model, $A'(\eta) = \frac{e^\eta}{1 + e^\eta} = p$ and $A''(\eta) = \frac{e^\eta}{(1 + e^\eta)^2} = p(1 - p)$. For the exponential model, $A'(\eta) = -\frac1\eta = \frac1\lambda$ and $A''(\eta) = \frac{1}{\eta^2} = \frac{1}{\lambda^2}$. Each time the derivatives of one function give the mean and the variance, with no sums or integrals.

The proposition also links the family to the method of moments. In a one-parameter family the moment equation for $T$ is
$$ A'(\hat\eta) = \frac1n \sum_{i=1}^n T(X_i) . $$
Since $A'' > 0$ when $T$ is not constant, $A'$ is increasing, and this equation has at most one solution. Chapter 4 shows that this solution is also the maximum likelihood estimator, so in exponential families the two methods agree.

::: pitfall pit:pest-expfam-support (A support that moves is not an exponential family)
The uniform law on $(0, \theta)$ has the density $\frac1\theta 1\{0 < x < \theta\}$. The indicator depends on $\theta$ and $x$ together, and it cannot be written as $h(x) \exp(\eta(\theta) T(x) - B(\theta))$. In such a form the set where the density is positive is the set where $h > 0$, which does not change with $\theta$. So the uniform model is not an exponential family, even though it has the one-dimensional sufficient statistic $M_n$. The same holds for the shifted exponential law on $(\theta, \infty)$.
:::

::: check chk:pest-exponential-families
1. Write the geometric law $(1 - p)^{k-1} p$, $k = 1, 2, \dots$, as an exponential family. Name $T$, $\eta$ and $A(\eta)$.
2. Use $A(\eta) = \log(1 + e^\eta)$ to find the variance of a Bernoulli variable as a function of $p$.
3. Is the model $\{\mathcal{N}(\theta, \theta^2) : \theta > 0\}$ an exponential family? Give $T$.
:::
