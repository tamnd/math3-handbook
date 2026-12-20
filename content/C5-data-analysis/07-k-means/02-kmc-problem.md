---
title: The k-means problem
---

A good cluster has its points near its centre. The k-means problem turns this into a number to make small: the sum of the squared distances of the points to the means of their clusters.

::: definition def:kmc-objective (The k-means problem)
Let $x_1, \dots, x_n \in \mathbb{R}^p$ and $1 \le k \le n$. For a nonempty set $C$ of indices, the mean is $\bar x_C = \frac{1}{|C|} \sum_{i \in C} x_i$, and
$$ W(C) = \sum_{i \in C} \lVert x_i - \bar x_C \rVert^2 , $$
with $W(\emptyset) = 0$. The **within-cluster sum of squares** of a partition $\mathcal{C} = \{C_1, \dots, C_k\}$ into at most $k$ clusters is $W(\mathcal{C}) = W(C_1) + \dots + W(C_k)$. For centres $M = (m_1, \dots, m_k)$ of $\mathbb{R}^p$ we also write
$$ W(\mathcal{C}, M) = \sum_{j=1}^{k} \sum_{i \in C_j} \lVert x_i - m_j \rVert^2 . $$
The **k-means problem** asks for a partition into at most $k$ clusters with the least value $W_k$ of $W(\mathcal{C})$.
:::

We allow empty clusters so that labels $\ell_i \in \{1, \dots, k\}$ always give a partition. This does not change $W_k$, since splitting a cluster never raises $W$, as we see below. The problem is often called k-means for short. Its name comes from the $k$ means that solve it.

## The mean is the best centre

::: proposition prop:kmc-mean (The mean minimizes the sum of squares)
Let $y_1, \dots, y_m \in \mathbb{R}^p$ have the mean $\bar y$. For every $c \in \mathbb{R}^p$,
$$ \sum_{i=1}^{m} \lVert y_i - c \rVert^2 = \sum_{i=1}^{m} \lVert y_i - \bar y \rVert^2 + m \lVert \bar y - c \rVert^2 . $$ {#eq:kmc-mean}
So $c = \bar y$ is the only point where the sum on the left is least.
:::

::: proof
Write $y_i - c = (y_i - \bar y) + (\bar y - c)$ and expand the square:
$$ \lVert y_i - c \rVert^2 = \lVert y_i - \bar y \rVert^2 + 2 (\bar y - c)^{\mathsf T} (y_i - \bar y) + \lVert \bar y - c \rVert^2 . $$
Sum over $i$. The middle terms give $2 (\bar y - c)^{\mathsf T} \sum_i (y_i - \bar y) = 0$, since $\sum_i y_i = m \bar y$. This is @eq:kmc-mean. Its last term is positive for $c \ne \bar y$.
:::

This is the identity of the variance, $E(Y - c)^2 = \operatorname{Var} Y + (EY - c)^2$, for the uniform law on the points. It has three uses in this chapter.

First, the sum of squares of a cluster depends only on the distances within it. Put $c = x_l$ in @eq:kmc-mean for the points of $C$, which gives $\sum_{i \in C} \lVert x_i - x_l \rVert^2 = W(C) + |C| \lVert \bar x_C - x_l \rVert^2$. Summing over $l \in C$ gives $2 |C| W(C)$, so
$$ W(C) = \frac{1}{2 |C|} \sum_{i \in C} \sum_{l \in C} \lVert x_i - x_l \rVert^2 . $$ {#eq:kmc-pairs}
The squared distances come from the Gram matrix by @thm:dmx-gram-distance. So a program can find $W$ from a matrix of squared Euclidean distances, without the points.

Second, the total sum of squares splits. Let $\bar x$ be the mean of all points, and $T = \sum_i \lVert x_i - \bar x \rVert^2 = (n - 1) \operatorname{tr} S$ with the sample covariance $S$. Put $c = \bar x$ in @eq:kmc-mean for each cluster and add:
$$ T = W(\mathcal{C}) + B(\mathcal{C}) , \qquad B(\mathcal{C}) = \sum_{j=1}^{k} |C_j| \, \lVert \bar x_{C_j} - \bar x \rVert^2 . $$ {#eq:kmc-total}
The total $T$ does not depend on the partition. So the partition with the least $W$ is also the one whose means lie farthest from $\bar x$, weighted by the sizes. For the standardized penguins $T = 341 \cdot 4 = 1364$. The clusters of @fig:kmc-opening have $W = 378.28$ and $B = 985.72$, so they hold 72.3 percent of the total.

Third, put $c = \bar x_{A \cup B}$ in @eq:kmc-mean for the points of $A$ and for those of $B$, two disjoint sets. This gives $W(A \cup B) \ge W(A) + W(B)$. So splitting a cluster never raises $W$, and $W_1 \ge W_2 \ge \dots \ge W_n = 0$.

## The best partition for given centres

::: definition def:kmc-voronoi (Voronoi cells and partition)
Let $M = (m_1, \dots, m_k)$ be centres in $\mathbb{R}^p$. The **Voronoi cell** of $m_j$ is
$$ V_j = \{ x \in \mathbb{R}^p : \lVert x - m_j \rVert \le \lVert x - m_l \rVert \text{ for } l = 1, \dots, k \} . $$
The **Voronoi partition** of the points for $M$ puts $x_i$ in the cluster $C_j$ with the least $j$ such that $x_i \in V_j$. So each point goes to a nearest centre, with the least index on a tie. We write
$$ \varphi(M) = \sum_{i=1}^{n} \min_{1 \le j \le k} \lVert x_i - m_j \rVert^2 . $$ {#eq:kmc-phi}
:::

The inequality $\lVert x - m_j \rVert^2 \le \lVert x - m_l \rVert^2$ reads $2 (m_l - m_j)^{\mathsf T} x \le \lVert m_l \rVert^2 - \lVert m_j \rVert^2$. For $m_l \ne m_j$ this is a closed half-space, bounded by the hyperplane of the points at the same distance from $m_j$ and $m_l$. So $V_j$ is an intersection of $k - 1$ half-spaces, a convex polyhedron. In the plane the borders of the cells lie on the perpendicular bisectors of the pairs of centres, as in @fig:kmc-voronoi.

::: figure fig:kmc-voronoi {fig=c5-kmc-voronoi width=0.8}
Sixty points uniform in a rectangle and the Voronoi cells of the three centres $c_1 = (1.5, 1)$, $c_2 = (4.5, 1.5)$ and $c_3 = (2.5, 3.2)$, drawn as large dots. Each point has the mark of its cell, and the cells hold 20, 25 and 15 points. The hollow squares are the means of the points of each cell. The cost about the centres is $W(\mathcal{C}, M) = 89.59$, and about the means it falls to $W(\mathcal{C}) = 81.07$.
:::

::: proposition prop:kmc-voronoi (The Voronoi partition is best for given centres)
Let $M = (m_1, \dots, m_k)$ be centres.

1. Every partition $\mathcal{C}$ into at most $k$ clusters has $W(\mathcal{C}, M) \ge \varphi(M)$, with equality for the Voronoi partition of $M$.
2. The least value of $\varphi$ over all $M \in (\mathbb{R}^p)^k$ is $W_k$, and the means of the clusters of an optimal partition attain it.
:::

::: proof
For part 1, compare the terms for one point. If $x_i$ lies in $C_j$, its term in $W(\mathcal{C}, M)$ is $\lVert x_i - m_j \rVert^2 \ge \min_l \lVert x_i - m_l \rVert^2$, its term in $\varphi(M)$. The Voronoi partition puts each point with a nearest centre, so all terms agree.

For part 2, let $\mathcal{C}$ be any partition and let $M$ hold the means of its clusters, with any point for an empty cluster. Then $W(\mathcal{C}) = W(\mathcal{C}, M) \ge \varphi(M)$ by part 1. So for an optimal partition $W_k \ge \varphi(M)$. Now let $M$ be any centres and $\mathcal{V}$ their Voronoi partition. By part 1 and @prop:kmc-mean, applied to each cluster,
$$ \varphi(M) = W(\mathcal{V}, M) \ge W(\mathcal{V}) \ge W_k . $$
Both inequalities together give $\min_M \varphi(M) = W_k$, attained at the means of an optimal partition.
:::

The k-means problem has two halves. For a given partition the best centres are the means (@prop:kmc-mean), and for given centres the best partition is the Voronoi partition (@prop:kmc-voronoi). Each half is easy. In @fig:kmc-voronoi the centres are not the means of their cells, and moving them to the means lowers the cost from 89.59 to 81.07. The new centres have new cells, and some points change cells. @sec:kmc-lloyd repeats the two halves until nothing changes.

## The whole problem is hard

The two halves are easy, and the whole problem is hard. Dasgupta proved that the k-means problem with $k = 2$ is NP-hard when the dimension $p$ is part of the input [@dasgupta2008]. Aloise, Deshpande, Hansen and Popat gave a short proof of the same fact, which replaced an earlier proof that was not valid [@aloise2009]. So no program is known that finds $W_2$ in time polynomial in $n$ and $p$ for all data.

Some special cases are easy. On the line, $p = 1$, each Voronoi cell is an interval, so an optimal cluster is a run of consecutive points in sorted order. Dynamic programming over the sorted points then finds $W_k$ in $O(k n^2)$ operations. For fixed $k$ and $p$ the number of Voronoi partitions of $n$ points is polynomial in $n$, and a search over them is exact but slow. In practice, programs use the fast local search of the next section.

::: check chk:kmc-problem
1. Three points on the line sit at 0, 1 and 5. Find $W$ of the partition $\{0, 1\}, \{5\}$ in two ways, by the mean and by @eq:kmc-pairs.
2. Show that $W(\mathcal{C})$ does not change when all points move by the same vector, and that it is multiplied by $a^2$ when all points are multiplied by a number $a$.
3. Two centres are $m_1 = (0, 0)$ and $m_2 = (2, 0)$. Describe their Voronoi cells, and say where the point $(1, 5)$ goes.
:::
