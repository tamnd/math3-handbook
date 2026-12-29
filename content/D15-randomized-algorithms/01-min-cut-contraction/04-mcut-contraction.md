---
title: The contraction algorithm
---

The game of Section 1.1 makes parallel edges: after the first merge, two edges join $ab$ and $c$. The algorithm must keep them, so it works on [[multigraph|multigraphs]]. In this chapter a multigraph has a finite set of vertices and a finite set of edges, and each edge has two different ends. Two edges may have the same two ends; they are parallel. There are no loops. The degree of a vertex is the number of edges at it, with parallel edges counted one by one.

## Contraction of an edge

::: definition def:mcut-contraction (Contraction in a multigraph) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $G$ be a multigraph and let $e$ be an edge with the ends $u$ and $v$. The contraction $G/e$ has the vertices of $G$ without $u$ and $v$, and one new vertex $w$. Each edge of $G$ that has no end in $\{u, v\}$ stays as it is. Each edge with one end in $\{u, v\}$ and the other end $z \notin \{u, v\}$ becomes an edge from $w$ to $z$. The edge $e$ and the other edges between $u$ and $v$ would become loops at $w$, and they are removed.
:::

So $G/e$ has one vertex less than $G$, and it loses exactly the edges between $u$ and $v$. Each vertex of $G/e$ stands for a group of vertices of $G$: the vertex $w$ for $\{u, v\}$, and each other vertex for itself. After several contractions, each vertex stands for the union of the groups that were merged into it. The contraction of D3 Chapter 1 (@def:kcon-contraction) is the same operation on simple graphs, where parallel edges are merged into one. @fig:mcut-multigraph shows why this chapter keeps them.

::: figure fig:mcut-multigraph {fig=d15-mcut-multigraph width=0.95}
A contraction in a multigraph. Left: the vertices $u, v, w, x$ with two parallel edges between $u$ and $v$, and the edges $uw$, $vw$, $vx$ and $wx$; one edge $uv$ is drawn in color. Middle: after the contraction of that edge, the other edge $uv$ would be a loop at the new vertex $uv$, drawn dashed. Right: the loop is removed, and four edges are left; the edges $uw$ and $vw$ are now two parallel edges between $uv$ and $w$.
:::

Two facts about contraction carry the whole analysis. Let $\lambda(G)$ be the size of a minimum cut, as in Section 1.2.

First, a cut of $G/e$ is a cut of $G$. A set $S'$ of vertices of $G/e$ gives the set $S$ of the vertices of $G$ in the groups of $S'$. An edge of $G/e$ joins $S'$ to its complement exactly when the edge of $G$ that it comes from joins $S$ to its complement. So the cut of $S'$ in $G/e$ has the same edges as the cut of $S$ in $G$. Hence $\lambda(G/e) \ge \lambda(G)$. The cuts of $G$ that survive in $G/e$ are those with $u$ and $v$ on the same side, that is, the cuts that contain no edge between $u$ and $v$.

Second, if $\lambda(G) = k$ and $G$ has $n$ vertices, then $G$ has at least $nk/2$ edges. For each vertex $z$, the set $\{z\}$ is one side of a cut, and this cut consists of the edges at $z$. So each degree is at least $k$, and the sum of the $n$ degrees counts each edge twice.

## The algorithm

::: algorithm alg:mcut-contract (The contraction algorithm)
1. given a connected multigraph $G$ with $n \ge 2$ vertices
2. while $G$ has more than two vertices
3. | pick an edge $e$ of $G$ uniformly at random: each of the $m$ edges with probability $1/m$
4. | replace $G$ by $G/e$
5. return the cut between the two groups that the two vertices left stand for
:::

A contraction of a connected multigraph is connected. So $G$ has an edge in line 3 as long as it has two vertices or more, and the loop stops after $n - 2$ rounds. Line 3 draws an edge with its multiplicity: two parallel edges are twice as likely as one edge. The Go code keeps the edges of $G$ and a label for the group of each vertex. A round picks a random edge, merges the two groups, and removes the edges that have become loops.

```go file=examples/D15/mincut/mincut.go region=contract
func Contract(g Graph, t int, rnd *rand.Rand) (h Graph, group []int) {
    label := make([]int, g.N) // label[v] names the group of v
    for v := range label {
        label[v] = v
    }
    edges := append([]Edge(nil), g.Edges...) // the edges between groups
    for groups := g.N; groups > t && len(edges) > 0; groups-- {
        e := edges[rnd.Intn(len(edges))] // each edge with probability 1/len(edges)
        a, b := label[e.U], label[e.V]
        for v := range label { // merge the group b into the group a
            if label[v] == b {
                label[v] = a
            }
        }
        kept := edges[:0] // remove the loops, keep the parallel edges
        for _, f := range edges {
            if label[f.U] != label[f.V] {
                kept = append(kept, f)
            }
        }
        edges = kept
    }
    return quotient(g.N, label, edges)
}
```

The function stops at $t$ groups, so that Section 1.6 can use it too. One run of @alg:mcut-contract is the call with $t = 2$. Each round of this code takes $O(n + m)$ steps. @exr:mcut-matrix does a whole run in $O(n^2)$ steps, and Section 1.7 does it in $O(m \, \alpha(n))$ steps.

## The bound of Karger

::: theorem thm:mcut-karger (Karger) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $G$ be a connected multigraph with $n \ge 2$ vertices, and let $C$ be a minimum cut of $G$. Then @alg:mcut-contract returns $C$ with probability at least
$$ \frac{2}{n(n-1)} = \binom{n}{2}^{-1} . $$
:::

::: proof
Let $C = (S, V \setminus S)$ and $k = \lambda(G) = |C|$. Then $k \ge 1$, since $G$ is connected. For $j = 1, \dots, n - 2$ let $E_j$ be the event that the edge of round $j$ is not in $C$.

Suppose that $E_1, \dots, E_j$ hold, and let $H$ be the multigraph after $j$ rounds. Each round merged the two ends of an edge that is not in $C$, and these ends are on the same side of $C$. So, by induction on the rounds, each group lies inside $S$ or inside $V \setminus S$. Then no edge of $C$ has become a loop, all $k$ edges of $C$ are edges of $H$, and they form a cut of $H$. The multigraph $H$ has $n - j$ vertices, and $\lambda(H) \ge \lambda(G) = k$ by the first fact above. By the second fact, $H$ has at least $(n - j)k/2$ edges.

Given the choices of the first $j$ rounds, round $j + 1$ picks a uniform edge of $H$. It picks an edge of $C$ with probability at most
$$ \frac{k}{(n - j)k/2} = \frac{2}{n - j} . $$
This holds for each history in $E_1 \cap \dots \cap E_j$, so $\mathbb{P}(E_{j+1} \mid E_1 \cap \dots \cap E_j) \ge 1 - 2/(n - j)$.

If all $n - 2$ events hold, then each of the two final groups lies on one side of $C$. Both sides are nonempty, so the two groups are $S$ and $V \setminus S$, and the algorithm returns $C$. By the rule of the products of conditional probabilities, this has probability at least
$$
\begin{aligned} \prod_{j=0}^{n-3} \Bigl(1 - \frac{2}{n - j}\Bigr) = \prod_{i=3}^{n} \frac{i - 2}{i} &= \frac{1 \cdot 2 \cdot 3 \cdots (n - 2)}{3 \cdot 4 \cdot 5 \cdots n} \\ &= \frac{2}{n(n - 1)} , \end{aligned}
$$
where $i = n - j$, and all factors from 3 to $n - 2$ cancel.
:::

@fig:mcut-survive shows the product for $n = 10$. The early factors are close to 1: a large multigraph has many edges, and a random edge rarely lies in a small cut. The last factors are $3/5$, $1/2$ and $1/3$, and they do most of the damage. Section 1.6 uses this picture.

::: figure fig:mcut-survive {fig=d15-mcut-survive width=0.8}
The bound of @thm:mcut-karger for $n = 10$. For each number $i$ of vertices from 10 down to 3, the light bar is the factor $1 - 2/i$, and the dark bar is the product of the factors so far. The last product is $2/(10 \cdot 9) = 1/45$.
:::

::: example ex:mcut-k4-steps (The proof on $K_4$)
Follow the proof for $K_4$ and the cut $C$ of the vertex $d$, with $k = 3$. In the first round the three edges of $C$ are picked with probability $3/6$. The proof bounds this by $2/4$, and the bound is exact here, since each degree equals $k$. After a safe first round, say the contraction of $ab$, the multigraph has 5 edges, and $C$ still has 3 of them. The next pick avoids $C$ with probability $2/5$. The proof uses only $1 - 2/3 = 1/3$, since it counts $3 \cdot 3/2 = 4.5$ edges and not 5: the vertex $ab$ has degree 4, above $k$. So $C$ comes out with probability $\frac12 \cdot \frac25 = \frac15$, against the bound $\frac12 \cdot \frac13 = \frac16$.
:::

The connection of $G$ matters. A multigraph that is not connected has $\lambda(G) = 0$, and the degree bound says nothing. For example, the graph with 6 vertices and no edges has $2^5 - 1 = 31$ cuts, all of size 0, and line 3 finds no edge.

::: pitfall pit:mcut-merge (Merging parallel edges)
Do not merge parallel edges after a contraction. In $K_4$, after the contraction of $ab$, a simple graph would be the triangle on $ab$, $c$ and $d$. A uniform edge of the triangle is $cd$ with probability $1/3$ instead of $1/5$, so the game would succeed with probability $2/3$ instead of $4/5$. The final cut would also have the wrong size: the triangle gives one edge between $abc$ and $d$, but $K_4$ has three. In the proof, the vertex $ab$ of the triangle has degree 2, less than $\lambda(K_4) = 3$, so the count of $(n - j)k/2$ edges fails.
:::

## How many runs

One run returns a minimum cut with probability $q \ge 1/\binom{n}{2}$, and its error is one-sided: each cut has at least $\lambda(G)$ edges. By @prop:mcut-amplify, $k$ runs that keep the smallest cut miss every minimum cut with probability at most $e^{-k/\binom{n}{2}}$. With $k = \lceil \binom{n}{2} \ln n \rceil$ runs this is at most $1/n$.

::: example ex:mcut-hundred (The number of runs for 100 vertices)
For $n = 100$ and an error of at most $1/100$, the bound $e^{-k/4950} \le 1/100$ asks for $k \ge 4950 \ln 100 \approx 22795.6$, so 22796 runs. The exact form $(1 - 1/4950)^k \le 1/100$ asks for $k \ge 22794$, as our program finds. The bound $1 - y \le e^{-y}$ costs two runs. In general a run of @exr:mcut-matrix takes $O(n^2)$ steps, so the error $1/n$ costs $O(n^4 \log n)$ steps.
:::

The bound of @thm:mcut-karger holds for every graph, and on many graphs the truth is far better. Join two copies of $K_4$ by one edge, as in @fig:mcut-bridge. This graph has 8 vertices and 13 edges. The bridge is its only minimum cut, of size 1, since each other cut cuts a copy of $K_4$ and so has at least 3 edges.

::: figure fig:mcut-bridge {fig=d15-mcut-bridge width=0.7}
Two copies of $K_4$, each drawn as a triangle with a vertex in its middle, joined by one edge, the bridge. The bridge is the only minimum cut.
:::

::: example ex:mcut-bridge (The bridge)
For this graph, the bound of @thm:mcut-karger is $2/(8 \cdot 7) = 1/28 \approx 0.036$. The exact probability that one run returns the bridge is
$$ \frac{6571}{15015} \approx 0.4376 , $$
computed by a table over all the multigraphs that the contractions can reach (@exr:mcut-bridge-exact). @ex:mcut-kruskal-bridge finds the same number with spanning trees. The bound is weak here because the degrees are 3 and 4, far above $\lambda(G) = 1$, and the first pick hits the bridge with probability $1/13$, not $2/8$. Ten runs miss the bridge with probability $(1 - 6571/15015)^{10} \approx 0.0032$.
:::

::: check chk:mcut-contraction

1. In the middle multigraph of @fig:mcut-k4, contract the edge $cd$. How many edges are left, and which cut of $K_4$ do they form?
2. Compute the bound of @thm:mcut-karger for $n = 5$ and for $n = 20$.
3. A connected multigraph has 10 vertices and $\lambda(G) = 4$. At least how many edges does it have?
:::
