---
title: Blueprints
---

Section 9.1 drew the statements of a chapter as a graph and chose an order for one file. A project of many people needs the same graph, but in a form that all of them can read and change, and that shows at each moment what is done. This form is the blueprint.

## Blueprints and dependency graphs

::: definition def:blue-blueprint (Blueprint) {lean="none: a document about a Lean project, not a Lean object"}
A **blueprint** of a formalization is a text in mathematical language that splits the work into nodes. Each node is a definition or a statement with a label. A node gives the Lean names that formalize it, the labels of the nodes that its statement uses, and the labels of the nodes that its proof uses. A node can carry two marks: one when its statement is in Lean, and one when its proof is.
:::

A blueprint is a paper whose proofs are cut into many short lemmas, more than a journal would print. Each lemma should be small enough for one person in a few days. The blueprint is written before the Lean code, and it changes while the work goes on.

::: definition def:blue-dependency-graph (Dependency graph) {lean="none: a graph built from a document, not a Lean object"}
The **dependency graph** of a blueprint is the directed graph whose vertices are the nodes, with an arc from $u$ to $v$ when the statement or the proof of $v$ uses $u$. A blueprint is sound only when its dependency graph has no directed cycle.
:::

A cycle would mean that some node is used, through a chain of other nodes, in its own proof. Recall from D3 (@def:dig-topological-order) that a directed graph without cycles has a topological order, an order of its vertices in which each arc goes forward. Here, such an order lists each node after all the nodes that it uses. One person could do the whole project in this order, and the files of the project can follow it.

## The states of a node

In this chapter a node is in one of four states. It is *proved* when its proof is in Lean. It is *ready* when it is not proved and all the nodes that it uses are proved, whether its statement is in Lean or not. It is *stated* when it is not ready, but its statement is in Lean. Otherwise it *waits*. @fig:blue-colours shows the four states in the colours of this book.

::: figure fig:blue-colours {fig=f4-blue-colours width=1.0}
The four states of a node. Grey: the node waits for nodes that it uses. Blue: all the nodes that it uses are proved, so the work on it can start. Teal outline: its statement is in Lean, but it is not ready. Teal fill: its proof is in Lean.
:::

The tool `leanblueprint` of Patrick Massot builds a blueprint from a LaTeX file [@massot2021]. Its command `leanblueprint web` makes a web page with the graph, `leanblueprint pdf` makes a PDF, and `leanblueprint checkdecls` checks that each Lean name of the blueprint exists. In the LaTeX file, a node is a theorem with a few extra commands. Here is the node of Euclid's lemma (@thm:euclid-lemma) in a blueprint of F1.

```latex
\begin{lemma}[Euclid's lemma]\label{thm:euclid-lemma}
  \lean{Nat.Prime.dvd_mul} \leanok \uses{def:prime}
  If a prime $p$ divides $ab$, then $p \mid a$ or $p \mid b$.
\end{lemma}
\begin{proof}
  \leanok \uses{lem:div-coprime-divides}
  If $p \nmid a$, then $p$ and $a$ are coprime. Cancel $a$.
\end{proof}
```

The command `\lean` names the Lean declaration. A `\leanok` in the statement says that the statement is in Lean, and one in the proof says that the proof is. The command `\uses` lists the arcs into the node. The graph of `leanblueprint` has more colours than ours. Its main difference: it calls a proof ready when the nodes that the proof uses are *stated*, not proved. In Lean you can use a lemma whose proof is still `sorry`, so the work on a proof can start before the lemmas below it are done.

## The frontier

The ready nodes form the frontier of the work. Two ready nodes never use each other, so two people can work on them at the same time. The frontier is never empty while some work is left.

::: proposition prop:blue-ready-nodes (Ready nodes) {lean="none: a fact about finite graphs; Exercise exr:blue-ready-lean formalizes it"}
Let $G$ be a finite directed graph without cycles, and let $D$ be a set of vertices, the nodes that are done. A vertex is ready when it is not in $D$ and all its predecessors are in $D$. Then no arc joins two ready vertices. If $D$ is not the whole vertex set, then some vertex is ready.
:::

::: proof
If $u \to v$ is an arc and $v$ is ready, then $u \in D$, so $u$ is not ready. For the second claim, start at any vertex $v_0 \notin D$. If $v_0$ is not ready, it has a predecessor $v_1 \notin D$. If $v_1$ is not ready, it has a predecessor $v_2 \notin D$, and so on. The vertices $v_0, v_1, v_2, \dots$ are different, since a repeated vertex would close a cycle. The graph is finite, so the walk stops at a ready vertex.
:::

So a project with a sound blueprint never gets stuck. Each day, each worker can take a ready node, until all nodes are done. The following algorithm plans this work for $k$ workers when each node takes one day.

::: algorithm alg:blue-frontier (Planning the work on a blueprint)
1. given a dependency graph $G$ and a number $k$ of workers
2. find a topological order of $G$; if there is none, report a cycle and stop
3. for each node $v$, let $h(v)$ be the number of nodes on the longest path that starts at $v$
4. let $D$ be empty
5. while $D$ is not all of $G$
6. | let $F$ be the set of ready nodes, sorted by $h$ from large to small
7. | the workers take the first $k$ nodes of $F$, and these join $D$ at the end of the day
:::

The program `examples/F4/blueprint` does this in Go. The frontier and one day of the plan are these lines.

```go file=examples/F4/blueprint/blueprint.go region=frontier
// Ready returns the frontier: the nodes that are not done and whose uses are all done, in the order of the file.
func Ready(g *Graph, done map[string]bool) []string {
    var front []string
    for _, v := range g.Nodes {
        if done[v] {
            continue
        }
        ok := true
        for _, u := range g.Uses[v] {
            ok = ok && done[u]
        }
        if ok {
            front = append(front, v)
        }
    }
    return front
}

// Simulate gives the work to k workers. Each day each worker takes one node of the frontier and proves it by the
// end of the day. The nodes with the longest chain of nodes above them go first. Simulate returns the nodes of each
// day; it assumes that the graph has no cycle.
func Simulate(g *Graph, k int) [][]string {
    height := Heights(g)
    done := map[string]bool{}
    var days [][]string
    for len(done) < len(g.Nodes) {
        front := Ready(g, done)
        sort.SliceStable(front, func(i, j int) bool { return height[front[i]] > height[front[j]] })
        if len(front) > k {
            front = front[:k]
        }
        for _, v := range front {
            done[v] = true
        }
        days = append(days, front)
    }
    return days
}
```

A node with a large $h$ starts a long chain of work, so it goes first. The longest path of $G$ is a lower bound for the number of days, whatever the number of workers. @fig:blue-frontier shows the frontier on a blueprint of the fundamental theorem of arithmetic (@thm:fundamental-theorem-arithmetic) with the 13 nodes of F1 that its proof needs. Its longest path has 7 nodes. One worker needs 13 days, two need 8, and three need 7.

::: figure fig:blue-frontier {fig=f4-blue-frontier width=1.0}
A blueprint of the fundamental theorem of arithmetic from F1, Chapters 7 to 9, with arcs from each node to the nodes that use it. Top: after two days of two workers. Bottom: after four days. The dashed line is the frontier: to its left the nodes are proved, and the blue nodes on it are ready. It moves to the right as the work goes on.
:::

::: check chk:blue-blueprint
1. In @fig:blue-frontier, top, which nodes are ready?
2. Why can a sound blueprint not have a cycle?
3. Can a node of the blueprint be ready in the colours of `leanblueprint` but wait in the states of this chapter? Give an example.
:::
