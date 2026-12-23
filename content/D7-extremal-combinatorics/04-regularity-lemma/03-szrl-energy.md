---
title: Energy
---

We want to divide all vertices into parts such that almost all pairs of parts are regular. First we say what "almost all" means. Then we define a number that measures the progress when a partition is refined.

## Regular partitions

Let $\mathcal{P} = \{V_1, \dots, V_k\}$ be a partition of the vertex set $V$. We look at all $k^2$ ordered pairs $(V_i, V_j)$, with $i = j$ allowed. In the matrix they are the $k^2$ blocks. The block of $(V_i, V_j)$ covers the share
$$ \frac{\lvert V_i \rvert \, \lvert V_j \rvert}{n^2} $$
of the matrix. We call this number the *weight* of the pair. The weights of all pairs have the sum 1.

::: definition def:szrl-regular-partition (Regular partition)
Let $\varepsilon > 0$. A partition $\mathcal{P} = \{V_1, \dots, V_k\}$ of the vertex set of a graph with $n$ vertices is a **regular partition** with the parameter $\varepsilon$, or *$\varepsilon$-regular*, if
$$ \sum_{(i, j) \in I} \lvert V_i \rvert \, \lvert V_j \rvert \le \varepsilon n^2 , $$
where $I$ is the set of the ordered pairs $(i, j)$ for which $(V_i, V_j)$ is not $\varepsilon$-regular.
:::

So the bad blocks may cover at most the share $\varepsilon$ of the matrix. The pairs $(V_i, V_i)$ count too: a part must usually look even inside. The partition into single vertices is $\varepsilon$-regular for each $\varepsilon > 0$, since each of its blocks is one cell.

A partition $\mathcal{Q}$ *refines* $\mathcal{P}$ if each part of $\mathcal{Q}$ is a subset of a part of $\mathcal{P}$. The *common refinement* of several partitions consists of all nonempty intersections of one part from each of them.

## The energy

::: definition def:szrl-energy (Energy of a partition)
The **energy of a partition** $\mathcal{P} = \{V_1, \dots, V_k\}$ of the vertex set of a graph with $n \ge 1$ vertices is
$$ q(\mathcal{P}) = \sum_{i=1}^k \sum_{j=1}^k \frac{\lvert V_i \rvert \, \lvert V_j \rvert}{n^2} \, d(V_i, V_j)^2 . $$
:::

The energy is the mean of the squares of the shades, taken over the whole matrix. All densities are between 0 and 1, and the weights have the sum 1. So
$$ 0 \le q(\mathcal{P}) \le 1 . $$ {#eq:szrl-energy-range}

Why squares? The weighted mean of the densities themselves is always $d(V, V)$ by @eq:szrl-density-mean, for each partition. It cannot show progress. The mean of the squares is large when the densities are far apart, and this happens when the blocks separate dense and sparse regions.

::: example ex:szrl-checkerboard (From 1/4 to 1/2)
Let $(A, B)$ be the second pair of @fig:szrl-regular-pair, with $A = A_1 \cup A_2$ and $B = B_1 \cup B_2$ split into halves. The pairs $(A_1, B_1)$ and $(A_2, B_2)$ have density 1, the other two have density 0. We look at this block only and take its area as 1. Before the split the energy is $\left( \frac{1}{2} \right)^2 = \frac{1}{4}$. After the split there are four blocks of area $\frac{1}{4}$, and the energy is
$$ \frac{1}{4} \left( 1^2 + 0^2 + 0^2 + 1^2 \right) = \frac{1}{2} . $$
The mean density is $\frac{1}{2}$ before and after. The energy has doubled. This is the largest possible value for the mean $\frac{1}{2}$, because $d^2 \le d$ for each density $d$.
:::

@fig:szrl-energy shows the same computation as a volume that we can see as an area. A block with area $w$ and density $d$ gives a rectangle with the sides $w$ and $d^2$.

::: figure fig:szrl-energy {fig=d7-szrl-energy width=1}
The energy as an area. The four parts have the weights $\frac{1}{4}$, drawn as the widths of the bars, and each bar has the height $d^2$. (a) One block of density $\frac{1}{2}$: the area is $0.25$. (b) Its four quarters with the densities $0.8$, $0.6$, $0.4$ and $0.2$: the area is $0.30$. (c) Four quarters with the densities $1$, $1$, $0$, $0$: the area is $0.50$. The dashed line has the height $0.25$. In all three pictures the mean density is $\frac{1}{2}$.
:::

## Refining a pair

The next lemma computes the change of the energy inside one block. It is an exact formula.

::: lemma lem:szrl-energy-pair (Energy under refinement)
Let $A$ and $B$ be nonempty sets of vertices with $d = d(A, B)$. Let $A$ be split into nonempty parts $A_1, \dots, A_r$ and $B$ into nonempty parts $B_1, \dots, B_s$. Then
$$ \sum_{i, j} \lvert A_i \rvert \, \lvert B_j \rvert \, d(A_i, B_j)^2 = \lvert A \rvert \, \lvert B \rvert \, d^2 + \sum_{i, j} \lvert A_i \rvert \, \lvert B_j \rvert \, \big( d(A_i, B_j) - d \big)^2 . $$ {#eq:szrl-energy-pair}
In particular, if a partition $\mathcal{Q}$ refines $\mathcal{P}$, then $q(\mathcal{Q}) \ge q(\mathcal{P})$.
:::

::: proof
Let $w_{ij} = \lvert A_i \rvert \, \lvert B_j \rvert$ and $d_{ij} = d(A_i, B_j)$. The sum of all $w_{ij}$ is $\lvert A \rvert \, \lvert B \rvert$, and $\sum w_{ij} d_{ij} = e(A, B) = \lvert A \rvert \, \lvert B \rvert \, d$. So
$$ \sum_{i,j} w_{ij} (d_{ij} - d)^2 = \sum_{i,j} w_{ij} d_{ij}^2 - 2d \cdot \lvert A \rvert \, \lvert B \rvert \, d + d^2 \lvert A \rvert \, \lvert B \rvert = \sum_{i,j} w_{ij} d_{ij}^2 - \lvert A \rvert \, \lvert B \rvert \, d^2 . $$
For the last claim apply this to each pair $(V_i, V_j)$ of parts of $\mathcal{P}$, with the parts of $\mathcal{Q}$ inside them. The last sum in @eq:szrl-energy-pair is not negative. Add over all pairs and divide by $n^2$.
:::

In the example the last sum is $4 \cdot \frac{1}{4} \cdot \left( \frac{1}{2} \right)^2 = \frac{1}{4}$, the exact growth of the energy. Now we use the formula for a pair that is not regular. Its witness shows where to cut, as in @fig:szrl-boost.

::: figure fig:szrl-boost {fig=d7-szrl-boost width=0.95}
An irregular pair and its witness. (a) A block of 32 rows and 32 columns with the density $d = 0.417$. (b) The frame marks $X$ and $Y$, with 12 vertices each. This pair has the density 0.861. The lines cut the block into four blocks, and the numbers are the densities. Before the cut the energy of the block, with area 1, is 0.174, and after the cut it is 0.207.
:::

Suppose that $(A, B)$ is not $\varepsilon$-regular, with the witness $(X, Y)$. We split $A$ into $X$ and $A \setminus X$ and $B$ into $Y$ and $B \setminus Y$, and leave out empty sets. The term of $(X, Y)$ in the last sum of @eq:szrl-energy-pair is
$$ \lvert X \rvert \, \lvert Y \rvert \, \big( d(X, Y) - d \big)^2 > \varepsilon \lvert A \rvert \cdot \varepsilon \lvert B \rvert \cdot \varepsilon^2 = \varepsilon^4 \lvert A \rvert \, \lvert B \rvert . $$ {#eq:szrl-gain}
So one irregular pair with the weight $w$ allows a growth of the energy by more than $\varepsilon^4 w$. If the irregular pairs have a weight of more than $\varepsilon$ in total, we expect a growth of $\varepsilon^5$. The next lemma makes all cuts at the same time.

::: lemma lem:szrl-energy-boost (Energy boost)
Let $0 < \varepsilon \le 1$, let $\mathcal{P} = \{V_1, \dots, V_k\}$ be a partition of the vertex set $V$, and let $I$ be the set of the ordered pairs $(i, j)$ for which $(V_i, V_j)$ is not $\varepsilon$-regular. Then there is a refinement $\mathcal{Q}$ of $\mathcal{P}$ with at most $k \, 2^{k+1}$ parts and
$$ q(\mathcal{Q}) \ge q(\mathcal{P}) + \varepsilon^4 \sum_{(i, j) \in I} \frac{\lvert V_i \rvert \, \lvert V_j \rvert}{n^2} . $$ {#eq:szrl-boost}
In particular, if $\mathcal{P}$ is not $\varepsilon$-regular, then $q(\mathcal{Q}) > q(\mathcal{P}) + \varepsilon^5$.
:::

::: proof
Plan: we choose a witness for each irregular pair and cut each part by all witnesses that touch it. No cut can destroy the gain of another cut, because the energy does not fall under refinement.

For each pair in $I$ with $i \le j$ choose a witness $X_{ij} \subseteq V_i$, $Y_{ij} \subseteq V_j$. The pair $(j, i)$ is in $I$ too, and $(Y_{ij}, X_{ij})$ is a witness for it, since $d(X, Y) = d(Y, X)$. A part $V_i$ contains at most one of the chosen sets for each $j \ne i$ and at most two for $j = i$. So these are at most $k + 1$ sets. Divide $V_i$ into classes: two vertices are in the same class if they lie in the same ones of these sets. There are at most $2^{k+1}$ classes, and each chosen set is a union of classes. Let $\mathcal{Q}$ consist of the nonempty classes of all parts. It has at most $k \, 2^{k+1}$ parts.

Fix a pair $(i, j) \in I$ with the witness $(X, Y)$. The parts of $\mathcal{Q}$ in $V_i$ refine the partition into $X$ and $V_i \setminus X$, and the parts in $V_j$ refine the partition into $Y$ and $V_j \setminus Y$. We go from $(V_i, V_j)$ to these at most four blocks, and then to the blocks of $\mathcal{Q}$. By @lem:szrl-energy-pair and @eq:szrl-gain the sum of $\lvert A \rvert \, \lvert B \rvert \, d(A, B)^2$ over the blocks inside $(V_i, V_j)$ grows by at least $\varepsilon^4 \lvert V_i \rvert \, \lvert V_j \rvert$ in the first step and does not fall in the second one. For a pair outside $I$ it does not fall. Add over all pairs and divide by $n^2$. This is @eq:szrl-boost. If $\mathcal{P}$ is not $\varepsilon$-regular, then the sum over $I$ is more than $\varepsilon$.
:::

The number of parts can grow from $k$ to $k \, 2^{k+1}$ in one step, because each part can be cut by a witness from each of the $k$ parts. This is the reason for the huge numbers in @sec:szrl-bounds.

::: check chk:szrl-energy
1. A graph has a vertex set that is split into $V_1$ and $V_2$ of equal size, with $d(V_1, V_1) = d(V_2, V_2) = 0.2$ and $d(V_1, V_2) = 0.6$. Find its energy and the energy of the partition with one part.
2. Why does @lem:szrl-energy-boost say "at most four blocks" in its proof, and not four?
3. For which partitions of $V$ is the energy equal to $d(V, V)^2$?
:::
