---
title: Regeneration
---

We keep the set $C$, the constant $\varepsilon \in (0, 1)$, the law $\nu$ of @eq:gssc-one-step, and the split chain $\check{X}_n = (X_n, Y_n)$ of @def:gssc-split-chain from an initial law $\check{\mu}$. Let $\alpha = C \times \{1\}$ be its atom. By Part 3 of @thm:gssc-nummelin-split, the chain starts afresh from $\check{\nu}$ at the time after each visit to $\alpha$.

::: definition def:gssc-regeneration-time (Regeneration time) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $\sigma_0 = \inf\{n \ge 0 : \check{X}_n \in \alpha\}$ and $\sigma_k = \inf\{n > \sigma_{k-1} : \check{X}_n \in \alpha\}$ for $k \ge 1$, with $\inf \emptyset = \infty$. The **regeneration times** are $T_k = \sigma_{k-1} + 1$ for $k \ge 1$, and $T_0 = 0$. For $k \ge 0$ with $T_{k+1} < \infty$, the $k$-th *cycle* is the finite sequence
$$ \mathsf{C}_k = (\check{X}_{T_k}, \check{X}_{T_k + 1}, \ldots, \check{X}_{T_{k+1} - 1}) , $$
and its length is $L_k = T_{k+1} - T_k$.
:::

The cycle $\mathsf{C}_0$ is the *delay*: it starts from $\check{\mu}$, not from $\check{\nu}$. A regeneration time is not a stopping time for the filtration of $(X_n)$, since it depends on the coins. It is a stopping time for $(\check{\mathcal{F}}_n)$: $\{\sigma_k = n\}$ is decided by $\check{X}_0, \ldots, \check{X}_n$, and $\{T_k = n\} = \{\sigma_{k-1} = n - 1\}$. A cycle takes its values in the set $W = \bigsqcup_{\ell \ge 1} \check{E}^\ell$ of finite sequences, with the σ-algebra whose sets are the unions $\bigcup_\ell B_\ell$ with $B_\ell$ measurable in $\check{E}^\ell$. The event $\{\mathsf{C}_0 \in B_\ell\} = \{T_1 = \ell\} \cap \{(\check{X}_0, \ldots, \check{X}_{\ell - 1}) \in B_\ell\}$ is measurable, so $\mathsf{C}_0$ is a random element of $W$ on $\{T_1 < \infty\}$.

For a countable chain and a state $x$, the set $C = \{x\}$ carries the condition @eq:gssc-one-step with $\nu = P(x, \cdot)$ and every $\varepsilon \in (0, 1)$. The coin is not needed there: the state $x$ is already an atom, and the cycles are the excursions of @prop:cmc-excursions-iid. The coin makes an atom where the chain has none.

::: proposition prop:gssc-cycles-iid (The cycles are i.i.d.) {lean="none: Mathlib has no strong Markov property for chains"}
Let $\check{\mathbb{P}}_{\check{\mu}}(\check{X}_n \in \alpha \text{ for infinitely many } n) = 1$. Then under $\check{\mathbb{P}}_{\check{\mu}}$ all $T_k$ are finite, the cycles $\mathsf{C}_0, \mathsf{C}_1, \mathsf{C}_2, \ldots$ are independent, and $\mathsf{C}_1, \mathsf{C}_2, \ldots$ all have the law of $\mathsf{C}_0$ under $\check{\mathbb{P}}_{\check{\nu}}$. In particular the lengths $L_1, L_2, \ldots$ are i.i.d. with the law of $T_1 = \sigma_0 + 1$ under $\check{\mathbb{P}}_{\check{\nu}}$.
:::

::: proof
The visits to $\alpha$ are infinitely many, so every $\sigma_k$ and every $T_k$ is finite almost surely. Fix $k \ge 1$. We first show that, for each bounded measurable $F$ on the path space and each $A \in \check{\mathcal{F}}_{\sigma_{k-1}}$,
$$ \check{\mathbb{E}}_{\check{\mu}}[F \circ \theta_{T_k} ; A] = \check{\mathbb{P}}_{\check{\mu}}(A) \, \check{\mathbb{E}}_{\check{\nu}}[F] . $$ {#eq:gssc-regen-markov}
Since $\theta_{T_k} = \theta_1 \circ \theta_{\sigma_{k-1}}$, the strong Markov property (@thm:mkv-strong-markov) at the finite stopping time $\sigma_{k-1}$ gives $\check{\mathbb{E}}_{\check{\mu}}[F \circ \theta_{T_k} ; A] = \check{\mathbb{E}}_{\check{\mu}}[u(\check{X}_{\sigma_{k-1}}) ; A]$ with $u(\check{x}) = \check{\mathbb{E}}_{\check{x}}[F \circ \theta_1]$. By the simple Markov property, $u(\check{x}) = \int \check{P}(\check{x}, d\check{z}) \, \check{\mathbb{E}}_{\check{z}}[F]$. For $\check{x} \in \alpha$ this is $\int \check{\mathbb{E}}_{\check{z}}[F] \, \check{\nu}(d\check{z}) = \check{\mathbb{E}}_{\check{\nu}}[F]$, and $\check{X}_{\sigma_{k-1}} \in \alpha$. This proves @eq:gssc-regen-markov.

The cycles $\mathsf{C}_0, \ldots, \mathsf{C}_{k-1}$ are functions of $\check{X}_0, \ldots, \check{X}_{\sigma_{k-1}}$, and the events that they define lie in $\check{\mathcal{F}}_{\sigma_{k-1}}$. The later cycles are the cycles of the shifted path: $\mathsf{C}_{k + j} = \mathsf{C}_j \circ \theta_{T_k}$ for $j \ge 0$. Take measurable sets $B_0, \ldots, B_k$ of $W$, $A = \{\mathsf{C}_0 \in B_0, \ldots, \mathsf{C}_{k-1} \in B_{k-1}\}$ and $F = \mathbf{1}_{\{\mathsf{C}_0 \in B_k\}}$. Then @eq:gssc-regen-markov gives
$$ \check{\mathbb{P}}_{\check{\mu}}(\mathsf{C}_0 \in B_0, \ldots, \mathsf{C}_k \in B_k) = \check{\mathbb{P}}_{\check{\mu}}(\mathsf{C}_0 \in B_0, \ldots, \mathsf{C}_{k-1} \in B_{k-1}) \, \check{\mathbb{P}}_{\check{\nu}}(\mathsf{C}_0 \in B_k) . $$
With $F = \mathbf{1}_{\{T_1 < \infty\}}$ and $A = \Omega$ the identity @eq:gssc-regen-markov also says that $\check{\mathbb{P}}_{\check{\nu}}(T_1 < \infty) = \check{\mathbb{P}}_{\check{\mu}}(T_{k+1} < \infty) = 1$, so $\mathsf{C}_0$ is defined $\check{\mathbb{P}}_{\check{\nu}}$-almost surely. By induction on $k$, the joint law of $\mathsf{C}_0, \ldots, \mathsf{C}_k$ is the product of the law of $\mathsf{C}_0$ under $\check{\mathbb{P}}_{\check{\mu}}$ and $k$ copies of its law under $\check{\mathbb{P}}_{\check{\nu}}$. This is the claim.
:::

The same argument with $\mathsf{C}_k$ replaced by $(\mathsf{C}_k, \mathsf{C}_{k+1}, \ldots)$ shows that the whole future $\check{X} \circ \theta_{T_k}$ is independent of $\check{\mathcal{F}}_{\sigma_{k-1}}$ and has the law $\check{\mathbb{P}}_{\check{\nu}}$. A function of a cycle, such as its length or the sum $\sum_{n = T_k}^{T_{k+1} - 1} f(X_n)$, inherits the independence.

## Regeneration times of the AR(1) chain

For the AR(1) chain with $\rho = 0.9$, $C = [-1, 1]$ and $\varepsilon = 0.03895$, the program runs the split chain for $10^5$ steps from $X_0 = 3$ with the seed $(2026, 65)$. It finds $2700$ regeneration times, one in $37.04$ steps on average. The regeneration times below $300$ are $15, 22, 25, 57, 137$ and $158$. @fig:gssc-regeneration shows the first $300$ steps of another run, drawn by the figure program with its own random numbers; there the regeneration times are $8, 92, 102$ and $126$. At each of these times $T_k$, the chain was in $C$ at the time $T_k - 1$ and its coin came up $1$. Many visits to $C$ pass without a regeneration, since each coin has the probability $0.039$.

::: figure fig:gssc-regeneration {fig=c13-gssc-regeneration width=0.95}
The first 300 steps of a run of the split AR(1) chain from $X_0 = 3$, drawn by the figure program. The band is $C = [-1, 1]$. A vertical line marks each regeneration time $T_k$: the state there is drawn from $\nu$, independent of the past.
:::

::: check chk:gssc-regeneration

1. Why is $T_1 = \sigma_0 + 1$, and not $\sigma_0$, the first time at which the chain starts afresh?
2. Is $\{T_1 = n\}$ in $\sigma(X_0, \ldots, X_n)$ in general? In $\check{\mathcal{F}}_n$?
3. Under $\check{\mathbb{P}}_{\check{\nu}}$, show that $T_1 \ge 1$, and that $\check{\mathbb{P}}_{\check{\nu}}(T_1 = 1) = \varepsilon \nu(C)$.
:::
