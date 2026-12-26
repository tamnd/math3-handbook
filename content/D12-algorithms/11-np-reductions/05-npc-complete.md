---
title: NP-hard and NP-complete problems
---

## The hardest problems in NP

A problem to which every problem in NP reduces is at least as hard as all of them.

::: definition def:npc-complete (NP-hard and NP-complete)
A decision problem $B$ is **NP-hard** if $A \le_p B$ for every $A \in \mathrm{NP}$. It is **NP-complete** if it is NP-hard and $B \in \mathrm{NP}$.
:::

::: lean def:npc-complete
:::

An NP-hard problem need not be in NP. The halting problem, the set of the machines with inputs on which they halt, is NP-hard and not decidable at all (@exr:npc-halting). The word is also used for problems that are not decision problems: an optimization problem is NP-hard if its solution would decide an NP-hard problem with polynomial extra work. In this sense the travelling salesman problem of Chapter 8 is NP-hard.

::: theorem thm:npc-complete-in-p (One NP-complete problem in P) {lean="none: this library has only part 3, not the claim that P equals NP when one NP-complete problem is in P"}
Let $B$ be NP-complete.

1. If $B \in \mathrm{P}$, then $\mathrm{P} = \mathrm{NP}$.
2. If $B \le_p C$ and $C \in \mathrm{NP}$, then $C$ is NP-complete.
3. Any two NP-complete problems reduce to each other.
:::

::: proof
1. Let $A \in \mathrm{NP}$. Then $A \le_p B$, and $B \in \mathrm{P}$, so $A \in \mathrm{P}$ by @prop:npc-p-closed. Hence $\mathrm{NP} \subseteq \mathrm{P}$, and @thm:npc-p-in-np gives the other inclusion.
2. For $A \in \mathrm{NP}$, $A \le_p B$ and $B \le_p C$ give $A \le_p C$ by @thm:npc-reduction-transitive. So $C$ is NP-hard, and it is in NP.
3. Each of the two is in NP, and the other is NP-hard.
:::

So the NP-complete problems stand or fall together. If one of them has an algorithm in polynomial time, all problems in NP have one. If one of them has none, none of them has one. After decades of effort no such algorithm is known, and this is the practical meaning of a proof of NP-completeness: it is strong evidence that no fast exact algorithm will be found.

## How a proof of NP-completeness goes

Part 2 of @thm:npc-complete-in-p gives the method. To show that a problem $C$ is NP-complete:

1. Show that $C \in \mathrm{NP}$, by a certificate and a verifier.
2. Choose a problem $B$ that is known to be NP-complete.
3. Give a function $f$ from instances of $B$ to instances of $C$, and show that a machine computes it in polynomial time.
4. Show that a yes instance $x$ of $B$ gives a yes instance $f(x)$ of $C$.
5. Show that a yes instance $f(x)$ of $C$ comes from a yes instance $x$ of $B$.

The direction matters. The known problem $B$ reduces to the new problem $C$, not the other way. A reduction from $C$ to $B$ proves only that $C$ is not harder than $B$. The method needs a first NP-complete problem, which must be proved NP-complete from the definition. S. A. Cook did this for the satisfiability of Boolean formulas in 1971 [@cook1971], and L. A. Levin found the same result independently in the Soviet Union, published in 1973 [@levin1973]. R. M. Karp then proved 21 problems NP-complete by chains of reductions in 1972 [@karp1972], among them CLIQUE, VERTEX-COVER, HAM-CYCLE and a form of SUBSET-SUM. Chapter 12 follows this path.

By @prop:npc-independent-clique and @prop:npc-cover-independent, CLIQUE, INDEPENDENT-SET and VERTEX-COVER are equivalent under reductions, and all three are in NP. Once one of them is NP-complete, so are the other two.

## Search reduces to decision

A decision problem asks only whether a clique exists. An algorithm that answers yes or no can also find the clique, with a few more questions.

::: algorithm alg:npc-search-clique (Find a clique with a decision procedure)
Input: a graph $G$ with the vertices $1, \dots, n$, a number $k \ge 2$ and a procedure $D(H, k)$ that decides whether $H$ has a clique of $k$ vertices.

1. if $D(G, k)$ is false: return "none"
2. set $H = G$
3. for $v = 1, \dots, n$:
4. $\quad$ let $H'$ be $H$ with all edges at $v$ deleted
5. $\quad$ if $D(H', k)$ is true: set $H = H'$
6. return the vertices that have an edge in $H$
:::

```go file=examples/D12/np/reduce.go region=search-clique
if !decide(g, k) {
    return nil
}
h := NewGraph(len(g), nil)
for u := range g {
    copy(h[u], g[u])
}
for v := range h { // try to delete v: remove all its edges
    row := append([]bool(nil), h[v]...)
    for u := range h {
        h[v][u], h[u][v] = false, false
    }
    if !decide(h, k) { // v is needed: put its edges back
        for u := range h {
            h[v][u], h[u][v] = row[u], row[u]
        }
    }
}
var c []int // the vertices that still have an edge form a k-clique
for v := range h {
    for u := range h {
        if h[v][u] {
            c = append(c, v)
            break
        }
    }
}
return c
```

::: theorem thm:npc-search-decision (Search reduces to decision for clique) {lean="none: the statement counts the calls to a decision procedure, and this library has no model of such calls yet"}
@alg:npc-search-clique makes at most $n + 1$ calls of $D$. If $G$ has a clique of $k$ vertices, it returns one. So if CLIQUE is in P, a clique of $k$ vertices can be found in polynomial time.
:::

::: proof
The calls are one in line 1 and one for each $v$. Suppose that $G$ has a clique of $k$ vertices. The loop keeps the invariant that $H$ has one, since $H$ changes only to an $H'$ for which $D$ said yes. Let $H_{\text{end}}$ be the final graph and $K$ a clique of $k$ vertices in it.

Let $v$ be a vertex with an edge in $H_{\text{end}}$, and let $H_v$ be the graph at the trial of $v$. The edges at $v$ survived, so $D(H_v', k)$ was false: every clique of $k$ vertices of $H_v$ contains $v$. The loop only deletes edges, so $H_{\text{end}} \subseteq H_v$, and $K$ is a clique of $H_v$. Hence $v \in K$. Conversely, each vertex of $K$ has an edge in $K$, since $k \ge 2$. So the vertices with an edge in $H_{\text{end}}$ are exactly those of $K$.

If $D$ runs in polynomial time, so does the whole algorithm, since it makes $n + 1$ calls on graphs of the same size, and each deletion takes $O(n)$ steps.
:::

@fig:npc-search shows the run. The same idea works for the other problems of this chapter: fix one piece of the certificate at a time, and ask whether the rest can still be completed. @exr:npc-search-ham applies it to Hamiltonian cycles. For NP-complete problems, search and decision are therefore equally hard up to a polynomial.

::: figure fig:npc-search {fig=d12-npc-search width=1.0}
@alg:npc-search-clique on a graph with the triangles 012 and 345, for $k = 3$. Each panel shows the graph after the trial of the vertex in the accent colour, with the deleted edges dotted. Deleting 0, 1 or 2 leaves a triangle, so their edges go. Deleting 3, 4 or 5 would leave none, so they stay. The last panel shows the clique 345.
:::

::: check chk:npc-complete
1. A problem $C$ satisfies $C \le_p \text{CLIQUE}$. What does this show about $C$?
2. In @fig:npc-search, which calls of $D$ answer no? What does the algorithm return for $k = 2$ on the same graph?
3. Change @alg:npc-search-clique so that it finds a largest clique, with $O(n)$ calls of $D$ after the size is known.
:::
