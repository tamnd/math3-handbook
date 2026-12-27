---
title: Exponential families
---

Here the parameter of an [[exponential-family|exponential family]] is a vector in its natural form.

::: definition def:smod-exponential (Exponential family in natural form)
Let $\mu$ be a σ-finite measure on $\mathcal{X}$, let $T \colon \mathcal{X} \to \mathbb{R}^k$ and $h \colon \mathcal{X} \to [0, \infty)$ be measurable, and let $\int h \, d\mu > 0$. The **natural parameter space** is
$$ \begin{aligned} \Xi &= \Big\{ \eta \in \mathbb{R}^k : \int e^{\langle \eta, T \rangle} h \, d\mu < \infty \Big\} , \\ A(\eta) &= \ln \int e^{\langle \eta, T \rangle} h \, d\mu . \end{aligned} $$ {#eq:smod-natural}
For $\eta \in \Xi$ let $P_\eta$ be the law with the density $p_\eta(x) = \exp(\langle \eta, T(x) \rangle - A(\eta)) \, h(x)$. An exponential family is a model $\{P_\eta : \eta \in \Xi_0\}$ with $\emptyset \ne \Xi_0 \subseteq \Xi$.

1. It is an **exponential family of full rank** if $\Xi_0$ has an interior point and no $\langle a, T \rangle$ with $a \ne 0$ is almost surely constant.
2. It is a **curved exponential family** if $\Xi_0$ is a smooth curve or surface of a dimension less than $k$ that lies in no affine hyperplane.
:::

By @thm:smod-factorization $T$ is sufficient. All $P_\eta$ have the same null sets: $N$ is null exactly when $\int_N h \, d\mu = 0$. So "almost surely" does not depend on $\eta$. For a sample of size $n$ the densities multiply, and the sample has the density $\exp\big( \langle \eta, \sum_i T(x_i) \rangle - n A(\eta) \big) \prod_i h(x_i)$. This is again an exponential family, with the same $\Xi$, the statistic $\sum_i T(x_i)$ and the log-normalizer $n A$.

| Family | $\eta$ | $T(x)$ | $A(\eta)$ | $\Xi$ |
|---|---|---|---|---|
| binomial, $n$ known | $\ln \frac{p}{1 - p}$ | $x$ | $n \ln(1 + e^\eta)$ | $\mathbb{R}$ |
| Poisson | $\ln \lambda$ | $x$ | $e^\eta$ | $\mathbb{R}$ |
| exponential, rate $b$ | $-b$ | $x$ | $-\ln(-\eta)$ | $(-\infty, 0)$ |
| $N(m, \sigma^2)$ | $\big( \frac{m}{\sigma^2}, -\frac{1}{2\sigma^2} \big)$ | $(x, x^2)$ | $-\frac{\eta_1^2}{4\eta_2} - \frac12 \ln(-2\eta_2)$ | $\mathbb{R} \times (-\infty, 0)$ |
| $N_k(m, \Sigma)$, $\Sigma$ known | $\Sigma^{-1} m$ | $x$ | $\frac12 \langle \eta, \Sigma \eta \rangle$ | $\mathbb{R}^k$ |
| $k + 1$ cells with chances $p_j$ | $\big( \ln \frac{p_j}{p_0} \big)_{j \le k}$ | $(\mathbf{1}\{x = j\})_{j \le k}$ | $\ln\big( 1 + \sum_j e^{\eta_j} \big)$ | $\mathbb{R}^k$ |
| gamma, shape $a$, rate $b$ | $(a, -b)$ | $(\ln x, x)$ | $\ln \Gamma(\eta_1) - \eta_1 \ln(-\eta_2)$ | $(0, \infty) \times (-\infty, 0)$ |

The factor $h(x)$ is $\binom nx$ for the binomial law, $1/x!$ for the Poisson law, $1/\sqrt{2\pi}$ for $N(m, \sigma^2)$, the density of $N_k(0, \Sigma)$ for $N_k(m, \Sigma)$, $1/x$ for the gamma law, and $1$ for the two others.

## The natural parameter space is convex

::: proposition prop:smod-natural-space (Convexity) {lean="none: Mathlib has ProbabilityTheory.convex_integrableExpSet only for one real parameter"}
The set $\Xi$ and the function $A$ on it are convex. Let $\eta \ne \eta'$ be in $\Xi$ and $0 < s < 1$. Then $A(s \eta + (1 - s) \eta') = s A(\eta) + (1 - s) A(\eta')$ holds if and only if $\langle \eta - \eta', T \rangle$ is almost surely constant, and this holds if and only if $P_\eta = P_{\eta'}$.
:::

::: proof
Let $u = e^{\langle \eta, T \rangle} h$ and $v = e^{\langle \eta', T \rangle} h$. Hölder's inequality (@thm:lsp-holder) with the exponents $\frac1s$ and $\frac{1}{1 - s}$ gives
$$ \begin{aligned} \int e^{\langle s\eta + (1 - s)\eta', T \rangle} h \, d\mu &= \int u^s v^{1 - s} \, d\mu \\ &\le \Big( \int u \, d\mu \Big)^s \Big( \int v \, d\mu \Big)^{1 - s} < \infty . \end{aligned} $$ {#eq:smod-holder}
Take logarithms. Equality holds if and only if $u = c v$ almost everywhere for a constant $c > 0$. Where $h > 0$ this says that $\langle \eta - \eta', T \rangle = \ln c$, and it also says that the normalized densities $p_\eta$ and $p_{\eta'}$ agree.
:::

@fig:smod-natural-space shows two such spaces. The family $N(\theta, \theta^2)$ of @ex:smod-normal-curve has $\eta = \big( \frac1\theta, -\frac{1}{2\theta^2} \big)$, so its parameters fill the curve $\eta_2 = -\frac12 \eta_1^2$ with $\eta_1 > 0$. It is a curved family.

::: figure fig:smod-natural-space {fig=p7-smod-natural-space width=0.9 panels=2}
(a) The space $\Xi$ of the gamma family is an open quadrant. The points are the exponential law of rate $1$, with $\eta = (1, -1)$, and the gamma law of shape $3$ and rate $2$. (b) The space $\Xi$ of the normal family is the open lower half plane. The curve holds the laws $N(\theta, \theta^2)$, with points at $\theta = 1$ and $\theta = \frac12$.
:::

## Means and covariances from the log-normalizer

::: theorem thm:smod-cumulants (The log-normalizer) {lean="none: Mathlib has ProbabilityTheory.analyticAt_cgf only for one real parameter"}
Let $\Xi$ have a nonempty interior $\Xi^\circ$.

1. On $\Xi^\circ$ the function $A$ has continuous partial derivatives of every order. Under $P_\eta$ with $\eta \in \Xi^\circ$ all moments of $T$ are finite, and
$$ \nabla A(\eta) = E_\eta T , \qquad \nabla^2 A(\eta) = \operatorname{Cov}_\eta T . $$ {#eq:smod-cumulants}
2. The function $A$ is strictly convex on $\Xi$ if and only if no $\langle a, T \rangle$ with $a \ne 0$ is almost surely constant.
3. In this case the **mean map** $\eta \mapsto E_\eta T$ is one-to-one on $\Xi^\circ$, its image is open, and its inverse is continuously differentiable.
:::

::: proof
1. Let $F(\eta) = \int e^{\langle \eta, T \rangle} h \, d\mu$. Fix $\eta_0 \in \Xi^\circ$ and $\varepsilon > 0$ such that $\eta_0 + 2\varepsilon\sigma \in \Xi$ for each of the $2^k$ vectors $\sigma$ of signs. Let $T^\beta = T_1^{\beta_1} \cdots T_k^{\beta_k}$, let $\lVert t \rVert_1 = \sum_i \lvert t_i \rvert$, and let no coordinate of $\eta - \eta_0$ be larger than $\varepsilon$ in size. Then $\langle \eta - \eta_0, T \rangle \le \varepsilon \lVert T \rVert_1$. With a constant $C_\beta$
$$ \lvert T^\beta \rvert \, e^{\langle \eta, T \rangle} \le C_\beta \, e^{\langle \eta_0, T \rangle + 2\varepsilon \lVert T \rVert_1} \le C_\beta \sum_\sigma e^{\langle \eta_0 + 2\varepsilon\sigma, T \rangle} . $$ {#eq:smod-envelope}
The right side times $h$ is integrable and does not depend on $\eta$. By @thm:mct-parameter-derivative, one partial derivative after the other, $\partial^\beta F(\eta) = \int T^\beta e^{\langle \eta, T \rangle} h \, d\mu$ near $\eta_0$. By dominated convergence this is continuous in $\eta$. Now $A = \ln F$ and $F > 0$. So $\partial_i A = \partial_i F / F = E_\eta T_i$, and
$$ \partial_i \partial_j A = \frac{\partial_i \partial_j F}{F} - \frac{\partial_i F}{F} \cdot \frac{\partial_j F}{F} = E_\eta (T_i T_j) - E_\eta T_i \, E_\eta T_j . $$

2. If no $\langle a, T \rangle$ is constant, then @prop:smod-natural-space excludes equality for any two points of $\Xi$. If $\langle a, T \rangle$ is constant, take $\eta \in \Xi^\circ$ and $\eta' = \eta + \varepsilon a \in \Xi$. Then $A$ is affine on the segment from $\eta$ to $\eta'$.

3. Let $\eta \ne \eta'$ be in $\Xi^\circ$. The function $g(s) = A(\eta' + s(\eta - \eta'))$ is differentiable and strictly convex on $[0, 1]$, so $g'(1) > g'(0)$. This says
$$ \langle \eta - \eta', \, \nabla A(\eta) - \nabla A(\eta') \rangle > 0 , $$
and the mean map is one-to-one. Its derivative is $\operatorname{Cov}_\eta T$. For $a \ne 0$ we have $\langle a, (\operatorname{Cov}_\eta T) a \rangle = \operatorname{Var}_\eta \langle a, T \rangle > 0$, so the matrix is invertible. By @thm:inverse-function the image holds a ball about each of its points, and the inverse is of class $C^1$.
:::

::: example ex:smod-gamma (The gamma family)
From the table $A(\eta) = \ln \Gamma(\eta_1) - \eta_1 \ln(-\eta_2)$. So
$$ \begin{aligned} E X &= \partial_2 A = -\frac{\eta_1}{\eta_2} = \frac{a}{b} , \\ \operatorname{Var} X &= \partial_2^2 A = \frac{\eta_1}{\eta_2^2} = \frac{a}{b^2} , \\ \operatorname{Cov}(\ln X, X) &= \partial_1 \partial_2 A = -\frac{1}{\eta_2} = \frac1b . \end{aligned} $$
:::

::: example ex:smod-truncated (Poisson without the value 0)
A detector that records only seconds with at least one particle gives counts with $P(x) = \frac{1}{e^\lambda - 1} \frac{\lambda^x}{x!}$ for $x \ge 1$. With $\eta = \ln \lambda$ this is an exponential family with $T(x) = x$, $\Xi = \mathbb{R}$ and
$$ \begin{aligned} A(\eta) &= \ln\big( e^{e^\eta} - 1 \big) , \\ A'(\eta) &= \frac{\lambda}{1 - e^{-\lambda}} , \\ A''(\eta) &= A'(\eta) \, \big( 1 + \lambda - A'(\eta) \big) . \end{aligned} $$ {#eq:smod-truncated}
@fig:smod-mean-map shows $A$ and the mean map. The image of the mean map is $(1, \infty)$.
:::

::: figure fig:smod-mean-map {fig=p7-smod-mean-map width=0.9 panels=2}
The Poisson family without the value $0$. (a) The function $A$ and its tangent at $\eta = 0.8027$. The slope of the tangent is $2.5$. (b) The mean map $A'$ increases from $1$ to $\infty$, so each mean above $1$ belongs to exactly one $\eta$. The dashed lines read off the value of $\eta$ for the mean $2.5$.
:::

::: check chk:smod-exponential
1. Find $\operatorname{Var} X$ for the binomial law from the table.
2. Write the laws $N(\theta, 1)$ with $\theta \in \mathbb{R}$ with $T(x) = (x, 2x)$. Is this form of full rank? What happens to the map $\eta \mapsto P_\eta$?
3. Why does part 3 of @thm:smod-cumulants speak of $\Xi^\circ$ and not of $\Xi$?
:::
