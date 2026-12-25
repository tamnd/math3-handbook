---
title: Exercises
---

::: exercise exr:kmc-lloyd-hand {level=1}
Six points in the plane are $A = (0, 0)$, $B = (2, 0)$, $C = (0, 2)$, $D = (6, 0)$, $E = (6, 2)$ and $F = (8, 2)$. Run Lloyd's algorithm with $k = 2$ from the centres $A$ and $B$. Give the clusters, the means and $W$ after each update step, and say when the algorithm stops.
:::

::: exercise exr:kmc-wcss-hand {level=1}
Six points on the line sit at 1, 2, 3, 7, 8 and 12. Find the within-cluster sum of squares of the partitions $\{1, 2, 3\}, \{7, 8\}, \{12\}$ and $\{1, 2, 3\}, \{7, 8, 12\}$. Check the second value by @eq:kmc-pairs.
:::

::: exercise exr:kmc-silhouette-hand {level=1}
Five points on the line form the clusters $\{1, 2, 3\}$ and $\{7, 8\}$. Find the silhouettes $s(i)$ of the points 3 and 7.
:::

::: exercise exr:kmc-mean-gradient {level=2}
Give a second proof of @prop:kmc-mean. Show that $f(c) = \sum_i \lVert y_i - c \rVert^2$ has the gradient $2 \sum_i (c - y_i)$ and the Hessian $2 m I$. Conclude that $f$ is strictly convex with its only critical point at $\bar y$, and find $f(c) - f(\bar y)$ from the Taylor expansion.
:::

::: exercise exr:kmc-move-point {level=2}
Let $A$ and $B$ be disjoint clusters with $a \ge 2$ and $b \ge 1$ points and the means $\bar a$ and $\bar b$, and let $x$ be a point of $A$.

1. Use @prop:kmc-ward to show that moving $x$ from $A$ to $B$ changes $W$ by
$$ \frac{b}{b + 1} \lVert x - \bar b \rVert^2 - \frac{a}{a - 1} \lVert x - \bar a \rVert^2 . $$
2. Let the partition be optimal. Show that $\lVert x - \bar b \rVert > \lVert x - \bar a \rVert$ when $x \ne \bar a$. So each point lies strictly inside the Voronoi cell of its own mean, more strictly than @prop:kmc-voronoi says.
:::

::: exercise exr:kmc-ward-pairs {level=2}
Give a second proof of @prop:kmc-ward from @eq:kmc-pairs. Split the double sum over $A \cup B$ into the pairs inside $A$, the pairs inside $B$ and the pairs between them, and find the last part by @eq:kmc-mean.
:::

::: exercise exr:kmc-ari-self {level=2}
Show that $\operatorname{ARI}(\mathcal{U}, \mathcal{U}) = 1$ for each partition $\mathcal{U}$ of $n \ge 2$ points into at least two clusters, not all of one point. Then show the converse: if $\operatorname{ARI}(\mathcal{U}, \mathcal{V}) = 1$ and the denominator of @eq:kmc-ari is not 0, then $\mathcal{U} = \mathcal{V}$.
:::

::: exercise exr:kmc-lloyd-ties {level=3}
This exercise is about the limits of @thm:kmc-lloyd-terminates.

1. Show that the number of steps is at most the number $S(n, 1) + \dots + S(n, k)$ of partitions into at most $k$ clusters.
2. Three points on the line sit at 0, 2 and 3. Show that the partition $\{0, 2\}, \{3\}$ with the centres 1 and 3 is stable under Lloyd's algorithm. Show that $\varphi(1, 3 - \varepsilon) < \varphi(1, 3)$ for small $\varepsilon > 0$, so the centres are not a local minimum of $\varphi$. Which assumption of part 3 of the theorem fails?
3. Run Lloyd's algorithm from the centres 1 and $3 - \varepsilon$, and find where it stops.
:::

::: exercise exr:kmc-first-centre-median {level=3}
This exercise varies @lem:kmc-first-centre.

1. The k-median problem uses distances in place of squared distances. Let $A$ be a nonempty set of points, and $c^*$ a point with the least $\sum_{i \in A} \lVert x_i - c \rVert$. Let $a$ be chosen uniformly from $A$. Show that $E \sum_{i \in A} \lVert x_i - x_a \rVert \le 2 \sum_{i \in A} \lVert x_i - c^* \rVert$.
2. Let $k = 1$. Show that k-means++ seeding has $E \, \varphi(M) = 2 W_1$, and that Lloyd's algorithm reaches $W_1$ after one update step.
:::

::: exercise exr:kmc-single-spacing {level=3}
The spacing of a partition into $k \ge 2$ clusters is the least distance $e_{il}$ over the pairs of points in different clusters. Let the distances be distinct. Show that the $k$ clusters of single linkage have the largest spacing among all partitions into $k$ clusters. Show that this spacing is the length of the $(k-1)$-th longest edge of the minimum spanning tree. Use @thm:kmc-single-mst.
:::

::: exercise exr:kmc-lance-williams {level=3}
1. Prove @thm:kmc-lance-williams for complete and average linkage.
2. Centroid linkage uses $d(A, B) = \lVert \bar a - \bar b \rVert^2$. Show that it satisfies @eq:kmc-lance-williams with $\alpha_A = \frac{a}{a + b}$, $\alpha_B = \frac{b}{a + b}$, $\beta = -\frac{ab}{(a + b)^2}$ and $\gamma = 0$.
3. Show that the heights of centroid linkage can decrease, with three points at the corners of an equilateral triangle of side 1.
:::

::: exercise exr:kmc-plusplus {level=4 source=arthur2007}
Prove @thm:kmc-plusplus. Fix an optimal partition $\mathcal{A}$, and call a cluster of $\mathcal{A}$ covered when a centre lies in it. Let $M$ be the centres so far, with $u > 0$ uncovered clusters. Let $U$ be the indices of the points in the uncovered clusters, and $C$ the other indices. Add $t \le u$ centres by $D^2$ sampling, and call the new set of centres $M'$. Show by induction on $t$ and $u$ that
$$ E \, \varphi(M') \le \Bigl( \varphi_C(M) + 8 \sum_{A \subseteq U} W(A) \Bigr) (1 + H_t) + \frac{u - t}{u} \, \varphi_U(M) , $$
where the sum runs over the uncovered clusters $A$ and $H_t = 1 + \frac12 + \dots + \frac1t$. Then apply the claim after the first centre with $t = u = k - 1$, and use @lem:kmc-first-centre.
:::

::: exercise exr:kmc-kleinberg {level=4 source=kleinberg2002}
Prove @thm:kmc-kleinberg. Show first that if $f$ is scale invariant and consistent, then no partition $\Gamma_0 = f(d_0)$ is a proper refinement of another partition $\Gamma_1 = f(d_1)$. Build one distance function to which consistency applies from both $\Gamma_0$ and $\Gamma_1$. Then use richness with the partition into single points and the partition with one cluster.
:::

::: exercise exr:kmc-seeding-compute {level=2 compute=true}
Use the nine groups of @sec:kmc-plusplus, with the generator `NewRng(20261221)` of the package `cluster` and the function `DiscGroups`. Find $W^*$ and the least distance $\Delta$ between points of different groups, and check $\Delta^2 > 2 W^*$. With the generator `NewRng(5)`, run Lloyd's algorithm 100 times from uniform seeds and then 100 times from k-means++ seeds. For each seeding print the mean and the worst ratio of the final cost to $W^*$, and the number of runs that reach $W^*$. Also print the mean ratio of the cost of the seeds before Lloyd's algorithm.
:::

::: exercise exr:kmc-iris-kmeans {level=1 compute=true}
Run k-means with $k = 3$ on the 150 iris flowers in cm, as the best of 20 runs with k-means++ seeds and the generator `NewRng(3)`. Print the table of clusters against species, the number of misplaced flowers, the adjusted Rand index and $W$. Compare $W$ with the Ward cut of @sec:kmc-hierarchical.
:::

::: exercise exr:kmc-raw-penguins {level=2 compute=true}
Run k-means with $k = 3$ on the raw measurements of the 342 penguins, without standardizing, as the best of 20 runs with the generator `NewRng(1)`. Print the table of clusters against species, the number of misplaced birds, the adjusted Rand index and the mean body mass of each cluster. Explain the result from the variances of the columns.
:::

::: exercise exr:kmc-penguins-two {level=1 compute=true}
Run k-means with $k = 2$ on the standardized penguins, as the best of 20 runs with the generator `NewRng(1)`. Print the table of clusters against species, the number of birds misplaced against the three species, the adjusted Rand index and the silhouette coefficient. Which species share a cluster?
:::

::: exercise exr:kmc-lean-midpoint {level=2 lean=true}
In Lean with Mathlib, prove the identity behind @prop:kmc-mean for two numbers $a$ and $b$ with the midpoint $m = (a + b)/2$:
$$ (a - c)^2 + (b - c)^2 = (a - m)^2 + (b - m)^2 + 2 (m - c)^2 . $$
So the midpoint gives the least sum of squared distances to $a$ and $b$. The tactic `ring` proves identities of commutative rings.

```lean
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

theorem kmc_midpoint (a b c : ℝ) :
    (a - c) ^ 2 + (b - c) ^ 2 = (a - (a + b) / 2) ^ 2 + (b - (a + b) / 2) ^ 2 + 2 * ((a + b) / 2 - c) ^ 2 := by
  sorry
```
:::

::: lean exr:kmc-lean-midpoint
:::

## Talk about it

- The silhouette picks two clusters of penguins, the gap statistic five and the species say three. Which would you report to a biologist, and how would you explain the others?
- k-means on the raw penguins finds groups of body mass. Is that a wrong answer, or the right answer to another question?
- Kleinberg's theorem says that each clustering method gives up scale invariance, richness or consistency. Which property would you give up for the penguins, and which for the rings?
