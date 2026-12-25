---
title: Thomassen's theorem
---

D1 proved that every planar graph is 5-colorable (@thm:five-color). The proof recolored a Kempe chain, and a recoloring of this kind needs the same colors everywhere. With lists it fails. Thomassen found a proof by induction in 1994 [@thomassen1994] that needs no recoloring. Its trick is to prove a stronger statement, whose extra conditions make the induction work.

## Near-triangulations

We use plane graphs as in D1 (@def:plane-graph, @def:face), and some facts that Chapter 12 explains in full. Every simple plane graph with at least three vertices is a spanning subgraph of a plane triangulation, a simple plane graph in which every face is bounded by a triangle. A cycle of a plane graph is a closed polygon or curve, and by the Jordan curve theorem (@thm:col-jordan) it has an inside and an outside.

::: definition def:lcol-near-triangulation (Near-triangulation) {lean="none: needs the faces of plane graphs, which Mathlib does not have"}
A **near-triangulation** is a plane graph with at least three vertices in which every face other than the outer face is bounded by a triangle. Its outer face must be bounded by a cycle $C$, the [outer cycle]{.idx}. The vertices not on $C$ are the inner vertices. A [chord]{.idx} of $C$ is an edge that joins two vertices of $C$ and is not an edge of $C$.
:::

A plane triangulation is a near-triangulation whose outer cycle is a triangle. @fig:lcol-near-triangulation shows a near-triangulation with seven vertices on the outer cycle and three inner vertices. It has one chord.

::: figure fig:lcol-near-triangulation {fig=d3-lcol-near-triangulation width=0.42}
A near-triangulation. The outer cycle $v_1 v_2 \dots v_7$ is thick, the inner vertices are $a$, $b$ and $c$, and every inner face is a triangle. The vertices $v_1$ and $v_2$ already have colors. The dashed edge $v_3 v_6$ is a chord.
:::

The induction uses two facts that follow from the Jordan curve theorem. We use them without a full proof.

1. A chord $xy$ lies inside $C$. It splits $C$ into two paths from $x$ to $y$, and each path forms a cycle with $xy$. The part of $G$ on and inside each of these two cycles is a near-triangulation. The two parts share only $x$, $y$ and the edge $xy$, and no edge joins the rest of one part to the rest of the other.
2. Let $C$ have no chord, and let $w$ be a vertex of $C$ with the neighbours $p$ and $q$ on $C$. Then the neighbours of $w$, in their order around $w$, are $p, u_1, \dots, u_m, q$ with inner vertices $u_i$, and consecutive ones are adjacent, since the faces at $w$ inside $C$ are triangles. If $G$ has more than three vertices, the graph $G - w$ is a near-triangulation whose outer cycle is $C$ with $w$ replaced by the path $p u_1 \dots u_m q$.

## The stronger statement

::: theorem thm:lcol-thomassen (Thomassen's theorem) {lean="none: needs the faces of plane graphs, which Mathlib does not have"}
Let $G$ be a near-triangulation with the outer cycle $C = v_1 v_2 \dots v_k$. Let $L$ be a list assignment with these properties:

- $v_1$ and $v_2$ already have different colors, $\alpha$ and $\beta$;
- $|L(v)| \ge 3$ for every other vertex $v$ of $C$;
- $|L(v)| \ge 5$ for every inner vertex $v$.

Then the colors of $v_1$ and $v_2$ extend to an $L$-coloring of $G$.
:::

::: proof
We use induction on the number $n$ of vertices. If $n = 3$, then $G$ is the triangle $v_1 v_2 v_3$. The list of $v_3$ has at least three colors, so it has a color other than $\alpha$ and $\beta$.

Let $n \ge 4$. There are two cases.

**Case 1: $C$ has a chord $xy$.** The chord splits $G$ into two near-triangulations by fact 1. Let $G_1$ be the one whose outer cycle contains the edge $v_1 v_2$, and $G_2$ the other one, as in @fig:lcol-thomassen-chord. Each part misses a vertex of $C$, so each has fewer vertices than $G$. The part $G_1$ satisfies the conditions of the theorem: its outer cycle consists of vertices of $C$ and contains $v_1 v_2$, and its inner vertices are inner vertices of $G$. By induction, the colors of $v_1$ and $v_2$ extend to an $L$-coloring $c_1$ of $G_1$. Now $x$ and $y$ have colors $c_1(x) \ne c_1(y)$, and they are adjacent on the outer cycle of $G_2$. So $G_2$ with $x$ and $y$ in the place of $v_1$ and $v_2$ also satisfies the conditions, and by induction it has an $L$-coloring $c_2$ that agrees with $c_1$ at $x$ and $y$. The two parts share only $x$ and $y$, and no edge joins the rest of $G_1$ to the rest of $G_2$. So $c_1$ and $c_2$ together form an $L$-coloring of $G$.

**Case 2: $C$ has no chord.** Look at $v_k$, the neighbour of $v_1$ on $C$ other than $v_2$. By fact 2 its neighbours in order are $v_1, u_1, \dots, u_m, v_{k-1}$, with inner vertices $u_i$, and the graph $G' = G - v_k$ is a near-triangulation with the outer cycle
$$ C' = v_1 v_2 \dots v_{k-1} u_m \dots u_1 . $$
The list of $v_k$ has at least three colors, so it has two colors $\gamma$ and $\delta$ other than $\alpha$. We keep them for $v_k$. Define new lists on $G'$: $L'(u_i) = L(u_i) \setminus \{\gamma, \delta\}$ for $i = 1, \dots, m$, and $L'(v) = L(v)$ for all other vertices. The $u_i$ are inner vertices of $G$, so $|L'(u_i)| \ge 5 - 2 = 3$. Now $G'$ with $L'$ satisfies the conditions of the theorem. The vertices $v_1$ and $v_2$ keep their colors, and the vertices of $C'$ have lists of size at least 3. The inner vertices of $G'$ are inner vertices of $G$ with their old lists. By induction, $G'$ has an $L'$-coloring $c'$.

It remains to color $v_k$. Its neighbours are $v_1$, with the color $\alpha \notin \{\gamma, \delta\}$, the vertices $u_i$, whose colors are not $\gamma$ or $\delta$, and $v_{k-1}$, which has one color. So $v_{k-1}$ blocks at most one of $\gamma$ and $\delta$, and $v_k$ gets the other one. @fig:lcol-thomassen-no-chord shows this case.
:::

::: figure fig:lcol-thomassen-chord {fig=d3-lcol-thomassen-chord width=0.8}
Case 1 of the proof, for the near-triangulation of @fig:lcol-near-triangulation. Left: the part $G_1$ below the chord $v_3 v_6$ contains $v_1 v_2$, and the induction colors it first. Right: the part $G_2$ above the chord, with $v_3$ and $v_6$ now colored, plays the role of the whole graph, with $v_3$ and $v_6$ in place of $v_1$ and $v_2$.
:::

::: figure fig:lcol-thomassen-no-chord {fig=d3-lcol-thomassen-no-chord width=0.8}
Case 2 of the proof. Left: the outer cycle has no chord, and $v_k$ has the neighbours $v_1, u_1, u_2, u_3, v_{k-1}$, with dashed edges to the inner ones. Right: $G - v_k$, whose outer cycle runs through $u_1, u_2, u_3$. These vertices lose the two colors $\gamma, \delta$ that $v_k$ keeps, so they have lists of size at least 3.
:::

The induction works because the statement is stronger than the result we want. In Case 2 the vertices $u_i$ move to the outer cycle with lists of size 3, and in Case 1 the second part starts with two colored vertices. A statement with lists of size 5 everywhere would not survive either step.

::: theorem thm:lcol-five-choosable (Planar graphs are 5-choosable) {lean="none: rests on Thomassen's theorem on near-triangulations"}
Every planar graph is 5-choosable.
:::

::: proof
Let $G$ be planar, with lists of size 5. A graph with at most two vertices has a coloring from them, so let $G$ have at least three vertices. Draw $G$ in the plane, and add edges until it is a plane triangulation $T$. Its outer face is a triangle $v_1 v_2 v_3$, so $T$ is a near-triangulation. Give $v_1$ a color $\alpha$ from its list and $v_2$ a color $\beta \ne \alpha$ from its list. All other lists have size 5, so @thm:lcol-thomassen gives an $L$-coloring of $T$. It is an $L$-coloring of $G$, which has fewer edges.
:::

With all lists equal to $\{1, \dots, 5\}$ this is a new proof of the five color theorem of D1.

## The algorithm

The proof is a recursive algorithm. The program needs the plane graph as a [rotation system]{.idx}: for each vertex, the list of its neighbours in their cyclic order around it. Chapter 12 studies rotation systems. Here they give the order $v_1, u_1, \dots, u_m, v_{k-1}$ of Case 2.

::: algorithm alg:lcol-thomassen (Thomassen's induction)
Input: a near-triangulation with its rotation system, the outer cycle $v_1 \dots v_k$, lists as in @thm:lcol-thomassen, and colors at $v_1$ and $v_2$.

1. if $G$ is a triangle, give $v_3$ a color of its list other than those of $v_1$ and $v_2$, and stop
2. if $C$ has a chord $xy$, split $G$ along it; solve the part with $v_1 v_2$, then the other part with $x$ and $y$ as its two colored vertices
3. otherwise read the neighbours $v_1, u_1, \dots, u_m, v_{k-1}$ of $v_k$ from the rotation, keep two colors $\gamma, \delta$ of $L(v_k) \setminus \{c(v_1)\}$, remove them from the lists of the $u_i$, and solve $G - v_k$ with the outer cycle $v_1 \dots v_{k-1} u_m \dots u_1$
4. give $v_k$ the color of $\gamma, \delta$ that $v_{k-1}$ does not have
:::

In `examples/D3/listcolor` the function `Thomassen` runs this algorithm. It marks the vertices of the current part as alive, and it finds the part of a chord by a search that does not cross $x$ or $y$. It reads Case 2 from the rotation at $v_k$:

```go file=examples/D3/listcolor/listcolor.go region=nochord
v1, vk, vk1 := outer[0], outer[k-1], outer[k-2]
var ring []int // the alive neighbours of vk in their cyclic order, starting at v1
r := rot[vk]
at := 0
for i, x := range r {
    if x == v1 {
        at = i
    }
}
for i := range r {
    if x := r[(at+i)%len(r)]; alive[x] {
        ring = append(ring, x)
    }
}
if ring[1] == vk1 { // the inner neighbours lie on the other side
    ring = append([]int{v1}, reverse(ring[1:])...)
}
inner := ring[1 : len(ring)-1]  // u_1, ..., u_m from v1 to v_{k-1}
ab := without(L[vk], c[v1])[:2] // two colors of vk kept in reserve
L2 := append([][]int(nil), L...)
for _, u := range inner {
    L2[u] = without(L[u], ab...)
}
alive[vk] = false
thomassen(g, rot, alive, append(append([]int{}, outer[:k-1]...), reverse(inner)...), L2, c)
alive[vk] = true
c[vk] = ab[0]
for _, w := range g.Neighbors(vk) {
    if alive[w] && c[w] == ab[0] {
        c[vk] = ab[1] // at most one neighbour, v_{k-1}, can have a color in ab
    }
}
```

The tests build random plane triangulations with their rotations, remove some outer vertices to make the outer cycle longer, and check the result for random lists of sizes 3 and 5. Each step removes a vertex or splits the graph after a search over the part, so the running time is $O(n^2)$.

::: check chk:lcol-thomassen
1. In Case 2 of the proof, why must $\gamma$ and $\delta$ differ from the color of $v_1$, but not from the color of $v_{k-1}$?
2. Why does the theorem require that $v_1$ and $v_2$ are adjacent?
3. Run the proof by hand on the wheel $W_4$, a 4-cycle $v_1 v_2 v_3 v_4$ with a center $z$. Let $v_1, v_2$ have the colors 1 and 2, let $v_3, v_4$ have the list $\{1, 2, 3\}$, and let $z$ have the list $\{1, 2, 3, 4, 5\}$.
:::
