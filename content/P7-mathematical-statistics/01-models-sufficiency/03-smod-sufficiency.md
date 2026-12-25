---
title: Sufficient statistics
---

Ben's machine of @sec:smod-opening is a conditional law that does not contain the parameter. For a law with a density each value of $T$ has the chance $0$, and a conditional probability is fixed only up to null sets. These null sets may depend on $\theta$. So the definition for general models asks for one [[probability-kernel|probability kernel]] that works for all $\theta$ (@def:cexp-kernel). We write $P_\theta^T$ for the law of $T = T(X)$ under $P_\theta$.

## Conditional laws of a vector

P3 proves that a real random variable has a regular conditional law (@thm:cexp-regular-exists). The data are a vector. The next lemma packs a vector into one number.

::: lemma lem:smod-one-number (One number for a vector) {lean="none: Mathlib has the general statement for standard Borel spaces, MeasurableEquiv"}
For every $k \ge 1$ there are Borel measurable maps $J \colon \mathbb{R}^k \to (0, 1)$ and $K \colon (0, 1) \to \mathbb{R}^k$ with $K(J(x)) = x$ for every $x \in \mathbb{R}^k$.
:::

::: proof
The function $a(x) = 1/(1 + e^{-x})$ maps $\mathbb{R}$ one to one onto $(0, 1)$, and it has the continuous inverse $a^{-1}(s) = \ln \frac{s}{1 - s}$. Each $s \in (0, 1)$ has exactly one binary expansion $s = \sum_{i \ge 1} d_i(s) \, 2^{-i}$ with infinitely many digits $1$. Its digits are measurable functions of $s$, because $\{d_i = 1\}$ is a finite union of intervals.

For $x \in \mathbb{R}^k$ deal the digits of the $k$ numbers $a(x_1), \ldots, a(x_k)$ into one sequence: digit number $i$ of $a(x_j)$ goes to place $(i - 1)k + j$. Let $J(x)$ be the number with this sequence of digits. The sequence has infinitely many digits $1$, so it is the expansion of $J(x)$. It also has a digit $0$, since $a(x_1) < 1$, so $0 < J(x) < 1$. The map $J$ is a series of measurable functions, hence measurable.

For $s \in (0, 1)$ let $s_j = \sum_{i \ge 1} d_{(i-1)k + j}(s) \, 2^{-i}$, and let coordinate $j$ of $K(s)$ be $a^{-1}(s_j)$ if $0 < s_j < 1$, and $0$ otherwise. This map is measurable. For $s = J(x)$ we get $s_j = a(x_j)$, so $K(J(x)) = x$.
:::

::: lemma lem:smod-regular-vector (Conditional law of a vector) {lean="none: Mathlib has it as ProbabilityTheory.condDistrib, for standard Borel spaces"}
Let $B$ be a Borel subset of $\mathbb{R}^k$, let $X$ be a random vector with values in $B$, and let $Y$ be a random element of a measurable space $(E, \mathcal{E})$. Then $X$ has a regular conditional law $\kappa$ given $Y$ such that $\kappa(y, \cdot)$ is a probability measure on $B$ for every $y \in E$. Two regular conditional laws of $X$ given $Y$ agree for $\mathbb{P}_Y$-almost every $y$.
:::

::: proof
Let $\kappa'$ be a regular conditional law of the real variable $J(X)$ given $Y$ (@thm:cexp-regular-exists). For a Borel set $C \subseteq \mathbb{R}^k$ put $\kappa''(y, C) = \kappa'(y, K^{-1}(C))$. Since $X = K(J(X))$, the event $X \in C$ is the event $J(X) \in K^{-1}(C)$. So for every $D \in \mathcal{E}$
$$ \mathbb{P}(X \in C, Y \in D) = \int_D \kappa''(y, C) \, \mathbb{P}_Y(dy) . $$
For $C = B$ and $D = E$ the left side is $1$. So the set $E_0 = \{y : \kappa''(y, B) = 1\}$ has $\mathbb{P}(Y \in E_0) = 1$. Let $\kappa(y, \cdot) = \kappa''(y, \cdot)$ for $y \in E_0$. For $y \notin E_0$ let $\kappa(y, \cdot)$ be the unit mass at one fixed point of $B$. This is the kernel that we want.

Let $\kappa_1$ and $\kappa_2$ be two regular conditional laws of $X$ given $Y$. The laws of $J$ under $\kappa_1(y, \cdot)$ and $\kappa_2(y, \cdot)$ are both regular conditional laws of $J(X)$ given $Y$. By @thm:cexp-regular-exists they agree for almost every $y$. For these $y$ the laws of $K \circ J$ agree too, and these are $\kappa_1(y, \cdot)$ and $\kappa_2(y, \cdot)$.
:::

## The definition

::: definition def:smod-sufficient (Sufficient statistic)
Let $\{P_\theta : \theta \in \Theta\}$ be a model on $\mathcal{X}$, and let $T$ be a statistic with values in a measurable space $\mathcal{T}$. The statistic $T$ is [[sufficient-statistic|sufficient]] for the model if there is one probability kernel $\kappa$ from $\mathcal{T}$ to $\mathcal{X}$ that is a regular conditional law of $X$ given $T$ under every $P_\theta$:
$$ P_\theta(X \in B, \, T \in C) = \int_C \kappa(t, B) \, P_\theta^T(dt) \qquad (\theta \in \Theta) $$ {#eq:smod-sufficient}
for all measurable $B \subseteq \mathcal{X}$ and $C \subseteq \mathcal{T}$.
:::

The definition of P2 (@def:pest-sufficient) asks for one function $q_B$ for each set $B$. For a dominated model on a Borel subset of $\mathbb{R}^m$ the two agree. Indeed, let $\kappa$ be a regular conditional law under $P^*$. Then $\kappa(T, B) = q_B(T)$ holds $P^*$-almost surely, so it holds $P_\theta$-almost surely for each $\theta$.

::: example ex:smod-ordered (The ordered sample)
Let $X_1, \ldots, X_n$ be independent real variables, all with the same law $P$, and let $P$ be any probability measure on $\mathbb{R}$. The *ordered sample* is $T = (X_{(1)}, \ldots, X_{(n)})$ with $X_{(1)} \le \cdots \le X_{(n)}$. Let $\kappa(t, B)$ be the share of the $n!$ rearrangements of the vector $t$ that lie in $B$. For each permutation $\sigma$ the vector $X_\sigma = (X_{\sigma(1)}, \ldots, X_{\sigma(n)})$ has the same law as $X$, and it has the same ordered sample. So
$$ P(X \in B, \, T \in C) = \frac{1}{n!} \sum_\sigma P(X_\sigma \in B, \, T \in C) = \int_C \kappa(t, B) \, P^T(dt) . $$
The kernel does not depend on $P$. The ordered sample is sufficient for this model, which is not dominated.
:::

@fig:smod-orbits shows how a statistic cuts the space of the data into sets on which it is constant. The kernel $\kappa(t, \cdot)$ is a law on the set $T = t$.

::: figure fig:smod-orbits {fig=p7-smod-orbits width=0.85 panels=2}
(a) The four results of two tosses, with $1$ for heads. The number of heads cuts them into three sets. In the middle set each result has the conditional chance $\frac12$. (b) Two values $x_1$ and $x_2$ from the law $N(0, \sigma^2)$. The statistic $x_1^2 + x_2^2$ is constant on each circle. The density is constant there too, so for every $\sigma$ the conditional law on a circle is the uniform one.
:::

## New data from the statistic

::: proposition prop:smod-simulate (A new sample from $T$) {lean="none: Mathlib has no sufficient statistics"}
Let $\mathcal{X}$ be a Borel subset of $\mathbb{R}^m$, and let $T$ be sufficient with the kernel $\kappa$. Then there is a measurable map $r \colon \mathcal{T} \times (0, 1) \to \mathcal{X}$ with the following property. Let $U$ have the uniform law on $(0, 1)$, independent of $X$, and let $X' = r(T(X), U)$. Then under every $P_\theta$ the pair $(X', T(X))$ has the same law as $(X, T(X))$. In particular $X'$ has the law $P_\theta$.
:::

::: proof
Let $F(t, s) = \kappa(t, \{x : J(x) \le s\})$ with $J$ from @lem:smod-one-number for $k = m$. For fixed $t$ this is the distribution function of $J$ under $\kappa(t, \cdot)$. Let $q(t, u) = \inf\{s : F(t, s) \ge u\}$ be its quantile function. The values of $J$ lie in $(0, 1)$, so $0 < q(t, u) < 1$. Since $q(t, u) \le s$ means $F(t, s) \ge u$, the map $q$ is measurable in the pair $(t, u)$. For fixed $t$, $q(t, U)$ has the distribution function $F(t, \cdot)$ (@prop:omeas-quantile), so $K(q(t, U))$ has the law $\kappa(t, \cdot)$. Let $r(t, u) = K(q(t, u))$ if this point lies in $\mathcal{X}$, and otherwise let $r(t, u)$ be a fixed point of $\mathcal{X}$. The second case has the chance $0$ for each $t$. Since $U$ is independent of $T(X)$, Tonelli's theorem (@thm:fub-tonelli) gives
$$ P_\theta(X' \in B, \, T \in C) = \int_C \mathbb{P}(r(t, U) \in B) \, P_\theta^T(dt) = \int_C \kappa(t, B) \, P_\theta^T(dt) , $$
which is $P_\theta(X \in B, T \in C)$ by @eq:smod-sufficient.
:::

So a person who has only $T(X)$ and a random number can do whatever a person with $X$ can do. Chapter 2 makes this precise for all decision problems.

## The factorization theorem

To find a conditional law is hard work. For a dominated model the density shows if $T$ is sufficient. The proof goes through the measure $P^*$ of the model.

::: lemma lem:smod-star (Densities with respect to $P^*$) {lean="none: Mathlib has no sufficient statistics"}
Let $\{P_\theta\}$ be a dominated model on a Borel subset $\mathcal{X}$ of $\mathbb{R}^m$, let $P^* = \sum_j 2^{-j} P_{\theta_j}$ be as in @lem:smod-halmos-savage, and let $T$ be a statistic. Then $T$ is sufficient if and only if for each $\theta$ there is a measurable $g_\theta \colon \mathcal{T} \to [0, \infty)$ with
$$ \frac{dP_\theta}{dP^*} = g_\theta(T) \qquad P^*\text{-almost surely} . $$ {#eq:smod-star}
:::

::: proof
Let $T$ be sufficient with the kernel $\kappa$. Take @eq:smod-sufficient for each $\theta_j$, multiply by $2^{-j}$ and add. So $\kappa$ is a regular conditional law of $X$ given $T$ under $P^*$ too. Every $P^*$-null set is $P_\theta$-null, so $P_\theta^T \ll P^{*T}$. Let $g_\theta$ be a density of $P_\theta^T$ with respect to $P^{*T}$. By @thm:cexp-disintegration for $P^*$ and the function $g_\theta(t) \mathbf{1}_B(x)$
$$ P_\theta(B) = \int \kappa(t, B) \, g_\theta(t) \, P^{*T}(dt) = \int_B g_\theta(T) \, dP^* $$
for every measurable $B$. This is @eq:smod-star.

Conversely, let @eq:smod-star hold. By @lem:smod-regular-vector $X$ has a regular conditional law $\kappa$ given $T$ under $P^*$. This is the one place where the proof needs a Borel subset of $\mathbb{R}^m$. For measurable $C \subseteq \mathcal{T}$, @eq:smod-star gives $P_\theta(T \in C) = \int_C g_\theta \, dP^{*T}$, so $g_\theta$ is a density of $P_\theta^T$ with respect to $P^{*T}$. By @thm:cexp-disintegration again
$$ P_\theta(X \in B, \, T \in C) = \int \mathbf{1}_B(X) \mathbf{1}_C(T) \, g_\theta(T) \, dP^* = \int_C \kappa(t, B) \, g_\theta(t) \, P^{*T}(dt) = \int_C \kappa(t, B) \, P_\theta^T(dt) . $$
The kernel $\kappa$ was chosen under $P^*$ before any $\theta$, so it serves every $\theta$.
:::

::: theorem thm:smod-factorization (Factorization theorem, dominated models) {lean="none: Mathlib has no sufficient statistics"}
Let $\{P_\theta\}$ be a model on a Borel subset $\mathcal{X}$ of $\mathbb{R}^m$ with densities $p_\theta$ with respect to a σ-finite measure $\mu$, and let $T$ be a statistic with values in $\mathcal{T}$. Then $T$ is sufficient if and only if there are measurable functions $h \colon \mathcal{X} \to [0, \infty)$ and $g_\theta \colon \mathcal{T} \to [0, \infty)$ such that for each $\theta \in \Theta$
$$ p_\theta(x) = g_\theta(T(x)) \, h(x) \qquad \text{for } \mu\text{-almost all } x . $$ {#eq:smod-factorization}
The exceptional null set may depend on $\theta$. The function $h$ does not.
:::

::: proof
Let $P^*$ be as in @lem:smod-halmos-savage, and let $p^* = \frac{dP^*}{d\mu}$, with values in $[0, \infty)$. The chain rule (@prop:radn-chain-rule) says that $p_\theta = \frac{dP_\theta}{dP^*} \, p^*$ $\mu$-almost everywhere. If $T$ is sufficient, then @eq:smod-star gives @eq:smod-factorization with $h = p^*$. Here an exceptional set of $P^*$ is a $\mu$-null set together with points where $p^* = 0$, and there both sides are $0$.

Conversely, let @eq:smod-factorization hold. Put $g^*(t) = \sum_j 2^{-j} g_{\theta_j}(t)$, with values in $[0, \infty]$. Adding countably many null sets, we get $p^* = \sum_j 2^{-j} p_{\theta_j} = g^*(T) \, h$ $\mu$-almost everywhere, with $\infty \cdot 0 = 0$. Let $g_\theta'(t) = g_\theta(t)/g^*(t)$ where $0 < g^*(t) < \infty$, and $g_\theta'(t) = 0$ elsewhere. We claim that for each $\theta$
$$ p_\theta = g_\theta'(T) \, p^* \qquad \mu\text{-almost everywhere} . $$ {#eq:smod-claim}
Where $0 < g^*(T) < \infty$, the right side is $g_\theta(T) \, h = p_\theta$. The set $\{g^*(T) = 0\}$ has $p^* = 0$ almost everywhere, so it is a $P^*$-null set. Hence it is $P_\theta$-null, and $p_\theta = 0$ almost everywhere on it. Where $g^*(T) = \infty$, the finite value of $p^*$ forces $h = 0$ almost everywhere, so $p_\theta = g_\theta(T) \, h = 0$. This proves the claim. By @eq:smod-claim $P_\theta(B) = \int_B g_\theta'(T) \, dP^*$ for every $B$, and $T$ is sufficient by @lem:smod-star.
:::

P2 states the theorem and proves it for countable spaces (@thm:pest-factorization).

::: example ex:smod-uniform-interval (Two numbers for one parameter)
Let $X_1, \ldots, X_n$ be a sample from the uniform law on $(\theta - \frac12, \theta + \frac12)$, with $\theta \in \mathbb{R}$. Write $x_{(1)}$ and $x_{(n)}$ for the smallest and the largest value. With Lebesgue measure on $\mathbb{R}^n$ the density is
$$ p_\theta(x) = \mathbf{1}\big\{ x_{(n)} - \tfrac12 < \theta < x_{(1)} + \tfrac12 \big\} . $$ {#eq:smod-interval-density}
It depends on $x$ only through $T(x) = (x_{(1)}, x_{(n)})$. So $T$ is sufficient, with $h = 1$.
:::

::: pitfall pit:smod-larger-model (Sufficient for which model?)
For a sample from $N(\theta, 1)$ the sum $\sum_i X_i$ is sufficient, since $\sum_i (x_i - \theta)^2 = \sum_i x_i^2 - 2\theta \sum_i x_i + n\theta^2$ and only the middle term holds both $x$ and $\theta$. Now let the variance be unknown too. Given the sum, the law of $\sum_i (X_i - \bar X)^2$ depends on $\sigma$, so for $n \ge 2$ the sum is not sufficient in the larger model. The word "sufficient" always means sufficient for a model. A person who reports only a sufficient statistic removes the data that could show that the model is wrong.
:::

::: check chk:smod-sufficiency
1. Let $X_1, \ldots, X_n$ be a sample from $N(m, \sigma^2)$ with both parameters unknown. Find a sufficient statistic with two components, and the functions $g_\theta$ and $h$.
2. Is $T(x) = x$ sufficient? What is its kernel, and what does @prop:smod-simulate give?
3. Let the model have only one law, $N(0, 1)$, and let $T$ be constant. Show that $T$ is sufficient. Which density is a function of $T$: the one with respect to $P^*$ or the one with respect to Lebesgue measure?
:::
