---
title: Lévy's 0-1 law
---

In Pólya's urn from one red and one blue ball, let $A = \{M_\infty > \frac12\}$, the event that red wins in the long run. Given the first $n$ draws, with $R_n$ red and $B_n$ blue balls in the urn, the urn starts again from $(R_n, B_n)$, so by @prop:mconv-polya the limit has the beta law $\beta_{R_n, B_n}$. So
$$ \mathbb{P}(A \mid \mathcal{F}_n) = \int_{1/2}^1 \beta_{R_n, B_n}(\theta) \, d\theta . $$
The Go function `UrnAbove` computes this integral as a binomial tail. Along one possible path:

| draws $n$ | $0$ | $1$ | $6$ | $50$ | $548$ |
|---|---|---|---|---|---|
| urn $(R_n, B_n)$ | $(1, 1)$ | $(2, 1)$ | $(5, 3)$ | $(30, 22)$ | $(300, 250)$ |
| $\mathbb{P}(A \mid \mathcal{F}_n)$ | $0.5$ | $0.75$ | $0.77344$ | $0.86878$ | $0.98362$ |

The fraction of red balls is $0.545$ at the end, close to $\frac12$, but the conditional probability of $A$ is close to $1$. @fig:mconv-zero-one shows twenty paths. Each one goes to $0$ or $1$, while $\mathbb{P}(A) = \frac12$.

::: figure fig:mconv-zero-one {fig=p3-mconv-zero-one width=1.0 panels=2}
The conditional probability that red wins in Pólya's urn, $\mathbb{P}(M_\infty > \frac12 \mid \mathcal{F}_n)$, from numpy seed $8$. (a) Twenty paths up to $n = 2000$, on a logarithmic time axis. (b) For $10\,000$ urns, the fraction with this probability between $0.01$ and $0.99$, against $n$.
:::

::: proposition prop:mconv-levy-01 (Lévy's 0-1 law)
Let $(\mathcal{F}_n)$ be a filtration and $A \in \mathcal{F}_\infty$. Then $\mathbb{P}(A \mid \mathcal{F}_n) \to 1_A$ almost surely and in $L^1$.
:::

::: proof
Apply @thm:mconv-levy-upward to $X = 1_A$, with $\mathbb{E}[1_A \mid \mathcal{F}_\infty] = 1_A$.
:::

::: lean prop:mconv-levy-01
:::

This is **Lévy's 0-1 law**. It holds for each event that the whole history decides, with no independence. With independence it gives a second proof of Kolmogorov's 0-1 law (@thm:indep-kolmogorov-01).

::: proposition prop:mconv-kolmogorov-01 (Kolmogorov's 0-1 law by martingales)
Let $X_1, X_2, \ldots$ be independent and let $A$ be a tail event. Then $\mathbb{P}(A)$ is $0$ or $1$.
:::

::: proof
Let $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$. Then $A \in \sigma(X_{n+1}, X_{n+2}, \ldots)$, which is independent of $\mathcal{F}_n$ by the grouping lemma (@thm:indep-grouping). So $\mathbb{P}(A \mid \mathcal{F}_n) = \mathbb{P}(A)$ by @prop:cexp-independent. Also $A \in \mathcal{F}_\infty$, so by @prop:mconv-levy-01 the constant $\mathbb{P}(A)$ tends to $1_A$ almost surely. So $1_A$ is almost surely a constant, and $\mathbb{P}(A)$ is $0$ or $1$.
:::

::: lean prop:mconv-kolmogorov-01
:::

The two laws differ in what they say about the path of guesses. In the urn, the guess $\mathbb{P}(A \mid \mathcal{F}_n)$ moves with the draws and settles at $0$ or $1$ in the end. For a tail event of an independent sequence, the guess never moves, so it must start at $0$ or $1$.

Lévy also extended the second Borel-Cantelli lemma to dependent events. Let $A_n \in \mathcal{F}_n$ and $p_n = \mathbb{P}(A_n \mid \mathcal{F}_{n-1})$. Then, up to a null set, infinitely many $A_n$ occur exactly on the event $\{\sum_n p_n = \infty\}$. We state it without proof. @exr:mconv-levy-borel-cantelli proves one half. For independent events $p_n = \mathbb{P}(A_n)$ is a number, and the two lemmas of Borel and Cantelli follow.

::: check chk:mconv-zero-one
1. In the urn, find $\mathbb{P}(A \mid \mathcal{F}_1)$ after a blue first draw.
2. Let $A = \{\sum_n X_n \text{ converges}\}$ for independent $X_n$. Is $\mathbb{P}(A \mid \mathcal{F}_n)$ random?
3. Let $X_1$ be a fair coin and $\mathcal{F}_n = \sigma(X_1)$ for each $n$. Which events have $\mathbb{P}(A \mid \mathcal{F}_n) \to 1_A$?
:::
