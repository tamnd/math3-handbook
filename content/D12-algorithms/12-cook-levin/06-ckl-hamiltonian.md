---
title: Hamiltonian cycles
---

## Rows for the variables

A [[hamiltonian-cycle|Hamiltonian cycle]] (@def:hamiltonian-cycle) passes through every vertex once. In a directed graph it must follow the arcs. DIR-HAM-CYCLE asks whether a directed graph has a Hamiltonian cycle, and HAM-CYCLE asks the same for a graph. The reduction from 3-SAT first builds a directed graph $D_\varphi$. Let $\varphi$ have the variables $x_1, \dots, x_n$ and the clauses $C_1, \dots, C_m$.

1. Variable $x_i$ has a row of $3m + 3$ nodes, numbered $0, \dots, 3m + 2$, with arcs in both directions between neighbours. Clause $C_j$ owns the nodes $3j - 1$ and $3j$ of each row. The other nodes are buffers, and the nodes $0$ and $3m + 2$ are the ends of the row.
2. A start node $s$ has arcs to both ends of row 1. Both ends of row $i$ have arcs to both ends of row $i + 1$, and both ends of row $n$ have arcs to an end node $t$. There is an arc from $t$ to $s$.
3. Each clause $C_j$ has a node $c_j$. If $x_i$ is a literal of $C_j$, there are arcs from node $3j - 1$ of row $i$ to $c_j$ and from $c_j$ to node $3j$. If $\neg x_i$ is a literal of $C_j$, the arcs go from node $3j$ to $c_j$ and from $c_j$ to node $3j - 1$.

A row traversed from left to right means $x_i = 1$, and from right to left $x_i = 0$. A clause node can be visited as a detour from a row, in the direction that makes its literal true. @fig:ckl-hamiltonian shows the graph for one clause.

::: figure fig:ckl-hamiltonian {fig=d12-ckl-hamiltonian width=0.95}
The directed graph for the single clause $C_1 = (x_1 \vee \neg x_2 \vee x_3)$, with one row of six nodes for each variable. The highlighted cycle goes right in the rows of $x_1$ and $x_3$ and left in the row of $x_2$, and visits $c_1$ by a detour from the row of $x_1$.
:::

::: lemma lem:ckl-detour (Detours return) {lean="none: the proof follows a Hamiltonian cycle through the graph of the gadgets, and it is long"}
If a Hamiltonian cycle $H$ of $D_\varphi$ enters $c_j$ from a node $a$ of row $i$, then it leaves $c_j$ to the node $b$ of row $i$ that the clause $C_j$ pairs with $a$.
:::

::: proof
Suppose that $H$ leaves $c_j$ to another node. The arcs into $b$ come from $a$, from $c_j$ and from the buffer $d$ on the other side of $b$. The arc out of $a$ in $H$ goes to $c_j$, and the arc out of $c_j$ does not go to $b$. So $H$ enters $b$ from $d$. It cannot return to $d$, since $H$ has more than two nodes, so it goes from $b$ to $a$. Now let $e$ be the buffer on the other side of $a$. Its only neighbours are $a$ and one more row node $e'$, and $a$ is already entered from $b$ and left to $c_j$. So $H$ must enter $e$ from $e'$ and leave it to $e'$, which a cycle through all nodes cannot do.
:::

## The reduction

::: theorem thm:ckl-hamiltonian (Hamiltonian cycles are NP-complete) {lean="none: the proof needs the lemma on detours, which this library has not stated yet"}
$\varphi$ is satisfiable if and only if $D_\varphi$ has a Hamiltonian cycle. So DIR-HAM-CYCLE is NP-complete.
:::

::: proof
DIR-HAM-CYCLE is in NP by Chapter 11. The graph has $n(3m + 3) + m + 2$ nodes and is built in polynomial time.

Let an assignment satisfy $\varphi$. Start at $s$, and go through the rows in order, each from end to end: from left to right if $x_i = 1$, and from right to left if $x_i = 0$. Then go to $t$ and back to $s$. For each clause choose one true literal. If it is $x_i$, row $i$ is traversed to the right and passes from node $3j - 1$ to node $3j$, so replace this arc by the detour through $c_j$. If it is $\neg x_i$, row $i$ is traversed to the left and passes from node $3j$ to node $3j - 1$, and the detour has the same direction. The result is a Hamiltonian cycle.

Conversely, let $H$ be a Hamiltonian cycle. By @lem:ckl-detour, each detour through $c_j$ returns to the row that it left. Replace each detour by the arc of the row between its two ends. The result $H'$ is a Hamiltonian cycle of the graph without the clause nodes. In that graph the inner nodes of a row have arcs only to their two neighbours in the row. So $H'$ passes through each row in one piece, from one end to the other. It goes from $s$ through rows $1, 2, \dots, n$ in order, since the arcs that leave a row go from its ends to the ends of the next row, or to $t$ from row $n$. Set $x_i = 1$ when row $i$ is traversed to the right. The node $c_j$ is visited by a detour from some row $i$. If its literal is $x_i$, the detour goes from node $3j - 1$ to node $3j$, along the direction of the row, so $x_i = 1$. If it is $\neg x_i$, then $x_i = 0$. Either way $C_j$ is satisfied.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-hamiltonian
n, m := f.N, len(f.Clauses)
L := 3*m + 3 // the row: an end, a buffer, then per clause two nodes and a buffer, an end
row := func(i, k int) int { return i*L + k }
s, t := n*L, n*L+1 // the start and the end of the chain of rows
clause := func(j int) int { return n*L + 2 + j }
g := graphs.New(n*L + 2 + m)
arc := func(u, v int) { g.AddArc(u, v, 0) }
for i := range n {
    for k := 0; k+1 < L; k++ {
        arc(row(i, k), row(i, k+1)) // to the right: x_i is true
        arc(row(i, k+1), row(i, k)) // to the left: x_i is false
    }
    ends := []int{row(i, 0), row(i, L-1)}
    for _, e := range ends {
        if i == 0 {
            arc(s, e)
        }
        if i+1 < n {
            arc(e, row(i+1, 0))
            arc(e, row(i+1, L-1))
        } else {
            arc(e, t)
        }
    }
}
arc(t, s)
for j, c := range f.Clauses {
    for _, l := range c {
        a, b := row(l>>1, 3*j+2), row(l>>1, 3*j+3)
        if l&1 == 1 {
            a, b = b, a // a negated literal is visited while going left
        }
        arc(a, clause(j))
        arc(clause(j), b)
    }
}
return g
```

The buffers matter. Without the buffer between the end of a row and the first pair of nodes, the proof of @lem:ckl-detour fails at that end, since an end has arcs to other rows. The tests run `HasDirectedHamiltonianCycle`, a search by backtracking, on the graphs of 400 random formulas and of 12 formulas with eight clauses on three variables, some of them unsatisfiable. They compare the answers with `BruteSAT`.

## From directed to undirected

::: proposition prop:ckl-undirected (Directions can be removed) {lean="none: the proof replaces each vertex by a path of three vertices, and it is long"}
Let $D$ be a directed graph with at least two nodes. Replace each node $v$ by a path $v_{\mathrm{in}}$, $v_{\mathrm{mid}}$, $v_{\mathrm{out}}$, and each arc $(u, v)$ by the edge $u_{\mathrm{out}} v_{\mathrm{in}}$. The graph $G$ that results has a Hamiltonian cycle if and only if $D$ has one. So HAM-CYCLE is NP-complete.
:::

::: proof
A Hamiltonian cycle $v_1, \dots, v_k$ of $D$ gives the cycle that passes through the three vertices of each $v_i$ in order and uses the edges $(v_i)_{\mathrm{out}} (v_{i+1})_{\mathrm{in}}$. Conversely, let $H$ be a Hamiltonian cycle of $G$. Each $v_{\mathrm{mid}}$ has degree 2, so $H$ contains the path $v_{\mathrm{in}}, v_{\mathrm{mid}}, v_{\mathrm{out}}$. Follow $H$ in the direction in which it passes some such path from in to out. After $v_{\mathrm{out}}$ it takes an edge to some $w_{\mathrm{in}}$, since all other neighbours of $v_{\mathrm{out}}$ are in vertices. Then it must continue to $w_{\mathrm{mid}}$ and $w_{\mathrm{out}}$. So $H$ passes every path from in to out, and the order of the paths is a Hamiltonian cycle of $D$ along its arcs. The graph $G$ has $3n$ vertices, and HAM-CYCLE is in NP.
:::

```go file=examples/D12/sat/reduce.go region=directed-to-undirected
n := g.N()
h := np.NewGraph(3*n, nil) // in(v) = 3v, mid(v) = 3v+1, out(v) = 3v+2
join := func(u, v int) { h[u][v], h[v][u] = true, true }
for v := range n {
    join(3*v, 3*v+1)
    join(3*v+1, 3*v+2)
    for _, a := range g.Out[v] {
        if a.To != v {
            join(3*v+2, 3*a.To)
        }
    }
}
return h
```

::: corollary cor:ckl-tsp (The travelling salesman problem is NP-hard) {lean="none: the proof needs the NP-completeness of Hamiltonian cycles, which this library has not stated yet"}
The decision form of the [[travelling-salesman-problem|travelling salesman problem]], "is there a tour of length at most $L$?", is NP-complete.
:::

::: proof
It is in NP: the tour is the certificate. Given a graph $G$ with $n$ vertices, let the distance be 1 between neighbours and 2 between other vertices, and let $L = n$. A tour of length $n$ uses only edges of $G$, so it is a Hamiltonian cycle of $G$, and every Hamiltonian cycle is such a tour.
:::

So the time $O(2^n n^2)$ of @thm:dyp-held-karp is no accident. A method in polynomial time for the travelling salesman problem would give one for every problem in NP. The Hamiltonian path problem HAM-PATH is NP-complete too (@exr:ckl-ham-path), and with Chapter 11 it follows that each of the two path problems reduces to the other.

::: check chk:ckl-hamiltonian
1. Count the nodes of $D_\varphi$ for the running example (@ex:ckl-running).
2. In @fig:ckl-hamiltonian, which assignments give a Hamiltonian cycle?
3. Why does the reduction from directed to undirected graphs need the middle vertex $v_{\mathrm{mid}}$?
:::
