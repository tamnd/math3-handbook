---
title: The Metropolis-Hastings kernel
---

The banana of @sec:mhgs-opening asked for one thing: a kernel that leaves a given law invariant and needs only ratios of its density. This section builds that kernel on a general space and proves that it is reversible.

Let $(E, \mathcal{E})$ be a measurable space with a σ-finite measure $\lambda$, for instance the Lebesgue measure on $\mathbb{R}^d$ or the counting measure on a countable set. In this chapter the target $\pi$ is a probability on $\mathcal{E}$ with a density with respect to $\lambda$, and we write $\pi(x)$ for this density. The program may know $\pi(x)$ only up to a constant factor. As in Chapter 6, kernels are those of @sec:gssc-kernels, and reversibility is that of @def:gssc-reversible-kernel.

## Proposals and acceptance

::: definition def:mhgs-proposal-kernel (Proposal kernel) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
A **proposal kernel** is a measurable function $q : E \times E \to [0, \infty)$ with $\int q(x, y) \, \lambda(dy) = 1$ for every $x \in E$. Its kernel is $Q(x, dy) = q(x, y) \, \lambda(dy)$.
:::

By Tonelli's theorem, $x \mapsto Q(x, B) = \int \mathbf{1}_B(y) q(x, y) \, \lambda(dy)$ is measurable for each $B$, so $Q$ is a Markov kernel. Tonelli's theorem needs $\lambda$ to be σ-finite, and this is why we ask for it.

::: definition def:mhgs-acceptance-probability (Acceptance probability) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
The **acceptance probability** of $\pi$ and $q$ is the function $\alpha : E \times E \to [0, 1]$ with
$$ \alpha(x, y) = \begin{cases} \min\Bigl( 1, \dfrac{\pi(y) \, q(y, x)}{\pi(x) \, q(x, y)} \Bigr) & \text{if } \pi(x) q(x, y) > 0 , \\ 1 & \text{if } \pi(x) q(x, y) = 0 . \end{cases} $$ {#eq:mhgs-alpha}
:::

A constant factor of $\pi$ cancels in the ratio. In this chapter the letter $\alpha$ always means this function. The value on the set $\{\pi(x) q(x, y) = 0\}$ does not matter for the theorem below, and the choice $1$ is a convention.

::: definition def:mhgs-metropolis-hastings (Metropolis-Hastings kernel) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
The **Metropolis-Hastings kernel** of $\pi$ and $q$ is
$$ P(x, dy) = \alpha(x, y) \, q(x, y) \, \lambda(dy) + r(x) \, \delta_x(dy) , \qquad r(x) = 1 - \int \alpha(x, y) \, q(x, y) \, \lambda(dy) . $$ {#eq:mhgs-kernel}
A Markov chain with this kernel is a [[metropolis-hastings-chain|Metropolis-Hastings chain]]. One step from $x$ draws $Y$ from $Q(x, \cdot)$ and an independent $U$ uniform on $[0, 1)$. It moves to $Y$ if $U < \alpha(x, Y)$, and else it stays at $x$.
:::

The step moves into a set $B$ when $Y \in B$ is accepted, or when the proposal is rejected and $x \in B$. These events have the probabilities $\int_B \alpha q \, d\lambda$ and $r(x) \mathbf{1}_B(x)$, and this is @eq:mhgs-kernel. Since $0 \le \alpha \le 1$, we have $0 \le r(x) \le 1$, so $P(x, \cdot)$ is a probability. The number $r(x)$ is the *rejection probability* at $x$. The density $\alpha(x, \cdot) q(x, \cdot)$ may also put mass near $x$, but the atom at $x$ comes from the rejections only (@fig:mhgs-kernel).

::: figure fig:mhgs-kernel {fig=c13-mhgs-kernel width=0.85}
One step of the Metropolis chain for $\pi = \mathcal{N}(0, 1)$ with the proposal $\mathcal{N}(x, 1)$ from $x = 1$. The dashed curve is the proposal density $q(1, \cdot)$, and the solid curve is the accepted part $\alpha(1, \cdot) q(1, \cdot)$. They agree on $[-1, 1]$, where $\pi(y) \ge \pi(1)$. The bar at $x = 1$ is the rejection probability $r(1) = 0.2897$.
:::

## Detailed balance

::: theorem thm:mhgs-detailed-balance (Metropolis-Hastings kernels are reversible) {lean="none: Mathlib has no Metropolis-Hastings kernel; the finite case is the Lean exercise of this chapter"}
Let $\lambda$ be σ-finite, let $\pi$ be a probability density and $q$ a proposal kernel with respect to $\lambda$. Then $\alpha$ and $r$ are measurable, @eq:mhgs-kernel is a Markov kernel, and $P$ is reversible with respect to $\pi$. In particular $\pi P = \pi$.
:::

::: proof
The plan has four steps.

1. Measurability of $\alpha$, of $r$ and of $P$, from the measurability of $\pi$ and $q$ and from Tonelli's theorem.
2. The off-diagonal part of $\pi(dx) P(x, dy)$ has the density $\min(\pi(x) q(x, y), \pi(y) q(y, x))$.
3. This density is symmetric, and so is the diagonal part.
4. Add the two parts and use @prop:gssc-reversible-invariant.

*Step 1.* The functions $a(x, y) = \pi(x) q(x, y)$ and $b(x, y) = \pi(y) q(y, x)$ are measurable on $E \times E$, as products of measurable functions. The set $G = \{a > 0\}$ is measurable. On $G$, $\alpha = \min(1, b/a)$ is a measurable function, and $\alpha = 1$ on the complement. So $\alpha = \mathbf{1}_G \min(1, b/a) + \mathbf{1}_{G^c}$ is measurable, where we read $b/a$ as $0$ off $G$. The function $\alpha q$ is measurable and nonnegative. Since $\lambda$ is σ-finite, Tonelli's theorem gives that $x \mapsto \int_B \alpha(x, y) q(x, y) \, \lambda(dy)$ is measurable for each $B \in \mathcal{E}$. With $B = E$ this gives the measurability of $r$. So $x \mapsto P(x, B)$ is measurable, and $P$ is a Markov kernel.

*Step 2.* Let $h(x, y) = \pi(x) q(x, y) \alpha(x, y)$. We claim that
$$ h(x, y) = \min\bigl( \pi(x) q(x, y), \; \pi(y) q(y, x) \bigr) \quad \text{for all } x, y \in E . $$ {#eq:mhgs-min}
If $a(x, y) > 0$, then $h = a \min(1, b/a) = \min(a, b)$. If $a(x, y) = 0$, then $h = 0$, and $\min(a, b) = 0$ since $b \ge 0$. So the points where $\pi(x) q(x, y) = 0$, where $\alpha = 1$ by convention, contribute nothing to either side.

*Step 3.* Let $A, B \in \mathcal{E}$. By @eq:mhgs-kernel,
$$ \int_A P(x, B) \, \pi(x) \lambda(dx) = \int_A \int_B h(x, y) \, \lambda(dy) \, \lambda(dx) + \int_{A \cap B} r(x) \pi(x) \, \lambda(dx) . $$
By @eq:mhgs-min, $h(x, y) = h(y, x)$. By Tonelli's theorem we may swap the order of the two integrals, and the first term becomes $\int_B \int_A h(y, x) \, \lambda(dx) \, \lambda(dy)$. After the names $x$ and $y$ change places, this is the first term with $A$ and $B$ exchanged. The second term depends on $A \cap B = B \cap A$ only.

*Step 4.* So the left side is symmetric in $A$ and $B$, and $P$ is reversible with respect to $\pi$. By @prop:gssc-reversible-invariant, $\pi P = \pi$.
:::

The proof used only one property of $\alpha$: the function $h$ is symmetric. Any function $a$ with $\pi(x) q(x, y) a(x, y)$ symmetric in $x$ and $y$ gives a reversible kernel. @sec:mhgs-peskun shows that the choice @eq:mhgs-alpha is the best of them. On a finite set with a symmetric $q$, the theorem is @thm:metropolis-stationary of P1, which we only compare with here.

Reversibility gives invariance and nothing more. It does not say that the chain reaches every set, or that its averages converge. If $q(x, y) = 0$ whenever $x$ and $y$ lie in different halves of $E$, the chain never leaves its half, although $\pi$ is invariant. Section 7.3 gives conditions for the chain to reach every set.

## Without densities

Not every proposal has a density with respect to a measure that also gives $\pi$ a density. A proposal that changes one coordinate only, or a proposal on a space of curves, is an example. Tierney found the general form.

::: theorem thm:mhgs-tierney (The general Metropolis-Hastings kernel) {lean="none: stated without proof; Mathlib has no Metropolis-Hastings kernel"}
Let $\pi$ be a probability and $Q$ a Markov kernel on $(E, \mathcal{E})$. Let $\mu(dx, dy) = \pi(dx) Q(x, dy)$, and let $\mu^{T}$ be its image under $(x, y) \mapsto (y, x)$. There is a symmetric set $R \in \mathcal{E} \otimes \mathcal{E}$ such that $\mu$ and $\mu^{T}$ are mutually absolutely continuous on $R$ and mutually singular on $R^c$. There is a version $\varrho$ of the density $d\mu/d\mu^{T}$ on $R$ with $0 < \varrho < \infty$ and $\varrho(x, y) = 1/\varrho(y, x)$. For a measurable $a : E \times E \to [0, 1]$, let $P(x, dy) = a(x, y) Q(x, dy) + s(x) \delta_x(dy)$ with $s(x) = 1 - \int a(x, y) \, Q(x, dy)$. Then $P$ is reversible with respect to $\pi$ if and only if

1. $a = 0$ almost everywhere for $\mu$ on $R^c$, and
2. $a(x, y) \varrho(x, y) = a(y, x)$ almost everywhere for $\mu$ on $R$.

The function $a(x, y) = \min(1, \varrho(y, x))$ on $R$ and $a = 0$ on $R^c$ satisfies both conditions.
:::

This is Proposition 1 and Theorem 2 of Tierney's note [@tierney1998]; we do not prove it here. With densities, $R$ is the set where $\pi(x) q(x, y)$ and $\pi(y) q(y, x)$ are both positive, and $\varrho(x, y) = \pi(x) q(x, y) / (\pi(y) q(y, x))$ there. Off $R$, our $\alpha$ is $0$ where $\pi(x) q(x, y) > 0 = \pi(y) q(y, x)$, and it is $1$ only on a null set of $\mu$. So @eq:mhgs-alpha agrees with Tierney's choice up to a null set of $\mu$.

::: check chk:mhgs-kernel

1. Let $q(x, y) = q(y, x)$. Show that $\alpha(x, y) = \min(1, \pi(y)/\pi(x))$ when $\pi(x) > 0$.
2. Let $\pi(x) > 0$ and $\pi(y) = 0$. What is $\alpha(x, y)$, and can the chain move from $x$ to $y$?
3. Why does the proof of @thm:mhgs-detailed-balance not care about the set where $\pi(x) = 0$?
:::
