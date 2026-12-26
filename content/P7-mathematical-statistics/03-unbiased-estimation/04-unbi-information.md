---
title: The information matrix
---

P2 defines the [[fisher-information|Fisher information]] for one real parameter. Here we fix conditions for the whole volume and prove what they give.

## The conditions

::: definition def:unbi-regular (Information conditions)
Let $\Theta \subseteq \mathbb{R}^k$ be open, and let $\{P_\theta : \theta \in \Theta\}$ be a model with densities $p_\theta$ with respect to a σ-finite measure $\mu$ on $\mathcal{X}$. The model satisfies the *information conditions* if:

1. there is a measurable set $\mathcal{X}_0$ such that for every $\theta$ the density $p_\theta(x)$ is positive for $x \in \mathcal{X}_0$ and $0$ for $x \notin \mathcal{X}_0$;
2. for each $x \in \mathcal{X}_0$ the function $\theta \mapsto p_\theta(x)$ is continuously differentiable;
3. with the [[score-function|score]] $s_\theta(x) = \nabla_\theta \ln p_\theta(x)$ for $x \in \mathcal{X}_0$, and $s_\theta(x) = 0$ elsewhere, the *information matrix*
$$ I(\theta) = E_\theta \, s_\theta(X) \, s_\theta(X)^{\mathsf T} $$ {#eq:unbi-information}
has finite entries that are continuous functions of $\theta$.
:::

The partial derivatives of $p_\theta(x)$ are limits of difference quotients, so they are measurable in $x$. A function that is measurable in $x$ and continuous in $\theta$ is a limit of functions that are constant in $\theta$ on small cubes. So $p_\theta(x)$ and $s_\theta(x)$ are measurable in $(x, \theta)$, as Fubini's theorem needs. By condition 1 all $P_\theta$ have the same null sets.

The uniform laws on $(0, \theta)$ fail condition 1. The laws with the density $\frac12 e^{-\lvert x - \theta \rvert}$ fail condition 2. Then other tools are needed (@sec:unbi-hcr and Chapter 10).

## Derivatives go inside the integral

We need no integrable function that dominates the derivatives of $p_\theta$, since the continuity of $I(\theta)$ is enough. The trick is to work with $r_\theta = \sqrt{p_\theta}$, a function of length $1$ in $L^2(\mu)$. Its gradient in $\theta$ is
$$ \dot r_\theta = \tfrac12 s_\theta \sqrt{p_\theta} , \qquad \int \lvert \dot r_\theta \rvert^2 \, d\mu = \tfrac14 \operatorname{tr} I(\theta) . $$ {#eq:unbi-root}
In the next lemma $\lVert f \rVert$ is the norm of $\lvert f \rvert$ in $L^2(\mu)$, also for functions $f$ with values in $\mathbb{R}^k$.

::: lemma lem:unbi-interchange (The derivative of a mean) {lean="none: Mathlib has no differentiable statistical models"}
Let the model satisfy the information conditions.

1. The map $\theta \mapsto \dot r_\theta$ is continuous in $L^2(\mu)$: $\lVert \dot r_{\theta'} - \dot r_\theta \rVert \to 0$ for $\theta' \to \theta$.
2. The map $\theta \mapsto r_\theta$ is differentiable in $L^2(\mu)$ with the derivative $\dot r_\theta$: $\lVert r_{\theta + h} - r_\theta - h^{\mathsf T} \dot r_\theta \rVert = o(\lvert h \rvert)$ for $h \to 0$.
3. Let $U \subseteq \Theta$ be open, and let $T$ be a real statistic such that $E_\theta T^2$ is bounded for $\theta \in U$. Then $\psi(\theta) = E_\theta T$ is continuously differentiable on $U$, with
$$ \nabla \psi(\theta) = E_\theta \big( T s_\theta \big) . $$ {#eq:unbi-interchange}
4. $E_\theta \, s_\theta = 0$ for every $\theta \in \Theta$.
:::

::: proof
*Part 1.* Let $\theta_j \to \theta$, and write $a_j = \dot r_{\theta_j}$ and $a = \dot r_\theta$. At each point $a_j \to a$. By condition 3 and @eq:unbi-root also $\int \lvert a_j \rvert^2 \, d\mu \to \int \lvert a \rvert^2 \, d\mu$. The functions $2 \lvert a_j \rvert^2 + 2 \lvert a \rvert^2 - \lvert a_j - a \rvert^2$ are nonnegative and tend to $4 \lvert a \rvert^2$. By Fatou's lemma
$$ 4 \int \lvert a \rvert^2 \, d\mu \le 4 \int \lvert a \rvert^2 \, d\mu - \limsup_j \int \lvert a_j - a \rvert^2 \, d\mu . $$
So the upper limit is $0$.

*Part 2.* Let $h$ be so small that the ball about $\theta$ with the radius $\lvert h \rvert$ lies in $\Theta$. For $x \in \mathcal{X}_0$ the function $t \mapsto r_{\theta + th}(x)$ is continuously differentiable on $[0, 1]$, since $p > 0$ there. So $r_{\theta + h} - r_\theta - h^{\mathsf T} \dot r_\theta = \int_0^1 h^{\mathsf T} (\dot r_{\theta + th} - \dot r_\theta) \, dt$. By the Cauchy-Schwarz inequality for the integral over $t$, and by @thm:fub-tonelli,
$$ \lVert r_{\theta + h} - r_\theta - h^{\mathsf T} \dot r_\theta \rVert^2 \le \lvert h \rvert^2 \int_0^1 \lVert \dot r_{\theta + th} - \dot r_\theta \rVert^2 \, dt . $$
The integral tends to $0$ by part 1.

*Part 3.* Let $E_\theta T^2 \le C$ on $U$, so $\lVert T r_\theta \rVert \le \sqrt C$. We first show that for $\theta' \to \theta$ in $U$, for a fixed $b \in L^2(\mu)$,
$$ \int T \, r_{\theta'} \, b \, d\mu \to \int T \, r_\theta \, b \, d\mu . $$ {#eq:unbi-weak}
Cut $T$ at $K > 0$. The part of the integrals with $\lvert T \rvert \le K$ converges, because $\lVert r_{\theta'} - r_\theta \rVert \to 0$ by part 2. The part with $\lvert T \rvert > K$ is at most $\sqrt C \, \lVert b \, \mathbf{1}\{\lvert T \rvert > K\} \rVert$, for $\theta'$ and for $\theta$. This is small for large $K$, by dominated convergence.

Let $h \to 0$. Since $p_{\theta + h} - p_\theta = (r_{\theta + h} + r_\theta)(r_{\theta + h} - r_\theta)$, part 2 gives
$$ \psi(\theta + h) - \psi(\theta) = \int T (r_{\theta + h} + r_\theta) \, h^{\mathsf T} \dot r_\theta \, d\mu + o(\lvert h \rvert) , $$
where the error is at most $2 \sqrt C$ times the norm in part 2. By @eq:unbi-weak with the components of $\dot r_\theta$ as $b$, the integral is $2 \int T r_\theta \, h^{\mathsf T} \dot r_\theta \, d\mu + o(\lvert h \rvert) = h^{\mathsf T} E_\theta(T s_\theta) + o(\lvert h \rvert)$. So $\psi$ is differentiable with the gradient @eq:unbi-interchange.

The gradient is continuous. Let $\theta' \to \theta$. Then $E_{\theta'}(T s_{\theta'}) = 2 \int T r_{\theta'} \dot r_{\theta'} \, d\mu$ differs from $2 \int T r_{\theta'} \dot r_\theta \, d\mu$ by at most $2 \sqrt C \, \lVert \dot r_{\theta'} - \dot r_\theta \rVert \to 0$, and @eq:unbi-weak applies to the second integral.

*Part 4.* Take $T = 1$ in part 3. The gradient of the constant $\psi = 1$ is $0$.
:::

So $I(\theta) = \operatorname{Cov}_\theta(s_\theta)$, and this matrix is positive semidefinite.

::: example ex:unbi-expfam-information (Exponential families)
Let $p_\eta(x) = e^{\langle \eta, T(x) \rangle - A(\eta)} h(x)$ as in @def:smod-exponential, with $\eta$ in an open set $\Theta \subseteq \Xi$. All densities are positive on $\{h > 0\}$. By @thm:smod-cumulants the score is $T - \nabla A(\eta) = T - E_\eta T$, and
$$ I(\eta) = \operatorname{Cov}_\eta T = \nabla^2 A(\eta) $$ {#eq:unbi-expfam-information}
is continuous. So the information conditions hold.
:::

## Rules for the information

::: proposition prop:unbi-information-rules (Sums and new parameters) {lean="none: Mathlib has no Fisher information"}
1. Let $Y$ and $Z$ be independent under each $\theta \in \Theta$, and let their models satisfy the information conditions. Then the model of $(Y, Z)$ satisfies them, its score is the sum of the two scores, and its information is the sum of the two matrices. A sample of size $n$ has $n$ times the information of one observation.
2. Let the model $\{P_\theta\}$ satisfy the information conditions, let $\Lambda \subseteq \mathbb{R}^l$ be open, and let $g \colon \Lambda \to \Theta$ be continuously differentiable. Then the model $\{P_{g(\lambda)} : \lambda \in \Lambda\}$ satisfies them, with the score $\dot g(\lambda)^{\mathsf T} s_{g(\lambda)}$ and the information
$$ \dot g(\lambda)^{\mathsf T} \, I(g(\lambda)) \, \dot g(\lambda) . $$ {#eq:unbi-reparametrize}
:::

::: proof
*Part 1.* The density with respect to the product measure is a product, positive exactly on the product of the two sets of condition 1, and its logarithm is a sum. The two scores are independent with mean $0$ by @lem:unbi-interchange, so the mixed terms of the information are $0$. For a sample repeat this $n - 1$ times.

*Part 2.* By the chain rule the gradient of $\ln p_{g(\lambda)}(x)$ in $\lambda$ is $\dot g(\lambda)^{\mathsf T} s_{g(\lambda)}(x)$, continuous in $\lambda$. Its square matrix has the mean @eq:unbi-reparametrize, which is continuous.
:::

The map $g$ need not be one-to-one, and $l$ may differ from $k$. If two values of $\lambda$ give the same law, the formula holds at both. If $\dot g(\lambda) v = 0$ for a vector $v \ne 0$, then the new information matrix is singular.

For a Poisson count let $\eta = \ln \lambda$. In $\eta$ the information is the variance $\lambda$, and $\frac{d\eta}{d\lambda} = \frac1\lambda$. So in the parameter $\lambda$ it is $\frac{1}{\lambda}$, and $\frac{10}{\lambda}$ for ten counts.

## The information in a statistic

The laws of a statistic $T$ need not have densities with a derivative at each point, so we define its score through means.

::: definition def:unbi-statistic-score (Score of a statistic)
Let the model satisfy the information conditions, and let $T \colon \mathcal{X} \to \mathcal{T}$ be a statistic. A *score of* $T$ at $\theta$ is a measurable $v \colon \mathcal{T} \to \mathbb{R}^k$ with $E_\theta \lvert v(T) \rvert^2 < \infty$ such that, for every bounded measurable $g \colon \mathcal{T} \to \mathbb{R}$, the function $\theta' \mapsto E_{\theta'} \, g(T)$ has the gradient $E_\theta \big( g(T) \, v(T) \big)$ at $\theta$. The *information in* $T$ is $I_T(\theta) = E_\theta \, v(T) \, v(T)^{\mathsf T}$.
:::

Two scores of $T$ at $\theta$ agree almost surely: if $u$ is their difference, the choice $g = \operatorname{sign} u_i$ gives $E_\theta \lvert u_i(T) \rvert = 0$. If the laws of $T$ satisfy the information conditions with densities $q_\theta$, then $\nabla_\theta \ln q_\theta$ is a score of $T$ by @lem:unbi-interchange, part 3.

::: theorem thm:unbi-information-loss (A statistic has no more information than the data) {lean="none: Mathlib has no Fisher information"}
Let the model satisfy the information conditions, and let $T$ be a statistic. Let $v_\theta$ be measurable with $v_\theta(T) = E_\theta(s_\theta \mid T)$.

1. $v_\theta$ is a score of $T$ at $\theta$.
2. $I(\theta) - I_T(\theta) = E_\theta \operatorname{Cov}_\theta(s_\theta \mid T) \ge 0$.
3. $I_T(\theta) = I(\theta)$ if and only if $s_\theta = v_\theta(T)$ $P_\theta$-almost surely. This holds for every $\theta$ if $T$ is sufficient.
:::

::: proof
1. By Jensen's inequality $E_\theta \lvert v_\theta(T) \rvert^2 \le E_\theta \lvert s_\theta \rvert^2 < \infty$. Let $g$ be bounded. By @lem:unbi-interchange the gradient of $E_\theta \, g(T)$ is $E_\theta(g(T) s_\theta)$, and by @thm:cexp-properties this is $E_\theta(g(T) v_\theta(T))$.
2. Let $w = s_\theta - v_\theta(T)$. Its conditional mean given $T$ is $0$, so $E_\theta \, w \, v_\theta(T)^{\mathsf T} = 0$. Hence $I(\theta) = I_T(\theta) + E_\theta \, w w^{\mathsf T}$, and $E_\theta(w w^{\mathsf T} \mid T) = \operatorname{Cov}_\theta(s_\theta \mid T)$.
3. The trace of the difference is $E_\theta \lvert w \rvert^2$, which is $0$ exactly if $w = 0$ almost surely. Let $T$ be sufficient, and let $f$ be a bounded function on $\mathcal{X}$. Then there is one bounded $\eta$ with $\eta(T) = E_\theta(f \mid T)$ for all $\theta$, so $E_\theta f = E_\theta \, \eta(T)$. Take the gradients of both sides:
$$ E_\theta(f s_\theta) = E_\theta \big( \eta(T) \, v_\theta(T) \big) = E_\theta \big( f \, v_\theta(T) \big) . $$
Since $f$ is arbitrary, $s_\theta = v_\theta(T)$ $P_\theta$-almost surely.
:::

In @exr:unbi-same-information the converse is proved: if $\Theta$ is connected and $I_T = I$ everywhere, then $T$ is sufficient.

::: check chk:unbi-information
1. Compute the information in $n$ tosses of a coin about the chance $p$, and about $\ln \frac{p}{1 - p}$.
2. Compute the mean of $\frac{\partial}{\partial \theta} \ln p_\theta$ for the uniform law on $(0, \theta)$. Which part of @lem:unbi-interchange fails?
3. Let $X$ have the law $N(\theta, 1)$. Find $I_T(0)$ for the sign $T$ of $X$.
:::
