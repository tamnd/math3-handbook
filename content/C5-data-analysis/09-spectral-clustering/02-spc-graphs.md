---
title: Similarity graphs
---

Spectral clustering works on a graph. When the data are points $x_1, \dots, x_n$ in $\mathbb{R}^p$, the first step is to build a graph whose edges join similar points. This section gives the three usual graphs and the quantities that the later sections need.

## Weights, degrees and volumes

::: definition def:spc-similarity-graph (Similarity graph)
A **similarity graph** on the vertices $V = \{1, \dots, n\}$ is a symmetric matrix $W = (w_{ij})$ with $w_{ij} \ge 0$ and $w_{ii} = 0$. Vertices $i$ and $j$ are joined by an edge of weight $w_{ij}$ when $w_{ij} > 0$. The degree of $i$ is $d_i = \sum_j w_{ij}$, and $D = \operatorname{diag}(d_1, \dots, d_n)$. For sets $A, B \subseteq V$,
$$ w(A, B) = \sum_{i \in A} \sum_{j \in B} w_{ij}, \qquad \operatorname{vol} A = \sum_{i \in A} d_i = w(A, V) . $$
:::

::: lean def:spc-similarity-graph
:::

A graph without weights is the case $w_{ij} \in \{0, 1\}$, and then $W$ is the adjacency matrix and $d_i$ the number of neighbours. The volume measures the size of a set by its edges, not by its vertices. $\operatorname{vol} V = \sum_i d_i$ is twice the total weight of the edges, and $w(A, A)$ counts each edge inside $A$ twice. For the complement $\bar A = V \setminus A$ we have $\operatorname{vol} A = w(A, A) + w(A, \bar A)$. The weight $w(A, \bar A)$ is the cut between $A$ and $\bar A$. We assume $d_i > 0$ for each $i$, since a vertex without edges has no place in any group.

The chapter uses three ways to turn distances into weights. Each needs a scale, and no rule fixes the scale.

1. The $\varepsilon$-neighbourhood graph joins $i$ and $j$ with weight 1 when $\lVert x_i - x_j \rVert \le \varepsilon$.
2. The $k$-nearest-neighbour graph joins $i$ and $j$ with weight 1 when $j$ is among the $k$ nearest points of $i$, or $i$ is among the $k$ nearest points of $j$. The mutual $k$-nearest-neighbour graph asks for both.
3. The Gaussian graph joins all pairs, with $w_{ij} = \exp(-\lVert x_i - x_j \rVert^2 / (2 \sigma^2))$.

The rule "or" makes the $k$-nearest-neighbour graph symmetric, since the relation "$j$ is among the $k$ nearest of $i$" is not. In that graph each vertex has degree at least $k$, so no vertex is isolated. The Gaussian graph has $n(n - 1)/2$ edges, but the weights of far pairs are tiny. The Euclidean distance is the usual choice, after standardizing the variables when their units differ (@sec:dmx-scaling).

::: algorithm alg:spc-graph (The k-nearest-neighbour graph)
1. for $i = 1, \dots, n$: $N_i \leftarrow$ the $k$ indices $j \ne i$ of least $\lVert x_i - x_j \rVert$, ties to the smaller index
2. for each $i$ and each $j \in N_i$:
3. | if the graph is mutual and $i \notin N_j$: skip $j$
4. | $w_{ij} \leftarrow 1$, $w_{ji} \leftarrow 1$
5. return $W$
:::

Line 1 costs $O(n^2 p)$ operations for the distances and $O(n^2 \log n)$ for the sorts. A k-d tree finds the neighbours faster in low dimension, but the digits have $p = 64$, where trees help little. The function `KNN` of the package `spectral` stores the graph as lists of neighbours, so the later steps cost $O(nk)$ per product with $W$.

```go file=examples/C5/spectral/graph.go region=spc-graph
nb := Nearest(X, k) // the k nearest of each point, ties to the smaller index
set := make([]map[int]bool, len(X))
for i := range set {
    set[i] = map[int]bool{}
}
for i := range nb {
    for _, j := range nb[i] {
        if mutual && !contains(nb[j], i) {
            continue
        }
        set[i][j], set[j][i] = true, true
    }
}
```

## Three graphs on the same points

@fig:spc-graphs draws the three graphs on 60 simulated points. The points lie near two interleaved half circles, the moons: 30 points at $(\cos t, \sin t)$ and 30 at $(1 - \cos t, 0.5 - \sin t)$, with $t$ uniform on $[0, \pi)$. Each coordinate then gets normal noise of standard deviation 0.08. The seed is 20261901.

::: figure fig:spc-graphs {fig=c5-spc-graphs width=0.95}
Three similarity graphs on the same 60 simulated points, 30 on each moon (seed 20261901). Left: the $\varepsilon$-neighbourhood graph with $\varepsilon = 0.3$ has 134 edges and 4 connected components. Middle: the 5-nearest-neighbour graph has 175 edges, and its 2 components are the two moons. Right: the Gaussian graph with $\sigma = 0.1$, with the 137 edges of weight above 0.01 drawn darker for larger weights. Its largest degree is 4.2270.
:::

The $\varepsilon$-graph has one radius for all points, and the density of the moons varies. With $\varepsilon = 0.2$ it has 81 edges and 16 components, 6 of them isolated points. With $\varepsilon = 0.4$ it has 180 edges and still 3 components. The $k$-nearest-neighbour graph adapts to the density. With $k = 3$ it has 109 edges and 4 components, with $k = 5$ its 2 components are the moons, and with $k = 8$ it is connected with 275 edges. The mutual graph is sparser: with $k = 5$ it has 125 edges and 5 components.

A graph whose components are the true groups is the ideal case of @sec:spc-algorithm. A graph that cuts a group into pieces is worse than a connected graph with a few edges between the groups. The spectrum sees each piece as a group of its own (@thm:laplacian-components). So we choose the scale large enough that each group is connected, and the rest of the chapter makes "a few edges between" precise.

## The rings and the digits

The two rings of @fig:kmc-rings have 150 simulated points each, on circles of radius 1 and 3 with noise of standard deviation 0.1. Their 10-nearest-neighbour graph has 1674 edges and two connected components, the two rings. No edge joins the rings: two points of different rings are at least 1.4506 apart, while the tenth nearest neighbour of each point lies within 1.0872 of it.

The digits data set holds 1797 images of handwritten digits, each a grid of 8 by 8 grey levels from 0 to 16, so $p = 64$ [@alpaydin1998]. The ten digits have between 174 and 183 images each. The 10-nearest-neighbour graph on the raw grey levels has 12339 edges and is connected. So no component gives the classes, and the spectrum must find groups that are joined by edges. @sec:spc-algorithm clusters this graph.

::: check chk:spc-graphs
1. Show that $\sum_i d_i = \operatorname{vol} V = 2 \sum_{i < j} w_{ij}$.
2. Why does each vertex of the $k$-nearest-neighbour graph have degree at least $k$, while a vertex of the mutual graph can have degree 0?
3. For the Gaussian graph, what happens to $W$ as $\sigma \to 0$ and as $\sigma \to \infty$?
:::
