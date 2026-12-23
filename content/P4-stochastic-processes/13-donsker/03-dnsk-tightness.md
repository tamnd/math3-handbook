---
title: Tightness in the space of paths
---

The tent of @ex:dnsk-tent converges at each time, and still its law has no limit on $C[0, 1]$. The reason is a rise of the height $1$ in a shorter and shorter time. In this section we show that such a rise is the only obstacle.

## Compact sets of paths

The modulus of continuity of a path $x \in C[0, 1]$ is
$$ \omega_x(\delta) = \max\{\lvert x(s) - x(t) \rvert : s, t \in [0, 1], \ \lvert s - t \rvert \le \delta\} , \qquad \delta > 0 . $$ {#eq:dnsk-modulus}
A continuous function on $[0, 1]$ is uniformly continuous, so $\omega_x(\delta) \to 0$ as $\delta \to 0$, for each path $x$. By the triangle inequality $\lvert \omega_x(\delta) - \omega_y(\delta) \rvert \le 2 \lVert x - y \rVert_\infty$, so $x \mapsto \omega_x(\delta)$ is continuous for fixed $\delta$.

By the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli) a set $F \subseteq C[0, 1]$ has a compact closure if and only if it is bounded and equicontinuous. Equicontinuous means that $\sup_{x \in F} \omega_x(\delta) \to 0$ as $\delta \to 0$: one modulus serves all paths of $F$ (@fig:dnsk-compact).

::: figure fig:dnsk-compact {fig=p4-dnsk-compact width=1.0 panels=2}
(a) Four paths from $0$ with $\omega_x(\delta) \le \sqrt\delta$ for all $\delta$. They stay in the grey region $\lvert x(t) \rvert \le \sqrt t$, and all paths from $0$ with this common modulus form a compact set. (b) The tents of @ex:dnsk-tent for $n = 2, 4, 8, 16$. They are bounded, but no modulus serves all of them.
:::

::: definition def:dnsk-modulus-tight (Uniformly small modulus)
Let $\mu_1, \mu_2, \ldots$ be laws on $C[0, 1]$. They have a uniformly small modulus if for each $\varepsilon > 0$
$$ \lim_{\delta \to 0} \limsup_{n \to \infty} \mu_n\{x : \omega_x(\delta) \ge \varepsilon\} = 0 . $$ {#eq:dnsk-small-modulus}
:::

::: lean def:dnsk-modulus-tight
:::

::: theorem thm:dnsk-tightness (Tightness in $C[0, 1]$) {lean="none: the proof joins the Arzelà-Ascoli theorem with a long estimate on the modulus of continuity, which is not in Lean yet"}
A sequence $(\mu_n)$ of laws on $C[0, 1]$ is [[tight-family|tight]] if and only if

1. for each $\eta > 0$ there is an $a$ with $\mu_n\{x : \lvert x(0) \rvert > a\} \le \eta$ for all $n$, and
2. the laws have a uniformly small modulus.
:::

::: proof
*The conditions are necessary.* Let $\eta > 0$, and let $K$ be a compact set with $\mu_n(K) \ge 1 - \eta$ for all $n$. Then $K$ is bounded and equicontinuous. So there is an $a$ with $\lvert x(0) \rvert \le a$ on $K$, and for each $\varepsilon > 0$ a $\delta_0$ with $\omega_x(\delta_0) < \varepsilon$ on $K$. Hence $\mu_n\{\lvert x(0) \rvert > a\} \le \eta$, and $\mu_n\{\omega_x(\delta) \ge \varepsilon\} \le \eta$ for all $n$ and all $\delta \le \delta_0$.

*From large $n$ to all $n$.* Assume 1 and 2. We show first that for $\varepsilon, \eta > 0$ there is one $\delta$ with
$$ \mu_n\{x : \omega_x(\delta) \ge \varepsilon\} \le \eta \qquad \text{for all } n . $$ {#eq:dnsk-all-n}
By condition 2 there are $\delta_0$ and $n_0$ such that this holds for $\delta = \delta_0$ and all $n \ge n_0$. For a single $n < n_0$ the events $\{\omega_x(\delta) \ge \varepsilon\}$ decrease to the empty set as $\delta \downarrow 0$, since $\omega_x(\delta) \to 0$ for each $x$. So their probability tends to $0$. The finitely many $n < n_0$ need only a smaller $\delta$, and a smaller $\delta$ keeps the bound for $n \ge n_0$.

*The conditions are sufficient.* Let $\eta > 0$. Choose $a$ with $\mu_n\{\lvert x(0) \rvert > a\} \le \frac\eta2$ for all $n$. By @eq:dnsk-all-n choose $\delta_k > 0$ for $k \ge 1$ with $\mu_n\{\omega_x(\delta_k) \ge \frac1k\} \le 2^{-k-1} \eta$ for all $n$. Let
$$ K = \big\{x : \lvert x(0) \rvert \le a , \ \omega_x(\delta_k) \le \tfrac1k \text{ for all } k \ge 1\big\} . $$
Then $\mu_n(K) \ge 1 - \frac\eta2 - \sum_k 2^{-k-1} \eta = 1 - \eta$ for all $n$. The set $K$ is closed, since $x(0)$ and $\omega_x(\delta_k)$ are continuous in $x$. It is equicontinuous. It is bounded: each $t$ is reached from $0$ in at most $\frac{1}{\delta_1} + 1$ steps of a length of at most $\delta_1$, so $\lvert x(t) \rvert \le a + \frac{1}{\delta_1} + 1$. By the theorem of Arzelà and Ascoli $K$ is compact.
:::

For a single law both conditions hold without any work. This is why the upper limit over $n$ is enough in @eq:dnsk-small-modulus.

## Checking the modulus on blocks

The modulus compares all pairs of times. For a random path it is easier to look at blocks of time, each with its own start.

::: lemma lem:dnsk-blocks (Pairs and blocks)
Let $0 = t_0 < t_1 < \cdots < t_r = 1$ with $t_j - t_{j-1} \ge \delta$ for all $j < r$. Then for each $x \in C[0, 1]$
$$ \omega_x(\delta) \le 3 \max_{1 \le j \le r} \ \max_{t_{j-1} \le s \le t_j} \lvert x(s) - x(t_{j-1}) \rvert . $$
:::

::: proof
Let $m$ be the double maximum, and let $s < t \le s + \delta$. If $s$ and $t$ lie in one block, then $\lvert x(s) - x(t) \rvert \le 2m$. If not, they lie in neighbouring blocks, $t_{j-1} \le s \le t_j \le t$, since a whole block strictly between them would have at least the length $\delta$. Then
$$ \lvert x(s) - x(t) \rvert \le \lvert x(s) - x(t_{j-1}) \rvert + \lvert x(t_{j-1}) - x(t_j) \rvert + \lvert x(t_j) - x(t) \rvert \le 3m . $$
:::

::: lean lem:dnsk-blocks
:::

The last block may be shorter than $\delta$. For laws, the lemma and the union bound give
$$ \mu\{\omega_x(\delta) \ge \varepsilon\} \le \sum_{j=1}^r \mu\Big\{ \max_{t_{j-1} \le s \le t_j} \lvert x(s) - x(t_{j-1}) \rvert \ge \tfrac\varepsilon3 \Big\} . $$ {#eq:dnsk-block-bound}
There are about $\frac1\delta$ blocks. So condition 2 holds if the oscillation in one block of the length $\delta$ exceeds $\frac\varepsilon3$ with a probability that is small compared with $\delta$. For the rescaled walks the modulus settles as $n$ grows (@fig:dnsk-modulus).

::: figure fig:dnsk-modulus {fig=p4-dnsk-modulus width=0.72}
The median of $\omega_x(\delta)$ over $400$ simulated paths from numpy seed $5$, on logarithmic scales. For the rescaled walks with $n = 100$ and $n = 1600$ steps $\pm 1$ the points at $\delta \ge 0.08$ differ by less than $15$ percent. The walk with $1600$ steps divided by $10$ instead of $40$ is $4$ times as high.
:::

## From points to paths

::: proposition prop:dnsk-fdd-tight (Finite-dimensional laws and tightness) {lean="none: the proof needs Prokhorov's theorem through isCompact_closure_of_isTightMeasureSet and the fact that the finite-dimensional laws fix a law on the continuous functions on the unit interval, which is not in Lean yet"}
Let $(\mu_n)$ be a tight sequence of laws on $C[0, 1]$. Suppose that for all $t_1, \ldots, t_m \in [0, 1]$ the images of $\mu_n$ under $x \mapsto (x(t_1), \ldots, x(t_m))$ converge weakly to a law on $\mathbb{R}^m$. Then there is a law $\mu$ on $C[0, 1]$ with these limits as finite-dimensional laws, and $\mu_n \Rightarrow \mu$.
:::

::: proof
By Prokhorov's theorem (@thm:wconv-prokhorov) each subsequence of $(\mu_n)$ has a further subsequence that converges weakly to some law on $C[0, 1]$. The map $x \mapsto (x(t_1), \ldots, x(t_m))$ is continuous. So by the mapping theorem each such limit law has the given finite-dimensional laws. By @sec:dnsk-space they fix the law, so all these limits are one law $\mu$.

Suppose that $\int f \, d\mu_n \not\to \int f \, d\mu$ for some bounded continuous $f$. Then there are an $\varepsilon > 0$ and a subsequence along which the two integrals differ by at least $\varepsilon$. A further subsequence converges weakly to $\mu$, which is a contradiction.
:::

The proposition also gives the existence of $\mu$. For Brownian motion we do not need this, since Chapter 10 has other proofs (@thm:bmc-existence).

::: check chk:dnsk-tightness
1. Which condition of @thm:dnsk-tightness fails for the tents of @ex:dnsk-tent, and which one for the constant paths $x_n = n$?
2. Let $Z \sim N(0, 1)$ and $X_n(t) = Z \sin(nt)$. Do the laws of $X_n$ have a uniformly small modulus?
3. Let the $\mu_n$ be tight. Are the laws of $\max_t \lvert x(t) \rvert$ under $\mu_n$ tight on $\mathbb{R}$?
:::
