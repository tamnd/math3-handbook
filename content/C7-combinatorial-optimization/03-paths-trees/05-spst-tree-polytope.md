---
title: The polytope of the spanning trees
---

The surveyors of the eight towns have a cheapest network with 31 km. They ask for a proof on one page, without the algorithm. Here is one. The towns B, D, E, G and H together have the roads BE, BH, DE, DG and EH, and each has 4 km. A tree has at most four roads among five towns. All other roads have at least 5 km. A tree has seven roads, so its cost is at least $7 \cdot 5 - 4 \cdot 1 = 31$.

This proof has a number for a set: each road pays 5, and each road inside the set BDEGH gets 1 back. We shall see that *each* cheapest tree has a proof of this kind, and that Kruskal's algorithm finds it.

## The inequalities

In this section $G = (V, E)$ is a connected graph with $n \ge 1$ vertices. Parallel edges and loops are allowed. For $U \subseteq V$ let $E[U]$ be the set of the edges with both ends in $U$. A forest has at most $\lvert U \rvert - 1$ edges in $E[U]$, if $U$ is not empty. This is @prop:tree-forest-edges for the forest on $U$. So the incidence vector $x = \chi^T$ of a spanning tree $T$ satisfies
$$ x \ge 0, \qquad x(E[U]) \le \lvert U \rvert - 1 \ \ (\emptyset \ne U \subsetneq V), \qquad x(E) = n - 1 . $$ {#eq:spst-tree-system}

::: theorem thm:spst-tree-polytope (Edmonds: the spanning tree polytope) {lean="none: Mathlib has no polytopes of spanning trees; checked by the Go tests"}
Let $G$ be a connected graph. The convex hull of the incidence vectors of the spanning trees of $G$ is the set of the solutions $x \in \mathbb{R}^E$ of @eq:spst-tree-system. It is called the **spanning tree polytope**.
:::

The proof looks at the dual of $\min cx$ over @eq:spst-tree-system. It has a number $z_U$ for each nonempty set $U$. For $U \ne V$ the constraint is $\le$ in a minimum problem, so $z_U \le 0$. The number $z_V$ is free. The dual program is
$$ \max \sum_U (\lvert U \rvert - 1) z_U \quad \text{subject to} \quad \sum_{U : \, e \in E[U]} z_U \le c_e \ \ (e \in E), \quad z_U \le 0 \ \ (U \ne V) . $$ {#eq:spst-tree-dual}
In the proof of the surveyors $z_V = 5$ and $z_U = -1$ for $U = \{B, D, E, G, H\}$. All other numbers are 0.

::: proof
Let $P$ be the convex hull and $Q$ the set of the solutions. We have seen $P \subseteq Q$. If $n = 1$, then $x(E) = 0$ and $x \ge 0$ force $x = 0$, so $Q = P = \{0\}$. Let $n \ge 2$. We show in two steps that $\min \{cx : x \in Q\}$ is attained by a spanning tree for each real $c$. Then we prove $Q \subseteq P$.

*A dual solution from Kruskal's algorithm.* First let $G$ have no loops. Let the algorithm take the edges $f_1, \dots, f_{n-1}$ in this order, so $c(f_1) \le \dots \le c(f_{n-1})$. Let $T$ be the tree, and let $U_i$ be the set of the vertices that are connected with $f_i$ by the edges $f_1, \dots, f_i$. So $U_i$ is the component that $f_i$ creates by joining two smaller ones. Each $U_i \ne V$ is later part of a larger component. Let $p(i)$ be the smallest $j > i$ with $U_i \subseteq U_j$. Put
$$ z_{U_{n-1}} = z_V = c(f_{n-1}), \qquad z_{U_i} = c(f_i) - c(f_{p(i)}) \ \ (i < n - 1), $$ {#eq:spst-kruskal-dual}
and $z_U = 0$ for all other sets. Since $p(i) > i$, we have $z_{U_i} \le 0$ for $i < n - 1$.

Let $e$ be an edge, and let $U_i$ be the first set that contains both ends of $e$. The sets that contain $U_i$ and are not $U_i$ itself are $U_{p(i)}, U_{p(p(i))}, \dots, V$. Any two of the sets $U_j$ are nested or disjoint, so no other $U_j$ contains both ends of $e$. The sum telescopes:
$$ \sum_{U : \, e \in E[U]} z_U = \bigl( c(f_i) - c(f_{p(i)}) \bigr) + \bigl( c(f_{p(i)}) - c(f_{p(p(i))}) \bigr) + \dots + c(f_{n-1}) = c(f_i) . $$ {#eq:spst-tree-telescope}
Before the step with $f_i$ the ends of $e$ were in different components. So $e$ had not been looked at before, or $e = f_i$. The algorithm takes the edges in the order of their costs. Hence $c(f_i) \le c_e$, and $z$ is feasible. For $e = f_i$ there is equality. The tree $T$ has exactly $\lvert U_i \rvert - 1$ edges in $E[U_i]$, since $U_i$ is connected by edges of $T$. So
$$ c(T) = \sum_{e \in T} \ \sum_{U : \, e \in E[U]} z_U = \sum_U z_U \lvert T \cap E[U] \rvert = \sum_U (\lvert U \rvert - 1) z_U . $$
By weak duality (@prop:pldy-duality) $\chi^T$ is optimal in $Q$ and $z$ is optimal in the dual program.

*Loops.* If $e$ is a loop at $v$, then @eq:spst-tree-system for $U = \{v\}$ gives $x_e = 0$. So the loops change nothing in $Q$, and none of them is in a tree. (In the dual program the number $z_{\{v\}}$ has the factor $\lvert U \rvert - 1 = 0$. Make it negative enough for the loops at $v$.)

*$Q \subseteq P$.* The polytope $P$ is the solution set of finitely many inequalities $ax \le \beta$ (@prop:cvxs-minkowski-weyl-bounded). For each of them, the maximum of $ax$ over $Q$ is attained by a spanning tree, by the first step with $c = -a$. The spanning trees are in $P$, so this maximum is at most $\beta$. Hence each $x \in Q$ satisfies all inequalities of $P$.
:::

The proof gives two results for the price of one. First, it shows again that Kruskal's algorithm is correct, now with a certificate. The proof of @thm:kruskal-correct is for graphs without parallel edges, and it is the same with them. Second, our proof gives a complete list of inequalities. The corners of the polytope are exactly the vectors $\chi^T$, by @prop:pldy-linear-over-hull. If the costs are integers, then the numbers @eq:spst-kruskal-dual are integers too. So the system @eq:spst-tree-system is totally dual integral (@def:pldy-tdi). This is a second way to the theorem, by @thm:pldy-edmonds-giles.

::: example ex:spst-tree-dual (The map)
Let the algorithm take the roads in the order BE, BH, DG, DE, AB, BC, CF. It creates the sets of the table.

| road | cost | new set | next set | $z_U$ |
| --- | --- | --- | --- | --- |
| BE | 4 | B, E | B, E, H | $4 - 4 = 0$ |
| BH | 4 | B, E, H | B, D, E, G, H | $4 - 4 = 0$ |
| DG | 4 | D, G | B, D, E, G, H | $4 - 4 = 0$ |
| DE | 4 | B, D, E, G, H | A, B, D, E, G, H | $4 - 5 = -1$ |
| AB | 5 | A, B, D, E, G, H | all but F | $5 - 5 = 0$ |
| BC | 5 | all but F | all | $5 - 5 = 0$ |
| CF | 5 | all | | $5$ |

The value is $4 \cdot (-1) + 7 \cdot 5 = 31$. This is the proof of the surveyors. @fig:spst-tree-dual shows the sets as a tree.
:::

::: figure fig:spst-tree-dual {fig=c7-spst-tree-dual width=0.95}
Kruskal's algorithm on the map and its dual solution. Left: the edges of the cheapest tree are thick, and the closed curve is around the set BDEGH. Right: the sets that the algorithm creates, each below the set that takes it up, with their numbers $z_U$. Only two numbers are not 0.
:::

Here is the whole algorithm. The two sides of an edge that joins two components pay its cost back, and the new set gets it. A single vertex has the factor 0, so the program does not store it.

```go file=examples/C7/paths/trees.go region=dual
for _, i := range order {
    e := edges[i]
    if &comp[e.U][0] == &comp[e.V][0] {
        continue // both ends are in the same component
    }
    for _, v := range []int{e.U, e.V} { // the two sets below the new one get their final numbers
        if at[v] >= 0 {
            t.Sets[at[v]].Times -= e.Cost
        }
    }
    set := append(append([]int{}, comp[e.U]...), comp[e.V]...)
    sort.Ints(set)
    for _, v := range set {
        comp[v], at[v] = set, len(t.Sets)
    }
    t.Edges, t.Sets = append(t.Edges, i), append(t.Sets, Cut{set, e.Cost})
}
```

::: pitfall pit:spst-tree-box (Bounds for single edges are not enough)
It is tempting to use only $0 \le x \le 1$ and $x(E) = n - 1$. Take a triangle and one more edge from a corner of it to a fourth vertex. The three edges of the triangle have $x = 1$ and the last edge has $x = 0$. This vector satisfies the short system, and it is no spanning tree. The inequality for the triangle, $x(E[U]) \le 2$, excludes it.
:::

The system has $2^n - 2$ inequalities for the sets $U$. No program writes them all down. But the largest value of $x(E[U]) - \lvert U \rvert$ over the nonempty sets can be found with cuts, so there is a fast answer to the separation problem (@def:pldy-separation-problem). Many of the inequalities are not needed. @exr:spst-tree-facets asks which ones are.

::: check chk:spst-tree-polytope
1. The vector $x$ has the value 1 on BE, BH, EH, DG, AB, BC and CF and the value 0 on the other roads. Which inequality does it violate?
2. The road FG now has 4 km. Find a cheapest tree and a dual solution with two sets.
3. Why is no upper bound $x_e \le 1$ in @eq:spst-tree-system?
:::
