---
title: Kernels and Galvin's theorem
---

Chapter 6 colored the edges of a bipartite graph $G$ with $\Delta(G)$ colors (@thm:ecol-konig). Is the same true with lists? In 1979 Dinitz asked this for $K_{n,n}$, as a question on $n \times n$ arrays with a list of $n$ symbols in each cell. Galvin answered it in 1995 [@galvin1995]. His proof joins orientations with the stable matchings of D1.

## Kernels

::: definition def:lcol-kernel (Kernel of a directed graph)
A **kernel** of a directed graph $D$ is a set $K$ of vertices with these two properties:

- $K$ is independent: no arc joins two vertices of $K$;
- every vertex outside $K$ is the tail of an arc whose head is in $K$.
:::

::: lean def:lcol-kernel
:::

::: definition def:lcol-kernel-perfect (Kernel-perfect directed graph)
A directed graph $D$ is **kernel-perfect** if for every set $S$ of vertices the subgraph $D[S]$ induced by $S$ has a kernel.
:::

::: lean def:lcol-kernel-perfect
:::

Not every directed graph has a kernel. @fig:lcol-kernel shows the directed triangle. A kernel can contain at most one of its vertices, since any two are joined by an arc. But one vertex receives no arc from the vertex that it points to. The second graph has two kernels. A directed graph without directed cycles is kernel-perfect (@exr:lcol-acyclic-kernel). Chapter 9 studies tournaments, in which any two vertices are joined by an arc. There a kernel is one vertex that receives an arc from every other vertex, so most tournaments have no kernel.

::: figure fig:lcol-kernel {fig=d3-lcol-kernel width=0.8}
Kernels. (a) The directed triangle has no kernel. (b) A directed 6-cycle with the chord from 0 to 3. The filled set $\{1, 3, 5\}$ is a kernel: it is independent, and each hollow vertex has an arc into it. The set $\{0, 2, 4\}$ is the other kernel.
:::

Kernels give list colorings, by the next theorem. It extends the greedy bound $|L(v)| > \deg^{+}_D(v)$ from orientations without directed cycles to all kernel-perfect ones.

::: theorem thm:lcol-kernel-coloring (Kernel-perfect orientations give list colorings) {lean="none: Mathlib has no kernels of directed graphs; the proof is long"}
Let $D$ be a kernel-perfect orientation of a graph $G$, and let $L$ be a list assignment with $|L(v)| > \deg^{+}_D(v)$ for every vertex $v$. Then $G$ has an $L$-coloring.
:::

::: proof
We use induction on the number of vertices. A graph with no vertices has the empty coloring. Otherwise take a color $\alpha$ in some list, and let $S$ be the set of vertices whose lists contain $\alpha$. The set $S$ is not empty. Let $K$ be a kernel of $D[S]$. Give every vertex of $K$ the color $\alpha$. This is allowed, since $K$ is independent in $D[S]$, so no edge of $G$ joins two vertices of $K$.

Now let $G' = G - K$ with the orientation $D' = D - K$. Every induced subgraph of $D'$ is an induced subgraph of $D$, so $D'$ is again kernel-perfect. For $v \in S \setminus K$ let $L'(v) = L(v) \setminus \{\alpha\}$, and for $v \notin S$ let $L'(v) = L(v)$. Take $v \in S \setminus K$. It lost one color. It also lost at least one out-neighbour, since $K$ is a kernel of $D[S]$ and $v$ has an arc into $K$. So $|L'(v)| > \deg^{+}_{D'}(v)$ still holds. A vertex outside $S$ keeps its list, and its out-degree does not increase. By induction $G'$ has an $L'$-coloring. No color in it is $\alpha$, because $\alpha$ is in no list $L'(v)$. So the coloring of $G'$ and the color $\alpha$ on $K$ form an $L$-coloring of $G$.
:::

## An orientation of the line graph

Let $G$ be bipartite with the sides $X$ and $Y$. The line graph $L(G)$ of Chapter 6 (@def:ecol-line-graph) has the edges of $G$ as its vertices, and two edges are adjacent if they share an end. We want a kernel-perfect orientation of $L(G)$ with small out-degrees. Take a proper edge coloring $c$ of $G$ with the colors $1, \dots, \Delta$, which exists by @thm:ecol-konig. Two adjacent edges $e$ and $f$ share exactly one end. Orient them as follows:

- if they share an end $x \in X$, the arc goes from the edge with the smaller color to the edge with the larger color;
- if they share an end $y \in Y$, the arc goes from the edge with the larger color to the edge with the smaller color.

Call this orientation $D_c$. An edge $e = xy$ with the color $i$ has at most $\Delta - i$ edges at $x$ with a larger color, and at most $i - 1$ edges at $y$ with a smaller color. So
$$ \deg^{+}_{D_c}(e) \le (\Delta - i) + (i - 1) = \Delta - 1 . $$

::: lemma lem:lcol-stable-kernel (Stable matchings are kernels) {lean="none: needs stable matchings and kernels; the proof is long"}
The orientation $D_c$ is kernel-perfect.
:::

::: proof
Let $S$ be a set of edges of $G$. We find a kernel of $D_c[S]$ with a stable matching (@def:stable-matching). The elements of $X$ propose and the elements of $Y$ receive. Each $x$ ranks the edges of $S$ at $x$ by their colors, the largest first. Each $y$ ranks the edges of $S$ at $y$ by their colors, the smallest first. D1 needs two sides of the same size and complete lists. So add new elements to the smaller side until both sides have the same size. Then let each element put the elements of the other side that it has not ranked yet at the end of its list. By @thm:gale-shapley there is a stable matching $M$. Let $K$ be the set of edges of $S$ in $M$.

The set $K$ is a matching, so no two of its edges share an end, and it is independent in $D_c[S]$. Let $e = xy$ be an edge of $S$ outside $K$. Since $M$ is stable, $(x, y)$ is not a blocking pair, so $x$ prefers its partner to $y$, or $y$ prefers its partner to $x$. In the first case, $y$ is in the first part of the list of $x$, so the partner of $x$ is ranked before $y$ there. Thus the partner gives an edge $f$ of $S$ at $x$ with a larger color than $e$. Then $f \in K$, and $D_c$ has the arc from $e$ to $f$. The second case is the same, with an edge of $K$ at $y$ with a smaller color. So $K$ is a kernel of $D_c[S]$.
:::

## Galvin's theorem

::: definition def:lcol-list-chromatic-index (List chromatic index)
The **list chromatic index** $\operatorname{ch}'(G)$ of a graph $G$ is the least $k$ such that for every assignment of lists of size $k$ to the edges, the edges have a proper coloring from their lists. Thus $\operatorname{ch}'(G) = \operatorname{ch}(L(G))$.
:::

::: lean def:lcol-list-chromatic-index
:::

Equal lists show that $\operatorname{ch}'(G) \ge \chi'(G) \ge \Delta(G)$.

::: theorem thm:lcol-galvin (Galvin's theorem) {lean="none: rests on kernels and stable matchings; the proof is long"}
Every bipartite graph $G$ satisfies $\operatorname{ch}'(G) = \Delta(G)$.
:::

::: proof
The lower bound $\operatorname{ch}'(G) \ge \Delta(G)$ holds for every graph. For the upper bound, take $c$ and $D_c$ as above. By @lem:lcol-stable-kernel, $D_c$ is a kernel-perfect orientation of $L(G)$ with out-degrees at most $\Delta - 1$. Lists of size $\Delta$ are longer than these out-degrees, so @thm:lcol-kernel-coloring gives a coloring from them.
:::

@fig:lcol-galvin shows the orientation for $K_{3,3}$. The proof of @thm:lcol-kernel-coloring is an algorithm, and the lemma finds each kernel.

::: figure fig:lcol-galvin {fig=d3-lcol-galvin width=0.8}
Galvin's orientation for $K_{3,3}$. (a) A proper coloring of the edges with the colors 1, 2, 3. (b) The line graph, with the edge $x_i y_j$ in row $i$ and column $j$. In a row the arcs go to larger colors, and in a column to smaller colors, so each vertex has out-degree 2. The three edges with the color 3 are filled. They form a kernel, which is the stable matching in which each $x_i$ prefers larger colors and each $y_j$ smaller ones.
:::

::: algorithm alg:lcol-galvin (Galvin's list edge coloring)
Input: a bipartite graph $G$ and a list of size $\Delta$ for each edge.

1. color the edges with $1, \dots, \Delta$ by @alg:ecol-bipartite, and let $D_c$ be the orientation above
2. while some edge has no color, take a color $\alpha$ from its list
3. let $S$ be the set of edges without a color whose lists contain $\alpha$
4. find a stable matching of $S$ in which each $x$ prefers larger colors and each $y$ smaller ones, and give its edges the color $\alpha$
5. remove $\alpha$ from the lists of the other edges of $S$
:::

In `examples/D3/listcolor` the function `Galvin` runs this loop, and the function `Kernel` finds the stable matching with the program of D1 in `examples/D1/galeshapley`:

```go file=examples/D3/listcolor/listcolor.go region=galvin
a := 0 // a color in the list of some edge without a color
for i := range edges {
    if col[i] == 0 && len(lists[i]) > 0 {
        a = lists[i][0]
        break
    }
}
if a == 0 {
    break
}
var S [][2]int // the edges without a color that have a in their lists
for i, e := range edges {
    if col[i] == 0 && contains(lists[i], a) {
        S = append(S, e)
    }
}
for _, e := range Kernel(left, c, S) { // a kernel of S gets the color a
    if e[0] > e[1] {
        e[0], e[1] = e[1], e[0]
    }
    col[index[e]] = a
}
for _, e := range S { // the rest of S loses a
    if i := index[e]; col[i] == 0 {
        lists[i] = without(lists[i], a)
    }
}
```

The tests check the result on random bipartite graphs with random lists of size $\Delta$. Each round colors at least one edge, so there are at most $m$ rounds of Gale and Shapley.

For $K_{n,n}$ the theorem answers the question of Dinitz: every $n \times n$ array with lists of size $n$ has a choice that is a Latin square in the rows and the columns. Galvin's paper also covers bipartite multigraphs [@galvin1995].

## The list coloring conjecture

Galvin's theorem says that $\operatorname{ch}'(G) = \chi'(G)$ for bipartite graphs. No graph is known for which the two numbers differ.

::: remark rem:lcol-list-conjecture (The list coloring conjecture)
Every multigraph $G$ satisfies $\operatorname{ch}'(G) = \chi'(G)$.
:::

The conjecture is open. With Vizing's theorem (@thm:ecol-vizing) it would give $\operatorname{ch}'(G) \le \Delta(G) + 1$ for every simple graph, and even this weaker bound is not proved. For vertices the gap can be large (@thm:lcol-bipartite-not-choosable), but for line graphs no gap is known.

::: check chk:lcol-galvin
1. Find a kernel of the directed path $1 \to 2 \to 3 \to 4$. Is it unique?
2. In the orientation $D_c$, why does an edge with the color $\Delta$ have no out-neighbour at its end in $X$?
3. Why does the proof of @thm:lcol-kernel-coloring need a kernel of $D[S]$, and not a kernel of $D$?
:::
