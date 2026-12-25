---
title: Do increasing events help each other?
---

Start with the smallest case. In $G(3, p)$ the three pairs $12$, $13$ and $23$ are edges independently, each with probability $p$. Let $C$ be the event that the graph is connected, and $E$ the event that $12$ is an edge. The graph is connected when it has at least two edges, so
$$ \mathbb{P}_p(C) = 3p^2(1 - p) + p^3 = 3p^2 - 2p^3 . $$
The event $C \cap E$ asks for the edge $12$ and at least one of the other two, so $\mathbb{P}_p(C \cap E) = p\big(1 - (1 - p)^2\big) = 2p^2 - p^3$. Then
$$ \mathbb{P}_p(C \cap E) - \mathbb{P}_p(C) \, \mathbb{P}_p(E) = 2p^2 - p^3 - 3p^3 + 2p^4 = 2p^2(1 - p)^2 \ge 0 . $$ {#eq:corr-g3}
So the two events are positively correlated for every $p$. Both events stay true when edges are added. This section names such events.

## The subsets of a finite set

Let $n \ge 0$ and $[n] = \{1, \dots, n\}$, with $[0] = \emptyset$. The power set $\mathcal{P}([n])$ (@def:power-set) has $2^n$ elements, and inclusion is a partial order on it (@def:partial-order). We call a subset of $\mathcal{P}([n])$ a *family*.

A *measure* on $\mathcal{P}([n])$ in this chapter is a function $\mu \colon \mathcal{P}([n]) \to [0, \infty)$, and a probability measure is one with total mass $1$. For a family $\mathcal{A}$ and a function $f$ we write
$$ \mu(\mathcal{A}) = \sum_{S \in \mathcal{A}} \mu(S) , \qquad \mathbb{E}[f] = \sum_{S \subseteq [n]} \mu(S) \, f(S) , $$
where the measure $\mu$ is fixed by the context. So a probability measure is the law of a random subset $R$ of $[n]$, and $\mu(\mathcal{A}) = \mathbb{P}(R \in \mathcal{A})$.

The main example is the law of a random subset whose points are chosen independently. Let $p = (p_1, \dots, p_n)$ with each $p_i$ in $[0, 1]$, and put each $i$ in $R$ with probability $p_i$, independently. Then $R = S$ with the probability
$$ \mu_p(S) = \prod_{i \in S} p_i \prod_{i \notin S} (1 - p_i) . $$ {#eq:corr-product}
This is the [[product-measure|product measure]] of N6 (@def:fub-product-measure) on $\{0, 1\}^n$ for the laws of Bernoulli with parameters $p_i$, read on sets. When each $p_i = 1/2$ it is the *uniform measure* $\mu(S) = 2^{-n}$, and then $\mu(\mathcal{A}) = |\mathcal{A}|/2^n$. When all $p_i$ are equal to one number $p$ we write $\mu_p$ again.

The random graph $G(n, p)$ (@def:gnp-model) is this space. Its ground set is the set of the $N = \binom{n}{2}$ pairs of vertices, and a graph is the set of its edges. So $G(n, p)$ is $\mu_p$ on the subsets of a set of size $N$, and a graph property is a family.

## Up-sets and down-sets

::: definition def:corr-up-set (Up-set and down-set)
Let $n \ge 0$, and let $\mathcal{A}$ be a family of subsets of $[n]$. Then $\mathcal{A}$ is an **up-set** when $S \in \mathcal{A}$ and $S \subseteq T \subseteq [n]$ imply $T \in \mathcal{A}$. It is a **down-set** when $S \in \mathcal{A}$ and $T \subseteq S$ imply $T \in \mathcal{A}$. A function $f \colon \mathcal{P}([n]) \to \mathbb{R}$ is *increasing* when $S \subseteq T$ implies $f(S) \le f(T)$, and *decreasing* when $S \subseteq T$ implies $f(S) \ge f(T)$.
:::

::: lean def:corr-up-set
:::

In the language of probability an up-set is an *increasing event* and a down-set is a *decreasing event*. A family is an up-set exactly when its indicator $\mathbf{1}_{\mathcal{A}}$ is an increasing function. The complement $\mathcal{P}([n]) \setminus \mathcal{A}$ of an up-set is a down-set, since a set below a set outside $\mathcal{A}$ is again outside $\mathcal{A}$. Unions and intersections of up-sets are up-sets. A function $f$ is decreasing exactly when $-f$ is increasing.

::: example ex:corr-upsets (Up-sets of the cube)
@fig:corr-opening draws $\mathcal{P}([3])$ as a cube. The family $\mathcal{U}$ of the sets that contain $1$ or contain both $2$ and $3$ is an up-set. It is the smallest up-set that holds $\{1\}$ and $\{2, 3\}$, the *up-set generated* by these two sets. The family $\mathcal{D}$ of the sets with at most one element is a down-set. The empty family and the whole family $\mathcal{P}([n])$ are both up-sets and down-sets. For each $i$ the family $\{S : i \in S\}$ is an up-set, and for each $k$ the family $\{S : |S| \ge k\}$ is an up-set.
:::

For $n \ge 2$ the family $\{S : |S| = 1\}$ is neither an up-set nor a down-set, since it holds $\{1\}$ but not $\emptyset$ or $\{1, 2\}$.

For graphs, an up-set of edge sets is an increasing [[monotone-graph-property|monotone graph property]] of Chapter 4 (@def:gnp-monotone), without the invariance under relabeling. To be connected, to hold a triangle and to have a perfect matching are increasing properties. To have no triangle, to be planar and to have chromatic number at most $3$ are decreasing ones. For $n \ge 4$, to hold exactly one triangle is neither.

In @fig:corr-opening the up-set and the down-set are negatively correlated: $\mu(\mathcal{U} \cap \mathcal{D}) = 1/8$ is less than $\mu(\mathcal{U}) \, \mu(\mathcal{D}) = 5/16$.

## Connectivity and triangles

Two events $\mathcal{A}$ and $\mathcal{B}$ are *positively correlated* when $\mu(\mathcal{A} \cap \mathcal{B}) \ge \mu(\mathcal{A}) \, \mu(\mathcal{B})$, and *negatively correlated* when the reverse inequality holds. For functions the gap $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g]$ is the [[covariance|covariance]] of $f$ and $g$ (@def:covariance). When $0 < \mu(\mathcal{B})$, positive correlation says $\mu(\mathcal{A} \cap \mathcal{B})/\mu(\mathcal{B}) \ge \mu(\mathcal{A})$: knowing $\mathcal{B}$ makes $\mathcal{A}$ at least as likely.

::: example ex:corr-g6 (Connectivity and a triangle in G(6, p))
Let $C$ be the event that $G(6, p)$ is connected and $T$ the event that it holds a triangle. A program runs through the $2^{15} = 32768$ graphs on $6$ labeled vertices and, for each number $m$ of edges, counts the graphs in $C$, in $T$ and in both. With these counts each probability is a polynomial in $p$, as in @eq:gnp-polynomial. At $p = 1/2$, $\mathbb{P}_{1/2}(C) = 1669/2048 \approx 0.815$, $\mathbb{P}_{1/2}(T) = 26979/32768 \approx 0.823$ and $\mathbb{P}_{1/2}(C \cap T) = 23133/32768 \approx 0.706$. The product $\mathbb{P}_{1/2}(C) \, \mathbb{P}_{1/2}(T)$ is about $0.671$, so the gap is about $0.035$. Given $C$, the graph holds a triangle with probability $23133/26704 \approx 0.866$. @fig:corr-graph-events draws the curves for all $p$.
:::

::: figure fig:corr-graph-events {fig=d4-corr-graph-events width=1}
The probabilities that $G(6, p)$ is connected ($C$) and that it holds a triangle ($T$), the thin curves, with the probability of both, the solid curve, and the product $\mathbb{P}_p(C) \, \mathbb{P}_p(T)$, the dashed curve. The curves come from exact counts over all $32768$ graphs. The solid curve lies above the dashed one for all $p$; the gap is largest, about $0.07$, near $p = 0.36$.
:::

The figure suggests a general fact: in $G(n, p)$ two increasing properties are positively correlated. @sec:corr-harris proves it for every product measure.

Not every natural measure behaves in this way. Let $N = \binom{n}{2}$ and $1 \le m < N$. In the uniform random graph $G(n, m)$ (@def:gnp-model), two pairs $e \ne f$ are both edges with probability $\binom{N - 2}{m - 2}/\binom{N}{m} = m(m - 1)/(N(N - 1))$. This is less than $(m/N)^2$, since $(m - 1) N < m (N - 1)$. So the increasing events "$e$ is an edge" and "$f$ is an edge" are negatively correlated, and positive correlation needs a hypothesis on the measure. For product measures this is @sec:corr-harris, and @sec:corr-fkg finds a weaker one.

::: check chk:corr-opening
1. Is the family of the subsets of $[4]$ that hold at least two of the points $1, 2, 3$ an up-set? Is the family of the sets that miss $4$ a down-set?
2. Show that the intersection of an up-set and a down-set need not be either.
3. In $G(3, p)$ let $A$ be the event that the graph has at least one edge and $B$ the event that it has no edge $13$. Are $A$ and $B$ positively or negatively correlated?
:::
