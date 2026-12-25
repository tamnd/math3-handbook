---
title: Exponential families and large deviations in P3
---

## Exponential tilting and maximum entropy {#sec:smod-link-entropy link=P3}

Let $0 \in \Xi$ and $k = 1$. Then the law of $T$ under $P_\eta$ is the tilted law of the law of $T$ under $P_0$ (@def:ldev-tilted). Here $A(\eta) - A(0)$ is the cumulant generating function of P3. For a vector $T$, a point $\eta$ inside $\Xi$ and any law $Q$ on $\mathcal{X}$ with $E_Q T = \nabla A(\eta)$ and a finite $\int \ln \frac{dQ}{dP_0} \, dQ$ one has
$$ \int \ln \frac{dQ}{dP_0} \, dQ = \int \ln \frac{dQ}{dP_\eta} \, dQ + \langle \eta, E_Q T \rangle - A(\eta) + A(0) . $$ {#eq:smod-entropy}
The first term on the right is a relative entropy, so it is at least $0$, and it is $0$ only for $Q = P_\eta$. Among all laws with the same mean of $T$ the law $P_\eta$ is nearest to $P_0$ in relative entropy.

**Short statistics for every sample size.** A sample from an exponential family with a continuous $T$ has a continuous sufficient statistic with $k$ components for every $n$. The **Pitman-Koopman-Darmois theorem** says that, for smooth positive densities on one interval, no other families have this property. We state the form of Barndorff-Nielsen and Pedersen [@barndorffnielsenpedersen1968]. Let $k < n$, and let the laws of $\mathcal{P}$ have positive densities $p_P$ with a continuous derivative on one open interval $I$. Let $T \colon I^n \to \mathbb{R}^k$ be continuous, and fix $P_0 \in \mathcal{P}$. Suppose that for each $P \in \mathcal{P}$ the ratio $\prod_i p_P(x_i)/p_{P_0}(x_i)$ is a function of $T(x)$ at every point $x \in I^n$. Then $\mathcal{P}$ is an exponential family with at most $k$ statistics.

Three conditions matter. The interval is the same for all laws: the uniform laws on $(0, \theta)$ have the maximum. The map $T$ is continuous, which excludes the packing of @lem:smod-one-number. The ratio is a function of $T$ at every point, not only almost everywhere. An exercise with four stars proves the case $k = 1$.
