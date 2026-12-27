---
title: Cuts from the structure
---

Chapter 1 has a small knapsack: five things with the weights $7, 4, 6, 3, 8$, the values $36, 23, 29, 14, 41$ and the limit 15. As a 0/1 program it is
$$ \max 36x_1 + 23x_2 + 29x_3 + 14x_4 + 41x_5 \quad \text{subject to} \quad 7x_1 + 4x_2 + 6x_3 + 3x_4 + 8x_5 \le 15 . $$ {#eq:tuni-knapsack}
Its relaxation takes the things with the best value per kilogram first (@prop:grd-fractional-knapsack). It takes the things 1 and 2 and half of the thing 5, with the value $79.5$. But the things 1, 2 and 5 weigh 19 together, so no whole solution has all three:
$$ x_1 + x_2 + x_5 \le 2 . $$
The point $(1, 1, 0, 0, \frac12)$ violates this. We found the cut without any weights for the rows. We only looked at what the row *means*.

## Covers

In this section the row is $ax \le b$ with integers $0 \le a_j \le b$, so each thing fits when it is the only one. Let $K$ be the set of the $x \in \{0, 1\}^n$ with $ax \le b$, and for a set $J$ of things let $K_J$ be the set of the $x \in K$ with $x_j = 0$ for $j \notin J$. The point 0 and the unit vectors $e_j$, $j \in J$, are in $K_J$. So the polytope $\operatorname{conv} K_J$ has the dimension $\lvert J \rvert$.

::: proposition prop:tuni-cover-inequality (Cover inequalities) {lean="none: Mathlib has no knapsack polytope"}
Let $C$ be a *cover*, that is, a set of things with $\sum_{j \in C} a_j > b$. Then the **cover inequality**
$$ \sum_{j \in C} x_j \le \lvert C \rvert - 1 $$ {#eq:tuni-cover}
holds for all $x \in K$. If each proper subset of $C$ fits, then @eq:tuni-cover defines a facet of $\operatorname{conv} K_C$.
:::

::: proof
If the inequality fails, then $x_j = 1$ for all $j \in C$, and $ax > b$. Now let each proper subset of $C$ fit. For $i \in C$ the incidence vector of $C \setminus \{i\}$ is in $K_C$ and satisfies the inequality with equality. These $\lvert C \rvert$ points are $\chi^C - e_i$, and they are affinely independent, since the vectors $e_i$ are. So the face has the dimension $\lvert C \rvert - 1$.
:::

We call $C$ a *smallest cover* if each proper subset fits. The example has seven of them:
$$ \{1, 2, 3\}, \ \{1, 3, 4\}, \ \{1, 2, 5\}, \ \{1, 3, 5\}, \ \{2, 3, 5\}, \ \{1, 4, 5\}, \ \{3, 4, 5\} . $$
@fig:tuni-cover shows the things 1, 2 and 5 only. The inequality of the weights cuts the corner of the cube at a slant and makes corners that are not whole. The cover inequality passes through three whole points.

::: figure fig:tuni-cover {fig=c7-tuni-cover width=0.92}
The points $(x_1, x_2, x_5)$ of the cube. Left: with the row $7x_1 + 4x_2 + 8x_5 \le 15$ there are the corners $(1, 1, \frac12)$ and $(\frac37, 1, 1)$. Right: with $x_1 + x_2 + x_5 \le 2$ all corners are whole.
:::

How do we find a violated cover inequality? Write @eq:tuni-cover as $\sum_{j \in C} (1 - x_j) \ge 1$. For a point $x$ we look for a cover with the smallest sum of the numbers $1 - x_j \ge 0$. This is another knapsack problem: the costs are $1 - x_j$, and the weight must be at least $b + 1$. A table over the weights $0, \dots, b + 1$ solves it with $O(nb)$ additions, as in @thm:dyp-knapsack. So the separation problem (@def:pldy-separation-problem) is easy for a small limit $b$.

## Lifting

The cover $\{1, 3, 5\}$ gives $x_1 + x_3 + x_5 \le 2$. Can the thing 2 join it? If we take the thing 2, there is room for $15 - 4 = 11$. Then only one of the things 1, 3, 5 fits. So even $x_1 + x_2 + x_3 + x_5 \le 2$ is valid. The new inequality is stronger, and it cost us one small knapsack problem.

::: proposition prop:tuni-lifting (Lifting) {lean="none: Mathlib has no knapsack polytope"}
Let $\alpha x \le \beta$ hold on $K_J$, where $\alpha_j = 0$ for $j \notin J$. Let $k \notin J$ and
$$ z = \max \{\alpha x : x \in K_J, \ ax \le b - a_k\} . $$
Then $\alpha x + \gamma x_k \le \beta$ holds on $K_{J \cup \{k\}}$ if and only if $\gamma \le \beta - z$. If $\alpha x \le \beta$ defines a facet of $\operatorname{conv} K_J$, then with $\gamma = \beta - z$ the new inequality defines a facet of $\operatorname{conv} K_{J \cup \{k\}}$.
:::

::: proof
For points with $x_k = 0$ the new inequality is the old one. The points with $x_k = 1$ are $x + e_k$ with $x \in K_J$ and $ax \le b - a_k$. The inequality holds for all of them if and only if $z + \gamma \le \beta$. The maximum exists, since $x = 0$ is allowed.

For the second part, the facet contains $\lvert J \rvert$ affinely independent points of $K_J$, because a facet of the hull of a finite set is the hull of some of its points. They satisfy the new inequality with equality. If $x$ attains $z$, then $x + e_k$ does so too, and it is affinely independent of the others, because only its entry $k$ is not 0. So the new face has at least the dimension $\lvert J \rvert$. It is not the whole polytope, because $\alpha \neq 0$. So it is a facet.
:::

We begin with $J = C$ and add the other things one after the other. In the end we have a facet of $\operatorname{conv} K$. The result depends on the order. For $C = \{1, 3, 5\}$ we get
$$ x_1 + x_2 + x_3 + x_5 \le 2 \ \text{ (first 2, then 4)}, \qquad x_1 + x_3 + x_4 + x_5 \le 2 \ \text{ (first 4, then 2)} . $$
Coefficients larger than 1 occur too. For the weights $4, 6, 3, 5, 8$, the limit 11 and the cover $\{1, 2, 4\}$ the order 5, 3 gives $x_1 + x_2 + x_4 + 2x_5 \le 2$.

## Cliques and odd cycles

Let $G = (V, E)$ be a graph without loops. The independent sets of $G$ are the solutions of $x_u + x_v \le 1$ for all edges $uv$ with $x \in \{0, 1\}^V$. The point with all entries $\frac12$ satisfies the relaxation, so its value is at least $\frac12 \lvert V \rvert$, even for a complete graph, where the best set has one vertex. The structure gives better inequalities:

- If the vertices of $Q$ are pairwise adjacent, then $x(Q) \le 1$, since an independent set has at most one vertex in $Q$. This is a *clique inequality*.
- If $C$ is a cycle with $2k + 1$ vertices, then $x(V(C)) \le k$. This is an *odd cycle inequality*. We get it by one rounding from the edges of $C$ with the weights $\frac12$.

In @exr:tuni-clique-rounds you get the clique inequalities by several rounds. In @exr:tuni-odd-cycles you separate the odd cycle inequalities with shortest paths. For the clique inequalities the separation is NP-hard. If all entries of $x$ are $\frac1k$, the question is if $G$ has more than $k$ pairwise adjacent vertices, that is, if the complement of $G$ has an independent set of this size (@prop:ckl-independent-set).

::: pitfall pit:tuni-cover (A cover belongs to one row)
A cover inequality is valid for the whole program, because each row of the program must hold. But a lifted coefficient is computed for one row and for *all* unknowns that are still free. If some unknowns were fixed before the lifting, the inequality is valid only for the points with these fixed values.
:::

::: check chk:tuni-valid
1. Which cover inequality does the point $(\frac57, 1, 1, 0, 0)$ violate?
2. Lift the cover inequality of $\{1, 2, 3\}$ with the thing 5.
3. Why must each thing fit if we want $\operatorname{conv} K$ to have the dimension $n$?
4. Which inequality of a cycle with three vertices is a clique inequality and an odd cycle inequality?
:::
