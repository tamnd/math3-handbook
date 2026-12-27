---
title: "Tanaka's equation again"
---

Chapter 6 studied Tanaka's equation @eq:wsol-tanaka,
$$ dX_t = \operatorname{sgn}(X_t) \, dB_t , \qquad X_0 = 0 . $$
By @prop:wsol-tanaka it has a weak solution, uniqueness in law holds, every solution $X$ is a Brownian motion, and with $(X, B)$ also $(-X, B)$ is a solution. Local time now shows how much of $X$ the driving motion $B$ determines: only $\lvert X \rvert$.

::: theorem thm:ltim-no-strong (Tanaka's equation and the filtration of $B$)
Let $(X, B)$ be a solution of Tanaka's equation on a filtered probability space $(\Omega, \mathcal{F}, (\mathcal{F}_t), \mathbb{P})$. Let $\mathcal{F}^B_t$ and $\mathcal{G}_t$ be the completions of $\sigma(B_s : s \le t)$ and $\sigma(\lvert X_s \rvert : s \le t)$. Then:

1. $B_t = \lvert X_t \rvert - L^0_t(X)$ for all $t$, almost surely;
2. $\mathcal{F}^B_t \subseteq \mathcal{G}_t$ for every $t$;
3. for every $t > 0$, $X_t$ is not $\mathcal{F}^B_t$-measurable.

So no solution of Tanaka's equation, on any space, is adapted to the completed filtration of $B$.
:::

::: proof
*Part 1.* Since $\operatorname{sgn}(x)^2 = 1$ for every $x$, associativity of the integral (@eq:itoi-associativity) gives
$$ B_t = \int_0^t \operatorname{sgn}(X_s)^2 \, dB_s = \int_0^t \operatorname{sgn}(X_s) \, dX_s . $$
Tanaka's formula @eq:ltim-tanaka for $X$ at $a = 0$ reads $\lvert X_t \rvert = \int_0^t \operatorname{sgn}(X_s) \, dX_s + L^0_t(X) = B_t + L^0_t(X)$.

*Part 2.* By @prop:wsol-tanaka, $X$ is a continuous local martingale with $\langle X \rangle_t = t$, so it is an $(\mathcal{F}_t)$ Brownian motion by @thm:bdg-levy. By @thm:ltim-trotter, almost surely
$$ L^0_t(X) = \lim_{k \to \infty} \frac{k}{2} \int_0^t \mathbf{1}\{\lvert X_s \rvert < 1/k\} \, ds . $$
Each integral on the right is a measurable function of the path $(\lvert X_s \rvert)_{s \le t}$, so $L^0_t(X)$ is $\mathcal{G}_t$-measurable, and so is $B_t = \lvert X_t \rvert - L^0_t(X)$. The same holds for each $B_s$ with $s \le t$, since $\mathcal{G}_s \subseteq \mathcal{G}_t$.

*Part 3.* Fix $t > 0$, and let $A \in \sigma(\lvert X_s \rvert : s \le t)$. By the definition of this σ-algebra, $\mathbf{1}_A = h((\lvert X_s \rvert)_{s \le t})$ for an indicator $h$ of a measurable set of paths. The process $-X$ is also a Brownian motion, so $(X_t, (\lvert X_s \rvert)_{s \le t})$ and $(-X_t, (\lvert X_s \rvert)_{s \le t})$ have the same law, and
$$ \mathbb{E}[X_t \mathbf{1}_A] = \mathbb{E}[-X_t \mathbf{1}_A] , \quad \text{so} \quad \mathbb{E}[X_t \mathbf{1}_A] = 0 . $$
This extends to $A \in \mathcal{G}_t$, which differs from such a set by a null set. So $\mathbb{E}[X_t \mid \mathcal{G}_t] = 0$. If $X_t$ were $\mathcal{F}^B_t$-measurable, it would be $\mathcal{G}_t$-measurable by part 2, and then $X_t = \mathbb{E}[X_t \mid \mathcal{G}_t] = 0$ almost surely. This is false, since $X_t$ has the law $N(0, t)$.
:::

Part 1 holds for any solution, so the pair $(-X, B)$ gives the same $B$ from the same $\lvert X \rvert$: the driving motion cannot tell $X$ from $-X$. @fig:ltim-tanaka-sde shows this on one path. In fact the two filtrations are equal: Skorokhod's lemma applied to part 1 gives $\lvert X_t \rvert = B_t + \max_{s \le t} (-B_s)$, so $\mathcal{G}_t \subseteq \mathcal{F}^B_t$ (@exr:ltim-filtration). The sign of $X$ on each excursion away from $0$ is randomness that $B$ does not contain. Section 6.8 announced this argument.

::: figure fig:ltim-tanaka-sde {fig=p6-ltim-tanaka-sde width=0.95 panels=2}
(a) A solution $X$ of Tanaka's equation on $[0, 1]$ (solid) and the solution $-X$ (dashed), with $n = 2^{14}$ steps. (b) The pieces of part 1 of @thm:ltim-no-strong: $\lvert X \rvert$ (solid), $L^0(X)$ (dashed) and $B = \lvert X \rvert - L^0(X)$ (dotted). Both curves of (a) give this $B$, on the grid up to the constant $2X_{1/n}$ of the first step. At $t = 1$, $L^0_1(X) = 0.871$.
:::

::: check chk:ltim-tanaka-sde
1. Part 1 of @thm:ltim-no-strong uses $\operatorname{sgn}(x)^2 = 1$. Would part 1 change if $\operatorname{sgn}(0)$ were $0$?
2. Is $B$ a Brownian motion for the filtration $(\mathcal{G}_t)$?
:::
