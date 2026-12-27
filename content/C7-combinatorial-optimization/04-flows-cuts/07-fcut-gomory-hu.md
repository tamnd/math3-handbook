---
title: All smallest cuts in one tree
---

In @sec:fcut-opening a tree with seven edges told us all 28 numbers. But we made it from the 28 numbers. Now we build it with seven flow computations. We also ask for more than numbers: each edge of the tree shall show a cut.

In this section and the next one, $G = (V, E)$ is an undirected graph with $n \ge 2$ vertices and capacities $u(e) \ge 0$. Parallel edges are allowed, and $G$ need not be connected. For $U \subseteq V$ let $\delta(U)$ be the set of the edges with exactly one end in $U$. So $\delta(U) = \delta(V \setminus U)$. A *cut between* $x$ and $y$ is a set $U$ that contains exactly one of them, and $\lambda(x, y)$ is the smallest capacity $u(\delta(U))$ of such a set.

## Two cuts that cross

Take two groups of towns on the map, $U = \{B, E, H\}$ and $W = \{A, B\}$. Their capacities are 7 and 18, with the sum 25. The groups cross: B is in both, and each has a town that the other one does not have. Replace them by $U \cap W = \{B\}$ and $U \cup W = \{A, B, E, H\}$. The capacities are 13 and 6, and the sum falls to 19. Or replace them by $U \setminus W = \{E, H\}$ and $W \setminus U = \{A\}$. The capacities are 14 and 9, with the sum 23. The sum can never grow.

::: lemma lem:fcut-cut-submodular (Two inequalities for cuts) {lean="none: exercise exr:fcut-lean-cut proves the first inequality for a finite graph with weights"}
For all sets $U, W \subseteq V$,
$$ u(\delta(U \cap W)) + u(\delta(U \cup W)) \le u(\delta(U)) + u(\delta(W)) , $$ {#eq:fcut-submodular}
$$ u(\delta(U \setminus W)) + u(\delta(W \setminus U)) \le u(\delta(U)) + u(\delta(W)) . $$ {#eq:fcut-posimodular}
:::

::: proof
The two sets divide $V$ into the four parts $U \cap W$, $U \setminus W$, $W \setminus U$ and the rest $R$. Look at an edge $e$ and at the two parts that contain its ends. If both ends are in the same part, $e$ is in none of the cuts. Count for the other edges how often $e$ appears on each side of @eq:fcut-submodular.

| ends of $e$ | right side | left side |
| --- | --- | --- |
| $U \cap W$ and $R$ | 2 | 2 |
| $U \setminus W$ and $W \setminus U$ | 2 | 0 |
| any other two parts | 1 | 1 |

For example, an edge between $U \cap W$ and $U \setminus W$ is in $\delta(W)$ and in $\delta(U \cap W)$, and in no other of the four cuts. Since $u(e) \ge 0$, the first inequality follows. For the second one use $\delta(W) = \delta(V \setminus W)$, and apply @eq:fcut-submodular to $U$ and $V \setminus W$. Their intersection is $U \setminus W$. Their union is the complement of $W \setminus U$, and it has the same cut as $W \setminus U$.
:::

::: figure fig:fcut-uncross {fig=c7-fcut-uncross width=0.95}
Left: two groups of towns that cross, $U = \{B, E, H\}$ with a solid border and the capacity 7, and $W = \{A, B\}$ with a dashed border and the capacity 18. Middle: the intersection $\{B\}$ with 13 and the union $\{A, B, E, H\}$ with 6. The road AH, drawn thick, is in both cuts on the left and in none here. Right: the differences $\{E, H\}$ with 14 and $\{A\}$ with 9. Here the road BC, drawn thick, has disappeared from both cuts.
:::

@fig:fcut-uncross shows the example. The first inequality also holds for the arcs that enter a set, as in @eq:spst-submodular, and for the arcs that leave it. The second one fails for arcs. Let the only arc go from $z$ to $v$, and let $U = \{v, z\}$ and $W = \{z\}$. No arc enters $U$ or $W$, but one arc enters $U \setminus W = \{v\}$.

The next lemma says how smallest cuts use this. Inside of a smallest cut there is always room for the other smallest cuts.

::: lemma lem:fcut-uncross (Smallest cuts that do not cross) {lean="none: Mathlib has no network flows; checked by the Go tests"}
Let $U$ be a smallest cut between two vertices $p$ and $q$, and let $x, y \in U$ with $x \ne y$. Let $W$ be a smallest cut between $x$ and $y$, and replace $W$ by its complement if necessary, so that $W$ does not contain the one of $p$ and $q$ that is outside of $U$. Then $U \cap W$ is a smallest cut between $x$ and $y$ too.
:::

::: proof
Let $p \in U$ and $q \notin U$, so $q \notin W$. Then $U \cup W$ contains $p$ and not $q$. It is a cut between $p$ and $q$, so $u(\delta(U \cup W)) \ge u(\delta(U))$. By @eq:fcut-submodular, $u(\delta(U \cap W)) \le u(\delta(W))$. And $U \cap W$ contains exactly one of $x$ and $y$, because $W$ does and both are in $U$.
:::

## The tree

::: definition def:fcut-gomory-hu-tree (Gomory-Hu tree)
A **Gomory-Hu tree** of $G$ is a tree $T$ with the vertex set $V$ and with this property. For each edge $xy$ of $T$, the two parts of $T$ without $xy$ are the two sides of a smallest cut between $x$ and $y$ in $G$. The *label* of $xy$ is the capacity $\lambda(x, y)$ of this cut.
:::

The edges of $T$ need not be edges of $G$. The following fact shows why such a tree is worth a lot. Let $x$ and $y$ be any two vertices. *Then $\lambda(x, y)$ is the smallest label on the path from $x$ to $y$ in $T$, and the edge with this label shows a smallest cut between $x$ and $y$.* By @eq:fcut-ultra, $\lambda(x, y)$ is at least the smallest label on the path. Each edge of the path separates $x$ from $y$ in $T$, so its cut separates them in $G$, and $\lambda(x, y)$ is at most its label.

On the map the tree is the one of @sec:fcut-opening. @fig:fcut-tree shows it with its seven cuts.

::: figure fig:fcut-tree {fig=c7-fcut-tree width=0.85}
The Gomory-Hu tree of the map. The towns are at their places, and the thick lines are the edges of the tree with their labels. The thin gray lines are the other roads. On this map each edge of the tree is a road, but that is not necessary. The dashed curves are the cuts of the edges CD with 3, AC with 6 and AB with 7.
:::

::: pitfall pit:fcut-only-values (Right numbers, wrong cuts)
A tree can have the right smallest labels on all paths and still show wrong cuts. Take the cycle 1, 2, 3, 4 with four edges of capacity 1. All $\lambda(x, y)$ are 2, so the path 1, 3, 2, 4 with three labels 2 gives all numbers. But without its middle edge it has the parts $\{1, 3\}$ and $\{2, 4\}$, and this cut has the capacity 4. It is no Gomory-Hu tree. The path 1, 2, 3, 4 is one.
:::

## Seven flows

Start with one bag that contains all vertices. In each step take a bag with at least two vertices, and split it in two by a smallest cut. The bags are the vertices of a tree, and in the end each bag has one vertex.

::: algorithm alg:fcut-gomory-hu (Tree of cuts) {lean="none: checked by the Go tests"}
Input: a graph $G$ with $n \ge 2$ vertices and finite capacities $u \ge 0$.

1. Start with a tree with one node, the bag $V$.
2. While some bag $X$ has at least two vertices:
   1. Choose $p \ne q$ in $X$. Without the node $X$ the tree falls into branches. For each branch, contract the union of its bags to one vertex. The vertices of $X$ stay as they are.
   2. Find a smallest cut between $p$ and $q$ in this smaller graph, with the sides $W \ni p$ and $W' \ni q$.
   3. Replace $X$ by two nodes $X \cap W$ and $X \cap W'$, and join them by an edge with the capacity of the cut as its label. Join each branch to the one of the two nodes that is on its side.
3. Return the tree.
:::

::: theorem thm:fcut-gomory-hu (Gomory and Hu) {lean="none: Mathlib has no network flows; checked by the Go tests"}
Each graph $G$ with $n \ge 2$ vertices and capacities $u \ge 0$ has a Gomory-Hu tree. @alg:fcut-gomory-hu finds one with $n - 1$ computations of a largest flow.
:::

::: proof
Each step makes one bag more and needs one flow. So there are $n - 1$ steps, and the result is a tree on $V$. We show that the following holds all the time.

*Invariant.* For each edge of the tree of bags, between the bags $X$ and $Y$, there are vertices $x \in X$ and $y \in Y$ such that the two sides of the edge form a smallest cut between $x$ and $y$ in $G$, and its capacity is the label.

At the end the bags are single vertices, and the invariant is @def:fcut-gomory-hu-tree. At the start there are no edges. Consider a step.

*The cut in the smaller graph is a smallest cut in $G$.* The cuts of the smaller graph are the cuts of $G$ that divide no branch. So we need a smallest cut between $p$ and $q$ in $G$ that divides no branch. Take one, $W$, that divides as few branches as possible, and suppose that it divides the branch $B$. By the invariant $B$ is a side of a smallest cut between some $y \in B$ and $x \in X$. Then $U = V \setminus B$ is one too, and $p, q \in U$. We may assume $y \notin W$, since otherwise we take the complement. By @lem:fcut-uncross, $W \setminus B$ is a smallest cut between $p$ and $q$. It does not divide $B$, and it divides no other branch that $W$ did not divide, because the branches are disjoint. This contradicts the choice of $W$.

*The invariant holds after the step.* For the new edge take $p$ and $q$. An edge that does not touch $X$ keeps its bags and its sides. Now look at an edge between $X$ and a bag $Y$ in the branch $B$. Its sides $B$ and $V \setminus B$ do not change. Let $x \in X$ and $y \in Y$ be its vertices, and let $B \subseteq W$, so the edge now ends in $X \cap W$. The other case is the same with $q$ for $p$. If $x \in W$, nothing changes. If $x \notin W$, we claim that $p$ can replace $x$. The set $B$ is a cut between $p$ and $y$, so $\lambda(p, y) \le u(\delta(B)) = \lambda(x, y)$. For the other direction use @lem:fcut-uncross for the smallest cut $W$ between $p$ and $q$. It gives a smallest cut $Z \subseteq W$ between $p$ and $y$. Neither $q$ nor $x$ is in $Z$.

- If $p \in Z$, then $Z$ is a cut between $p$ and $q$. So $u(\delta(Z)) \ge \lambda(p, q) = u(\delta(W)) \ge \lambda(x, y)$, because $W$ contains $y$ and not $x$.
- If $y \in Z$, then $Z$ is a cut between $y$ and $x$. So $u(\delta(Z)) \ge \lambda(x, y)$.

In both cases $\lambda(p, y) \ge \lambda(x, y)$. So $B$ is a smallest cut between $p$ and $y$, with the same label.
:::

::: example ex:fcut-seven-steps (The tree of the map)
The program always takes the first bag with two towns in alphabetical order.

| step | $p$, $q$ | bag | parts | label |
| --- | --- | --- | --- | --- |
| 1 | A, B | all towns | A, C, D, F, G and B, E, H | 7 |
| 2 | A, C | A, C, D, F, G | A and C, D, F, G | 6 |
| 3 | C, D | C, D, F, G | C and D, F, G | 3 |
| 4 | B, E | B, E, H | B, H and E | 9 |
| 5 | D, F | D, F, G | D and F, G | 4 |
| 6 | F, G | F, G | F and G | 5 |
| 7 | B, H | B, H | B and H | 11 |

After step 5 the bags D and F, G are joined by the label 4, for the towns D and F. Step 6 splits F from G. The branch with D is on the side of G. So the edge now goes from D to G, and it still has the label 4: a smallest cut between D and F is also one between D and G.
:::

The heart of a step in Go has these lines. The slice `class` has the number of the bag of each vertex, and `links` has the edges of the tree.

```go file=examples/C7/flows/gomoryhu.go region=gomory-hu
group := make([]int, n) // the vertex of the contracted graph to which v belongs
for v, c := range class {
    if c == x {
        group[v] = size + v // a vertex of the class x stays as it is
    } else {
        group[v] = branch[c] // each branch of the tree at x becomes one vertex
    }
}
var small []Edge
for _, e := range edges {
    small = append(small, Edge{group[e.U], group[e.V], e.Cap})
}
r, _, _ := Dinitz(TwoWays(size+n, small), size+p, size+q)
side := r.Reach(size + p) // the side of p in a smallest cut between p and q
value := CutValue(small, side)
for v, c := range class { // the vertices of x on the side of q form the new class
    if c == x && !side[size+v] {
        class[v] = size
    }
}
for i, l := range links { // a branch on the side of q now hangs on the new class
    if l.U == x && !side[l.V] {
        links[i].U = size
    } else if l.V == x && !side[l.U] {
        links[i].V = size
    }
}
links = append(links, Edge{x, size, value})
```

Gusfield showed that the contractions are not necessary [@gusfield1990]. All $n - 1$ flows can be computed in $G$ itself, and a few lines of code turn them into a Gomory-Hu tree. We state this and do not use it.

For digraphs there is no such tree in general. The numbers $\lambda(x, y)$ and $\lambda(y, x)$ can differ there, and $\delta(U) = \delta(V \setminus U)$ is no longer true.

::: check chk:fcut-gomory-hu
1. Read $\lambda(H, G)$ and a smallest cut between H and G from the tree of the map.
2. $G$ is itself a tree with positive capacities. Which tree is a Gomory-Hu tree of it?
3. In the example of the two groups $U$ and $W$, which edges make @eq:fcut-submodular strict, and which ones make @eq:fcut-posimodular strict?
:::
