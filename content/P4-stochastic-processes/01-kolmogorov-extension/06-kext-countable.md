---
title: What the product σ-algebra cannot see
---

A cylinder looks at finitely many times. Countable unions and intersections of cylinders look at countably many times. The next theorem says that the product σ-algebra contains nothing more.

::: theorem thm:kext-countable-coordinates (Events depend on countably many coordinates)
Let $(E, \mathcal{E})$ be a measurable space and $T$ a nonempty set. For each $A \in \mathcal{E}^{\otimes T}$ there are a countable set $T_0 \subseteq T$ and a set $B \in \mathcal{E}^{\otimes T_0}$ with $A = \pi_{T_0}^{-1}(B)$. So if $\omega \in A$ and $\omega'$ agrees with $\omega$ on $T_0$, then $\omega' \in A$.
:::

::: proof
Let $\mathcal{G}$ be the family of sets $A \subseteq E^T$ of the form $\pi_{T_0}^{-1}(B)$ with $T_0$ countable and $B \in \mathcal{E}^{\otimes T_0}$. Each measurable cylinder is in $\mathcal{G}$, with a finite $T_0$. If $A = \pi_{T_0}^{-1}(B)$, then $E^T \setminus A = \pi_{T_0}^{-1}(E^{T_0} \setminus B)$. Let $A_n = \pi_{T_n}^{-1}(B_n)$ for $n \ge 1$, and let $U = \bigcup_n T_n$, a countable set. The restriction from $U$ to $T_n$ is measurable, as in part 1 of @prop:kext-cylinder-product. So $A_n = \pi_U^{-1}(C_n)$ with $C_n \in \mathcal{E}^{\otimes U}$, and $\bigcup_n A_n = \pi_U^{-1}(\bigcup_n C_n)$. So $\mathcal{G}$ is a σ-algebra that contains the measurable cylinders, and it contains $\mathcal{E}^{\otimes T}$ by @prop:kext-cylinder-product. The last claim holds since $\omega' \in A$ depends on $\omega'|_{T_0} = \omega|_{T_0}$ only.
:::

::: lean thm:kext-countable-coordinates
:::

@fig:kext-countable shows what the theorem means for $T = [0, 1]$.

::: figure fig:kext-countable {fig=p4-kext-countable width=1.0 panels=2}
Paths that agree on a countable set. (a) A continuous path $\omega$ and the path $\omega'$ that differs from it at the one time $s$. (b) The path $\omega$ and a second path $\omega''$ that agrees with it at the first $16$ points of a sequence $T_0$ and rises above it between them.
:::

::: proposition prop:kext-continuous-not-measurable (Continuity is not an event)
Let $T = [0, 1]$ and $S = \mathbb{R}$.

1. The set $C[0, 1]$ of continuous paths is not in $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$.
2. There are two processes $(B_t)$ and $(B'_t)$ on one probability space with the same finite-dimensional distributions, such that each path of $B$ is continuous and no path of $B'$ is continuous.
:::

::: proof
1. Suppose that $C[0, 1] = \pi_{T_0}^{-1}(B)$ with a countable $T_0$, as in @thm:kext-countable-coordinates. Pick $s \in [0, 1] \setminus T_0$, which exists since $[0, 1]$ is uncountable. The path $\omega = 0$ is continuous, and $\omega' = \mathbf{1}_{\{s\}}$ agrees with it on $T_0$. So $\omega' \in C[0, 1]$, which is false.
2. Let $(B_t)$ be a Brownian motion on $[0, 1]$ with continuous paths (@thm:brown-levy-construction), and let $U$ be uniform on $[0, 1]$ and independent of it. Let $B'_t = B_t + \mathbf{1}_{\{t = U\}}$. For a fixed $t$, $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(U = t) = 0$, so for each finite $J$ the vectors $(B_t)_{t \in J}$ and $(B'_t)_{t \in J}$ are equal almost surely. Each path of $B'$ jumps by $1$ at the time $U$.
:::

::: lean prop:kext-continuous-not-measurable
:::

By @prop:kext-unique the two processes of part 2 have the same law on $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$. So no event of this σ-algebra tells them apart. P3 met this example after @def:brown-brownian, where almost no path of $B'$ is continuous. The same holds for the set $\{\sup_t X_t \le 1\}$ (@exr:kext-sup-not-measurable) and for the bounded or the increasing paths (@exr:kext-not-measurable-sets).

The measure on the product still carries the information. Let $\mu$ be the law of the canonical process with the Brownian covariance on $[0, 1]$. Each set $A \in \mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$ with $A \supseteq C[0, 1]$ has $\mu(A) = \mathbb{P}(B \in A) = 1$ by @prop:kext-unique, since the paths of $B$ are continuous. So $C[0, 1]$ has the outer measure $1$. Chapter 10 of this volume changes each $X_t$ on a null set to get continuous paths, by the Kolmogorov-Chentsov theorem.

::: check chk:kext-countable
1. Show that $\{\omega : \omega(q) > 0 \text{ for each rational } q \in [0, 1]\}$ is in $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$. Which set $T_0$ works?
2. For the processes of part 2 above, find $\mathbb{P}(\sup_{t \in [0, 1]} (B'_t - B_t) = 1)$.
3. Show that the one-point set $\{0\}$ of $\mathbb{R}^{[0, 1]}$ is not in $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$.
:::
