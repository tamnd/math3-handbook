---
title: Hierarchical clustering
---

k-means needs the number $k$ before it starts, and its answers for $k = 3$ and $k = 4$ need not fit together. **Hierarchical clustering** builds a nested family of partitions, one for each $k$, in which each partition comes from the next finer one by joining two clusters. We study the agglomerative form. It starts with $n$ clusters of one point each and joins the two nearest clusters, $n - 1$ times, until one cluster remains.

## Linkage criteria

To join the nearest clusters we need a dissimilarity $d(A, B)$ of two clusters, built from the distances of their points. Write $a = |A|$ and $b = |B|$, and $\bar a$ and $\bar b$ for the means of the points of $A$ and $B$.

::: definition def:kmc-linkage (Linkage criteria)
A **linkage criterion** gives the dissimilarity $d(A, B)$ of two disjoint nonempty clusters. With $e_{il} = \lVert x_i - x_l \rVert$:

1. single linkage: $d(A, B) = \min \{ e_{il} : i \in A, \; l \in B \}$;
2. complete linkage: $d(A, B) = \max \{ e_{il} : i \in A, \; l \in B \}$;
3. average linkage: $d(A, B) = \frac{1}{ab} \sum_{i \in A} \sum_{l \in B} e_{il}$;
4. Ward linkage: $d(A, B) = W(A \cup B) - W(A) - W(B)$, the increase of the within-cluster sum of squares when $A$ and $B$ join.
:::

Single linkage looks at the nearest pair, so two clusters are near when one chain of points links them. Complete linkage looks at the farthest pair, so it keeps the diameter of each cluster small. Average linkage lies between the two. Ward linkage takes the goal of k-means and joins the two clusters whose union raises $W$ the least. Each merge gets a height, the dissimilarity $d(A, B)$ of the two clusters it joins.

::: proposition prop:kmc-ward (The cost of a Ward merge)
Let $A$ and $B$ be disjoint nonempty clusters. Then
$$ W(A \cup B) - W(A) - W(B) = \frac{a b}{a + b} \, \lVert \bar a - \bar b \rVert^2 . $$ {#eq:kmc-ward}
:::

::: proof
The mean of $A \cup B$ is $m = (a \bar a + b \bar b)/(a + b)$. Apply @eq:kmc-mean to the points of $A$ with $c = m$, and to those of $B$, and add:
$$ W(A \cup B) = W(A) + W(B) + a \lVert \bar a - m \rVert^2 + b \lVert \bar b - m \rVert^2 . $$
Here $\bar a - m = \frac{b}{a + b} (\bar a - \bar b)$ and $\bar b - m = -\frac{a}{a + b} (\bar a - \bar b)$. So the last two terms are $\frac{a b^2 + b a^2}{(a + b)^2} \lVert \bar a - \bar b \rVert^2 = \frac{ab}{a + b} \lVert \bar a - \bar b \rVert^2$.
:::

So Ward linkage needs only the sizes and the means. For two points it is $\frac12 e_{il}^2$. In general the factor $ab/(a + b)$ lies between $\frac12 \min(a, b)$ and $\min(a, b)$, so a large cluster pays more to join than a small one at the same distance. The heights of all merges add up to $W$ of one cluster, the total $T$ of @eq:kmc-total.

## The Lance-Williams update

After a merge, a program needs the dissimilarity of the new cluster to every other cluster. Lance and Williams found that the common linkages give it from three old values [@lance1967].

::: theorem thm:kmc-lance-williams (The Lance-Williams update)
Let $A$, $B$ and $C$ be disjoint nonempty clusters with $a$, $b$ and $c$ points. For each linkage of @def:kmc-linkage,
$$ d(A \cup B, C) = \alpha_A \, d(A, C) + \alpha_B \, d(B, C) + \beta \, d(A, B) + \gamma \, \lvert d(A, C) - d(B, C) \rvert , $$ {#eq:kmc-lance-williams}
with the following coefficients. Single linkage: $\alpha_A = \alpha_B = \frac12$, $\beta = 0$, $\gamma = -\frac12$. Complete linkage: $\alpha_A = \alpha_B = \frac12$, $\beta = 0$, $\gamma = \frac12$. Average linkage: $\alpha_A = \frac{a}{a + b}$, $\alpha_B = \frac{b}{a + b}$, $\beta = \gamma = 0$. Ward linkage: $\alpha_A = \frac{a + c}{a + b + c}$, $\alpha_B = \frac{b + c}{a + b + c}$, $\beta = -\frac{c}{a + b + c}$, $\gamma = 0$.
:::

::: proof
We prove the cases of single and Ward linkage, and @exr:kmc-lance-williams asks for the other two. Write $s = d(A, C)$ and $t = d(B, C)$.

Single linkage: the pairs between $A \cup B$ and $C$ are the pairs between $A$ and $C$ together with those between $B$ and $C$. So $d(A \cup B, C) = \min(s, t) = \frac12 s + \frac12 t - \frac12 \lvert s - t \rvert$.

Ward linkage: let $m$ be the mean of $A \cup B$ and $\bar c$ that of $C$. Put $a$ copies of $\bar a$ and $b$ copies of $\bar b$ into @eq:kmc-mean, with the mean $m$ and the point $\bar c$. With the computation in the proof of @prop:kmc-ward this gives
$$ a \lVert \bar a - \bar c \rVert^2 + b \lVert \bar b - \bar c \rVert^2 = \frac{ab}{a + b} \lVert \bar a - \bar b \rVert^2 + (a + b) \lVert m - \bar c \rVert^2 . $$
By @prop:kmc-ward, $(a + c) \, s = a c \lVert \bar a - \bar c \rVert^2$, $(b + c) \, t = b c \lVert \bar b - \bar c \rVert^2$ and $c \, d(A, B) = c \frac{ab}{a + b} \lVert \bar a - \bar b \rVert^2$. So the numerator of the right side of @eq:kmc-lance-williams is
$$ (a + c) s + (b + c) t - c \, d(A, B) = c (a + b) \lVert m - \bar c \rVert^2 . $$
Divided by $a + b + c$, this is $\frac{(a + b) c}{a + b + c} \lVert m - \bar c \rVert^2 = d(A \cup B, C)$ by @prop:kmc-ward.
:::

The update also shows that the heights never decrease. Let $A$ and $B$ be the pair with the least dissimilarity, so that $s, t \ge d(A, B)$. Then $\min(s, t)$, $\max(s, t)$ and a weighted mean of $s$ and $t$ are at least $d(A, B)$. For Ward linkage the right side is at least $\frac{(a + c) + (b + c) - c}{a + b + c} \, d(A, B) = d(A, B)$. So no later merge is lower than the last one, and the merges can be drawn as a tree with heights.

::: algorithm alg:kmc-agglomerative (Agglomerative clustering with the Lance-Williams update)
1. make the clusters $\{1\}, \dots, \{n\}$ active, with $d(\{i\}, \{l\}) = e_{il}$, or $\frac12 e_{il}^2$ for Ward linkage
2. for $t = 1, \dots, n - 1$:
3. | find the two active clusters $A$ and $B$ with the least $d(A, B)$
4. | record the merge of $A$ and $B$ at the height $h_t = d(A, B)$
5. | for each other active cluster $C$: compute $d(A \cup B, C)$ by @eq:kmc-lance-williams
6. | replace $A$ and $B$ by the active cluster $A \cup B$
7. return the merges and their heights
:::

The function `Agglomerative` of the package `cluster` does these lines, and the function `LanceWilliams` does line 5. The search of line 3 looks at all pairs, so the program takes $O(n^3)$ operations and $O(n^2)$ memory. Faster programs exist for each linkage. For Ward linkage the program uses half the squared distances of the points. Then each height is the increase of $W$ by @prop:kmc-ward, and the test `TestWardHeights` checks that the heights add up to $T$.

```go file=examples/C5/cluster/hier.go region=kmc-lance-williams
switch link {
case Single:
    return 0.5*dAC + 0.5*dBC - 0.5*math.Abs(dAC-dBC)
case Complete:
    return 0.5*dAC + 0.5*dBC + 0.5*math.Abs(dAC-dBC)
case Average:
    return (a*dAC + b*dBC) / (a + b)
default: // Ward, with half squared distances
    return ((a+c)*dAC + (b+c)*dBC - c*dAB) / (a + b + c)
}
```

The partition into $k$ clusters is the state after the first $n - k$ merges. Different linkages give different partitions. @fig:kmc-linkage shows two long strips and a round group. Single linkage follows the chains of near points along each strip and finds the three groups. Complete and Ward linkage prefer compact clusters, so they cut the strips across. The same chains are the weakness of single linkage when a few points lie between two groups. A chain of them can join the groups into one cluster, an effect called chaining.

::: figure fig:kmc-linkage {fig=c5-kmc-linkage width=0.95}
Two strips of 50 points each and a round group of 25 points, cut into three clusters by single linkage (top), complete linkage (middle) and Ward linkage (bottom). Single linkage finds the three groups. Complete linkage cuts both strips across and joins their right ends to the round group. Ward linkage cuts both strips in the middle and keeps the round group whole. The adjusted Rand indices against the groups are 1, 0.206 and 0.298, and 0.322 for average linkage.
:::

## Single linkage and the minimum spanning tree

The single linkage dissimilarity of two clusters is the shortest edge between them in the complete graph on the points, with the distances $e_{il}$ as weights. Kruskal's algorithm also adds the shortest edge between two components at each step (@alg:kruskal). Gower and Ross saw that the two methods are the same [@gower1969].

::: theorem thm:kmc-single-mst (Gower and Ross)
Let the distances $e_{il}$ of the pairs of points be distinct, and let $T$ be the minimum spanning tree of the complete graph on the points with the weights $e_{il}$. Then merge $t$ of single linkage joins the two clusters that the $t$-th shortest edge of $T$ joins, at the height of its length. So the $k$ clusters of single linkage are the components of $T$ with its $k - 1$ longest edges removed.
:::

::: proof
With distinct weights the minimum spanning tree is unique, so $T$ is the tree that Kruskal's algorithm builds (@thm:kruskal-correct). Let $e_1, \dots, e_{n-1}$ be the edges that Kruskal's algorithm adds, in this order, so in the order of length. We show by induction on $t$ that after $t$ merges the clusters of single linkage are the components of the forest $F_t = \{e_1, \dots, e_t\}$. For $t = 0$ both are the single points.

Assume the claim for $t - 1$. Single linkage merges the two clusters joined by the shortest edge $e$ between two different components of $F_{t-1}$, at the height of its length. Kruskal's algorithm looks at the edges in the order of length. Each shorter edge $f$ came before $e$, and if its ends lay in different components then, $f$ was added. Components only grow, so the ends of each shorter edge lie in one component of $F_{t-1}$. Hence $e$ is the first edge after $e_{t-1}$ whose ends lie in different components, and Kruskal's algorithm adds it: $e = e_t$. So the clusters after $t$ merges are the components of $F_t$.

After $n - k$ merges the clusters are the components of $F_{n-k}$, the tree $T$ without its $k - 1$ longest edges $e_{n-k+1}, \dots, e_{n-1}$.
:::

So single linkage costs no more than a minimum spanning tree. Prim's algorithm (@alg:prim) on the complete graph takes $O(n^2)$ operations, and the function `MSTCut` uses it. The test `TestSingleIsMSTCut` checks that `Agglomerative` with single linkage and `MSTCut` give the same partitions for $k = 1, \dots, 10$ on simulated points, and that the heights are the lengths of the tree edges. @fig:kmc-mst shows the cut tree.

::: figure fig:kmc-mst {fig=c5-kmc-mst width=0.95}
Thirty-six points, 12 around each of $(0, 0)$, $(4, 0.5)$ and $(2, 3.5)$. Left: the minimum spanning tree of the complete graph with the Euclidean distances as weights. Right: the two longest edges, of lengths 2.201 and 2.019, are dashed, and the three components that remain carry three marks. The next edge has the length 0.934. The components are the three groups and the three clusters of single linkage.
:::

## The dendrogram

A **dendrogram** draws the merges as a tree. The points are the leaves at the bottom. Merge $t$ draws a horizontal bar at the height $h_t$ that joins the two subtrees it merges. A horizontal line at a height between $h_{n-k}$ and $h_{n-k+1}$ cuts the tree into the $k$ clusters. A long vertical gap between two consecutive heights suggests a natural number of clusters.

@fig:kmc-dendrogram shows Ward linkage on the 150 iris flowers of Fisher, four measurements in cm [@fisher1936; @anderson1935]. The last five heights are 7.33, 11.75, 20.48, 75.65 and 526.42. The last merge joins the setosa flowers with the rest at a large height, and the next one joins two groups of versicolor and virginica flowers. The cut at three clusters gives the table below.

| cluster | setosa | versicolor | virginica | size |
| --- | --- | --- | --- | --- |
| 1 | 50 | 0 | 0 | 50 |
| 2 | 0 | 49 | 15 | 64 |
| 3 | 0 | 1 | 35 | 36 |

::: figure fig:kmc-dendrogram {fig=c5-kmc-dendrogram width=0.95}
The dendrogram of Ward linkage on the 150 iris flowers. The vertical axis is the square root of the height, so that the low merges stay visible. Under each leaf is the mark of its species: setosa filled, versicolor hollow, virginica a cross. The dashed line cuts the tree into three clusters, of 50, 64 and 36 flowers. The heights add up to 681.37, the total sum of squares.
:::

So 16 flowers are misplaced. The other linkages misplace 48 (single), 24 (complete) and 14 (average). Single linkage joins versicolor and virginica in one cluster of 98 flowers and keeps two flowers apart. The best of 20 runs of k-means misplaces 16 flowers as well, with $W = 78.85$. The Ward cut has $W = 681.37 - 75.65 - 526.42 = 79.30$. Each merge of Ward linkage is the best one at its step, but a greedy chain of best merges need not give the best partition. The test `TestIris` checks these numbers.

::: check chk:kmc-hierarchical
1. Four points on the line sit at 0, 1, 3 and 7. Run single linkage and complete linkage by hand, and give the heights of the merges.
2. Two clusters have 2 and 3 points, with the means $(0, 0)$ and $(5, 0)$. Find the Ward dissimilarity.
3. By @thm:kmc-single-mst, what is the largest height in the dendrogram of single linkage?
:::
