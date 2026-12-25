---
title: Strong components
---

In the running example of @sec:gra-dfs, the vertices $a, b, c$ reach each other, and so do $d, e, f$ and $g, h$. But $d$ does not reach $a$. These three groups are the strong components of the graph. Inside a group every vertex reaches every other, and between the groups the arcs go one way only.

::: definition def:gra-strong-component (Strong components)
Two vertices $u$ and $v$ of a directed graph are mutually reachable, written $u \leftrightarrow v$, if $u$ reaches $v$ and $v$ reaches $u$. The strong components of the graph are the classes of the relation $\leftrightarrow$. The graph is strongly connected if it has only one strong component.
:::

::: lean def:gra-strong-component
:::

The relation $\leftrightarrow$ is an [[equivalence-relation|equivalence relation]] (@def:equivalence-relation), so its classes split the vertices. It is reflexive, since the walk of length 0 goes from $u$ to $u$. It is symmetric by its definition. It is transitive, since a walk from $u$ to $v$ followed by a walk from $v$ to $w$ is a walk from $u$ to $w$, and the same holds for the way back. @sec:gra-lean checks this proof in Lean. Each vertex on a walk from $u$ to $v$, where $u \leftrightarrow v$, lies in the class of $u$: it reaches $v$ and hence $u$, and $u$ reaches it.

::: proposition prop:gra-component-graph (The component graph)
Let $G$ be a directed graph. The component graph has one vertex for each strong component of $G$, and an arc $(C, C')$ when $C \ne C'$ and some arc of $G$ goes from $C$ to $C'$. It is acyclic. In a depth-first search of $G$, let $f(C)$ be the largest finish time of a vertex of $C$. Then each arc $(C, C')$ of the component graph has $f(C) > f(C')$.
:::

::: proof
A cycle $C_1, \dots, C_k, C_1$ of the component graph would give walks from every vertex of $C_1$ to every vertex of $C_2$ and back. Then $C_1$ and $C_2$ would be one class, which is false. So the component graph is acyclic.

Let $(x, y)$ be an arc of $G$ with $x \in C$ and $y \in C'$. Let $z$ be the vertex of $C \cup C'$ that the search discovers first. If $z \in C$, then at the time $d(z)$ all vertices of $C$ and $C'$ are white. Each of them is reached from $z$ by a path inside $C$, perhaps followed by the arc $(x, y)$ and a path inside $C'$. By @thm:gra-white-path they are all descendants of $z$, so $f(z) = f(C)$ is larger than every finish time in $C'$. If $z \in C'$, then by the same argument all of $C'$ are descendants of $z$, and $f(z) = f(C')$. No vertex of $C$ is reachable from $z$, since otherwise $C'$ would reach $C$ and the two would be one class. So the vertices of $C$ are not descendants of $z$, and they are white at the time $d(z)$. By @lem:gra-parenthesis their intervals start after $f(z)$, so $f(C) > f(z) = f(C')$.
:::

::: lean prop:gra-component-graph
:::

## The algorithm of Kosaraju and Sharir

The vertex with the largest finish time lies in a component $C$ that no arc enters from another component. In the reverse graph $G^R$, no arc leaves $C$. So a search of $G^R$ from this vertex finds exactly $C$. The **Kosaraju-Sharir algorithm** repeats this step.

::: algorithm alg:gra-kosaraju (Kosaraju-Sharir algorithm)
Input: a directed graph $G$ with lists of out-neighbours.

1. run @alg:gra-dfs-times on $G$, and list the vertices in decreasing order of finish time
2. build the reverse graph $G^R$, and set $k = 0$
3. for each vertex $u$ in this list that has no component yet:
4. $\quad$ search $G^R$ from $u$, through the vertices that have no component yet
5. $\quad$ give the component number $k$ to each vertex found, and set $k = k + 1$
:::

```go file=examples/D12/graphs/scc.go region=kosaraju
func (g *Digraph) Kosaraju() (comp []int, k int) {
    order := g.DFS().Order // the first pass: decreasing finish times
    r := g.Reverse()
    comp = make([]int, g.N())
    for v := range comp {
        comp[v] = -1
    }
    var visit func(u int)
    visit = func(u int) {
        comp[u] = k
        for _, a := range r.Out[u] {
            if comp[a.To] < 0 {
                visit(a.To)
            }
        }
    }
    for _, u := range order { // the second pass, on the reverse digraph
        if comp[u] < 0 {
            visit(u)
            k++
        }
    }
    return comp, k
}
```

::: theorem thm:gra-kosaraju-sharir (Kosaraju and Sharir) {lean="none: the proof needs the finish times of a depth-first search, which this library has not stated yet"}
The searches of line 4 find exactly the strong components of $G$. The numbers $0, 1, \dots, k - 1$ that line 5 gives are a topological order of the component graph: each arc of $G$ between two components goes to a larger number. The algorithm takes $O(n + m)$ steps.
:::

::: proof
The graphs $G$ and $G^R$ have the same strong components, since reversing a walk turns a walk from $u$ to $v$ into a walk from $v$ to $u$. We show by induction on $j$ that the $j$-th search of line 4 finds exactly one component $C_j$, and that $f(C_1) > f(C_2) > \dots$.

Let the first $j - 1$ searches have found $C_1, \dots, C_{j-1}$. The next start $u$ is the vertex with the largest finish time among the other vertices. Let $C$ be its component, so $f(u) = f(C)$, and $f(C)$ is the largest among the remaining components. The search of $G^R$ from $u$ finds all of $C$, since $C$ is strongly connected in $G^R$ and none of its vertices has a number yet. Let it leave $C$ along an arc $(x, y)$ of $G^R$, with $x \in C$ and $y \in C' \ne C$. Then $(y, x)$ is an arc of $G$, and $f(C') > f(C)$ by @prop:gra-component-graph. So $C'$ is not a remaining component, and it is one of $C_1, \dots, C_{j-1}$. The search does not enter its vertices. So the search finds exactly $C_j = C$.

For an arc of $G$ from $C_i$ to $C_j$ with $i \ne j$, @prop:gra-component-graph gives $f(C_i) > f(C_j)$, and so $i < j$. Both searches and the construction of $G^R$ take $O(n + m)$ steps.
:::

In the running example the first search gives the order $g, h, a, b, d, e, f, c$ of decreasing finish times. The search of $G^R$ from $g$ finds $\{g, h\}$, the next one from $a$ finds $\{a, b, c\}$, and the last one from $d$ finds $\{d, e, f\}$. @fig:gra-strong-components shows the components and the component graph.

::: figure fig:gra-strong-components {fig=d12-gra-strong-components width=0.9}
Left: the running example with its three strong components shaded, numbered 0, 1, 2 in the order in which the Kosaraju-Sharir algorithm finds them. Right: the component graph, with the arcs $\{g, h\} \to \{d, e, f\}$ and $\{a, b, c\} \to \{d, e, f\}$. It is acyclic, and its arcs go to larger numbers.
:::

## Tarjan's algorithm

Tarjan's algorithm [@tarjan1972] finds the components with one search. The first vertex of a component $C$ that the search discovers is its root. By @thm:gra-white-path all of $C$ lies below the root in the search forest. The algorithm keeps a stack of the vertices whose component is not known yet. It numbers the vertices $1, 2, \dots$ in the order of discovery, and it computes for each vertex $u$ a low link $\mathrm{low}(u)$.

::: algorithm alg:gra-tarjan-scc (Tarjan's algorithm)
Input: a directed graph with lists of out-neighbours.

1. for each vertex $u$ without a number, call $\mathrm{visit}(u)$, where $\mathrm{visit}(u)$ does the following:
2. $\quad$ give $u$ the next number $\mathrm{index}(u)$, set $\mathrm{low}(u) = \mathrm{index}(u)$, and push $u$ on the stack
3. $\quad$ for each out-neighbour $v$ of $u$:
4. $\quad\quad$ if $v$ has no number: call $\mathrm{visit}(v)$, and set $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{low}(v))$
5. $\quad\quad$ else if $v$ is on the stack: set $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{index}(v))$
6. $\quad$ if $\mathrm{low}(u) = \mathrm{index}(u)$: pop the stack down to $u$, and these vertices form a new component
:::

The algorithm rests on an invariant. When $\mathrm{visit}(u)$ ends, consider the vertices that are still on the stack and that the subtree of $u$ reaches by tree arcs followed by one other arc. Then $\mathrm{low}(u)$ is the least number of such a vertex, or $\mathrm{index}(u)$ if this is less. It follows that $\mathrm{low}(u) = \mathrm{index}(u)$ exactly when $u$ is the root of its component, and that the vertices above $u$ on the stack then form its component. @exr:gra-tarjan-correct asks for the proof. The algorithm takes $O(n + m)$ steps. It finds a component only after all components that it reaches, so it numbers the components in the reverse of a topological order. On the running example it finds $\{d, e, f\}$, then $\{a, b, c\}$, then $\{g, h\}$. The test of the Go package checks on random graphs that `Kosaraju` and `TarjanSCC` give the same classes, and that these are the classes of mutual reachability.

## Two literals in each clause

A formula of 2-satisfiability is a conjunction of clauses $(a \lor b)$, where each $a$ and $b$ is a variable $x_i$ or its negation $\lnot x_i$. The question is whether some assignment of true and false to the variables makes every clause true. The clause $(a \lor b)$ says: if $a$ is false then $b$ is true, and if $b$ is false then $a$ is true. The implication graph has the $2n$ literals as vertices and the two arcs $(\lnot a, b)$ and $(\lnot b, a)$ for each clause. A path from $a$ to $b$ means that $a$ true forces $b$ true.

The formula has a satisfying assignment exactly when no variable $x_i$ lies in the same strong component as $\lnot x_i$. If this holds, number the components in a topological order, and set $x_i$ true when the component of $x_i$ comes after the component of $\lnot x_i$. This assignment satisfies the formula [@aspvall1979]. @exr:gra-two-sat asks for the proof. The function `TwoSAT` of the Go package does this with `Kosaraju`, in $O(n + m)$ steps for $m$ clauses. Its test compares the answer with a search through all $2^n$ assignments. With three literals in a clause the problem is NP-complete, as Chapter 12 shows.

::: check chk:gra-strong
1. Find the strong components of the graph with the arcs $(1, 2), (2, 3), (3, 1), (3, 4), (4, 5), (5, 4)$, and draw its component graph.
2. Add the arc $(5, 1)$. How many components are left?
3. Write the implication graph of $(x_1 \lor x_2) \land (\lnot x_1 \lor x_2)$. Must $x_2$ be true?
:::
