---
title: Types, flags and densities
---

## Graphs with marked vertices

We fix a class $\mathcal{G}$ of graphs for the whole chapter. It may be the class of all graphs, or the class of all graphs that are $H$-free for some $H$. We need three properties. Each graph isomorphic to a member is a member. Each induced subgraph of a member is a member. For each $n \ge 0$ there is a member with $n$ vertices. For $H$-free graphs all three hold if $H$ has at least one edge, since the graphs without edges are members.

In @sec:flga-opening we marked one vertex. In general we mark $k$ vertices, and we give them the numbers $1, \dots, k$.

::: definition def:flga-type (Type)
A *type* of size $k \ge 0$ is a graph $\sigma \in \mathcal{G}$ with the vertex set $[k]$. The only type of size 0 is the empty type, written $\emptyset$.
:::

Isomorphic types with different numbers count as different. The type with the vertices 1, 2, 3 and the edge $12$ is not the type with the edge $13$. The only type of size 1 is written $1$.

::: definition def:flga-flag (Flag)
Let $\sigma$ be a type of size $k$. A **flag of a type** $\sigma$, or *$\sigma$-flag*, is a pair $F = (M, \theta)$ of a graph $M \in \mathcal{G}$ and an injective map $\theta \colon [k] \to V(M)$. The condition is that $i$ and $j$ are adjacent in $\sigma$ exactly when $\theta(i)$ and $\theta(j)$ are adjacent in $M$. The vertices $\theta(1), \dots, \theta(k)$ are the *roots*. The *size* of $F$ is the number of all vertices of $M$, with the roots.

An isomorphism of the $\sigma$-flags $(M, \theta)$ and $(M', \theta')$ is a bijection $\alpha \colon V(M) \to V(M')$ that keeps edges and missing edges and has $\alpha(\theta(i)) = \theta'(i)$ for each $i \in [k]$.
:::

So an isomorphism sends the root $i$ to the root $i$. It may move the other vertices in any way that keeps the graph. For each $\ell \ge k$ let $\mathcal{F}^\sigma_\ell$ be the set of the $\sigma$-flags of size $\ell$, where isomorphic flags count as one. For $\sigma = \emptyset$ a flag is a graph, and $\mathcal{F}^\emptyset_\ell$ is the list of the graphs in $\mathcal{G}$ on $\ell$ vertices up to isomorphism.

The smallest $\sigma$-flag is $\sigma$ itself, with the identity as $\theta$. It is the only flag of size $k$, and we write it as $1_\sigma$. @fig:flga-flags shows the flags of size 3 for a type of size 2.

::: figure fig:flga-flags {fig=d7-flga-flags width=1}
The type with two adjacent vertices, on the left, and its four flags of size 3 in the class of all graphs. The roots are drawn as squares with their numbers, and the third vertex as a circle. The two flags in the middle are different, because an isomorphism must send the root 1 to the root 1.
:::

::: example ex:flga-one-root (Flags with one root)
Let $\mathcal{G}$ be the class of all graphs, and $\sigma = 1$. There are two flags of size 2: the flag $e$, in which the root and the other vertex are adjacent, and the flag $\bar e$, in which they are not. There are six flags of size 3, and we use these names in the whole chapter. Let $r$ be the root and $x, y$ the other vertices.

| Flag | Edges | Number of edges |
|---|---|---|
| $\alpha_0$ | none | 0 |
| $\alpha_1$ | $rx$ | 1 |
| $\alpha_2$ | $xy$ | 1 |
| $\alpha_3$ | $rx$, $ry$ | 2 |
| $\alpha_4$ | $rx$, $xy$ | 2 |
| $\alpha_5$ | $rx$, $ry$, $xy$ | 3 |

In the class of triangle-free graphs $\alpha_5$ is missing, and five flags are left.
:::

## Densities

::: definition def:flga-density (Density of a flag)
Let $\sigma$ be a type of size $k$, let $F$ be a $\sigma$-flag of size $\ell$, and let $(G, \theta)$ be a $\sigma$-flag of size $n \ge \ell$. Choose a set $S$ of $\ell - k$ vertices of $G$ that are not roots, with equal probability for all such sets. The **flag density** $p(F; (G, \theta))$ is the probability that $S$ and the roots span a flag isomorphic to $F$.
:::

More precisely, the flag is $(G[S \cup \theta([k])], \theta)$. We write $p(F; G)$ if the roots of $G$ are clear. For $\sigma = \emptyset$ it is the probability that $\ell$ random vertices of $G$ span an induced copy of $F$. The numbers $d_0, \dots, d_3$ of @sec:flga-opening are of this type. For $\sigma = 1$ and the root $v$ we have $p(e; (G, v)) = \frac{d(v)}{n-1} = x_v$. In all cases $p(1_\sigma; G) = 1$.

For two $\sigma$-flags $F_1, F_2$ of sizes $\ell_1, \ell_2$ and $n \ge \ell_1 + \ell_2 - k$ we choose a pair $(S_1, S_2)$ of *disjoint* sets of nonroots with $\ell_1 - k$ and $\ell_2 - k$ elements, all pairs with equal probability. Let $p(F_1, F_2; G)$ be the probability that $S_1$ and the roots span a copy of $F_1$, and at the same time $S_2$ and the roots span a copy of $F_2$. The edges between $S_1$ and $S_2$ are free.

::: lemma lem:flga-chain (Chain rule)
Let $\sigma$ be a type of size $k$.

1. Let $F$ be a $\sigma$-flag of size $\ell$, let $\ell \le m \le n$, and let $G$ be a $\sigma$-flag of size $n$. Then
$$ p(F; G) = \sum_{M \in \mathcal{F}^\sigma_m} p(F; M) \, p(M; G) . $$ {#eq:flga-chain}
2. Let $F_1, F_2$ be $\sigma$-flags of sizes $\ell_1, \ell_2$, let $\ell_1 + \ell_2 - k \le m \le n$, and let $G$ be a $\sigma$-flag of size $n$. Then
$$ p(F_1, F_2; G) = \sum_{M \in \mathcal{F}^\sigma_m} p(F_1, F_2; M) \, p(M; G) . $$ {#eq:flga-chain-pairs}
:::

::: proof
Choose a random set $T$ of $m - k$ nonroots of $G$, and then a random set $S \subseteq T$ of $\ell - k$ elements. No nonroot of $G$ plays a special role in this choice, so all sets $S$ of this size have the same probability. So $p(F; G)$ is the probability that $S$ and the roots span $F$. The set $T$ and the roots span exactly one flag $M \in \mathcal{F}^\sigma_m$, up to isomorphism, and here we use that $\mathcal{G}$ contains the induced subgraphs of $G$. The flag is $M$ with the probability $p(M; G)$. Under this condition $S$ gives $F$ with the probability $p(F; M)$. The sum over $M$ is @eq:flga-chain.

For the second part choose $T$ first, and then a random pair of disjoint sets in $T$. Since $m - k \ge (\ell_1 - k) + (\ell_2 - k)$, there is room for both. Again all pairs of disjoint sets in $G$ have the same probability, and the same sum gives @eq:flga-chain-pairs.
:::

@fig:flga-chain shows the two steps. The formula @eq:flga-edge-density was the chain rule for one edge, with $\ell = 2$, $m = 3$ and no roots.

::: figure fig:flga-chain {fig=d7-flga-chain width=0.8}
The chain rule with one root. The root $r$ is the square. The large circle is the flag $G$. The middle circle around the root contains the random set $T$, and the root with $T$ spans a flag $M$ of size 5. The two filled vertices in $T$ are the random set $S$, and the root with $S$ spans the flag $F$ of size 3. The choice of $T$ and then $S$ gives each set of two nonroots with the same probability.
:::

## The product of two densities

In @sec:flga-opening the number $x_v^2$ was almost the density of two different neighbors. The same holds in general. Two random sets of a fixed size in a large graph are disjoint, except with a probability of order $\frac1n$.

::: lemma lem:flga-product (Product of densities)
Let $F_1, F_2$ be $\sigma$-flags of sizes $\ell_1, \ell_2$, where $\sigma$ has size $k$. Let $G$ be a $\sigma$-flag of size $n$ with $n > k$ and $n \ge \ell_1 + \ell_2 - k$. Then
$$ \bigl\lvert p(F_1; G) \, p(F_2; G) - p(F_1, F_2; G) \bigr\rvert \le \frac{(\ell_1 - k)(\ell_2 - k)}{n - k} . $$
:::

::: proof
Choose $S_1$ and $S_2$ independently, each as in @def:flga-density. Let $A$ be the event that $S_1$ gives $F_1$ and $S_2$ gives $F_2$. By independence $\mathbb{P}(A) = p(F_1; G)\, p(F_2; G)$. Let $D$ be the event that $S_1 \cap S_2 = \emptyset$. It has positive probability, since $n \ge \ell_1 + \ell_2 - k$. Under the condition $D$ all pairs of disjoint sets are equally likely, so $\mathbb{P}(A \mid D) = p(F_1, F_2; G)$.

Write $\mathbb{P}(A) = \mathbb{P}(A \cap D) + \mathbb{P}(A \cap \overline{D})$, where $\overline D$ is the opposite event. Then
$$ \mathbb{P}(A) - \mathbb{P}(A \mid D) = \mathbb{P}(A \cap \overline{D}) - \mathbb{P}(\overline{D}) \, \mathbb{P}(A \mid D) . $$
Both numbers on the right lie between 0 and $\mathbb{P}(\overline{D})$, so the left side has absolute value at most $\mathbb{P}(\overline D)$. Each of the $n - k$ nonroots is in $S_1$ with probability $\frac{\ell_1 - k}{n - k}$ and in $S_2$ with probability $\frac{\ell_2 - k}{n - k}$, and these events are independent. So the mean number of common elements is $(n - k) \cdot \frac{(\ell_1 - k)(\ell_2 - k)}{(n-k)^2}$. The probability of at least one common element is not larger than this mean.
:::

The constant depends only on the sizes of the flags, and not on $G$. For $F_1 = F_2 = e$ the lemma gives the error $\frac{1}{n-1}$, and @eq:flga-small-error gave the better value $\frac{1}{4(n-2)}$ for $n \ge 3$. We need only the order.

::: example ex:flga-products (Products of the two smallest flags)
Take $\sigma = 1$, $F_1, F_2 \in \{e, \bar e\}$ and $m = 3$ in the class of all graphs. We compute $p(F_1, F_2; M)$ for the six flags $M$ of @ex:flga-one-root. The two nonroots of $M$ are $S_1$ and $S_2$, in one of two orders.

| | $\alpha_0$ | $\alpha_1$ | $\alpha_2$ | $\alpha_3$ | $\alpha_4$ | $\alpha_5$ |
|---|---|---|---|---|---|---|
| $p(e, e; M)$ | 0 | 0 | 0 | 1 | 0 | 1 |
| $p(e, \bar e; M)$ | 0 | $\frac12$ | 0 | 0 | $\frac12$ | 0 |
| $p(\bar e, \bar e; M)$ | 1 | 0 | 1 | 0 | 0 | 0 |

For example, in $\alpha_4$ the root is adjacent to $x$ and not to $y$. Only the order $S_1 = \{x\}$, $S_2 = \{y\}$ gives the pair $(e, \bar e)$, and it has the probability $\frac12$. The edge $xy$ does not matter for this. By @eq:flga-chain-pairs the density of two neighbors is $p(\alpha_3; G) + p(\alpha_5; G)$, and up to an error of order $\frac1n$ it is $x_v^2$.
:::

::: check chk:flga-flags
1. How many flags of size 3 has the type with two vertices that are not adjacent, in the class of all graphs?
2. What does the chain rule say for $\ell = k$, that is, for $F = 1_\sigma$?
3. Let $G$ be a $\sigma$-flag of size $k + 1$, where $\sigma$ has size $k$, and let $\ell_1 = \ell_2 = k + 1$. Why is $p(F_1, F_2; G)$ not defined?
:::
