---
title: Exercises
---

::: exercise exr:mixt-three-values {level=1}
Let $\mu = (\frac12, \frac13, \frac16)$ on $\{1, 2, 3\}$, and let $\nu$ be uniform. Find $d_{TV}(\mu, \nu)$, an event at which the maximum in @eq:mixt-tv is reached, and a coupling $(X, Y)$ of $\mu$ and $\nu$ with $\mathbb{P}(X \ne Y) = d_{TV}(\mu, \nu)$.
:::

::: exercise exr:mixt-lazy-weight {level=1}
Let $P$ be irreducible, $0 < \delta < 1$ and $P_\delta = \delta I + (1 - \delta) P$.

1. Show that $P_\delta$ is irreducible and aperiodic, with the stationary law of $P$.
2. Let $P$ be the chain on $\{0, 1\}$ that changes its state in each step. Find $d(t)$ for $P_\delta$. Which $\delta$ is best?
:::

::: exercise exr:mixt-two-states {level=1}
Let $S = \{0, 1\}$, $P(0, 1) = a$ and $P(1, 0) = b$ with $a, b \in (0, 1]$. Find $d(t)$ and $\bar d(t)$. For which $a, b$ is $d$ strictly decreasing, and for which is it constant?
:::

::: exercise exr:mixt-not-submultiplicative {level=2}

1. Show that $d(2t) \le 2 d(t)^2$ for every chain.
2. Use @exr:mixt-two-states to find chains for which this is an equality for each $t$. So $d(s + t) \le d(s) \, d(t)$ is false in general.
:::

::: exercise exr:mixt-biased-cube {level=2}
Let $0 < p < 1$. In each step pick one of the $n$ coordinates of a state of $\{0, 1\}^n$ uniformly, and replace its value by $1$ with probability $p$ and by $0$ with probability $1 - p$. Find the stationary law, and show that $d(t) \le s(t) \le n (1 - \frac1n)^t$. Is the chain lazy?
:::

::: exercise exr:mixt-odd-cycle {level=2}
Consider the walk on $\mathbb{Z}_n$ that always moves, for odd $n \ge 3$. Find its eigenvalues, $\gamma$ and $\gamma_*$. Compare its relaxation time with that of the lazy walk for $n = 21$. Which one is smaller, and why?
:::

::: exercise exr:mixt-tree {level=2}
Take a binary tree in which the root has two children, each vertex above the last level has two children, and there are $n \ge 7$ vertices in all. Show that the lazy walk on it has $t_{\mathrm{mix}}(\frac14) \ge \frac{n - 2}{2}$. Compare this with the largest distance between two vertices.
:::

::: exercise exr:mixt-cliques {level=2}
Join two complete graphs with $n \ge 2$ vertices each by one edge. Show that the lazy walk has $\Phi_* = \frac{1}{2(n^2 - n + 1)}$. Treat a set that splits a clique apart from the others.
:::

::: exercise exr:mixt-depth {level=2}
In @ex:mixt-two-modes replace the constant $6$ in the target by $\beta > 0$. Show that $t_{\mathrm{mix}}(\frac14) \ge \frac12 e^\beta$.
:::

::: exercise exr:mixt-eulerian {level=2}
Prove the recursion @eq:mixt-eulerian. Put a new card with the number $c \in \{1, \ldots, n\}$ at the bottom of a deck of $n - 1$ cards, where the old numbers from $c$ on go up by one. For how many $c$ does the number of rising sequences stay the same?
:::

::: exercise exr:mixt-torus {level=3}
Let $n \ge 3$ and $m \ge 1$. In each step of a walk on $\mathbb{Z}_n^m$ pick one of the $m$ coordinates uniformly, and let it do one step of the lazy walk on $\mathbb{Z}_n$. Show that
$$ t_{\mathrm{mix}}(\tfrac14) \le \Big\lceil \frac{m n^2}{2} \Big\rceil \lceil \log_2 (4m) \rceil . $$
Look at blocks of $\lceil m n^2/2 \rceil$ steps.
:::

::: exercise exr:mixt-separation {level=3}

1. Let $P(x, y) \ge c \, \pi(y)$ for all $x, y$, with $0 < c < 1$. Construct a strong stationary time with $\mathbb{P}_x(\tau > t) = (1 - c)^t$ for each start.
2. Let the chain be reversible. Show that $s(2t) \le 1 - (1 - \bar d(t))^2$. Write $P^{2t}(x, y)/\pi(y)$ as a sum over the state at the time $t$.
:::

::: exercise exr:mixt-random-to-top {level=3}
The inverse of the top-to-random shuffle takes a uniformly chosen card and puts it on the top. Start with the order $1, \ldots, n$, and let $M$ be the number of different cards chosen in $t$ steps.

1. For an order $\sigma$ let $\ell(\sigma)$ be the largest $\ell$ such that the last $\ell$ cards of $\sigma$ have increasing numbers. Show that $\sigma$ has the probability $\frac{1}{n!} q_{\ell(\sigma)}$ after $t$ steps, with $q_\ell = \sum_{m \ge n - \ell} \mathbb{P}(M = m) \, (n - m)!$.
2. Deduce that the top-to-random shuffle has
$$ d(t) = \frac12 \sum_{\ell = 1}^{n - 1} \Big( \frac{1}{\ell!} - \frac{1}{(\ell + 1)!} \Big) |q_\ell - 1| + \frac{1}{2 \, n!} |q_n - 1| . $$
For $n = 52$ a program finds $d(178) \approx 0.251$ and $d(179) \approx 0.246$.
:::

::: exercise exr:mixt-l2 {level=3}
Let $P$ be irreducible and reversible.

1. Show that $4 \, d_{TV}(P^t(x, \cdot), \pi)^2 \le \sum_{j = 2}^N \lambda_j^{2t} f_j(x)^2$.
2. Deduce for the lazy walk on $\{0, 1\}^n$ that $d(t) \le \frac12 \sqrt{\exp(n e^{-2t/n}) - 1}$. Evaluate this at $t = \frac12 n \log n + \frac34 n$, and compare it with the coupling bound and with the exact values $39$ for $n = 20$ and $275$ for $n = 100$.
:::

::: exercise exr:mixt-test-function {level=3}
Let $P$ be irreducible and reversible.

1. Show that $\gamma = \min \frac{\mathcal{E}(f)}{\pi(f^2) - \pi(f)^2}$ over all functions $f$ that are not constant.
2. For the lazy walk on $\mathbb{Z}_n$ with $n$ even let $f(x)$ be the distance from $x$ to $0$. Show that $\gamma \le \frac{12}{n^2 + 8}$. Compare this for $n = 20$ with the true gap and with the bound $2 \Phi_*$.
:::

::: exercise exr:mixt-bayer-diaconis {level=4 source=bayerdiaconis1992}
Prove the formula of @prop:mixt-bayer-diaconis for the probability of an order. Let $a = 2^k$.

1. Show that $k$ inverse riffle shuffles have the same law as this one step: give each card a uniform number in $\{0, \ldots, a - 1\}$, independently, and sort the cards by their numbers, where cards with equal numbers keep their order.
2. Let $\sigma$ be an order with $e$ places $i < n$ where the card at the place $i$ is larger than the card at $i + 1$. Count the lists of numbers that give $\sigma$.
3. How does $e$ show in the number of rising sequences of the inverse permutation? Finish the proof.
:::

::: exercise exr:mixt-cheeger-sharp {level=4 source=lawlersokal1988}
Let $P$ be irreducible and reversible.

1. Read the proof of @thm:mixt-cheeger again and get the sharper bound $\gamma \ge 1 - \sqrt{1 - \Phi_*^2}$.
2. Show that no bound $\gamma \ge c \, \Phi_*^\alpha$ with $c > 0$ and $\alpha < 2$ holds for all chains.
3. Take the lazy walk on a connected graph with $m$ edges and no loops. Show that $\Phi_* \ge \frac{1}{2m}$ and $t_{\mathrm{mix}}(\frac14) \le \lceil 8 m^2 \log(8m) \rceil$. So no graph is slower than a polynomial in its size.
:::

::: exercise exr:mixt-compute {level=2 compute=true}
Compute @eq:mixt-bd-distance with exact fractions.

1. Find $d(k)$ for $n = 52$ and $k = 1, \ldots, 12$. By which factor does it fall in the last steps?
2. How many riffle shuffles bring $d$ to $\frac14$ or less for a deck of 32 cards, and how many for two decks with $104$ different cards?
:::

::: exercise exr:mixt-lean-tv {level=2 lean=true}
Mathlib has the total variation distance as `MeasureTheory.tvDist`. Prove in Lean that it is symmetric, and that two laws at distance at most $\varepsilon$ from a third are at distance at most $2 \varepsilon$ from each other. The second statement is the inequality $\bar d(t) \le 2 d(t)$.

```lean
import Mathlib.MeasureTheory.Measure.TotalVariation.Defs
open MeasureTheory

example {S : Type*} [MeasurableSpace S] (μ ν : Measure S) :
    tvDist μ ν = tvDist ν μ := by
  sorry

example {S : Type*} [MeasurableSpace S] (μ ν π : Measure S) [IsProbabilityMeasure π]
    (ε : ℝ) (hμ : tvDist μ π ≤ ε) (hν : tvDist ν π ≤ ε) : tvDist μ ν ≤ 2 * ε := by
  sorry
```
:::
