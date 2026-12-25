---
title: Eulerian trails and circuits
---

Chapter 9 showed why no walk crosses each bridge of Königsberg exactly once: such a walk forces all but two vertices to have an even degree. This section proves the converse, which Euler stated and Hierholzer proved, and turns the proof into an algorithm. The section works with multigraphs, as Königsberg needs, and a loop adds 2 to the degree of its vertex.

## Euler's theorem

::: definition def:eulerian-trail (Eulerian trail)
An **Eulerian trail** in a multigraph $G$ is a trail that uses each edge of $G$ exactly once. A closed Eulerian trail is an **Eulerian circuit**.
:::

::: lean def:eulerian-trail
:::

The parity argument of @sec:graphs-as-models shows two facts. If $G$ has an Eulerian circuit, every vertex has an even degree. If $G$ has an Eulerian trail from $x$ to $y \ne x$, then $x$ and $y$ have odd degrees and all other vertices have even degrees. The theorem says that for connected multigraphs these conditions are also enough.

::: theorem thm:euler-trail (Euler's theorem) {lean="none: this library has the theorem only for simple graphs, not for the multigraphs of this section"}
Let $G$ be a connected multigraph with at least one edge.

1. $G$ has an Eulerian circuit if and only if every vertex of $G$ has an even degree.
2. $G$ has an Eulerian trail that is not closed if and only if exactly two vertices of $G$ have an odd degree. Each such trail starts at one of the two and ends at the other.
:::

::: proof
The parity argument gives "only if" in both parts. For "if" in part 1 we use [[strong-induction|strong induction]] on the number $m$ of edges. Let all degrees be even, and start a walk at a vertex $v$ with an edge. At each step, go along an edge that the walk has not used yet, while there is one. The walk stops after at most $m$ steps. It cannot stop at a vertex $w \ne v$. Each earlier visit of $w$ used two edges at $w$, and the last arrival used one more. So an odd number of the edges at $w$ are used, and since $\deg(w)$ is even, one edge at $w$ is not used. So the walk stops at $v$, and it is a closed trail $C$.

If $C$ uses all edges, it is an Eulerian circuit. If not, let $H$ be $G$ without the edges of $C$. Each vertex loses an even number of edges, so all degrees in $H$ are even. Each component of $H$ with an edge has fewer than $m$ edges, so by induction it has an Eulerian circuit. Each such component $K$ shares a vertex with $C$. To see this, take a path in $G$ from $v$ to a vertex of $K$, and let $w$ be its last vertex on $C$. After $w$ the path uses only edges of $H$, so $w$ lies in $K$. At a shared vertex $u$, put the circuit of the component into $C$: go along $C$ to $u$, then around the circuit back to $u$, then along the rest of $C$. Do this for each component, and the result is an Eulerian circuit of $G$.

For "if" in part 2, let $x$ and $y$ be the two vertices of odd degree. Add a new edge $xy$, a second one if $xy$ is already an edge. The new multigraph is connected and all its degrees are even, so it has an Eulerian circuit by part 1. Start it with the new edge, going from $y$ to $x$, and drop this first step. What remains is an Eulerian trail of $G$ from $x$ to $y$.
:::

Part 2 is why the section works with multigraphs: the added edge can be a second edge between $x$ and $y$. In Königsberg all four vertices have an odd degree, so Königsberg has neither an Eulerian circuit nor an Eulerian trail.

::: example ex:conn-nikolaus (The house in one line)
Draw a square with the corners $1, 2, 3, 4$ in order around it, 1 and 2 at the bottom, both diagonals $13$ and $24$, and a roof with the top vertex 5 joined to 3 and 4. Can you draw the house without lifting the pen and without drawing a line twice? The degrees are $3, 3, 4, 4, 2$. Exactly two are odd, so an Eulerian trail exists, and it starts at 1 or 2 and ends at the other. One trail is $(1, 2, 4, 3, 1, 4, 5, 3, 2)$. A start at 3, 4 or 5 never works.
:::

## Hierholzer's algorithm

The proof is an algorithm. Walk until you are stuck, then find a vertex on the closed trail with an unused edge, walk again from there, and put the new closed trail into the old one. @fig:euler-circuit shows it on $K_5$, where every degree is 4.

::: algorithm alg:hierholzer (Eulerian circuit)
1. from a vertex $v$ with an edge, walk along unused edges until you are stuck; call the closed trail $C$
2. while some vertex $u$ of $C$ has an unused edge:
3. $\quad$ walk from $u$ along unused edges until you are stuck, which happens at $u$
4. $\quad$ put this closed trail into $C$ at $u$
:::

::: lean alg:hierholzer
:::

::: figure fig:euler-circuit {fig=d1-euler-circuit width=0.95}
Hierholzer's algorithm on $K_5$. Left: from 0 the walk $(0, 1, 2, 0, 3, 4, 0)$ is stuck at 0. Middle: the four unused edges form the closed trail $(1, 3, 2, 4, 1)$ from the vertex 1 of the first trail. Right: the second trail put into the first at 1 gives the Eulerian circuit $(0, 1, 3, 2, 4, 1, 2, 0, 3, 4, 0)$.
:::

A program does the splicing with a stack. The stack holds the current walk. When the vertex on top has an unused edge, the walk goes along it, and the new end goes on the stack. When the vertex on top is stuck, it moves to the output list. The output receives the circuit backwards, and a vertex that leaves the stack early is exactly where a later closed trail is put in.

```go file=examples/D1/euler/euler.go region=hierholzer
stack := []int{start}
var trail []int
for len(stack) > 0 {
    u := stack[len(stack)-1]
    for next[u] < len(inc[u]) && used[inc[u][next[u]]] {
        next[u]++ // skip the edges at u that are used
    }
    if next[u] == len(inc[u]) { // no edge is left at u
        trail = append(trail, u)
        stack = stack[:len(stack)-1]
        continue
    }
    e := inc[u][next[u]]
    used[e] = true
    stack = append(stack, other(e, u)) // walk on along e
}
```

Here `inc[u]` lists the numbers of the edges at $u$, and `next[u]` skips the used ones, so each edge is looked at a fixed number of times. The time is proportional to $n + m$. The function `Trail` first counts the vertices of odd degree. With two of them, it starts at one of them, and the same loop gives an Eulerian trail. At the end it checks that the output has $m + 1$ vertices. A shorter output means that some edges lie in another component.

::: pitfall pit:conn-euler-connected (The edges must be connected)
The degree condition is not enough for a graph with two components that have edges: two disjoint triangles have all degrees even and no Eulerian circuit. Isolated vertices do no harm, because a trail never needs to visit them. So the precise condition is that all edges lie in one component.
:::

::: check chk:conn-euler
1. For which $n$ does $K_n$ have an Eulerian circuit? For which $p$ and $q$ does $K_{p,q}$?
2. Does the Petersen graph have an Eulerian trail? Does $Q_4$ have an Eulerian circuit?
3. A connected graph has exactly four vertices of odd degree. What is the smallest number of trails that together use each edge exactly once?
:::
