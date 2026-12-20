---
title: Solutions
---

## Check yourself

::: answer chk:kmc-opening
1. $S(4, 2) = 7$. The partitions are $\{a\}, \{b, c, d\}$; $\{b\}, \{a, c, d\}$; $\{c\}, \{a, b, d\}$; $\{d\}, \{a, b, c\}$; $\{a, b\}, \{c, d\}$; $\{a, c\}, \{b, d\}$; and $\{a, d\}, \{b, c\}$.
2. Yes. Both put the first two points together, the next two together and the last point in a cluster of its own. Only the names of the clusters differ.
3. The best match gives the large cluster to the Adelie birds and the other one to the Gentoo birds. The 68 Chinstrap birds have no cluster of their own, so 68 birds are misplaced.
:::

::: answer chk:kmc-problem
1. The mean of $\{0, 1\}$ is $\frac12$, so $W = \frac14 + \frac14 = \frac12$, and $\{5\}$ adds 0. By @eq:kmc-pairs the ordered pairs of $\{0, 1\}$ have the squared distances 1 and 1, so $W = \frac{1}{2 \cdot 2} \cdot 2 = \frac12$.
2. A shift by $v$ shifts each mean by $v$, so each difference $x_i - \bar x_C$ stays the same. A factor $a$ multiplies each mean by $a$, so each difference is multiplied by $a$ and each squared norm by $a^2$.
3. The bisector of $m_1$ and $m_2$ is the line $x = 1$. So $V_1$ is the half-plane $x \le 1$ and $V_2$ the half-plane $x \ge 1$. The point $(1, 5)$ lies in both cells, and the Voronoi partition puts it in $C_1$, the cluster with the least index.
:::

::: answer chk:kmc-lloyd
1. The assignment step gives $\{0\}$ and $\{1, 4, 6\}$, since 4 and 6 are nearer to 1 than to 0. The update step moves the centres to 0 and $\frac{11}{3}$. Then $W = 0 + \frac{64 + 1 + 49}{9} = \frac{114}{9}$.
2. Without the rule a point at the same distance from two centres could change its label at no gain. The labels would then change while $W$ stays the same, and a labelling could come back, so the proof that no labelling occurs twice would fail.
3. No. The centre of an empty cluster adds nothing to $\varphi$ near $M$, so it can move a little in each direction without a change of $\varphi$. So $\varphi(M') = \varphi(M)$ for some $M' \ne M$ near $M$.
:::

::: answer chk:kmc-plusplus
1. The squared distances to the nearest centre are 1 for the point 1, 16 for the point 4 and 1 for the point 9, with the sum 18. So the probabilities are $\frac{1}{18}$, $\frac{16}{18}$ and $\frac{1}{18}$. The centres 0 and 10 have the probability 0.
2. The seeds give the first partition of Lloyd's algorithm, with the cost $\varphi$ of the seeds. By part 1 of @thm:kmc-lloyd-terminates the cost never rises after that, so the final cost is also at most $8 (\ln k + 2) W_k$ in expectation.
3. The partition $\{0, \dots, 0, 1, \dots, 1\}, \{L\}$ has $W = 2m \cdot \frac14 = \frac{m}{2}$. Any partition that puts the point $L$ with other points costs more than $\frac{m}{2}$ for large $L$. So $W_2 = \frac{m}{2}$. Two uniform seeds from the $2m + 1$ points both miss $L$ with the probability $\frac{2m}{2m + 1} \cdot \frac{2m - 1}{2m} = \frac{2m - 1}{2m + 1}$. Then both seeds lie in $[0, 1]$, and the point $L$ by itself costs at least $(L - 1)^2$. So the ratio to $W_2$ is at least $2 (L - 1)^2 / m$, which grows without bound.
:::

::: answer chk:kmc-hierarchical
1. Single linkage joins 0 and 1 at the height 1, then $\{0, 1\}$ and 3 at the height 2, and then the point 7 at the height 4. Complete linkage joins 0 and 1 at the height 1. Then $d(\{0, 1\}, 3) = 3$ and $d(3, 7) = 4$, so it joins $\{0, 1\}$ and 3 at the height 3, and then the point 7 at the height $\max(7, 6, 4) = 7$.
2. By @prop:kmc-ward the dissimilarity is $\frac{2 \cdot 3}{5} \cdot 25 = 30$.
3. The last merge has the largest height, and by @thm:kmc-single-mst it is the length of the longest edge of the minimum spanning tree.
:::

::: answer chk:kmc-validity
1. $s = \frac{3 - 2}{3} = \frac13$.
2. Each cluster of one partition meets each cluster of the other in one point, so $I = 0$. Both partitions have two clusters of two points, so $R = K = 2$. With $\binom{4}{2} = 6$ the expected value is $E = \frac{4}{6} = \frac23$. So $\operatorname{ARI} = \frac{0 - 2/3}{2 - 2/3} = -\frac12$.
3. $W_k$ depends on the number $n$ of points, the range of the data and the dimension, and no simple formula gives its value for data without clusters. A reference set of uniform points with the same $n$ and the same box has all these properties, so its $\log W_k$ is the right value to compare with.
:::

::: answer chk:kmc-limits
1. Multiplying all distances by $\alpha > 0$ keeps their order. Single linkage looks only at the order of the edges, so it makes the same merges in the same order, and the stop at $k$ clusters gives the same partition.
2. No. For an optimal partition, part 2 of @prop:kmc-voronoi says that each cluster lies in the Voronoi cell of its own mean, up to ties. The cells are convex, so the convex hull of a cluster lies in its cell. Two cells meet only on their bisector, so two hulls can only touch there, and the hulls do not overlap. The same holds for each stop of Lloyd's algorithm.
3. With $n \ge 2$ there are partitions with $j$ clusters for each $j$ from 1 to $n$. A function with a fixed $k$ gives only partitions into at most $k$ clusters, or exactly $k$ of them. So it misses the partition into $n$ single points when $k < n$, and the partition with one cluster when $k > 1$.
:::

## Exercises

::: solution exr:kmc-lloyd-hand
The first assignment step puts $C$ with $A$, since $\lVert C - A \rVert = 2 < \sqrt 8$, and $D$, $E$ and $F$ with $B$. The update step gives the clusters $\{A, C\}$ and $\{B, D, E, F\}$ with the means $(0, 1)$ and $(5.5, 1)$, and $W = 2 + 23 = 25$.

The next assignment step moves $B$, which has the squared distance 5 to $(0, 1)$ and 13.25 to $(5.5, 1)$. The update step gives $\{A, B, C\}$ and $\{D, E, F\}$ with the means $(\frac23, \frac23)$ and $(\frac{20}{3}, \frac43)$, and $W = \frac{16}{3} + \frac{16}{3} = \frac{32}{3}$. The third assignment step changes no label, so the algorithm stops after two update steps.
:::

::: solution exr:kmc-wcss-hand
The cluster $\{1, 2, 3\}$ has the mean 2 and $W = 2$. The cluster $\{7, 8\}$ has $W = \frac12$, and $\{12\}$ has $W = 0$. So the first partition has $W = 2.5$. The cluster $\{7, 8, 12\}$ has the mean 9 and $W = 4 + 1 + 9 = 14$, so the second partition has $W = 16$. By @eq:kmc-pairs the squared distances 1, 25 and 16 of the pairs in $\{7, 8, 12\}$ give $W = \frac{2 \cdot 42}{2 \cdot 3} = 14$.
:::

::: solution exr:kmc-silhouette-hand
For the point 3, $a = \frac{2 + 1}{2} = 1.5$ and $b = \frac{4 + 5}{2} = 4.5$, so $s = \frac{3}{4.5} = \frac23$. For the point 7, $a = 1$ and $b = \frac{6 + 5 + 4}{3} = 5$, so $s = \frac45$.
:::

::: solution exr:kmc-mean-gradient
Each term $\lVert y_i - c \rVert^2 = (y_i - c)^{\mathsf T} (y_i - c)$ has the gradient $2 (c - y_i)$ in $c$. So $\nabla f(c) = 2 \sum_i (c - y_i) = 2 m (c - \bar y)$, and the Hessian is $2 m I$. The Hessian is positive definite, so $f$ is strictly convex, and its only critical point $c = \bar y$ is its only minimum. Since $f$ is a polynomial of degree 2, the Taylor expansion at $\bar y$ is exact: $f(c) = f(\bar y) + 0 + \frac12 (c - \bar y)^{\mathsf T} (2 m I) (c - \bar y) = f(\bar y) + m \lVert c - \bar y \rVert^2$. This is @eq:kmc-mean.
:::

::: solution exr:kmc-move-point
1. Let $A' = A \setminus \{x\}$ with the mean $\bar a'$. Then $\bar a' - x = \frac{a \bar a - x}{a - 1} - x = \frac{a}{a - 1} (\bar a - x)$. By @prop:kmc-ward for $A'$ and $\{x\}$,
$$ W(A) - W(A') = \frac{a - 1}{a} \lVert \bar a' - x \rVert^2 = \frac{a}{a - 1} \lVert x - \bar a \rVert^2 . $$
By @prop:kmc-ward for $B$ and $\{x\}$, $W(B \cup \{x\}) - W(B) = \frac{b}{b + 1} \lVert x - \bar b \rVert^2$. The change of $W$ is the second value minus the first.
2. The move keeps $A'$ nonempty, so the new partition has as many clusters. In an optimal partition the change is at least 0, so
$$ \lVert x - \bar b \rVert^2 \ge \frac{b}{b + 1} \lVert x - \bar b \rVert^2 \ge \frac{a}{a - 1} \lVert x - \bar a \rVert^2 > \lVert x - \bar a \rVert^2 $$
when $x \ne \bar a$. So the point is strictly nearer to its own mean than to any other mean.
:::

::: solution exr:kmc-ward-pairs
By @eq:kmc-pairs, $2 (a + b) W(A \cup B)$ is the sum of the squared distances over the ordered pairs of $A \cup B$. The pairs inside $A$ give $2 a W(A)$, those inside $B$ give $2 b W(B)$, and the pairs between give twice $P = \sum_{i \in A} \sum_{l \in B} \lVert x_i - x_l \rVert^2$. For a fixed $l \in B$, @eq:kmc-mean with $c = x_l$ gives $\sum_{i \in A} \lVert x_i - x_l \rVert^2 = W(A) + a \lVert \bar a - x_l \rVert^2$. Sum over $l$ and apply @eq:kmc-mean again to the points of $B$ with $c = \bar a$:
$$ P = b W(A) + a \bigl( W(B) + b \lVert \bar b - \bar a \rVert^2 \bigr) . $$
So $(a + b) W(A \cup B) = a W(A) + b W(B) + P = (a + b) \bigl( W(A) + W(B) \bigr) + a b \lVert \bar a - \bar b \rVert^2$. Divide by $a + b$.
:::

::: solution exr:kmc-ari-self
For $\mathcal{V} = \mathcal{U}$ the table is diagonal, so $I = R = K$. Then the numerator $R - E$ equals the denominator $\frac12 (R + R) - E$, and $\operatorname{ARI} = 1$, also when the denominator is 0 by the convention.

For the converse, write $N = \binom{n}{2}$. Since $R, K \le N$, we have $\frac12 (R + K) \ge \sqrt{R K} \ge R K / N = E$. Equality needs $R = K$ and $R \in \{0, N\}$, so the denominator is 0 only when both partitions are the single points or both are one cluster. In these cases $\mathcal{U} = \mathcal{V}$. Otherwise $\operatorname{ARI} = 1$ means $I = \frac12 (R + K)$. With $I \le R$ and $I \le K$ this gives $I = R = K$. Now $\binom{x + y}{2} = \binom{x}{2} + \binom{y}{2} + x y$, so $\sum_b \binom{n_{ab}}{2} \le \binom{u_a}{2}$ with equality only when one $n_{ab}$ is $u_a$. So $I = R$ means that each $U_a$ lies inside one $V_b$, and $I = K$ means that each $V_b$ lies inside one $U_a$. Hence $\mathcal{U} = \mathcal{V}$.
:::

::: solution exr:kmc-lloyd-ties
1. The cost $W(\mathcal{C}^t)$ depends only on the partition, and it falls strictly while the labels change. So no partition occurs twice, and the number of steps is at most the number of partitions into at most $k$ nonempty clusters, $\sum_{j=1}^{k} S(n, j)$.
2. The point 0 is nearer to 1, the point 3 is the centre 3, and the point 2 has the distance 1 to both centres. So it keeps its label, and the partition $\{0, 2\}, \{3\}$ has the means 1 and 3 again. Now $\varphi(1, 3) = 1 + 1 + 0 = 2$, and for $0 < \varepsilon < 1$
$$ \varphi(1, 3 - \varepsilon) = 1 + (1 - \varepsilon)^2 + \varepsilon^2 = 2 - 2 \varepsilon + 2 \varepsilon^2 < 2 . $$
The point 2 has two nearest centres, so the assumption of part 3 fails.
3. From 1 and $3 - \varepsilon$ the point 2 joins the second centre. The means become 0 and 2.5, and the next assignment step changes no label. The algorithm stops at $\{0\}, \{2, 3\}$ with $W = \frac12$, the optimum $W_2$.
:::

::: solution exr:kmc-first-centre-median
1. By the triangle inequality $\lVert x_i - x_a \rVert \le \lVert x_i - c^* \rVert + \lVert c^* - x_a \rVert$. Average over $a \in A$ and sum over $i \in A$:
$$ \frac{1}{|A|} \sum_{a \in A} \sum_{i \in A} \lVert x_i - x_a \rVert \le \sum_{i \in A} \lVert x_i - c^* \rVert + \sum_{a \in A} \lVert c^* - x_a \rVert = 2 \sum_{i \in A} \lVert x_i - c^* \rVert . $$
2. With $k = 1$ the seeding chooses one point uniformly. By @lem:kmc-first-centre for the set of all points, $E \, \varphi(M) = 2 W(\{1, \dots, n\}) = 2 W_1$. The first assignment step puts all points in one cluster, and the update step moves the centre to the mean, with the cost $W_1$.
:::

::: solution exr:kmc-single-spacing
Let $e_1, \dots, e_{n-1}$ be the edges of the minimum spanning tree $F_{n-1}$ in increasing order, as in the proof of @thm:kmc-single-mst. Let $\Gamma$ be the components of $F_{n-k} = \{e_1, \dots, e_{n-k}\}$, the $k$ clusters of single linkage. The proof shows that $e_{n-k+1}$ is the shortest edge between two components of $F_{n-k}$. So the spacing of $\Gamma$ is the length of $e_{n-k+1}$, the $(k - 1)$-th longest edge of $F_{n-1}$.

Let $\Gamma' \ne \Gamma$ be another partition into $k$ nonempty clusters. If each cluster of $\Gamma$ lay inside one cluster of $\Gamma'$, then $\Gamma$ would refine $\Gamma'$, and with the same number of clusters $\Gamma = \Gamma'$. So some cluster of $\Gamma$ meets two clusters of $\Gamma'$. This cluster is a tree with edges from $F_{n-k}$, and one of its edges joins two clusters of $\Gamma'$. The edge is shorter than $e_{n-k+1}$, so the spacing of $\Gamma'$ is smaller than that of $\Gamma$. Kleinberg and Tardos use this argument [@kleinberg2006].
:::

::: solution exr:kmc-lance-williams
1. Write $s = d(A, C)$ and $t = d(B, C)$. Complete linkage: the pairs between $A \cup B$ and $C$ are those between $A$ and $C$ and those between $B$ and $C$, so $d(A \cup B, C) = \max(s, t) = \frac12 s + \frac12 t + \frac12 \lvert s - t \rvert$. Average linkage: the sum over the pairs between $A \cup B$ and $C$ is $a c \, s + b c \, t$, and there are $(a + b) c$ pairs. So $d(A \cup B, C) = \frac{a s + b t}{a + b}$.
2. Let $m$ be the mean of $A \cup B$. The proof of @thm:kmc-lance-williams gives
$$ \lVert m - \bar c \rVert^2 = \frac{a}{a + b} \lVert \bar a - \bar c \rVert^2 + \frac{b}{a + b} \lVert \bar b - \bar c \rVert^2 - \frac{ab}{(a + b)^2} \lVert \bar a - \bar b \rVert^2 , $$
which is @eq:kmc-lance-williams with the given coefficients.
3. All three pairs have $d = 1$, so the first merge is at the height 1, say of $A$ and $B$. By part 2 the dissimilarity of $A \cup B$ and $C$ is $\frac12 + \frac12 - \frac14 = \frac34$, the squared height of the triangle. So the second merge is lower than the first, and the heights cannot be drawn as a tree with increasing heights.
:::

::: solution exr:kmc-plusplus
Write $W(U) = \sum_{A \subseteq U} W(A)$ over the uncovered clusters, $\varphi = \varphi_C(M) + \varphi_U(M)$, and $\varphi_A = \varphi_A(M)$. Since adding centres never raises a cost, all costs below are at most their values for $M$.

For $t = 0$ the claim reads $\varphi \le \varphi_C + 8 W(U) + \varphi_U$, which holds. For $t = u = 1$, the new centre lies in the uncovered cluster with the probability $\varphi_U / \varphi$, and then @lem:kmc-uncovered-cluster bounds the expected cost by $\varphi_C + 8 W(U)$. Otherwise the cost is at most $\varphi$. So the expected cost is at most $\varphi_C + 8 W(U) + \frac{\varphi_C}{\varphi} \varphi \le 2 \bigl( \varphi_C + 8 W(U) \bigr)$, and $1 + H_1 = 2$.

For the step, assume the claim for $(t - 1, u)$ and $(t - 1, u - 1)$. The first new centre lies in $C$ with the probability $\varphi_C / \varphi$. Then $u$ stays, and the claim for $(t - 1, u)$ gives at most $\bigl( \varphi_C + 8 W(U) \bigr) (1 + H_{t-1}) + \frac{u - t + 1}{u} \varphi_U$. The first new centre lies in the uncovered cluster $A$ with the probability $\varphi_A / \varphi$. Then $A$ becomes covered, its expected new cost is at most $8 W(A)$ by @lem:kmc-uncovered-cluster, and the uncovered points cost at most $\varphi_U - \varphi_A$. The claim for $(t - 1, u - 1)$ gives at most $\bigl( \varphi_C + 8 W(U) \bigr) (1 + H_{t-1}) + \frac{u - t}{u - 1} (\varphi_U - \varphi_A)$. By the inequality of the power means, $\sum_A \varphi_A^2 \ge \varphi_U^2 / u$, so
$$ \sum_{A} \frac{\varphi_A}{\varphi} (\varphi_U - \varphi_A) \le \frac{\varphi_U^2}{\varphi} \cdot \frac{u - 1}{u} . $$
Add the two cases. With $\varphi_C + \varphi_U = \varphi$ the result is at most
$$ \bigl( \varphi_C + 8 W(U) \bigr) (1 + H_{t-1}) + \frac{u - t}{u} \varphi_U + \frac{\varphi_C \, \varphi_U}{u \, \varphi} . $$
The last term is at most $\varphi_C / u \le \varphi_C / t$, and $H_{t-1} + \frac1t = H_t$. This proves the claim.

For the theorem, let the first centre lie in the optimal cluster $A$. By @lem:kmc-first-centre its expected cost is $2 W(A)$. Apply the claim with $t = u = k - 1$ and $C = A$:
$$ E \, \varphi(M) \le \bigl( 2 W(A) + 8 W_k - 8 W(A) \bigr) (1 + H_{k-1}) \le 8 W_k (1 + H_{k-1}) . $$
Finally $H_{k-1} \le 1 + \ln k$ gives $8 (\ln k + 2) W_k$.
:::

::: solution exr:kmc-kleinberg
Let $f$ be scale invariant and consistent. Suppose that $\Gamma_0 = f(d_0)$ is a proper refinement of $\Gamma_1 = f(d_1)$. Choose $\varepsilon$ with $0 < \varepsilon \le \min d_0 / \max d_0$ and $L \ge \max d_1 / \min d_1$, over the pairs $i \ne j$. Let $d(i, j) = \varepsilon$ for $i$ and $j$ in one cluster of $\Gamma_0$. Let $d(i, j) = 1$ for $i$ and $j$ in one cluster of $\Gamma_1$ but in different clusters of $\Gamma_0$. Let $d(i, j) = L$ for $i$ and $j$ in different clusters of $\Gamma_1$.

By scale invariance $f(\beta d_0) = \Gamma_0$ with $\beta = 1 / \max d_0$, and all values of $\beta d_0$ lie in $[\varepsilon, 1]$. Inside the clusters of $\Gamma_0$, $d = \varepsilon \le \beta d_0$, and between them $d \ge 1 \ge \beta d_0$. So consistency gives $f(d) = \Gamma_0$.

Also $f(\alpha d_1) = \Gamma_1$ with $\alpha = 1 / \min d_1$, and all values of $\alpha d_1$ lie in $[1, L]$. Inside the clusters of $\Gamma_1$, $d \le 1 \le \alpha d_1$, and between them $d = L \ge \alpha d_1$. So consistency gives $f(d) = \Gamma_1 \ne \Gamma_0$, a contradiction.

With $n \ge 2$ the partition into single points is a proper refinement of the partition with one cluster. A rich function would have both in its range, which the first part rules out.
:::

::: solution exr:kmc-seeding-compute
The program finds $W^* = 130.36$ and $\Delta = 18.13$, so $\Delta^2 = 328.82 > 2 W^* = 260.72$. Uniform seeds give the mean ratio 63.56 and the worst 176.34, with 4 runs at $W^*$. The k-means++ seeds give the mean ratio 2.160 and the worst 22.57, with 94 runs at $W^*$. Before Lloyd's algorithm the seeds have the mean ratios 243.65 for uniform seeds and 4.286 for k-means++. The test `TestKnownOptimum` checks these numbers.
:::

::: solution exr:kmc-iris-kmeans
The table has the rows $(50, 0, 0)$, $(0, 48, 14)$ and $(0, 2, 36)$ against setosa, versicolor and virginica, so 16 flowers are misplaced. The adjusted Rand index is 0.7302 and $W = 78.85$, below the Ward cut with $W = 79.30$. The test `TestIris` checks these numbers.
:::

::: solution exr:kmc-raw-penguins
The table has the rows $(112, 52, 1)$, $(39, 16, 52)$ and $(0, 0, 70)$ against Adelie, Chinstrap and Gentoo, with the sizes 165, 107 and 70. So 144 birds are misplaced, and the adjusted Rand index is 0.3191. The mean body masses are 3518, 4449 and 5435 g. The body mass has the variance $6.43 \cdot 10^5$, against 198 or less for the other columns, so it makes almost all of the squared distances. The clusters are three bands of body mass, and they cut across the species. The test `TestPenguinExercises` checks these numbers.
:::

::: solution exr:kmc-penguins-two
The table has the rows $(151, 68, 0)$ and $(0, 0, 123)$ against Adelie, Chinstrap and Gentoo. The Adelie and Chinstrap birds share a cluster, so 68 birds are misplaced. The adjusted Rand index is 0.6551, $W = 564.05$ and the silhouette coefficient is 0.5315, the largest over $k = 2, \dots, 8$. The test `TestPenguinExercises` checks the first three numbers.
:::

::: solution exr:kmc-lean-midpoint
```lean
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

theorem kmc_midpoint (a b c : ℝ) :
    (a - c) ^ 2 + (b - c) ^ 2 = (a - (a + b) / 2) ^ 2 + (b - (a + b) / 2) ^ 2 + 2 * ((a + b) / 2 - c) ^ 2 := by
  ring
```
Both sides are polynomials in $a$, $b$ and $c$ with rational coefficients, and they expand to the same normal form. The tactic `ring` computes these normal forms in the field $\mathbb{R}$, where division by 2 is multiplication by the inverse of 2. Since $2 (m - c)^2 \ge 0$, with equality only at $c = m$, the identity shows that $m$ gives the least sum, the case of two points of @prop:kmc-mean.
:::
