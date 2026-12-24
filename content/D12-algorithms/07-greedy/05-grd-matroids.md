---
title: Matroids
---

## Independence and exchange

Kruskal's algorithm and the rule of earliest finish time share a pattern. Both scan the elements in a fixed order and keep an element if the kept set stays "good". For Kruskal's algorithm a set of edges is good if it is a forest. Why does this pattern give an optimum for forests but not for every family of good sets? The answer is an axiom of exchange, which forests satisfy. Whitney found it in 1935 in the linear independence of vectors and in the forests of graphs [@whitney1935].

::: definition def:grd-matroid (Matroid)
A **matroid** is a pair $M = (E, \mathcal{I})$ of a finite set $E$, the ground set, and a family $\mathcal{I}$ of subsets of $E$, the independent sets, with three properties:

1. $\emptyset \in \mathcal{I}$;
2. if $J \in \mathcal{I}$ and $I \subseteq J$, then $I \in \mathcal{I}$;
3. if $I, J \in \mathcal{I}$ and $|I| < |J|$, then there is an element $e \in J \setminus I$ with $I \cup \{e\} \in \mathcal{I}$.

A pair with the properties 1 and 2 is an independence system. Property 3 is the exchange axiom.
:::

::: lean def:grd-matroid
:::

The columns of a matrix form a matroid, with the linearly independent sets of columns as the independent sets. The exchange axiom is then the Steinitz exchange lemma of linear algebra. A second example has no structure at all. The uniform matroid $U_{k,n}$ has $n$ elements, and its independent sets are the sets of at most $k$ elements. The exchange axiom holds, since any element of $J \setminus I$ can be added to $I$ when $|I| < |J| \le k$.

::: definition def:grd-graphic-matroid (Graphic matroid)
The **graphic matroid** $M(G)$ of a graph $G = (V, E)$ has the ground set $E$, and a set of edges is independent if it is a [[forest]], that is, if it contains no cycle.
:::

::: lean def:grd-graphic-matroid
:::

::: proposition prop:grd-graphic-is-matroid (Forests form a matroid) {lean="none: the exchange axiom for forests needs a count of the components of a forest, and the proof is long"}
For each graph $G$, the graphic matroid $M(G)$ is a matroid.
:::

::: proof
The empty set is a forest, and each subset of a forest is a forest. For the exchange axiom, let $I$ and $J$ be forests with $|I| < |J|$. A forest with $k$ edges on the $n$ vertices of $G$ has $n - k$ trees. Suppose that each edge of $J$ has both ends in one tree of $I$. Then each tree of $(V, J)$ lies inside a tree of $(V, I)$, so $(V, J)$ has at least as many trees as $(V, I)$. That is, $n - |J| \ge n - |I|$, which contradicts $|I| < |J|$. So some edge $e \in J$ joins two different trees of $I$. This edge is not in $I$, and $I \cup \{e\}$ is a forest.
:::

@fig:grd-matroid-exchange shows the proof on six vertices. Each edge of $J$ that closes a cycle with $I$ lies inside a tree of $I$, and some edge of $J$ does not.

::: figure fig:grd-matroid-exchange {fig=d12-grd-matroid-exchange width=0.95}
The exchange axiom for forests. (a) A forest $I$ with two edges, and so four trees. (b) A forest $J$ with four edges. Its edge $04$ closes a cycle with $I$, and it is dashed. The edges $12$, $34$ and $45$ join two trees of $I$. (c) The forest $I + e$ for the edge $e = 12$.
:::

Not every independence system is a matroid. In the path $a, b, c, d$, take the matchings, the sets of edges without a common end, as the independent sets. The matchings $I = \{bc\}$ and $J = \{ab, cd\}$ have $|I| < |J|$, but neither $ab$ nor $cd$ can be added to $I$.

## Bases and rank

::: definition def:grd-matroid-base (Base and rank)
A **base of a matroid** is an independent set that is maximal: no element can be added to it. The rank $r(A)$ of a set $A \subseteq E$ is the largest size of an independent subset of $A$.
:::

::: lean def:grd-matroid-base
:::

All bases of a matroid have the same size. Indeed, if $B$ and $B'$ were bases with $|B| < |B'|$, the exchange axiom would give an element of $B'$ that can be added to $B$, so $B$ would not be maximal. The same argument inside a set $A$ shows that all maximal independent subsets of $A$ have $r(A)$ elements. In the graphic matroid of a connected graph, the bases are the spanning trees, and the rank of $E$ is $n - 1$. In $U_{k,n}$ the bases are the sets of $k$ elements.

## The greedy algorithm of a matroid

Each element $e$ gets a weight $w(e) \ge 0$, and the weight of a set is the sum of the weights of its elements. We look for an independent set of largest weight. Since the weights are not negative, we may look for a base of largest weight. The greedy algorithm tries the elements in decreasing order of weight.

::: algorithm alg:grd-matroid-greedy (The greedy algorithm of an independence system)
Input: an independence system $(E, \mathcal{I})$ with a test of independence, and weights $w(e) \ge 0$.

1. sort the elements so that $w(e_1) \ge w(e_2) \ge \dots \ge w(e_m)$
2. set $A = \emptyset$
3. for $i = 1, \dots, m$:
4. $\quad$ if $A \cup \{e_i\} \in \mathcal{I}$: add $e_i$ to $A$
5. return $A$
:::

```go file=examples/D12/greedy/matroid.go region=matroid-greedy
var chosen []int
for _, x := range order { // the elements by decreasing weight
    if indep(append(slices.Clone(chosen), x)) { // keep x if the set stays independent
        chosen = append(chosen, x)
    }
}
```

The Go function `MatroidGreedy` takes the test of independence as a function. For the graphic matroid the function `Forest` tests a set of edges with union-find. Kruskal's algorithm for a minimum spanning tree is this greedy algorithm on $M(G)$ with the weights $c - w(e)$, for a constant $c$ larger than every $w(e)$. All spanning trees have $n - 1$ edges, so a base of largest weight $c(n - 1) - w(T)$ is a spanning tree of least weight $w(T)$. For $U_{2,5}$ with the weights $3, 9, 1, 7, 5$ the algorithm keeps the elements of weight 9 and 7, the two heaviest ones.

The next theorem says that the exchange axiom is exactly what greedy needs.

::: theorem thm:grd-rado-edmonds (Rado and Edmonds) {lean="none: this library has matroids, but not the greedy algorithm on a set system with weights"}
Let $(E, \mathcal{I})$ be an independence system. @alg:grd-matroid-greedy returns an independent set of largest weight for every choice of weights $w \ge 0$ exactly when $(E, \mathcal{I})$ is a matroid.
:::

::: proof
Let $(E, \mathcal{I})$ be a matroid, and let $G = \{g_1, \dots, g_k\}$ be the output, in the order in which the algorithm adds the elements. The set $G$ is independent. It is a base. Suppose that $G \cup \{e\}$ were independent. The set $A \cup \{e\}$ that the algorithm tested for $e$ is a subset of it, so it is independent by property 2, and $e$ would have been added. Let $B = \{b_1, \dots, b_k\}$ be any base, with $w(b_1) \ge \dots \ge w(b_k)$. We show that $w(g_r) \ge w(b_r)$ for each $r$, so that greedy stays ahead.

Suppose not, and let $r$ be the least index with $w(g_r) < w(b_r)$. Apply the exchange axiom to $I = \{g_1, \dots, g_{r-1}\}$ and $J = \{b_1, \dots, b_r\}$. It gives an element $b_j \in J \setminus I$ with $I \cup \{b_j\}$ independent, and $w(b_j) \ge w(b_r) > w(g_r)$. So the algorithm tested $b_j$ before $g_r$. At that time $A$ was a subset of $I$, so $A \cup \{b_j\}$ was independent, and the algorithm added $b_j$. Then $b_j$ is some $g_s$ with $w(g_s) > w(g_r)$, so $s < r$ and $b_j \in I$. This is a contradiction. So $w(G) \ge w(B)$ for each base $B$. Each independent set lies in a base, which weighs at least as much, since $w \ge 0$. So $G$ has the largest weight.

Now let the independence system fail the exchange axiom. There are independent sets $I$ and $J$ with $|I| < |J|$ such that $I \cup \{e\}$ is dependent for each $e \in J \setminus I$. Let $k = |I|$, so that $k \ge 1$, since a set $\{e\} \subseteq J$ is independent by property 2. Set $w(e) = k + 2$ on $I$, $w(e) = k + 1$ on $J \setminus I$, and $w(e) = 0$ elsewhere. The algorithm first tries the elements of $I$ and adds them all. Then it tries the elements of $J \setminus I$ and rejects them all. Its output weighs $k(k + 2) = k^2 + 2k$. But $J$ weighs at least $(k + 1)^2 = k^2 + 2k + 1$. So greedy is not optimal for these weights.
:::

For the matchings of the path $a, b, c, d$, the proof with $I = \{bc\}$, $J = \{ab, cd\}$ and $k = 1$ gives the weights $w(bc) = 3$ and $w(ab) = w(cd) = 2$. Greedy keeps only $bc$, with the weight 3, while $\{ab, cd\}$ weighs 4. Matchings of largest weight need other methods, which Chapter 9 and D13 touch.

::: check chk:grd-matroids
1. Is the family of all subsets of $E$ a matroid? What are its bases?
2. In $K_4$, how many bases does the graphic matroid have, and what is its rank?
3. Run @alg:grd-matroid-greedy on $U_{2,4}$ with the weights $4, 1, 3, 2$.
:::
