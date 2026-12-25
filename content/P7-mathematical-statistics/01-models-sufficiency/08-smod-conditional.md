---
title: Conditional laws in an exponential family
---

Often one number is of interest and the rest of the parameter is in the way. In an exponential family we can remove the rest: we condition on its statistic.

::: theorem thm:smod-conditional-family (Conditioning removes a parameter) {lean="none: Mathlib has no exponential families"}
Let $\{P_{\theta,\zeta} : (\theta, \zeta) \in \Omega\}$, with $\emptyset \ne \Omega \subseteq \mathbb{R} \times \mathbb{R}^k$, be an exponential family with the densities
$$ \exp\big( \theta \, U(x) + \langle \zeta, T(x) \rangle - A(\theta, \zeta) \big) \, h(x) , \qquad U \colon \mathcal{X} \to \mathbb{R} , \quad T \colon \mathcal{X} \to \mathbb{R}^k . $$
Fix $(\theta_0, \zeta_0) \in \Omega$, let $\Theta_1$ be the set of all $\theta$ that occur in $\Omega$, and let $\lambda(t, \cdot)$ be a regular conditional law of $U$ given $T$ under $P_{\theta_0, \zeta_0}$. Put $m_\theta(t) = \int e^{(\theta - \theta_0) u} \, \lambda(t, du)$.

1. There is one set $N \subset \mathbb{R}^k$ such that $T \in N$ is null for the model, and $m_\theta(t) < \infty$ for all $\theta \in \Theta_1$ and all $t \notin N$. For each $\theta \in \Theta_1$ and every $\zeta$ with $(\theta, \zeta) \in \Omega$ the conditional law of $U$ given $T = t$ is, for $t \notin N$,
$$ \kappa_\theta(t, du) = \frac{e^{(\theta - \theta_0) u}}{m_\theta(t)} \, \lambda(t, du) . $$ {#eq:smod-conditional}
This is an exponential family in $\theta$ that does not contain $\zeta$.
2. For each fixed $\theta \in \Theta_1$ the laws of $T$ under $P_{\theta,\zeta}$ form an exponential family with the natural parameter $\zeta$.
:::

::: proof
Write $P_0$ for $P_{\theta_0, \zeta_0}$ and $P_0^T$ for the law of $T$ under it. The kernel $\lambda$ exists by @thm:cexp-regular-exists. For $(\theta, \zeta) \in \Omega$ the quotient of the densities is $\frac{dP_{\theta,\zeta}}{dP_0} = c \, e^{(\theta - \theta_0) U + \langle \zeta - \zeta_0, T \rangle}$ with a constant $c > 0$. By @thm:cexp-disintegration, for Borel sets $B \subseteq \mathbb{R}$ and $C \subseteq \mathbb{R}^k$,
$$ P_{\theta,\zeta}(U \in B, \, T \in C) = \int_C c \, e^{\langle \zeta - \zeta_0, t \rangle} \Big( \int_B e^{(\theta - \theta_0) u} \, \lambda(t, du) \Big) P_0^T(dt) . $$ {#eq:smod-joint-law}
For $B = \mathbb{R}$ this says that the law of $T$ has the density $c \, e^{\langle \zeta - \zeta_0, t \rangle} m_\theta(t)$ with respect to $P_0^T$, which is part 2. Its integral is $1$, so $m_\theta(t) < \infty$ for $P_0^T$-almost all $t$.

The null set may still depend on $\theta$. For each $t$ the set $\{\theta : m_\theta(t) < \infty\}$ is an interval, by @prop:smod-natural-space for the measure $\lambda(t, \cdot)$. Choose a countable set $D \subseteq \Theta_1$ such that each point of $\Theta_1$ lies in $D$ or between two points of $D$. Let $N$ be the set of all $t$ with $m_\theta(t) = \infty$ for some $\theta \in D$. It is a countable union of null sets, and for $t \notin N$ all $m_\theta(t)$ with $\theta \in \Theta_1$ are finite. They are positive too. Let $\kappa_\theta$ be as in @eq:smod-conditional for $t \notin N$, and the unit mass at $0$ for $t \in N$. By @eq:smod-joint-law and part 2
$$ P_{\theta,\zeta}(U \in B, \, T \in C) = \int_C \kappa_\theta(t, B) \, c \, e^{\langle \zeta - \zeta_0, t \rangle} m_\theta(t) \, P_0^T(dt) = \int_C \kappa_\theta(t, B) \, P_{\theta,\zeta}^T(dt) . $$
So $\kappa_\theta$ is a regular conditional law of $U$ given $T$, for every $\zeta$ at once.
:::

::: example ex:smod-two-poisson (Two Poisson counts)
Let $X_1$ and $X_2$ be independent Poisson counts with the means $\lambda_1$ and $\lambda_2$. The exponent is $x_1 \ln \lambda_1 + x_2 \ln \lambda_2 = \theta x_1 + \zeta (x_1 + x_2)$ with $\theta = \ln(\lambda_1/\lambda_2)$ and $\zeta = \ln \lambda_2$. For $\theta_0 = 0$ the conditional law of $X_1$ given the sum $t$ is binomial with $t$ trials and the chance $\frac12$, by @eq:smod-given-sum with two boxes. By @eq:smod-conditional the weights for $\theta$ are in proportion to $\binom{t}{u} e^{\theta u}$. This is the binomial law with $t$ trials and the chance $e^\theta/(1 + e^\theta) = \lambda_1/(\lambda_1 + \lambda_2)$.
:::

::: example ex:smod-table (A table with four cells)
A treatment helped $12$ of $20$ patients, and a placebo helped $5$ of $20$. So the rows of the table are $(12, 8)$ and $(5, 15)$. Let the two numbers of successes $X$ and $Y$ be independent and binomial, with $20$ trials and the chances $p$ and $p'$. The exponent is $\theta x + \zeta (x + y)$, where $\zeta = \ln \frac{p'}{1 - p'}$ and $\psi = e^\theta = \frac{p/(1 - p)}{p'/(1 - p')}$ is the odds ratio. Given $X + Y = 17$, all margins of the table are fixed, and
$$ P(X = x \mid X + Y = 17) = \frac{1}{m(\psi)} \binom{20}{x} \binom{20}{17 - x} \psi^x , \qquad 0 \le x \le 17 . $$ {#eq:smod-table}
The unknown $\zeta$ is gone. For $\psi = 1$ the mean is $8.5$, the value $12$ has the chance $0.0220$, and $12$ or more has the chance $0.0268$. @fig:smod-conditional shows the law for three values of $\psi$.
:::

::: figure fig:smod-conditional {fig=p7-smod-conditional width=0.95 panels=3}
The law of the first cell of the table given its margins, for the odds ratios $\psi = 1$, $3$ and $4.5$. The value $4.5$ is the odds ratio of the table itself. The accent marks the observed value $12$. The means are $8.5$, $11.2$ and $12.1$.
:::

::: example ex:smod-normal-given-squares (A normal sample given the sum of squares)
For a sample from $N(m, \sigma^2)$ with $n \ge 2$ the exponent is $\theta U + \zeta T$ with $U = \sum_i x_i$, $\theta = m/\sigma^2$, $T = \sum_i x_i^2$ and $\zeta = -\frac{1}{2\sigma^2}$. For $m = 0$ the law is invariant under rotations, so given $T = t$ the sample has the uniform law on the sphere of radius $\sqrt t$. Then $W = U/\sqrt{nT}$ is one coordinate of a uniform point on the unit sphere, with a density in proportion to $(1 - w^2)^{(n-3)/2}$ on $(-1, 1)$. This does not depend on $t$. For general $\theta$ the conditional density of $W$ given $T = t$ is in proportion to $e^{\theta \sqrt{nt} \, w} (1 - w^2)^{(n-3)/2}$, without $\zeta$.
:::

In each example the question $\theta = 0$ is of interest: equal rates, a treatment without effect, a mean $0$. Given $T$ the law of $U$ is then known completely. Chapter 4 makes its best unbiased tests from this fact, among them the test of Fisher for tables and the $t$ test.

::: check chk:smod-conditional
1. For two Poisson counts with the sum $6$ and $\theta = \ln 2$, find the conditional chance of $X_1 = 6$.
2. In @ex:smod-table exchange the two columns, so that $X$ counts failures. What happens to $\psi$?
3. Why is $\lambda(t, \cdot)$ in the theorem taken under one law of the model and not under $\mu$?
:::
