---
title: Solutions
---

## Check yourself

::: answer chk:mixt-opening
1. Nine shuffles, with the distance $0.085$.
2. The event "you win" has probabilities under the two laws that differ by at most $0.167$. So the chance is between $0.333$ and $0.667$.
3. Let $B$ be the set of the orders that are possible after one shuffle. The shuffled deck is in $B$ with probability 1, and a uniform deck with probability at most $2^{52}/52! < 10^{-51}$.
:::

::: answer chk:mixt-distance
1. $\bar d(100) \le 0.2$, so $d(300) \le d(100) \, \bar d(100)^2 \le 0.004$.
2. Each row is $\pi$, since a law $\mu$ has $\mu P$ equal to this row. So $d(1) = 0$. As $d(0) = 1 - \min_x \pi(x)$, the mixing time is 1 for $\varepsilon$ below this value, and else 0.
3. For a start with the law $\mu$ the law of $X_t$ is the mean $\sum_x \mu(x) P^t(x, \cdot)$. For each event its difference from $\pi$ is a mean of differences that are at most $d(t)$.
:::

::: answer chk:mixt-coupling
1. The theorem uses $T_{x, y}$, so a meeting at some random time before $t$ is not enough. But the proof needs only that $\mathbb{P}(X_t \ne Y_t)$ is small at the one time $t$ of the bound.
2. Only the $m$ coordinates must be picked, so the bound is $m (1 - \frac1n)^t$.
3. $100 \log 100 + 100 \log 100 \approx 921.03$, so $922$ steps are enough.
:::

::: answer chk:mixt-sst
1. No. At this time $B$ is on the top for sure, and under the uniform law with probability $\frac1n$ only.
2. We have $P^t(x, y) \ge (1 - \varepsilon) \pi(y)$ for each $y$. Multiply by $f(y) \ge 0$ and sum over $y$.
3. $P^m(x, y) = \pi(y)$ for all $x, y$, so each row of $P^m$ is $\pi$, and $d(m) = 0$.
:::

::: answer chk:mixt-riffle
1. We need $2^t \ge 132600$. As $2^{17} = 131072$, this is $t = 18$.
2. Two: $1, 2$ and $3, 4, 5$. The card 3 stands before the card 2.
3. The reversed deck has 52 rising sequences, and $k$ shuffles give at most $2^k$. So $2^k \ge 52$ and $k \ge 6$.
:::

::: answer chk:mixt-spectral
1. The second eigenvalue is $-0.8$. So $\gamma = 1.8$ and $\gamma_* = 0.2$.
2. They are $\frac12 (1 + \lambda_j)$, with the same eigenfunctions.
3. $t_{\mathrm{rel}} = 100$. The lower bound is $99 \log 2 \approx 68.6$, and the upper bound is $\lceil 100 \log 4000 \rceil = 830$.
:::

::: answer chk:mixt-conductance
1. The law is uniform, and each of the sets $\{0\}$ and $\{1\}$ has $\Phi = a$. So $\Phi_* = a$.
2. $\Phi(A) = 10^{-6}/0.3$, so $t_{\mathrm{mix}}(\frac14) \ge \frac{0.3}{4 \cdot 10^{-6}} = 75000$.
3. Cheeger's inequality and its consequence @eq:mixt-cheeger-mixing. The latter needs a lazy chain too. The definition of $\Phi_*$ and the bottleneck bound do not need it.
:::

## Exercises

::: solution exr:mixt-three-values
The differences $\mu - \nu$ are $\frac16, 0, -\frac16$. So $d_{TV}(\mu, \nu) = \frac16$, reached at $B = \{1\}$. Let $(X, Y)$ take the values $(1, 1)$, $(2, 2)$, $(3, 3)$ and $(1, 3)$ with the probabilities $\frac13, \frac13, \frac16, \frac16$. Then $X$ has the law $\mu$, $Y$ is uniform, and $\mathbb{P}(X \ne Y) = \frac16$.
:::

::: solution exr:mixt-lazy-weight
1. Off the diagonal $P_\delta$ is $(1 - \delta) P$, so the same states are joined by paths. The diagonal is at least $\delta > 0$, so the chain is aperiodic. And $\pi P_\delta = \delta \pi + (1 - \delta) \pi = \pi$.
2. Each step changes the state with probability $1 - \delta$. Let $u_t$ be the probability to be at the start at the time $t$. Then $u_{t + 1} - \frac12 = (2 \delta - 1)(u_t - \frac12)$, so $d(t) = |u_t - \frac12| = \frac12 |2 \delta - 1|^t$. For $\delta = \frac12$ the chain is stationary after one step.
:::

::: solution exr:mixt-two-states
The stationary law is $\pi(0) = \frac{b}{a + b}$ and $\pi(1) = \frac{a}{a + b}$. With $\lambda = 1 - a - b$ induction gives $P^t(0, 1) = \pi(1)(1 - \lambda^t)$ and $P^t(1, 0) = \pi(0)(1 - \lambda^t)$. On two states the distance is the difference at one state. So
$$ d(t) = \frac{\max(a, b)}{a + b} |\lambda|^t , \qquad \bar d(t) = |P^t(0, 1) - P^t(1, 1)| = |\lambda|^t . $$
If $0 < |\lambda| < 1$, then $d$ is strictly decreasing. It is constant only for $a = b = 1$, where the chain has the period 2. For $\lambda = 0$ it is $0$ from the time 1 on.
:::

::: solution exr:mixt-not-submultiplicative
1. By @prop:mixt-submultiplicative $d(2t) \le d(t) \, \bar d(t) \le 2 d(t)^2$.
2. For $a = b$ we have $d(t) = \frac12 |\lambda|^t$, so $2 d(t)^2 = \frac12 |\lambda|^{2t} = d(2t)$. For $a = b$ and $\lambda \ne 0$ this is larger than $d(t)^2$.
:::

::: solution exr:mixt-biased-cube
Let $\pi(x) = \prod_i p^{x_i} (1 - p)^{1 - x_i}$. If $y$ is $x$ with the $i$-th value changed from $0$ to $1$, then $\pi(x) \frac pn = \pi(y) \frac{1 - p}{n}$, since the other factors agree. So $\pi$ is reversible, and it is stationary. The chain is irreducible, and it can stay at each state.

Let $\tau$ be the first time when all coordinates have been picked. Given all picks, the last values put into the $n$ places are independent with the law $(1 - p, p)$, so the state at $\tau$ has the law $\pi$, given $\tau$. This is a strong stationary time, and its tail is as in @prop:mixt-hypercube.

The chain stays at the state $(1, \ldots, 1)$ with probability $p$ and at $(0, \ldots, 0)$ with probability $1 - p$. So it is lazy only for $p = \frac12$.
:::

::: solution exr:mixt-odd-cycle
The functions $e_k$ in the proof of @prop:mixt-eigenvalues give the eigenvalues $\cos \frac{2 \pi k}{n}$. The second largest is $\cos \frac{2 \pi}{n}$, so $\gamma = 1 - \cos \frac{2 \pi}{n}$. For $k = \frac{n \pm 1}{2}$ the eigenvalue is $\cos(\pi \pm \frac \pi n) = -\cos \frac \pi n$. This has the largest absolute value, since $\cos \frac \pi n > \cos \frac{2 \pi}{n}$, and no angle $\frac{2 \pi k}{n}$ is closer to $\pi$. So $\gamma_* = 1 - \cos \frac \pi n$.

For $n = 21$ the walk that always moves has $t_{\mathrm{rel}} \approx 89.5$, and the lazy walk has $t_{\mathrm{rel}} = \frac{2}{1 - \cos(2 \pi/21)} \approx 45.0$. The lazy walk is better, although it moves half as often. The other walk must forget the parity of the time, and on an odd cycle it can do this only by going round.
:::

::: solution exr:mixt-tree
The tree has $n - 1$ edges, so the degrees add up to $2(n - 1)$. Let $A$ be the set of the vertices below and including one child of the root. It has $\frac{n - 1}{2}$ vertices and $\frac{n - 3}{2}$ edges inside, and one edge leads out. So its degrees add up to $n - 3 + 1 = n - 2$, and $\pi(A) = \frac{n - 2}{2(n - 1)} < \frac12$. For the lazy walk the edge has the flow $\frac{1}{2 \cdot 2(n - 1)}$. Hence $\Phi(A) = \frac{1}{2(n - 2)}$, and @prop:mixt-bottleneck gives the claim.

Two vertices are at distance at most $2 \log_2 n$. The tree has short paths, but the walk rarely takes them, because at each inner vertex two of three edges lead down. For $n = 31$ the bound is $14.5$, and a program finds the mixing time 69.
:::

::: solution exr:mixt-cliques
Each clique has $\binom n2$ edges, so with the edge between them the degrees in one clique add up to $D = n(n - 1) + 1 = n^2 - n + 1$. The total is $2D$. For the lazy walk $\Phi(A) = \frac{c}{2 v}$, where $c$ is the number of edges that leave $A$ and $v$ is the sum of the degrees in $A$. Here $v \le D$.

If $A$ is one of the cliques, then $c = 1$ and $v = D$, so $\Phi(A) = \frac{1}{2D}$. For each other $A$ with $0 < \pi(A) \le \frac12$, some clique has $j$ vertices in $A$ with $1 \le j \le n - 1$. So $c \ge j(n - j) \ge n - 1 \ge 1$, and $\Phi(A) \ge \frac{1}{2D}$ again.
:::

::: solution exr:mixt-depth
The target is symmetric about $15$, so $\pi(A) = \frac12(1 - \pi(15)) < \frac12$ for $A = \{0, \ldots, 14\}$. The Metropolis rule gives $\pi(14) P(14, 15) = \frac12 \min(\pi(14), \pi(15)) = \frac12 \pi(15)$. Also $\pi(A) \ge \pi(7) = e^\beta \pi(15)$. So $\Phi(A) \le \frac12 e^{-\beta}$, and @prop:mixt-bottleneck gives $t_{\mathrm{mix}}(\frac14) \ge \frac12 e^\beta$. For $\beta = 6$ this is $201.7$. The bound $607.5$ of the example uses the exact $\pi(A)$.
:::

::: solution exr:mixt-eulerian
The number of rising sequences is 1 plus the number of breaks, where a break is a number $i$ such that the card $i + 1$ stands above the card $i$. Each deck of $n$ cards comes from exactly one pair of a deck of $n - 1$ cards and a number $c$ of the bottom card.

Put $c$ at the bottom. The pair $c - 1, c$ is no break, since $c$ is last. The pair $c, c + 1$ is a break, if $c \le n - 1$. For $2 \le c \le n - 1$ these pairs replace the pair $c - 1, c$ of the old deck. So the number of breaks stays the same if $c = n$ or if $c - 1$ was a break of the old deck. Otherwise it goes up by one.

An old deck with $r$ rising sequences has $r - 1$ breaks. So the number stays for $r$ values of $c$ and goes up for the other $n - r$ values. A new deck with $r$ rising sequences comes from an old one with $r$ in $r$ ways, or from an old one with $r - 1$ in $n - (r - 1)$ ways.
:::

::: solution exr:mixt-torus
Let both walks pick the same coordinate. If they agree in it, they move together there. If not, one of the two moves, as in the coupling of @prop:mixt-cycle. Each walk by itself is the walk of the exercise, and a coordinate that agrees stays so.

Consider one coordinate at any time. It needs a mean of at most $\frac{n^2}{4}$ picks until the walks agree in it. The times between its picks are independent of the moves and have the mean $m$. So the mean time is at most $\frac{m n^2}{4}$. By Markov's inequality it takes more than $L = \lceil m n^2/2 \rceil$ steps with probability at most $\frac12$. This holds from each pair of states, so by the Markov property the coordinate still differs after $j$ blocks of $L$ steps with probability at most $2^{-j}$. By the union bound some coordinate differs with probability at most $m \, 2^{-j}$. For $j = \lceil \log_2 (4m) \rceil$ this is at most $\frac14$, and @thm:mixt-coupling-bound applies.
:::

::: solution exr:mixt-separation
1. The matrix $R(x, y) = \frac{P(x, y) - c \, \pi(y)}{1 - c}$ has nonnegative entries and row sums 1. Before each step throw a coin that shows heads with probability $c$. For heads draw the next state from $\pi$, and for tails from $R(x, \cdot)$. Then the next state has the law $c \pi + (1 - c) R(x, \cdot) = P(x, \cdot)$, so this is the chain, with the filtration of the coins and states. Let $\tau$ be the time after the step of the first head. Given $\tau = t$, the state $X_t$ is a fresh draw from $\pi$. And $\mathbb{P}_x(\tau > t) = (1 - c)^t$.

2. By reversibility $P^t(z, y)/\pi(y) = P^t(y, z)/\pi(z)$. So with $u(z) = P^t(x, z)$ and $v(z) = P^t(y, z)$
$$ \frac{P^{2t}(x, y)}{\pi(y)} = \sum_z \frac{u(z) v(z)}{\pi(z)} = \sum_z \pi(z) \Big( \frac{\sqrt{u(z) v(z)}}{\pi(z)} \Big)^2 \ge \Big( \sum_z \sqrt{u(z) v(z)} \Big)^2 , $$
by the Cauchy-Schwarz inequality with $\sum_z \pi(z) = 1$. As $\sqrt{uv} \ge \min(u, v)$ and $\sum_z \min(u, v) = \sum_z (u - (u - v)^+) = 1 - d_{TV}(u, v) \ge 1 - \bar d(t)$, the ratio is at least $(1 - \bar d(t))^2$. So for reversible chains the separation is small soon after the total variation is.
:::

::: solution exr:mixt-random-to-top
1. After $t$ steps the $m$ chosen cards are on the top, the one chosen last first. The other $n - m$ cards follow in increasing order. List the chosen cards in the order of their last choice. A permutation of the names of the cards does not change the law of the choices. So given $M = m$ this list is uniform among the $\frac{n!}{(n - m)!}$ lists of $m$ different cards. So $\sigma$ has the conditional probability $\frac{(n - m)!}{n!}$ if its last $n - m$ cards are increasing, which means $n - m \le \ell(\sigma)$, and else $0$. Sum over $m$.

2. For $\ell \le n$ the last $\ell$ cards of a uniform order are increasing with probability $\frac{1}{\ell!}$. So $\ell(\sigma) = \ell$ holds for the share $\frac{1}{\ell!} - \frac{1}{(\ell + 1)!}$ of all orders if $\ell < n$, and for the share $\frac{1}{n!}$ if $\ell = n$. The sum $\frac12 \sum_\sigma |\frac{1}{n!} q_{\ell(\sigma)} - \frac{1}{n!}|$ is the formula. It is the distance for the inverse shuffle, and by @lem:mixt-inverse also for the top-to-random shuffle. The law of $M$ follows step by step: from $m$ different cards the next choice gives a new one with probability $1 - \frac mn$.
:::

::: solution exr:mixt-l2
1. By the Cauchy-Schwarz inequality with the weights $\pi$,
$$ 4 \, d_{TV}(P^t(x, \cdot), \pi)^2 = \Big( \sum_y \pi(y) \Big| \frac{P^t(x, y)}{\pi(y)} - 1 \Big| \Big)^2 \le \sum_y \pi(y) \Big( \frac{P^t(x, y)}{\pi(y)} - 1 \Big)^2 . $$
By @eq:mixt-expansion the function $y \mapsto \frac{P^t(x, y)}{\pi(y)} - 1$ has the coefficients $\lambda_j^t f_j(x)$ for $j \ge 2$ in the orthonormal basis. So the right side is $\sum_{j \ge 2} \lambda_j^{2t} f_j(x)^2$.

2. Here the eigenfunctions are the $\chi_A$, with $\chi_A^2 = 1$. So
$$ 4 \, d(t)^2 \le \sum_{k = 1}^n \binom nk \Big( 1 - \frac kn \Big)^{2t} \le \sum_{k = 1}^n \binom nk e^{-2tk/n} = (1 + e^{-2t/n})^n - 1 \le \exp(n e^{-2t/n}) - 1 . $$
At $t \ge \frac12 n \log n + \frac34 n$ we have $n e^{-2t/n} \le e^{-3/2}$, and $\frac12 \sqrt{\exp(e^{-3/2}) - 1} < 0.25$. This gives $t_{\mathrm{mix}}(\frac14) \le 45$ for $n = 20$ and $306$ for $n = 100$, where the coupling gives $88$ and $600$. The leading term $\frac12 n \log n$ is half of that of the coupling, and the exact values $39$ and $275$ are close to it.
:::

::: solution exr:mixt-test-function
1. Both $\mathcal{E}(f)$ and the variance $\pi(f^2) - \pi(f)^2$ stay the same if we subtract a constant. So we can take $\pi(f) = 0$, and then the claim is @eq:mixt-gap-minimum.

2. For even $n$ each move changes $f$ by exactly 1, also at $0$ and at $\frac n2$. The chain moves with probability $\frac12$, so $\mathcal{E}(f) = \frac14$. Next, $\pi(f) = \frac n4$ and
$$ \pi(f^2) = \frac1n \Big( 2 \sum_{k = 1}^{n/2 - 1} k^2 + \frac{n^2}{4} \Big) = \frac{(n - 1)(n - 2)}{12} + \frac n4 = \frac{n^2 + 2}{12} . $$
The variance is $\frac{n^2 + 2}{12} - \frac{n^2}{16} = \frac{n^2 + 8}{48}$, and the ratio is $\frac{12}{n^2 + 8}$. For $n = 20$ this is $0.0294$, the true gap is $0.0245$, and $2 \Phi_* = 0.1$. A test function with a gradual slope beats an indicator function here.
:::

::: solution exr:mixt-bayer-diaconis
1. Read the bits of a card as a number in base 2, with the last bit as the first digit. This is a bijection from $\{0, 1\}^k$ to $\{0, \ldots, a - 1\}$, so the numbers are independent and uniform. By the first step in the proof of @prop:mixt-riffle-sst the deck is sorted by these numbers, and cards with equal numbers keep their order.

2. Let $\sigma$ have the cards $\sigma_1, \ldots, \sigma_n$ from top to bottom, and let $s_i$ be the number of the card $\sigma_i$. The result is $\sigma$ if and only if $s_1 \le s_2 \le \cdots \le s_n$, with $s_i < s_{i + 1}$ at the $e$ places with $\sigma_i > \sigma_{i + 1}$, since cards with equal numbers stand in increasing order. Let $t_i$ be $s_i$ plus the number of the places $j < i$ where equality is allowed. Then $t_1 < \cdots < t_n$ is any strictly increasing list in $\{0, \ldots, a - 1 + (n - 1 - e)\}$. There are $\binom{a + n - 1 - e}{n}$ such lists.

3. By 2 the inverse shuffles give $\sigma$ with probability $a^{-n} \binom{a + n - 1 - e}{n}$. So by the proof of @lem:mixt-inverse the $k$ riffle shuffles give the inverse permutation $\rho = \sigma^{-1}$ with this probability. In the deck $\rho$ the card $i$ stands at the place $\sigma_i$. So the card $i + 1$ stands above the card $i$ at exactly $e$ numbers $i$, and $\rho$ has $r = e + 1$ rising sequences. The probability is $2^{-nk} \binom{2^k + n - r}{n}$.
:::

::: solution exr:mixt-cheeger-sharp
1. If $\gamma \ge 1$, nothing is to show. Let $\gamma < 1$ and $u = \mathcal{E}(g)/\langle g, g \rangle_\pi$. Then $u \le \gamma$ by @eq:mixt-cheeger-step. Without the last estimate, step 3 of the proof gives $\Phi_*^2 \le u(2 - u)$. The function $u(2 - u)$ increases on $[0, 1]$, so $\Phi_*^2 \le \gamma(2 - \gamma) = 1 - (1 - \gamma)^2$. Solve for $\gamma$.

2. The lazy walk on the cycle with $n$ even has $\Phi_* = \frac1n$ and $\gamma \le \frac{\pi^2}{n^2}$. The bound would give $c \, n^{-\alpha} \le \pi^2 n^{-2}$ for all even $n$, which is false for $\alpha < 2$ and large $n$.

3. As in @exr:mixt-cliques, $\Phi(A) = \frac{c}{2v}$ with $c \ge 1$ because the graph is connected, and $v \le m$ because the degrees add up to $2m$. So $\Phi_* \ge \frac{1}{2m}$. The chain is lazy and reversible with $\pi_{\min} \ge \frac{1}{2m}$. By @eq:mixt-cheeger-mixing $t_{\mathrm{mix}}(\frac14) \le \lceil 8m^2 \log(8m) \rceil$.
:::

::: solution exr:mixt-compute
The function `RiffleTV` of @alg:mixt-riffle does the work.

1. For $k \le 10$ see the table of Section 4.1. Then $d(11) \approx 0.022$ and $d(12) \approx 0.011$. In the last steps the distance halves.
2. For 32 cards $d(6) \approx 0.322$ and $d(7) \approx 0.164$, so 7 shuffles are needed. For 104 cards $d(8) \approx 0.454$ and $d(9) \approx 0.237$, so 9 are needed.
:::

::: solution exr:mixt-lean-tv
The symmetry is the lemma `tvDist_comm`. The second statement is the triangle inequality through $\pi$, and then the symmetry for the second term.

```lean
import Mathlib.MeasureTheory.Measure.TotalVariation.Defs
open MeasureTheory

example {S : Type*} [MeasurableSpace S] (μ ν : Measure S) :
    tvDist μ ν = tvDist ν μ :=
  tvDist_comm μ ν

example {S : Type*} [MeasurableSpace S] (μ ν π : Measure S) [IsProbabilityMeasure π]
    (ε : ℝ) (hμ : tvDist μ π ≤ ε) (hν : tvDist ν π ≤ ε) : tvDist μ ν ≤ 2 * ε := by
  have h := tvDist_triangle μ π ν
  rw [tvDist_comm π ν] at h
  linarith
```
:::
