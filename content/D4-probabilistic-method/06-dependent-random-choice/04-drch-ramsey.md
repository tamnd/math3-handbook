---
title: Ramsey numbers of sparse bipartite graphs
---

D1 Chapter 14 defined the [[ramsey-number|Ramsey number]] $R(s, t)$ for complete graphs (@def:ramsey-number). The same question makes sense for each graph $H$. How large must $N$ be so that each [[edge-coloring|2-coloring]] of the edges of the [[complete-graph|complete graph]] $K_N$ has a copy of $H$ in one color?

::: definition def:drch-graph-ramsey (Ramsey number of a graph)
Let $H$ be a graph. The **Ramsey number of a graph** $H$, written $r(H)$, is the least positive integer $N$ such that every coloring of the edges of $K_N$ in red and blue has a [[monochromatic|monochromatic]] copy of $H$. A monochromatic copy is a [[subgraph|subgraph]] of $K_N$, isomorphic to $H$, whose edges all have the same color.
:::

::: lean def:drch-graph-ramsey
:::

Let $H$ have $k$ vertices. Then $H$ is a subgraph of $K_k$, so $r(H) \le R(k, k)$, and $r(H)$ exists by @thm:ramsey-finite. Also $r(H) \ge k$, since $K_{k-1}$ has too few vertices. For the complete graph, $r(K_k) = R(k, k)$, and $R(k, k) > 2^{k/2}$ by @thm:erdos-lower-bound. So $r(H)$ can be exponential in the number of vertices of $H$.

For sparse graphs the situation is different. Burr and Erdős [@burrerdos1975] conjectured that $r(H) \le c(\Delta) \, n$ for every graph $H$ with $n$ vertices and maximum degree $\Delta$, where $c(\Delta)$ depends only on $\Delta$. Chvátal, Rödl, Szemerédi and Trotter proved it, and some bipartite graphs need $c(\Delta) \ge 2^{c \Delta}$ for a constant $c > 0$ [@foxsudakov2011, Section 6]. For bipartite graphs, dependent random choice gives a bound of the form $2^{c \Delta} n$.

::: theorem thm:drch-ramsey-bipartite (Bipartite graphs with bounded degree) {lean="none: rests on dependent random choice for colorings and an embedding; the proof is long"}
Let $H$ be a bipartite graph with $n$ vertices and maximum degree $\Delta \ge 1$. Then
$$ r(H) \le \Delta \, 2^{\Delta + 3} \, n \le 2^{2 \Delta + 3} \, n . $$
:::

The proof is due to Fox and Sudakov [@foxsudakov2009], as in [@foxsudakov2011, Theorem 6.1 and Corollary 6.2]. It proves a statement on dense graphs, and the color with more edges gives the theorem.

::: proof
Write $d = \Delta$. Since $H$ has an edge, $n \ge 2$. We prove the following claim. Let $0 < \varepsilon \le 1$, and let $G$ be a graph with $N \ge 8d \, \varepsilon^{-d} n$ vertices and at least $\varepsilon \binom{N}{2}$ edges. Then $G$ contains $H$.

In a coloring of $K_N$ with $N \ge d \, 2^{d+3} n$, one color has at least $\frac{1}{2} \binom{N}{2}$ edges. The claim with $\varepsilon = 1/2$ needs $N \ge 8d \, 2^d n = d \, 2^{d+3} n$, so this color contains $H$. Also $d \le 2^d$, which gives the second bound.

*Step 1: a set with few bad sets.* Let $\varepsilon_1 = (1 - 1/N) \, \varepsilon$. The average degree of $G$ is at least $\varepsilon (N - 1) = \varepsilon_1 N$. Since $N \ge 16 d$, we have $(1 - 1/N)^d \ge 1 - d/N > 1/2$, so $\varepsilon_1^d N > \varepsilon^d N / 2 \ge 4dn$.

Choose $d$ vertices of $G$ uniformly at random, independently and with repetition, and let $A$ be their common neighborhood. As in the proof of @thm:drch-lemma, $\mathbb{E} \lvert A \rvert \ge \varepsilon_1^d N$. Call a set $S$ of $d$ vertices *bad* if $\lvert N(S) \rvert < n$, and let $Z$ be the number of bad sets inside $A$. By @eq:drch-subset,
$$ \mathbb{E}[Z] \le \binom{N}{d} \left( \frac{n}{N} \right)^d \le \frac{n^d}{d!} . $$
Let $\mu = (\mathbb{E} \lvert A \rvert)^d$. Suppose first that $\mathbb{E}[Z] > 0$. The function $z \mapsto \max(z, 0)^d$ is convex, so Jensen's inequality gives $\mathbb{E} \lvert A \rvert^d \ge \mu$. So
$$ \mathbb{E} \left[ \lvert A \rvert^d - \frac{\mu \, Z}{2 \, \mathbb{E}[Z]} - \frac{\mu}{2} \right] \ge \mu - \frac{\mu}{2} - \frac{\mu}{2} = 0 . $$
Fix a choice with a value at least 0. Then $\lvert A \rvert^d \ge \mu / 2$, and $Z \le 2 \lvert A \rvert^d \, \mathbb{E}[Z] / \mu$. If $\mathbb{E}[Z] = 0$, then $Z = 0$ always, and we fix a choice with $\lvert A \rvert \ge \mathbb{E} \lvert A \rvert$.

In both cases $\lvert A \rvert \ge 2^{-1/d} \, \mathbb{E} \lvert A \rvert \ge \varepsilon_1^d N / 2 > 2dn$. Also, with $\mu \ge (\varepsilon_1^d N)^d$ and $n / (\varepsilon_1^d N) < 1/(4d)$,
$$ Z \le \frac{2 \lvert A \rvert^d n^d}{d! \, (\varepsilon_1^d N)^d} < \frac{2 \lvert A \rvert^d}{d! \, (4d)^d} . $$
Let $u = \lvert A \rvert$. Since $u > 2(d - 1)$, each factor $u - i$ with $1 \le i \le d - 1$ is larger than $u/2$. So $u^d \le 2^{d-1} d! \binom{u}{d}$, and $Z < (2d)^{-d} \binom{u}{d}$.

So $G$ has a set $U = A$ of $u > 2dn \ge 4d$ vertices in which fewer than $(2d)^{-d} \binom{u}{d}$ sets of $d$ vertices are bad.

*Step 2: good sets.* For $S \subseteq U$ with $\lvert S \rvert = j \le d$, let $\beta(S)$ be the number of bad $d$-sets in $U$ that contain $S$. Call $S$ *good* if
$$ \beta(S) < (2d)^{j - d} \binom{u}{d - j} . $$
The empty set is good, by Step 1. A good set with $d$ vertices has $\beta(S) < 1$, so it is not bad, and it has at least $n$ common neighbors.

Let $S$ be good with $j < d$, and let $k = d - j$. The number of $d$-sets in $U$ that contain $S$ is $\binom{u - j}{k}$. Since $u > 3d - 1$, each factor in
$$ \frac{\binom{u - j}{k}}{\binom{u}{k}} = \prod_{i = 0}^{k - 1} \left( 1 - \frac{j}{u - i} \right) $$
is larger than $1/2$. So $\binom{u-j}{k} > 2^{-k} \binom{u}{k} \ge (2d)^{-k} \binom{u}{k} > \beta(S)$. Some $d$-set that contains $S$ is not bad, and $N(S)$ contains its common neighborhood. So every good set has at least $n$ common neighbors.

Again let $S$ be good with $j < d$ and $k = d - j$. Let $B_S$ be the set of $v \in U \setminus S$ for which $S \cup \{v\}$ is not good. Each bad $d$-set that contains $S$ has $k$ vertices outside $S$, so $\sum_{v \in U \setminus S} \beta(S \cup \{v\}) = k \, \beta(S)$. Each $v \in B_S$ adds at least $(2d)^{1 - k} \binom{u}{k - 1}$ to the sum. With $\binom{u}{k} / \binom{u}{k-1} = (u - k + 1)/k$,
$$ \lvert B_S \rvert < \frac{k \, (2d)^{-k} \binom{u}{k}}{(2d)^{1 - k} \binom{u}{k - 1}} = \frac{u - k + 1}{2d} \le \frac{u}{2d} . $$

*Step 3: the embedding.* Let $V_1$ and $V_2$ be the parts of $H$, and list $V_1$ as $w_1, \dots, w_p$. We map $w_1, \dots, w_p$ into $U$ one at a time by an injective map $f$. We keep this rule: for each $w \in V_2$, the image $f(N(w) \cap \{w_1, \dots, w_i\})$ of its neighbors embedded so far is good. At the start each image is $\emptyset$, which is good.

At step $i$, let $w \in V_2$ be a neighbor of $w_i$. Its set $S_w = f(N(w) \cap \{w_1, \dots, w_{i-1}\})$ is good, and it has fewer than $d$ vertices, since $w_i$ is a neighbor of $w$ outside the list. We choose $f(w_i)$ in $U$ outside the $i - 1$ used vertices and outside $B_{S_w}$ for each such $w$. Since $w_i$ has at most $d$ neighbors, fewer than $u/2 + i$ vertices are excluded. Also $u/2 > dn \ge n > i$, so fewer than $u$ vertices are excluded, and a choice exists. Then each new image $S_w \cup \{f(w_i)\}$ is good, and the other images do not change.

After step $p$, the set $f(N(w))$ is good for each $w \in V_2$, so it has at least $n$ common neighbors. If $w$ has no neighbors, then $f(N(w)) = \emptyset$, and $N(\emptyset) = V(G)$. Take the vertices of $V_2$ one at a time, and map each $w$ to an unused vertex of $N(f(N(w)))$. Fewer than $n$ vertices are used at each time, so this is possible. Each edge of $H$ joins $V_1$ to $V_2$, and it goes to an edge of $G$. So $G$ contains $H$.
:::

Step 1 picks the same random set $A$ as @thm:drch-lemma, but the bad sets can outnumber the vertices of $U$, so they cannot all be removed. Step 3 steers the embedding around them.

@fig:drch-ramsey shows the statement for the cube $Q_3$, which is bipartite with 8 vertices and maximum degree 3.

::: figure fig:drch-ramsey {fig=d4-drch-ramsey width=1}
(a) A random coloring of the 45 edges of $K_{10}$ (seed 1), with 23 edges solid and 22 edges dashed. (b) A monochromatic $Q_3$ in the dashed color, on 8 of the 10 vertices, found by a search. One coloring does not prove $r(Q_3) \le 10$, and the theorem guarantees a monochromatic $Q_3$ only for $N \ge 1536$.
:::

## Ramsey numbers of cubes

The [[hypercube-graph|hypercube]] $Q_d$ has the $2^d$ binary words of length $d$ as vertices. Two words are adjacent when they differ in exactly one place (@def:graph-hypercube). Each vertex has degree $d$. The words with an even number of ones form one part and the others form the second part, so $Q_d$ is bipartite. @fig:drch-cube shows $Q_3$ and $Q_4$.

::: figure fig:drch-cube {fig=d4-drch-cube width=1}
The cubes $Q_3$ and $Q_4$, with the words of even weight in the accent color and the words of odd weight in ink. (a) $Q_3$ has 8 vertices in parts of 4, and 12 edges. (b) $Q_4$ has 16 vertices in parts of 8, and 32 edges.
:::

::: corollary cor:drch-cube (Ramsey numbers of cubes) {lean="none: rests on thm:drch-ramsey-bipartite"}
For each $d \ge 1$,
$$ r(Q_d) \le d \, 2^{2d + 3} . $$
:::

::: proof
The cube $Q_d$ is bipartite with $n = 2^d$ vertices and maximum degree $d$. By @thm:drch-ramsey-bipartite, $r(Q_d) \le d \, 2^{d+3} \, 2^d = d \, 2^{2d + 3}$.
:::

For $Q_3$ the bound is $3 \cdot 2^9 = 1536$, and for $Q_4$ it is $4 \cdot 2^{11} = 8192$. The basic lemma gives $r(Q_d) \le 2^{3d}$ with $t = 3d/2$ random vertices [@foxsudakov2011, Theorem 3.4], and this is @exr:drch-cube-basic.

The number of vertices of $Q_d$ is $2^d$, so $r(Q_d) \ge 2^d$. Burr and Erdős conjectured that $r(Q_d) \le c \, 2^d$ for a constant $c$. A preprint of OpenAI, dated September 23, 2026, claims a proof [@openai2026z]. It is not refereed at the time of writing, and this chapter does not use it. The corollary gives $r(Q_d) \le 2^{2d + 3 + \log_2 d}$, so the exponent is about twice the conjectured one.

::: check chk:drch-ramsey
1. Why does $r(H) \ge \lvert V(H) \rvert$ hold for every graph $H$?
2. In Step 3 of the proof, why does each set $S_w$ have fewer than $d$ vertices when $w_i$ is a neighbor of $w$?
3. For which $d$ is the bound $2^{3d}$ better than $d \, 2^{2d+3}$, and which is better for $Q_{10}$?
:::
