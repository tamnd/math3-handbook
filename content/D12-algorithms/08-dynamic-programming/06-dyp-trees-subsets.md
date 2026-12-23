---
title: Trees and subsets
---

## Independent sets in trees

An independent set of a graph is a set of vertices with no edge between two of them (@def:col-clique-independent). To find a largest one is hard for graphs in general: Chapter 12 proves that the problem is NP-complete. In a tree it takes $O(n)$ steps, because the subtrees are the subproblems.

Root the tree at a vertex $r$, and for each vertex $v$ let $T_v$ be the subtree of $v$ and its descendants. A best independent set of $T_v$ either contains $v$ or not, and the two cases need different things from the children. Let $\operatorname{in}(v)$ be the largest size of an independent set of $T_v$ that contains $v$, and $\operatorname{out}(v)$ the largest size of one that does not.

::: proposition prop:dyp-tree-independent (Independent sets of a tree) {lean="none: the statement uses rooted trees with their subtrees, which this library has not stated yet"}
For a vertex $v$ with the children $u_1, \dots, u_k$,
$$
\operatorname{in}(v) = 1 + \sum_{t=1}^{k} \operatorname{out}(u_t), \qquad \operatorname{out}(v) = \sum_{t=1}^{k} \max\bigl(\operatorname{in}(u_t), \operatorname{out}(u_t)\bigr),
$$
with $\operatorname{in}(v) = 1$ and $\operatorname{out}(v) = 0$ for a leaf. A largest independent set of the tree has the size $\max(\operatorname{in}(r), \operatorname{out}(r))$, and all the values take $O(n)$ steps.
:::

::: proof
The edges of $T_v$ are the edges from $v$ to its children and the edges inside the subtrees $T_{u_t}$. So a set $I \subseteq T_v$ is independent exactly when each part $I \cap T_{u_t}$ is independent, and, if $v \in I$, no child $u_t$ is in $I$. If $v \in I$, the parts are independent sets of the $T_{u_t}$ without $u_t$, and they can be chosen apart from each other. So the largest size is $1 + \sum \operatorname{out}(u_t)$. If $v \notin I$, each part is any independent set of $T_{u_t}$, of size at most $\max(\operatorname{in}(u_t), \operatorname{out}(u_t))$, and the best parts together are independent. A tree with $n$ vertices has $n - 1$ edges, so the sums over all $v$ have $n - 1$ terms in all.
:::

The values must be computed from the leaves up, so that the children come before their parent. The Go function first lists the vertices in the order of a search from the root, and then runs through the list backwards. To find the set itself, go down from the root: take $r$ if $\operatorname{in}(r) \ge \operatorname{out}(r)$, and at each child of a vertex in the set, skip the child. At each child of a vertex not in the set, make the same comparison again.

```go file=examples/D12/dynprog/tree.go region=tree-independent
for k := n - 1; k >= 0; k-- { // children before parents
    v := order[k]
    in[v] = 1
    for _, u := range adj[v] {
        if u != parent[v] {
            in[v] += out[u]
            out[v] += max(in[u], out[u])
        }
    }
}
```

@fig:dyp-tree-independent shows the values for a tree of 12 vertices. The same two values per vertex work for weights on the vertices, where a sum of weights replaces the count. They also work for many other problems on trees, such as the least vertex cover and the least dominating set, with a few more values per vertex (@exr:dyp-path-independent).

::: figure fig:dyp-tree-independent {fig=d12-dyp-tree-independent width=0.85}
A tree on 12 vertices with the pair $\operatorname{in}(v)/\operatorname{out}(v)$ at each vertex. At the root both values are 7. The largest independent set $\{a, e, g, h, i, j, k\}$, found by the walk down from the root, is in the accent colour.
:::

## The travelling salesman problem

In the **travelling salesman problem** the input is $n$ cities $0, 1, \dots, n - 1$ and a distance $d(i, j) \ge 0$ for each ordered pair. A tour visits each city once and returns to the start, so it is a Hamiltonian cycle (@def:hamiltonian-cycle) of the complete graph. The goal is a tour of least total length. A tour can start at city 0, so there are $(n - 1)!$ tours to try, more than $10^{17}$ for $n = 20$.

The subproblems of Bellman and of Held and Karp remember the set of cities visited and the city where the path stands now, but not the order of the visits [@bellman1962; @held1962]. For a set $S \subseteq \{1, \dots, n - 1\}$ and a city $j \in S$, let $C(S, j)$ be the least length of a path that starts at 0, visits the cities of $S$ once each, and ends at $j$.

::: theorem thm:dyp-held-karp (The Bellman-Held-Karp algorithm) {lean="none: this library has not stated the travelling salesman problem and its table over the subsets yet"}
$C(\{j\}, j) = d(0, j)$, and for $|S| \ge 2$ and $j \in S$,
$$
C(S, j) = \min_{i \in S \setminus \{j\}} \bigl(C(S \setminus \{j\}, i) + d(i, j)\bigr).
$$
The least length of a tour is $\min_{j} \bigl(C(\{1, \dots, n-1\}, j) + d(j, 0)\bigr)$. @alg:dyp-held-karp computes it in $O(2^n n^2)$ steps and $O(2^n n)$ space.
:::

::: proof
A path from 0 through $S$ that ends at $j$, with $|S| \ge 2$, has a city $i \in S \setminus \{j\}$ directly before $j$. Its part up to $i$ is a path from 0 through $S \setminus \{j\}$ that ends at $i$, and any such path can be extended by the arc from $i$ to $j$. So the least length is the minimum over $i$ of the best path to $i$ plus $d(i, j)$. A tour is a path through all of $\{1, \dots, n-1\}$ that ends at some $j$, followed by the arc from $j$ back to 0. There are fewer than $2^{n-1} n$ pairs $(S, j)$, and each takes a minimum over fewer than $n$ cities.
:::

::: algorithm alg:dyp-held-karp (Bellman-Held-Karp)
Input: the distances $d(i, j)$ for $0 \le i, j < n$, with $n \ge 2$.

1. for $j = 1, \dots, n - 1$: set $C(\{j\}, j) = d(0, j)$
2. for $s = 2, \dots, n - 1$, for each $S \subseteq \{1, \dots, n-1\}$ with $|S| = s$, for each $j \in S$:
3. $\quad$ compute $C(S, j)$ by @thm:dyp-held-karp
4. return $\min_j \bigl(C(\{1, \dots, n-1\}, j) + d(j, 0)\bigr)$
:::

The Go function stores a set as a bit mask, where bit $j - 1$ stands for city $j$. A subset of $S$ has a smaller mask than $S$, so a loop over the masks in increasing order finds each $C(S \setminus \{j\}, i)$ before it is needed.

```go file=examples/D12/dynprog/heldkarp.go region=held-karp
c := make([][]int, full) // c[S][j]: the shortest path from 0 through S that ends at j in S
for s := range c {
    c[s] = make([]int, n)
    for j := range c[s] {
        c[s][j] = inf
    }
}
for j := 1; j < n; j++ {
    c[1<<(j-1)][j] = d[0][j]
}
for s := 1; s < full; s++ { // subsets in increasing order, so subsets come first
    if bits.OnesCount(uint(s)) < 2 {
        continue
    }
    for j := 1; j < n; j++ {
        if s&(1<<(j-1)) == 0 {
            continue
        }
        r := s &^ (1 << (j - 1)) // S without j
        for i := 1; i < n; i++ {
            if r&(1<<(i-1)) != 0 && c[r][i]+d[i][j] < c[s][j] {
                c[s][j] = c[r][i] + d[i][j]
            }
        }
    }
}
```

@fig:dyp-held-karp shows the subsets for five cities as a lattice. The table has 32 states, against $4! = 24$ tours. For small $n$ the tours are fewer, but for $n = 20$ the table has $19 \cdot 2^{18}$, about $5 \cdot 10^6$, states and takes about $10^8$ steps, against more than $10^{17}$ tours. The time $O(2^n n^2)$ is still exponential. Chapter 12 shows that the travelling salesman problem is NP-hard, and for general distances no algorithm in $O(c^n)$ steps with a constant $c < 2$ is known.

::: figure fig:dyp-held-karp {fig=d12-dyp-held-karp width=0.9}
The 16 subsets of the cities $\{1, 2, 3, 4\}$ for a problem with five cities, by size, with the number of states $(S, j)$ of each. The chain $\{3\}$, $\{3, 4\}$, $\{2, 3, 4\}$, $\{1, 2, 3, 4\}$, in the accent colour, carries the values $C = 5, 9, 14, 18$ of the best tour $0, 3, 4, 2, 1, 0$, of length 21.
:::

::: check chk:dyp-trees-subsets
1. Find $\operatorname{in}$ and $\operatorname{out}$ for a path of five vertices, rooted at one end.
2. How many states $(S, j)$ does the table of @thm:dyp-held-karp have for $n$ cities?
3. Why does the state $(S, j)$ need the last city $j$, and not only the set $S$?
:::
