---
title: Tightness and Prokhorov's theorem
---

In @ex:wconv-escape the mass of $\delta_n$ moves out of each bounded interval. A family of laws that keeps most of its mass in one compact set, uniformly over the family, cannot lose mass in this way. This section shows that this condition, tightness, gives convergent subsequences, on the line by Helly's theorem and on a Polish space by **Prokhorov's theorem**.

## Tight families

::: definition def:wconv-tight (Tight family)
A family $\Pi$ of laws on a metric space $S$ is **tight** if for each $\varepsilon > 0$ there is a compact set $K \subseteq S$ with $\mu(K) > 1 - \varepsilon$ for all $\mu \in \Pi$.
:::

::: lean def:wconv-tight
:::

On $\mathbb{R}$ the compact sets lie inside intervals $[-a, a]$, so a family is tight if and only if $\sup_{\mu \in \Pi} \mu(\mathbb{R} \setminus [-a, a]) \to 0$ as $a \to \infty$.

::: example ex:wconv-tight-normals (Normal laws with bounded parameters)
Let $\Pi$ be the family of normal laws $N(m, s^2)$ with $|m| \le 1$ and $0 < s \le 1.5$. Take $\varepsilon = 0.05$ and $a = 1 + 1.5 \cdot 1.96 = 3.94$. If $X$ has the law $N(m, s^2)$, then $|X| > a$ implies $|X - m| > 1.5 \cdot 1.96$, and this has a probability less than $0.05$. So $K = [-a, a]$ holds more than $1 - \varepsilon$ of each law in $\Pi$. For the nine laws with $m \in \{-1, 0, 1\}$ and $s \in \{0.5, 1, 1.5\}$ the largest mass outside $K$ is $0.0255$, for $m = \pm 1$ and $s = 1.5$.

The laws $N(n, 1)$, $n \ge 0$, form a family that is not tight. For each $a$, the law $N(n, 1)$ with $n > a + 2$ gives $[-a, a]$ less than $\Phi(-2) = 0.0228$.
:::

@fig:wconv-tight shows laws of the tight family and laws of the family that is not tight.

::: figure fig:wconv-tight {fig=p3-wconv-tight width=1.0 panels=2}
(a) The densities of nine normal laws $N(m, s^2)$ with $\lvert m \rvert \le 1$ and $s \le 1.5$, and the interval $K = [-3.94, 3.94]$ (shaded), which holds at least $0.95$ of each. (b) The densities of $N(n, 1)$ for $n = 0, \ldots, 4$: no fixed interval holds most of the mass of all of them.
:::

Bounded moments give tightness. If $\sup_{\mu \in \Pi} \int |x| \, d\mu(x) = C < \infty$, then by Markov's inequality $\mu(\mathbb{R} \setminus [-a, a]) \le C / a$ for all $\mu \in \Pi$, and this tends to $0$ as $a \to \infty$. A finite family is tight, since one law $\mu$ on $\mathbb{R}$ has $\mu([-a, a]) \to 1$.

## Tight sequences on the line

::: proposition prop:wconv-tight-real (Tightness on the line)
Let $\mu_n$ be a tight sequence of laws on $\mathbb{R}$. Then a subsequence converges weakly to a law. Moreover, if every subsequence that converges weakly at all has the same limit $\mu$, then $\mu_n \Rightarrow \mu$.
:::

::: proof
By Helly's theorem (@thm:wconv-helly), a subsequence of the distribution functions $F_{n_k}$ converges to a defective distribution function $G$ at each continuity point of $G$. Let $\varepsilon > 0$, and choose $a$ with $\mu_n([-a, a]) > 1 - \varepsilon$ for all $n$. Choose continuity points $x < -a$ and $y > a$ of $G$. Then
$$ G(x) = \lim_k F_{n_k}(x) \le \varepsilon , \qquad G(y) = \lim_k F_{n_k}(y) \ge 1 - \varepsilon . $$
So $G(-\infty) \le \varepsilon$ and $G(\infty) \ge 1 - \varepsilon$ for each $\varepsilon$, and $G$ is a distribution function. By @prop:wconv-cdf, $\mu_{n_k}$ converges weakly to the law with the distribution function $G$.

For the second claim, suppose that $\mu_n \not\Rightarrow \mu$. Then there are $f \in C_b(\mathbb{R})$, $\delta > 0$ and a subsequence with $|\int f \, d\mu_{n_k} - \int f \, d\mu| \ge \delta$ for all $k$. This subsequence is tight, so by the first claim it has a further subsequence that converges weakly, and by the hypothesis the limit is $\mu$. This contradicts the bound $\delta$.
:::

::: lean prop:wconv-tight-real
:::

The second claim is the usual way to prove weak convergence: show tightness, and identify the limit of each convergent subsequence. Chapter 6 identifies the limit through characteristic functions, and the Lindeberg-Feller theorem of Chapter 7 is proved in this way.

## Prokhorov's theorem

A family $\Pi$ of laws on $S$ is *relatively compact* if each sequence in $\Pi$ has a subsequence that converges weakly to a law on $S$. The limit need not lie in $\Pi$. Recall from G1 that a Polish space is a separable space with a complete metric (@def:cplt-polish). Examples are $\mathbb{R}^d$, the space $C[0, 1]$ with the sup metric, and $\mathbb{R}^{\mathbb{N}}$.

::: theorem thm:wconv-prokhorov (Prokhorov's theorem)
Let $\Pi$ be a family of laws on a metric space $S$.

1. If $\Pi$ is tight, then $\Pi$ is relatively compact.
2. If $S$ is a Polish space and $\Pi$ is relatively compact, then $\Pi$ is tight.
:::

::: lean thm:wconv-prokhorov
:::

We prove the first part in three steps: a compact space, the embedding into a compact space, and the transfer back. The tool for the compact space is the Riesz representation theorem of N6 (@thm:rmk-riesz). It says that a positive linear functional $\Lambda$ on $C(K)$, for a compact metric space $K$, is $\Lambda f = \int f \, d\mu$ for a unique finite Borel measure $\mu$.

::: proof
Part 1, Step 1: a compact space. Let $K$ be a compact metric space and $\nu_n$ laws on $K$. By the Stone-Weierstrass theorem of N3, $C(K)$ is separable (@cor:sw-separable). Let $f_1, f_2, \ldots$ be dense in $C(K)$. The numbers $\int f_j \, d\nu_n$ are bounded by $\lVert f_j \rVert_\infty$. As in the proof of @thm:wconv-helly, a diagonal subsequence $\nu_{n_k}$ has $\int f_j \, d\nu_{n_k}$ convergent for every $j$. For $f \in C(K)$ and $\varepsilon > 0$, choose $j$ with $\lVert f - f_j \rVert_\infty < \varepsilon$. Then the numbers $\int f \, d\nu_{n_k}$ differ from a convergent sequence by at most $\varepsilon$. So they form a Cauchy sequence, and
$$ \Lambda f = \lim_k \int f \, d\nu_{n_k} $$
exists for each $f \in C(K)$. The functional $\Lambda$ is linear, $\Lambda f \ge 0$ for $f \ge 0$, and $\Lambda 1 = 1$. By @thm:rmk-riesz there is a measure $\nu$ on $K$ with $\Lambda f = \int f \, d\nu$, and $\nu(K) = \Lambda 1 = 1$. So $\nu_{n_k} \Rightarrow \nu$.

Step 2: the embedding. Let $\mu_n$ be a sequence in $\Pi$. By tightness choose compact sets $K_1 \subseteq K_2 \subseteq \cdots$ with $\mu_n(K_m) > 1 - 1/m$ for all $n$; replace $K_m$ by $K_1 \cup \cdots \cup K_m$ if needed. Each compact metric space is separable, so $S_0 = \bigcup_m K_m$ is a separable metric space. A separable metric space is regular and second countable, so by Urysohn's metrization theorem (@thm:metz-urysohn) there is a homeomorphism $\iota$ of $S_0$ onto a subset of the cube $Q = [0, 1]^{\mathbb{N}}$. The cube is a compact metric space. Each $\mu_n$ gives $S_0$ the mass $1$, so $\hat\mu_n(B) = \mu_n(\iota^{-1}(B) \cap S_0)$ defines laws $\hat\mu_n$ on $Q$. By Step 1, a subsequence $\hat\mu_{n_k}$ converges weakly to a law $\hat\mu$ on $Q$.

Step 3: back to $S$. The set $\iota(K_m)$ is compact, hence closed in $Q$. By the closed set form of @thm:wconv-portmanteau,
$$ \hat\mu\big(\iota(K_m)\big) \ge \limsup_k \hat\mu_{n_k}\big(\iota(K_m)\big) = \limsup_k \mu_{n_k}(K_m) \ge 1 - 1/m . $$
So $\hat\mu$ gives the set $\bigcup_m \iota(K_m) = \iota(S_0)$ the mass $1$. For a Borel set $A \subseteq S$, the set $\iota(A \cap K_m)$ is a Borel set of the compact set $\iota(K_m)$, since $\iota$ is a homeomorphism of $K_m$ onto it. Let
$$ \mu(A) = \lim_m \hat\mu\big(\iota(A \cap K_m)\big) = \hat\mu\big(\iota(A \cap S_0)\big) . $$
This is a law on $S$. Let $F \subseteq S$ be closed. Then $F \cap K_m$ is compact, so $\iota(F \cap K_m)$ is closed in $Q$, and
$$ \limsup_k \mu_{n_k}(F) \le \frac1m + \limsup_k \mu_{n_k}(F \cap K_m) \le \frac1m + \hat\mu\big(\iota(F \cap K_m)\big) \le \frac1m + \mu(F) . $$
Let $m \to \infty$. By the portmanteau theorem, $\mu_{n_k} \Rightarrow \mu$.

Part 2. Choose a complete metric for $S$; weak convergence and compactness depend only on the topology, so we may use it. Let $x_1, x_2, \ldots$ be dense in $S$, and for $m, k \ge 1$ let $G_{m,k} = \bigcup_{i \le k} B(x_i, 1/m)$, an open set. For fixed $m$, $G_{m,k}$ increases to $S$ as $k \to \infty$. We claim: for each $m$ and $\delta > 0$ there is $k$ with $\mu(G_{m,k}) > 1 - \delta$ for all $\mu \in \Pi$. If not, there are $\mu_k \in \Pi$ with $\mu_k(G_{m,k}) \le 1 - \delta$ for each $k$. A subsequence $\mu_{k_j}$ converges weakly to a law $\mu$. For fixed $k$ and $k_j \ge k$, $G_{m,k} \subseteq G_{m,k_j}$, so by the open set form of the portmanteau theorem
$$ \mu(G_{m,k}) \le \liminf_j \mu_{k_j}(G_{m,k}) \le \liminf_j \mu_{k_j}(G_{m,k_j}) \le 1 - \delta . $$
This contradicts $\mu(G_{m,k}) \to 1$ as $k \to \infty$.

Now let $\varepsilon > 0$. For each $m$ choose $k_m$ with $\mu(G_{m,k_m}) > 1 - \varepsilon 2^{-m}$ for all $\mu \in \Pi$, and let $K$ be the closure of $\bigcap_m G_{m,k_m}$. For each $m$ the set $K$ is covered by $k_m$ closed balls of the radius $1/m$, so $K$ is totally bounded. It is closed in the complete space $S$, so it is complete, and hence compact. For each $\mu \in \Pi$,
$$ \mu(S \setminus K) \le \sum_m \mu(S \setminus G_{m,k_m}) < \sum_m \varepsilon 2^{-m} = \varepsilon . $$
:::

A family with one member is relatively compact, so Part 2 gives a fact of its own: each law on a Polish space is tight. For a law on $\mathbb{R}$ this is clear, but for a law on $C[0, 1]$ it says that a random continuous function lies, up to the probability $\varepsilon$, in a compact set of functions. By the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli), such a set is a set of equicontinuous functions. P4 uses this to prove that random walks, scaled in time and space, converge in law to Brownian motion.

::: pitfall pit:wconv-relatively-compact (The limit may leave the family)
The normal laws $N(0, 1/n)$ form a tight family, and they converge weakly to $\delta_0$, which is not a normal law. Relative compactness allows limits outside $\Pi$. A family is compact only if it also contains the limits, as the family of all laws on a compact metric space does by Step 1.
:::

::: check chk:wconv-prokhorov
1. Is the family of all Poisson laws with the means $\lambda \in (0, 5]$ tight? Is the family of all Poisson laws tight?
2. Let $X_n$ be random variables with $\sup_n \mathbb{E}[X_n^2] < \infty$. Show that the laws of $X_n$ form a tight family.
3. In Step 3 of the proof, why must $F \cap K_m$ be compact, and not only closed?
:::
