---
title: Only one way
---

Could the same $\mu$ be a mean of ergodic measures in another way? To ask this for infinitely many measures we need a measure on a set of measures.

Let $\mathcal{M}(X)$ be the set of the probability measures on $\mathcal{B}$, with the smallest σ-algebra for which all maps $\nu \mapsto \nu(A)$ with $A \in \mathcal{B}$ are measurable. Then $\nu \mapsto \int f \, d\nu$ is measurable for each bounded measurable $f$. Let $\mathcal{E}(X, T)$ be the set of the $\nu \in \mathcal{M}(X)$ that $T$ keeps and for which $T$ is ergodic. For a probability measure $P$ on $\mathcal{M}(X)$, the *mean* of $P$ is the measure $\mu(A) = \int \nu(A) \, dP(\nu)$. Then also $\int f \, d\mu = \int \big( \int f \, d\nu \big) dP(\nu)$ for bounded measurable $f$.

::: proposition prop:edc-unique (The decomposition is unique)
Let $X$ be a standard space and $T : X \to X$ measurable.

1. The set $\mathcal{E}(X, T)$ is measurable in $\mathcal{M}(X)$.
2. Let $T$ keep $\mu$, and let $\mu_x$ be the conditional measures of $\mathcal{I}$. The image of $\mu$ under the map $x \mapsto \mu_x$ is a probability measure $P$ on $\mathcal{M}(X)$ with $P(\mathcal{E}(X, T)) = 1$ and the mean $\mu$.
3. This $P$ is the only one with these two properties.
:::

::: proof
Let $D \subseteq C(K)$ be countable and dense as before.

*Part 1.* The measure $\nu$ is invariant exactly if $\int f \circ T \, d\nu = \int f \, d\nu$ for all $f \in D$. These are countably many measurable conditions. For an invariant $\nu$ the end of the proof of @thm:edc-ergodic-decomposition shows: if $A_N f \to \int f \, d\nu$ in $L^2(\nu)$ for all $f \in D$, then $\nu$ is ergodic. The converse is @thm:bkh-von-neumann. So for invariant $\nu$, ergodicity means that $\int \lvert A_N f \rvert^2 \, d\nu - ( \int f \, d\nu )^2 \to 0$ as $N \to \infty$ for all $f \in D$. Each term is a measurable function of $\nu$, so $\mathcal{E}(X, T)$ is measurable.

*Part 2.* The map $x \mapsto \mu_x$ is measurable, since each $x \mapsto \mu_x(A)$ is. The rest is @thm:edc-ergodic-decomposition.

*Part 3.* Let $Q$ have the two properties. Let $G$ be the set of the $x$ with $A_N f(x) \to \int f \, d\mu_x$ for all $f \in D$. Then $\mu(G) = 1$ by @thm:bkh-birkhoff. Since $\mu$ is the mean of $Q$, we have $\nu(G) = 1$ for $Q$-almost every $\nu$. Take such a $\nu$ that is also ergodic. For $\nu$-almost every $x$ the averages $A_N f(x)$ with $f \in D$ converge to $\int f \, d\nu$, by @thm:bkh-birkhoff for $\nu$, and to $\int f \, d\mu_x$. So $\mu_x = \nu$ for $\nu$-almost every $x$. For each bounded measurable $F$ on $\mathcal{M}(X)$ this gives
$$ \int F(\mu_x) \, d\mu(x) = \int \Big( \int F(\mu_x) \, d\nu(x) \Big) dQ(\nu) = \int F(\nu) \, dQ(\nu) . $$ {#eq:edc-law}
The left side is $\int F \, dP$. So $Q = P$.
:::

@fig:edc-simplex shows the case of three ergodic measures.

::: figure fig:edc-simplex {fig=n16-edc-simplex width=0.95 panels=2}
Left: a system with three ergodic measures $\nu_1, \nu_2, \nu_3$. The measure $\mu$ is their center of mass for one choice of the weights only. Right: in a square the center has two representations by corners. So a square is not the set of the invariant measures of a map.
:::

For a continuous map of a compact metric space, by @thm:uqe-extreme the ergodic measures are the [[extreme-point-convex|extreme points]] of $M(X, T)$. Choquet's theorem says that in a metrizable compact convex set each point is the mean of a probability measure on the extreme points [@phelps2001, Chapter 3]. For invariant measures this measure is unique.

::: example ex:edc-coins (A mixture of two coins)
Take one of two coins with the probability $\frac12$ each, one with the probability $0.3$ of heads and the other with $0.6$. Then throw this coin forever. The law $\mu$ on $\{0, 1\}^{\mathbb{N}}$ is $\frac12 (\nu_{0.3} + \nu_{0.6})$, where $\nu_p$ is the Bernoulli measure with $\nu_p(x_0 = 1) = p$. The shift keeps $\mu$, and each $\nu_p$ is ergodic (@prop:mps-bernoulli-ergodic), so $\nu_{0.3}$ and $\nu_{0.6}$ are the ergodic parts. The first throw is heads with the probability $0.45$. The first two are heads with the probability $\frac12 (0.09 + 0.36) = 0.225$, and this is more than $0.45^2 = 0.2025$. So the throws are not independent. In @fig:edc-coins the share of heads shows which coin was taken.
:::

::: figure fig:edc-coins {fig=n16-edc-coins width=0.85}
200 sequences of the mixture of @ex:edc-coins, and the share of heads after $n$ throws. The curves go to $0.3$ and $0.6$, and none goes to $0.45$, the mean.
:::

Let $\mu$ be a measure on $\{0, 1\}^{\mathbb{N}}$ that does not change under finite permutations of the places. By de Finetti's theorem (@prop:mconv-de-finetti) it is a mean of the $\nu_\theta$ with $0 \le \theta \le 1$. All $\nu_\theta$ are ergodic for the shift, so by @prop:edc-unique they are the ergodic parts of $\mu$.

The entropy respects the decomposition too. The case of two parts is @exr:kse-affine.

::: proposition prop:edc-entropy (Entropy is the mean over the parts)
For a standard system with the ergodic parts $\mu_x$ we have $h_\mu(T) = \int h_{\mu_x}(T) \, d\mu(x)$.
:::

This is proved in @exr:edc-entropy.

::: check chk:edc-unique
1. Let $\mu = \frac12(\nu_{0.3} + \nu_{0.6})$ as in @ex:edc-coins. What is $P$ of @prop:edc-unique, and what is the entropy of $\mu$ in bits?
2. Two ergodic measures $\nu \ne \nu'$ have $\frac12(\nu + \nu') = \frac12(\rho + \rho')$ with ergodic $\rho$ and $\rho'$. What follows?
3. Is the mixture of two coins a Bernoulli measure for some $p$?
:::
