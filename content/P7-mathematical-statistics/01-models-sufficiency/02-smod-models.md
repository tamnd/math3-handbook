---
title: Models and densities
---

A [[statistical-model|statistical model]] is a family $\{P_\theta : \theta \in \Theta\}$ of probability measures on one measurable space $(\mathcal{X}, \mathcal{A})$. The family may have a parameter that is a number, a vector or a function. We say that a set $N \in \mathcal{A}$ is *null for the model* if $P_\theta(N) = 0$ for every $\theta \in \Theta$. A [[statistic]] is a measurable map $T$ from $\mathcal{X}$ to a measurable space.

## One measure for all laws

::: definition def:smod-dominated (Dominated model)
A **dominated model** is a model $\{P_\theta : \theta \in \Theta\}$ for which there is a σ-finite measure $\mu$ on $\mathcal{A}$ with $P_\theta \ll \mu$ for every $\theta \in \Theta$. We write $p_\theta = \frac{dP_\theta}{d\mu}$ for a density of $P_\theta$ with values in $[0, \infty)$.
:::

The densities exist by @thm:radn-radon-nikodym. A model on a countable space is dominated by the counting measure, and $p_\theta(x) = P_\theta(\{x\})$. A model with densities on $\mathbb{R}^n$ is dominated by Lebesgue measure. If $X = (X_1, \ldots, X_n)$ is a sample from a law with the density $p_\theta$ with respect to $\mu$, then $X$ has the density $p_\theta(x_1) \cdots p_\theta(x_n)$ with respect to the product measure $\mu^{\otimes n}$.

A density is fixed only up to a $\mu$-null set, and this set may be a different one for each $\theta$. For an uncountable $\Theta$ the union of these null sets can be the whole space.

::: pitfall pit:smod-versions (A likelihood needs a version)
Let $P_\theta$ be the normal law $N(\theta, 1)$ on $\mathbb{R}$, and let $\tilde p_\theta(x) = \frac{1}{\sqrt{2\pi}} e^{-(x - \theta)^2/2}$ for $x \ne \theta$ and $\tilde p_\theta(\theta) = 0$. Each $\tilde p_\theta$ is a density of $P_\theta$, since it was changed at one point only. But for each observation $x$ the function $\theta \mapsto \tilde p_\theta(x)$ has no maximum: it comes near its supremum as $\theta \to x$, and at $\theta = x$ it is $0$. So a statement on a likelihood function names the version of the density. A statement that holds "for each $\theta$, for $\mu$-almost all $x$" needs no choice.
:::

::: example ex:smod-not-dominated (A model that is not dominated)
For each real $\theta$ let $X = \theta + \varepsilon$, where $\varepsilon$ is $0$ or $1$, each with the chance $\frac12$. Then $P_\theta(\{\theta\}) = \frac12$. Suppose that a σ-finite measure $\mu$ dominates all these laws. Then $\mu(\{\theta\}) > 0$ for every real $\theta$. The line is a countable union of sets $B_i$ with $\mu(B_i) < \infty$, and $B_i$ has at most $m \, \mu(B_i)$ points $\theta$ with $\mu(\{\theta\}) \ge \frac1m$. So only countably many points have a positive measure, which contradicts the choice of $\theta$. The model is not dominated.
:::

## A countable subfamily is enough

The measure $\mu$ comes from outside the model, and it can be too large: Lebesgue measure dominates the uniform laws on subsets of $[0, 1]$, but it also counts what happens outside $[0, 1]$. There is a measure that is made from the model itself. @fig:smod-null-sets shows the idea for laws with moving supports.

::: figure fig:smod-null-sets {fig=p7-smod-null-sets width=0.95 panels=2}
The uniform laws on $(\theta - \frac12, \theta + \frac12)$ for $0 \le \theta \le 4$. (a) Each horizontal segment is the support of one law, at the height $\theta$. The five thick segments, for $\theta = 0, 1, 2, 3, 4$, cover the same part of the line as all segments together, up to six end points. (b) The density of the mixture of these five laws with equal weights. A set that is null for the mixture is null for every law of the model.
:::

::: lemma lem:smod-halmos-savage (Halmos-Savage) {lean="none: Mathlib has no dominated families of laws"}
Let $\{P_\theta : \theta \in \Theta\}$ be a nonempty model that is dominated by a σ-finite measure $\mu$. Then there is a sequence $\theta_1, \theta_2, \ldots$ in $\Theta$, in which members may repeat, such that for every $N \in \mathcal{A}$
$$ P_{\theta_j}(N) = 0 \text{ for all } j \quad \text{if and only if} \quad P_\theta(N) = 0 \text{ for all } \theta \in \Theta . $$
So the probability measure
$$ P^* = \sum_{j=1}^\infty 2^{-j} P_{\theta_j} $$ {#eq:smod-pstar}
satisfies $P_\theta \ll P^*$ for every $\theta$, and $P^* \ll \mu$. Its null sets are the null sets of the model.
:::

::: proof
We may replace $\mu$ by a finite measure with the same null sets. Indeed, cut $\mathcal{X}$ into disjoint sets $B_1, B_2, \ldots$ of finite measure, and take $\sum_i 2^{-i} \mu(A \cap B_i)/(1 + \mu(B_i))$. So let $\mu(\mathcal{X}) < \infty$.

Choose a density $p_\theta$ for each $\theta$, and put $S_\theta = \{x : p_\theta(x) > 0\}$. For a countable set $C \subseteq \Theta$ let $S_C = \bigcup_{\theta \in C} S_\theta$, which is measurable. Let $s$ be the supremum of $\mu(S_C)$ over all countable $C$. Then $s \le \mu(\mathcal{X}) < \infty$. Choose countable sets $C_n$ with $\mu(S_{C_n}) \to s$, and let $C$ be their union. It is countable, and $\mu(S_C) = s$. So $S_C$ is the largest set, up to null sets, on which a countable subfamily lives. For each $\theta \in \Theta$
$$ \mu(S_\theta \setminus S_C) = \mu(S_{C \cup \{\theta\}}) - \mu(S_C) \le s - s = 0 . $$ {#eq:smod-largest}

Now let $P_c(N) = 0$ for all $c \in C$. Then $\int_N p_c \, d\mu = 0$, and $p_c > 0$ on $S_c$, so $\mu(N \cap S_c) = 0$. The union over the countable set $C$ gives $\mu(N \cap S_C) = 0$. For any $\theta \in \Theta$ the set $N \cap S_\theta$ lies in $(N \cap S_C) \cup (S_\theta \setminus S_C)$, so it is $\mu$-null by @eq:smod-largest. Hence $P_\theta(N) = P_\theta(N \cap S_\theta) = 0$. The other direction holds since $C \subseteq \Theta$. Let $\theta_1, \theta_2, \ldots$ be a list of $C$, with repetitions if $C$ is finite. A set $N$ is null for $P^*$ exactly when it is null for every $P_{\theta_j}$, so the null sets of $P^*$ are those of the model. If $\mu(N) = 0$, then all $P_{\theta_j}(N) = 0$, so $P^* \ll \mu$.
:::

This is the **Halmos-Savage lemma** [@halmossavage1949]. The measure $P^*$ is a probability, it is made from laws of the model, and a statement that holds $P^*$-almost surely holds $P_\theta$-almost surely for every $\theta$. In the figure $\theta_j$ runs through $0, 1, 2, 3, 4$ and the weights are equal. Any positive weights with the sum $1$ do the same work.

For a model in which all laws have the same null sets, such as the normal laws $N(\theta, 1)$, one law is enough: $P^* = P_{\theta_1}$ for any $\theta_1$.

::: check chk:smod-models
1. Find a sequence $\theta_1, \theta_2, \ldots$ as in @lem:smod-halmos-savage for the uniform laws on $(0, \theta)$ with $\theta > 0$. Is one value enough?
2. Is the family of all probability measures on $\mathbb{R}$ dominated? And on the set of the whole numbers?
3. Where does the proof of the lemma use that $\mu$ is σ-finite?
:::
