---
title: Uses in random graphs and in families of sets
---

The question at the start of the chapter now has an answer. Let $Q$ and $R$ be increasing properties of graphs on $[n]$, and let $\mathbb{P}_p(R) > 0$. Both are up-sets of edge sets, and $G(n, p)$ is a product measure, so @thm:corr-harris gives
$$ \mathbb{P}_p(Q \mid R) = \frac{\mathbb{P}_p(Q \cap R)}{\mathbb{P}_p(R)} \ge \mathbb{P}_p(Q) . $$
Knowing that the graph is connected makes a triangle at least as likely, for every $n$ and every $p > 0$, as @ex:corr-g6 found for $n = 6$.

## Decreasing properties

To have no triangle and to be [[planar-graph|planar]] (@def:plane-graph) are decreasing properties: removing an edge keeps a planar drawing planar and creates no triangle. By @thm:corr-harris for two down-sets, the probability of no triangle and planar is at least $\mathbb{P}_p(\text{no triangle}) \, \mathbb{P}_p(\text{planar})$. With @cor:corr-harris-product for the $\binom{n}{3}$ triangle events, as in @ex:corr-no-triangle, the right side is at least $(1 - p^3)^{\binom{n}{3}} \, \mathbb{P}_p(\text{planar})$.

## Intersecting families

A family $\mathcal{A}$ of subsets of $[n]$ is *intersecting* when $S \cap T \ne \emptyset$ for all $S, T \in \mathcal{A}$, with $S = T$ allowed, so $\emptyset \notin \mathcal{A}$. The family of the sets that hold the point $1$ is intersecting, with $2^{n-1}$ sets. A family cannot hold both a set and its complement, so an intersecting family has at most $2^{n-1}$ sets. How large can a union of $k$ intersecting families be?

::: proposition prop:corr-kleitman-union (Kleitman's bound for intersecting families)
Let $n \ge 1$ and $k \ge 1$, and let $\mathcal{A}_1, \dots, \mathcal{A}_k$ be intersecting families of subsets of $[n]$. Then
$$ \Big| \bigcup_{i=1}^{k} \mathcal{A}_i \Big| \le 2^n - 2^{n-k} . $$ {#eq:corr-kleitman-union}
:::

::: proof
The plan: enlarge each family to a maximal intersecting family, show that such a family is an up-set of $2^{n-1}$ sets, and apply @cor:corr-harris-product to the complements.

Let $\mathcal{M}$ be an intersecting family that is maximal: no set can be added to it. It is not empty, since $[n]$ meets every nonempty set. It is an up-set. If $S \in \mathcal{M}$ and $S \subseteq T$, then $T$ meets every set that $S$ meets, and $T \ne \emptyset$, so $\mathcal{M} \cup \{T\}$ is intersecting and $T \in \mathcal{M}$. It holds exactly one set of each pair $\{S, [n] \setminus S\}$. It cannot hold both, since they are disjoint. If $S \notin \mathcal{M}$, then $S = \emptyset$ or $S$ misses some $A \in \mathcal{M}$. In the first case $[n] \setminus S = [n] \in \mathcal{M}$. In the second, $A \subseteq [n] \setminus S$, so $[n] \setminus S \in \mathcal{M}$ since $\mathcal{M}$ is an up-set. The $2^n$ sets form $2^{n-1}$ such pairs, since $n \ge 1$, so $|\mathcal{M}| = 2^{n-1}$.

Each $\mathcal{A}_i$ lies in a maximal intersecting family $\mathcal{M}_i$, and enlarging the families can only enlarge the union. The complements $\mathcal{M}_i^c = \mathcal{P}([n]) \setminus \mathcal{M}_i$ are down-sets with $2^{n-1}$ sets each. By @cor:corr-harris-product for the uniform measure,
$$ \frac{1}{2^n} \Big| \bigcap_{i=1}^{k} \mathcal{M}_i^c \Big| \ge \Big( \frac{1}{2} \Big)^k . $$
The union of the $\mathcal{M}_i$ is the complement of this intersection, so it has at most $2^n - 2^{n-k}$ sets.
:::

::: lean prop:corr-kleitman-union
:::

For $k \le n$ the bound is sharp: the families $\{S : i \in S\}$ for $i = 1, \dots, k$ have the union of the sets that meet $[k]$, which has $2^n - 2^{n-k}$ sets. For $k > n$ the bound is not an integer, and @exr:corr-kleitman-sharp finds the true maximum.

## When the hypotheses fail

Positive correlation needs a hypothesis on the measure. The smallest uniform random graph with two edges shows how it fails.

::: example ex:corr-counterexample (A measure that is not log-supermodular)
Let the ground set be the three edges $1, 2, 3$ of a triangle, and let $\mu$ be uniform on the three graphs with two edges: $\mu(\{1, 2\}) = \mu(\{1, 3\}) = \mu(\{2, 3\}) = 1/3$, and $\mu(S) = 0$ for the other sets. This is $G(3, 2)$ (@fig:corr-counterexample). The events $\mathcal{A} = \{S : 1 \in S\}$ and $\mathcal{B} = \{S : 2 \in S\}$ are increasing, with $\mu(\mathcal{A}) = \mu(\mathcal{B}) = 2/3$. But $\mu(\mathcal{A} \cap \mathcal{B}) = \mu(\{1, 2\}) = 1/3 < 4/9$. The measure is not log-supermodular: for $S = \{1, 2\}$ and $T = \{1, 3\}$, $\mu(S) \, \mu(T) = 1/9$ but $\mu(S \cup T) \, \mu(S \cap T) = 0$.
:::

::: figure fig:corr-counterexample {fig=d4-corr-counterexample width=1}
(a) The weights of the measure of @ex:corr-counterexample on the cube of the subsets of the three edges: $1/3$ on $12$, $13$ and $23$, and $0$ elsewhere. (b) The three graphs with two edges, each with its missing edge dashed. Two of the three graphs hold edge $1$ and two hold edge $2$, but only one holds both: $1/3 < (2/3)^2$.
:::

The test of the package computes the gap of @ex:corr-counterexample, $1/3 - 4/9 = -1/9$, and checks that the measure fails @eq:corr-lsm. Each edge has probability $2/3$, but the number of edges is fixed, and this creates the negative correlation.

::: check chk:corr-random-graphs
1. Are the events "$G(n, p)$ is connected" and "$G(n, p)$ is planar" positively or negatively correlated?
2. Show that the family of the subsets of $[4]$ with at least $3$ elements is intersecting. Is it maximal?
3. Change the measure of @ex:corr-counterexample to give the weight $1/4$ to each of $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ and $[3]$. Does the pair $S = \{1, 2\}$, $T = \{1, 3\}$ still break @eq:corr-lsm?
:::
