---
title: Codes and distances
---

## Codes with a window

A **sliding block code** of window $n$ is a map $\varphi : A^{\mathbb{Z}} \to B^{\mathbb{Z}}$ of the form $\varphi(x)_i = f(x_{i-n}, \dots, x_{i+n})$ with a function $f : A^{2n+1} \to B$ and finite alphabets $A$ and $B$. Such a map is continuous, and $\varphi \sigma = \sigma \varphi$. So for each invariant measure $\mu$ it is a factor map to $B^{\mathbb{Z}}$ with the image measure $\varphi_*\mu$.

Let $p$ and $q$ be the laws of @sec:orn-opening, on the alphabets $A$ and $B$. Let $\varphi$ be an isomorphism between their shifts that agrees almost everywhere with a sliding block code $f$, and let its inverse agree with a sliding block code $g$. The set of the $x$ with $g(f(x)) = x$ is closed and has the measure $1$. Each cylinder has positive measure, so the set is dense. Hence $g(f(x)) = x$ for every $x$, and $f(g(y)) = y$ for every $y$ in the same way. So $f$ is a bijection that commutes with $\sigma$, and it maps the fixed points of $\sigma$ onto those of $\sigma$. These are the constant texts, $4$ on one side and $5$ on the other, a contradiction.

A window can still come close to Meshalkin's code. It fails only where the partner is outside, as in @fig:orn-code.

::: figure fig:orn-code {fig=n16-orn-code width=0.95}
The text of @ex:orn-twenty and its image. The marks show the bits that come from outside the piece.
:::

::: proposition prop:orn-window (The error of a window)
Let $\varphi$ be Meshalkin's code and $\psi : A^{\mathbb{Z}} \to B^{\mathbb{Z}}$ a sliding block code of window $n \ge 1$. Then
$$ p^{\mathbb{Z}} \{ \varphi(x)_0 \ne \psi(x)_0 \} \ge \tfrac14 u_n , $$ {#eq:orn-window}
with the numbers $u_n$ of @eq:orn-open. For one such $\psi$ there is equality.
:::

::: proof
Let $E$ be the event that there is a close bracket at $0$ without a partner among the $n$ places before it. By @lem:orn-open it has the probability $\frac12 u_n$. On $E$ the first bit of $\varphi(x)_0$ is the bit at a place $i < -n$. Fix the types. Then this bit is fair and independent of the bits in the window. So $\psi(x)_0$ is wrong with probability at least $\frac12$. For equality, let $\psi$ use the partner where the window shows it, and the bit $0$ in its place elsewhere.
:::

For $n = 10, 100, 1000$ the smallest error is $0.0615$, $0.0199$ and $0.0063$. For a tenth of the error the window must be $100$ times as long (@fig:orn-open).

::: figure fig:orn-open {fig=n16-orn-open width=0.85}
The probability $u_n$ that a bracket has no partner within $n$ places, for $n$ from $1$ to $10^4$. Both scales are logarithmic. The points follow the line $\sqrt{2/(\pi n)}$.
:::

## A distance between processes

Two processes are close if they can run side by side so that their symbols differ only in a small share of the places.

::: definition def:orn-dbar (The d-bar distance)
Let $\mu$ and $\nu$ be invariant measures of the shift on $A^{\mathbb{Z}}$, with $A$ finite. Their **d-bar distance** $\bar d(\mu, \nu)$ is the minimum of $\lambda \{ (x, y) : x_0 \ne y_0 \}$ over the measures $\lambda$ on $A^{\mathbb{Z}} \times A^{\mathbb{Z}}$ that are invariant under $\sigma \times \sigma$ and have the images $\mu$ and $\nu$ under the two coordinates.
:::

There is a minimum. The product $\mu \times \nu$ is one of the measures $\lambda$. The conditions on the images are equations for integrals of continuous functions, so by @prop:uqe-set the measures $\lambda$ form a compact set. The set $\{ x_0 \ne y_0 \}$ is open and closed, so its measure is a continuous function of $\lambda$.

If $\bar d(\mu, \nu) = 0$, then $x_0 = y_0$ almost surely for the best $\lambda$. By invariance $x = y$ almost surely, and $\mu = \nu$. The distance is symmetric, and @exr:orn-triangle proves the triangle inequality. If $\varphi$ and $\psi$ are two factor maps from one system $(X, \mu, T)$ to $A^{\mathbb{Z}}$, then $(\varphi, \psi)_*\mu$ is one of the measures $\lambda$. So $\bar d(\varphi_*\mu, \psi_*\mu) \le \mu \{ \varphi(x)_0 \ne \psi(x)_0 \}$.

::: proposition prop:orn-dbar-iid (Independent symbols)
Let $p$ and $q$ be two laws on $A$. Then $\bar d(p^{\mathbb{Z}}, q^{\mathbb{Z}}) = \frac12 \sum_{a \in A} \lvert p(a) - q(a) \rvert$.
:::

The right side is the [[total-variation-distance|total variation distance]] of $p$ and $q$.

::: proof
*Lower bound.* For each $\lambda$ of the definition the pair $(x_0, y_0)$ is a [[coupling]] of $p$ and $q$. By @lem:coupling-inequality and @prop:markov-tv-formula $x_0 \ne y_0$ has at least the probability on the right.

*Upper bound.* Let $r(a) = \min(p(a), q(a))$ and $m = \sum_a r(a)$. We choose a pair $(a, b)$ as follows. With probability $m$ choose $a$ from the law $r / m$ and let $b = a$. With probability $1 - m$ choose $a$ from $(p - r)/(1 - m)$ and $b$ from $(q - r)/(1 - m)$, independently. If $m$ is $0$ or $1$, only one case occurs. Then $a$ has the law $r + (p - r) = p$, and $b$ has the law $q$. In the second case $a \ne b$, because $p - r$ and $q - r$ are never both positive at one symbol. Since $\lvert p - q \rvert = p + q - 2r$, the probability of $a \ne b$ is $1 - m = \frac12 \sum_a \lvert p(a) - q(a) \rvert$. Let $w$ be the law of the pair. The measure $w^{\mathbb{Z}}$ on the sequences of pairs is invariant and has the images $p^{\mathbb{Z}}$ and $q^{\mathbb{Z}}$.
:::

For the laws $(0.5, 0.5)$ and $(0.6, 0.4)$ the distance is $0.1$. @fig:orn-dbar shows the best coupling.

::: figure fig:orn-dbar {fig=n16-orn-dbar width=0.95}
Left: the best coupling of $(0.5, 0.5)$ and $(0.6, 0.4)$ puts as much mass as it can on equal symbols. Right: two texts from this coupling. The marks show the places where they differ.
:::

## Entropy is continuous for this distance

::: proposition prop:orn-dbar-entropy (Entropy and distance)
Let $A$ have $k \ge 2$ symbols, and let $\delta = \bar d(\mu, \nu)$. Then
$$ \lvert h_\mu(\sigma) - h_\nu(\sigma) \rvert \le H(\delta, 1 - \delta) + \delta \log(k - 1) . $$ {#eq:orn-dbar-entropy}
:::

::: proof
Take a measure $\lambda$ that attains the minimum. Let $\xi$ be the partition by $x_0$, let $\eta$ be the one by $y_0$, and let $\zeta$ be the one into $\{ x_0 = y_0 \}$ and its complement. By @thm:kse-kolmogorov-sinai the entropy of $\sigma$ for $\mu$ is that of the partition by $x_0$. It depends only on the measures of cylinders, so it equals $h_\lambda(\sigma \times \sigma, \xi)$. In the same way $h_\nu(\sigma) = h_\lambda(\sigma \times \sigma, \eta)$. By part 3 of @prop:kse-rate the difference $h_\mu(\sigma) - h_\nu(\sigma)$ is at most $H(\xi \mid \eta) \le H(\xi \vee \zeta \mid \eta)$. By @eq:kse-chain the last number is $H(\zeta \mid \eta) + H(\xi \mid \eta \vee \zeta)$. The first term is at most $H(\zeta) = H(\delta, 1 - \delta)$. For the second, look at a cell of $\eta \vee \zeta$. If $x_0 = y_0$ on it, then $x_0$ is known there. If not, $x_0$ has at most $k - 1$ values, and its entropy on the cell is at most $\log(k - 1)$. The cells of the second kind have the measure $\delta$ together. Now exchange $\mu$ and $\nu$.
:::

The bound on $H(\xi \mid \eta)$ in this proof is the inequality of Fano. The right side of @eq:orn-dbar-entropy tends to $0$ with $\delta$. For the two coins above the entropies differ by $0.029$ bits, and the bound is $H(0.1, 0.9)$, or $0.469$ bits.

::: check chk:orn-codes
1. The map $\varphi(x)_i = x_{i+3}$ is an isomorphism of the shift of $p$ with itself. Is it a sliding block code? What is its inverse?
2. Compute $\bar d$ for the shifts of $(\frac12, \frac14, \frac14)$ and $(\frac14, \frac14, \frac12)$.
3. Let $\nu$ be an invariant measure on $\{0, 1\}^{\mathbb{Z}}$ with entropy $0$. Show that its distance to the shift of $(\frac12, \frac12)$ is $\frac12$.
:::
