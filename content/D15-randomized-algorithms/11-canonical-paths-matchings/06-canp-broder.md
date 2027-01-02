---
title: The chain of Broder
---

The number of perfect matchings is the coefficient $m_n$ of the top power in $Z(\lambda)$. For a bipartite graph it is the permanent of a $0/1$ matrix, and D14 Chapter 7 shows that the exact permanent of such matrices is #P-complete. The chain on all matchings does not count it directly, since its bound grows with the activity. In this section and the next two, $G$ has $2n$ vertices and $m$ edges, so the results of the last two sections apply with $2n$ in place of $n$. We write $\mathcal{M}_k$ for the set of matchings with $k$ edges, so $m_k = |\mathcal{M}_k|$, and $\mathcal{M}_n$ is the set of perfect matchings.

::: definition def:canp-near-perfect (Near-perfect matching) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Subgraph.IsMatching whose support misses exactly two vertices"}
A **near-perfect matching** of a graph with $2n$ vertices is a matching with $n - 1$ edges. It leaves exactly two vertices $u, v$ uncovered, its *holes*. We write $\mathcal{M}(u, v)$ for the set of near-perfect matchings with the holes $u$ and $v$, and
$$
q = \frac{m_{n-1}}{m_n}
$$
for the ratio of near-perfect to perfect matchings when $m_n \ge 1$.
:::

In a bipartite graph with the sides $U$ and $W$ of size $n$ each, one hole lies in $U$ and one in $W$. Let the graph have $m_n \ge 1$. A perfect matching $M$ gives $n$ near-perfect ones, $M - e$ for $e \in M$. Each near-perfect matching $N$ with the holes $u, v$ comes in this way from at most one perfect matching, namely $N + uv$. So
$$
q \ge n .
$$ {#eq:canp-q-at-least-n}
The argument does not use the two sides, so $q \ge n$ holds for every graph with $2n$ vertices and $m_n \ge 1$. @fig:canp-near-perfect shows both kinds on the cycle $C_6$.

::: figure fig:canp-near-perfect {fig=d15-canp-near-perfect width=0.9}
The cycle $C_6$ has $2$ perfect matchings and $9$ near-perfect ones, so $q = \frac92$. Left: a perfect matching. Right: a near-perfect matching with the holes $u$ and $v$.
:::

::: definition def:canp-broder-chain (Broder chain) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Matrix.rowStochastic matrix on the perfect and near-perfect matchings"}
Let $G$ have $2n$ vertices and $m_n \ge 1$, and let $\Omega = \mathcal{M}_n \cup \mathcal{M}_{n-1}$. The **Broder chain** on $\Omega$ moves from $M$ as follows. With probability $\frac12$ it stays at $M$. Else it chooses an edge $e$ of $G$ uniformly at random and forms the proposal $M'$ of @def:canp-js-chain. It moves to $M'$ if $M' \in \Omega$, and else it stays at $M$.
:::

From a perfect matching only the down moves are possible. From a near-perfect matching the down moves leave $\Omega$, so only the up move at the two holes and the slides remain. This is the chain of Broder in the form of Jerrum and Sinclair [@jerrumsinclair1989, Section 3]. Each move between different states has the probability $\frac{1}{2m}$, and its reverse has the same probability, by the proof of @prop:canp-js-reversible. So $P$ is symmetric, and the uniform law $\pi$ on $\Omega$ is stationary. The chain is irreducible: the canonical paths below lead from each state to each perfect matching, and since $P$ is symmetric, each path can also be run backwards.

::: example ex:canp-broder-small (Two small chains)
The graph $K_{3,3}$ has $3! = 6$ perfect matchings. A near-perfect matching is fixed by its holes $u \in U$, $v \in W$ and a perfect matching of the remaining $K_{2,2}$, so $m_2 = 9 \cdot 2 = 18$ and $q = 3$. The cycle $C_6$ has $2$ perfect matchings and $9$ near-perfect ones. For $C_6$ we have $q = \frac92 > n = 3$, and for $K_{3,3}$ we have $q = n$. @exr:canp-k22 and @exr:canp-even-cycle ask for the counts on $K_{2,2}$ and on the even cycles.
:::

For the theorem we need a fact about the numbers $m_k$. It holds for every graph, bipartite or not.

::: lemma lem:canp-log-concave (Log-concavity) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with a double count by Finset.card_mul_eq_card_mul"}
For every graph and every $k \ge 1$,
$$
m_{k-1} \, m_{k+1} \le m_k^2 .
$$
So if $m_n \ge 1$, then the ratios $m_{k-1}/m_k$ do not decrease as $k$ increases from $1$ to $n$, and $m_k \le q^{n-k} m_n$ for $0 \le k \le n$.
:::

::: proof
Let $A = \mathcal{M}_{k+1} \times \mathcal{M}_{k-1}$ and $B = \mathcal{M}_k \times \mathcal{M}_k$. For a pair $(M, M')$ of matchings, the components of $M \oplus M'$ are paths and cycles with alternating edges. Call a component an *$M$-path* if it has one more edge of $M$ than of $M'$, and an *$M'$-path* if it has one more edge of $M'$. All other components have as many edges of $M$ as of $M'$. So the number of $M$-paths minus the number of $M'$-paths is $|M| - |M'|$. For $r \ge 1$ let $A_r$ be the set of pairs in $A$ with $r + 1$ $M$-paths and $r - 1$ $M'$-paths. For $r \ge 0$ let $B_r$ be the set of pairs in $B$ with $r$ paths of each kind. The sets $A_r$ cover $A$, and the sets $B_r$ cover $B$.

If $P$ is an $M$-path of $(M, M') \in A_r$, then $L = M \oplus P$ and $L' = M' \oplus P$ are matchings, since the ends of $P$ meet no other edge of $M$ or $M'$. Also $|L| = |L'| = k$, and $P$ is an $L'$-path, so $(L, L') \in B_r$. Call $(L, L')$ *reachable* from $(M, M')$. Each pair in $A_r$ reaches exactly $r + 1$ pairs, one for each $M$-path. Conversely, $(M, M')$ is found from $(L, L')$ and the $L'$-path $P$ as $(L \oplus P, L' \oplus P)$, so each pair in $B_r$ is reachable from exactly $r$ pairs in $A_r$, one for each of its $L'$-paths. Counting the reachable pairs in two ways gives $(r + 1) |A_r| = r |B_r|$, so $|A_r| \le |B_r|$. Summing over $r \ge 1$ gives $|A| \le |B|$, which is the inequality.

If $m_n \ge 1$, then $m_k \ge 1$ for $k \le n$, since we can delete edges of a perfect matching. So the inequality gives $m_{k-1}/m_k \le m_k / m_{k+1}$ for $1 \le k \le n - 1$. So each ratio $m_{k-1}/m_k$ is at most the last one, $m_{n-1}/m_n = q$, and $m_k \le q^{n-k} m_n$ follows by induction downwards from $k = n$.
:::

This is [@jerrumsinclair1989, Theorem 5.1], and the proof above is theirs. The program `TestLogConcave` checks the inequality for several small graphs.

## The theorem

Now we route each state $x \in \Omega$ to each perfect matching $y$. We use the canonical paths of @sec:canp-monomer-dimer with one change in the order: the path components of $x \oplus y$ come first, and then the cycles, each group in the order of the smallest vertices. If $x$ is perfect, then each vertex has an edge of $x$ and an edge of $y$, so $x \oplus y$ has only cycles. If $x$ has the holes $u, v$, then $u$ and $v$ are the ends of one path of $x \oplus y$, which starts and ends with edges of $y$, and all other components are cycles. So the path is unwound first, by slides and one up move, through near-perfect matchings to a perfect one. Then each cycle is unwound by a down move, slides and an up move, through near-perfect matchings. All states stay in $\Omega$. This is why the path comes first: a down move on a near-perfect matching would leave $\Omega$.

The proof of @lem:canp-encoding works for this order without change, since the decoder finds all of $I \oplus F$ before it uses the order. We use parts 1, 2 and 4 of the lemma.

::: theorem thm:canp-broder (Mixing of the Broder chain) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from the variance bound through the perfect matchings and lem:canp-log-concave"}
Let $G$ have $2n$ vertices, $m$ edges and $m_n \ge 1$. Then the Broder chain has $\pi(\mathcal{M}_n) = 1/(1 + q)$, and its spectral gap satisfies
$$
\gamma \ge \frac{1}{8 m n (1 + q)^2} .
$$
:::

The plan of the proof is as follows. We bound the variance by a sum over the pairs $(x, y)$ with $y$ perfect only, at the cost of a factor $1/\pi(\mathcal{M}_n) = 1 + q$. We route these pairs, and we bound the load on a transition by the number of possible names $\eta$. The names are matchings with at least $n - 2$ edges, and log-concavity bounds their number by $(1 + q) |\Omega|$.

::: proof
Since $\pi$ is uniform, $\pi(\mathcal{M}_n) = m_n / (m_n + m_{n-1}) = 1/(1 + q)$. Write $p = \pi(\mathcal{M}_n)$.

Step 1. For every constant $c$, $\operatorname{Var}_\pi(f) \le \sum_x \pi(x) (f(x) - c)^2$, since the mean minimizes the right side. Take $c = f(y)$ for $y \in \mathcal{M}_n$, multiply by $\pi(y)/p$, and sum over $y \in \mathcal{M}_n$:
$$
\operatorname{Var}_\pi(f) \le \frac1p \sum_{x \in \Omega} \sum_{y \in \mathcal{M}_n} \pi(x) \pi(y) \big(f(x) - f(y)\big)^2 .
$$

Step 2. Let $B$ be the largest value over the transitions $t$ of $\frac{1}{Q(t)} \sum \pi(x) \pi(y)$, where the sum runs over the pairs $x \in \Omega$, $y \in \mathcal{M}_n$, $x \ne y$, whose path uses $t$. Let $\ell$ be the longest length of these paths. The Cauchy-Schwarz step and the change of the order of the sums in the proof of @thm:canp-canonical-paths give
$$
\sum_{x \in \Omega} \sum_{y \in \mathcal{M}_n} \pi(x) \pi(y) \big(f(x) - f(y)\big)^2 \le 2 \ell B \, \mathcal{E}(f) .
$$
So $\operatorname{Var}_\pi(f) \le (2 \ell B / p) \, \mathcal{E}(f)$, and $\gamma \ge p / (2 \ell B)$ by @prop:canp-variational.

Step 3. We bound $B$. Fix a transition $t = (M, M')$. All moves of the chain go between matchings with $n$ and $n - 1$ edges or between two matchings with $n - 1$ edges, so $|M \cup M'| = n$. A pair $(I, F)$ through $t$ has $|I| \ge n - 1$ and $|F| = n$, so part 2 of @lem:canp-encoding gives
$$
|\eta| = |I| + |F| - |M \cup M'| - \tau \ge (n - 1) + n - n - 1 = n - 2 .
$$
By part 4, different pairs through $t$ have different names. So the number of pairs through $t$ is at most $|\Omega'|$, where $\Omega' = \mathcal{M}_n \cup \mathcal{M}_{n-1} \cup \mathcal{M}_{n-2}$. By @lem:canp-log-concave, $m_{n-2} \le q \, m_{n-1}$, so
$$
|\Omega'| \le m_n + (1 + q) m_{n-1} \le (1 + q) |\Omega| .
$$
Each pair has the weight $\pi(x) \pi(y) = |\Omega|^{-2}$, and $Q(t) = \frac{1}{2m |\Omega|}$. So
$$
B \le 2 m |\Omega| \cdot \frac{(1 + q) |\Omega|}{|\Omega|^2} = 2 m (1 + q) .
$$

Step 4. The graph has $2n$ vertices, so $\ell \le 2n$ as in @sec:canp-monomer-dimer. Steps 2 and 3 give $\gamma \ge \frac{1}{1 + q} \cdot \frac{1}{2 \cdot 2n \cdot 2m (1 + q)} = \frac{1}{8 m n (1 + q)^2}$.
:::

So the Broder chain mixes in polynomial time on every class of graphs where $q$ is bounded by a polynomial in $n$. By @eq:canp-lazy-mixing with $\pi_{\min} = 1/|\Omega|$ and $|\Omega| \le 2^m$, it reaches the distance $\varepsilon$ after
$$
\big\lceil 8 m n (1 + q)^2 \big(m \ln 2 + \ln(1/\varepsilon)\big) \big\rceil
$$
steps. Jerrum and Sinclair proved a bound of this kind through the conductance [@jerrumsinclair1989, Theorem 3.6]. On small graphs the bound is weak. For $K_{3,3}$ the program finds $B = 9$ against the bound $72$, $\ell = 4$, and the exact gap $0.0904$, while the theorem promises $1/3456 \approx 2.9 \cdot 10^{-4}$.

## Counting perfect matchings

A sampler for $\Omega$ does not by itself count $\mathcal{M}_n$. We count with the chain on all matchings instead, at an activity so large that the perfect matchings carry more than half of the weight.

::: corollary cor:canp-perfect-count (Counting perfect matchings) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from thm:canp-count-matchings and lem:canp-log-concave"}
Let $G$ have $2n$ vertices, $m$ edges and $m_n \ge 1$, and let $\hat q \ge q$ be a known number. Put $\lambda^* = 2 \hat q$. Then $\pi_{\lambda^*}(\mathcal{M}_n) > \frac12$. There is a Monte Carlo algorithm that takes $G$, $\hat q$, $\varepsilon \in (0, 1]$ and $\delta \in (0, 1)$, and outputs a number within the factor $1 \pm \varepsilon$ of $m_n$ with probability at least $1 - \delta$. Its running time is bounded by a polynomial in $n$, $m$, $\hat q$, $1/\varepsilon$ and $\max\{1, \ln(1/\delta)\}$.
:::

::: proof
By @lem:canp-log-concave, $m_{n-j} \le q^j m_n \le \hat q^j m_n$. So
$$
Z(\lambda^*) = \sum_{j = 0}^{n} m_{n-j} \lambda^{*\,n-j} \le m_n \lambda^{*\,n} \sum_{j = 0}^{n} \Big(\frac{\hat q}{\lambda^*}\Big)^j = m_n \lambda^{*\,n} \sum_{j = 0}^{n} 2^{-j} < 2 \, m_n \lambda^{*\,n} ,
$$
and $p := \pi_{\lambda^*}(\mathcal{M}_n) = m_n \lambda^{*\,n} / Z(\lambda^*) > \frac12$. Also $m_n = Z(\lambda^*) \, p / \lambda^{*\,n}$, so it is enough to estimate $Z(\lambda^*)$ and $p$, each within the factor $1 \pm \varepsilon/3$, with a failure probability of at most $\delta/2$ each. Then the product lies within $(1 \pm \varepsilon/3)^2$, and $(1 + \varepsilon/3)^2 \le 1 + \varepsilon$ and $(1 - \varepsilon/3)^2 \ge 1 - \varepsilon$ for $\varepsilon \le 1$.

For $Z(\lambda^*)$, note $\lambda^* \ge 2n \ge 1/m$ by @eq:canp-q-at-least-n, and use @thm:canp-count-matchings with $\varepsilon/3$ and $\delta/2$.

For $p$, draw $s' = \lceil 200/\varepsilon^2 \rceil$ matchings, each by a new run of the Jerrum-Sinclair chain with the activity $\lambda^*$, long enough for the distance $\varepsilon/16$ by @thm:canp-monomer-dimer. Let $\hat p$ be the share of perfect matchings among them. The law of a sample gives $\mathcal{M}_n$ a probability $p'$ with $|p' - p| \le \varepsilon/16$, so $|p'/p - 1| \le \varepsilon/8$ and $p' \ge \frac12 - \frac1{16} = \frac{7}{16}$. By Chebyshev's inequality,
$$
\mathbb{P}\Big(|\hat p - p'| > \frac{\varepsilon}{6} p'\Big) \le \frac{36 \, (1 - p')}{s' \varepsilon^2 p'} \le \frac{36 \cdot 9}{7 \cdot 200} < \frac14 .
$$
Outside this event, $\hat p / p$ lies between $(1 - \varepsilon/8)(1 - \varepsilon/6) \ge 1 - \varepsilon/3$ and $(1 + \varepsilon/8)(1 + \varepsilon/6) \le 1 + \varepsilon/3$, the last since $\frac18 + \frac16 + \frac{1}{48} = \frac{5}{16} < \frac13$. The median of $2k + 1 \ge 8 \ln(2/\delta)$ independent copies of $\hat p$ fails with probability at most $\delta/2$ by @prop:bins-median-trick.

All the runs use the activities of @prop:canp-activity-steps up to $\lambda^* = 2 \hat q$, on a graph with $2n$ vertices. So $\bar\lambda \le 2 \hat q$, and $|\ln \lambda_i| \le \max\{\ln m, \ln(2 \hat q)\}$. By @thm:canp-monomer-dimer each run takes a polynomial number of steps in $n$, $m$, $\hat q$ and $\ln(1/\varepsilon)$. The numbers of runs are polynomial in $n$, $\ln(m \hat q)$, $1/\varepsilon$ and $\max\{1, \ln(1/\delta)\}$.
:::

For a bipartite graph $G_A$ with the biadjacency matrix $A$, the count $m_n$ is the permanent $\operatorname{per} A$. So the corollary is a fully polynomial randomized approximation scheme for the permanent on every class of $0/1$ matrices where $q$ has a known polynomial bound. The next section gives such a class.

::: check chk:canp-broder

1. In the Broder chain on $K_{3,3}$, how many moves leave a perfect matching, and how many leave a near-perfect one with the holes $u, v$?
2. Why can the canonical path from a near-perfect matching to a perfect one not start with a cycle?
:::
