---
title: Independent sets, cliques and covers
---

## Gadgets

A reduction from 3-SAT to a problem about graphs must express two kinds of choice. Each variable takes one of two values, and each clause picks a literal that makes it true. The reductions of this chapter build a small piece of the target instance for each variable and for each clause, and join the pieces so that their choices agree. Such a piece is a **gadget**. The art of a reduction is in the gadgets, and the proof that it works checks them one at a time.

The first reduction needs only one gadget: a triangle for each clause.

## From 3-SAT to independent set

Let $\varphi$ be a formula of 3-SAT with clauses $C_1, \dots, C_m$. The graph $G_\varphi$ has a vertex for each literal of each clause, so $3m$ vertices. It has two kinds of edges:

1. the three vertices of each clause form a triangle;
2. two vertices are joined when their literals are opposite, $x_i$ and $\neg x_i$, in different clauses.

The reduction maps $\varphi$ to the pair $(G_\varphi, m)$. @fig:ckl-independent-set shows the graph of the running example (@ex:ckl-running).

::: figure fig:ckl-independent-set {fig=d12-ckl-independent-set width=0.85}
The graph $G_\varphi$ of the running example. Each clause is a triangle, and opposite literals are joined. The three filled vertices, $x_1$ in $C_1$, $x_2$ in $C_2$ and $\neg x_3$ in $C_3$, form an independent set, and they come from the assignment $x_1 = x_2 = 1$, $x_3 = 0$.
:::

::: proposition prop:ckl-independent-set (Independent set is NP-complete) {lean="none: this library has only the equivalence with satisfiability, not that the problem is NP-complete"}
$\varphi$ is satisfiable if and only if $G_\varphi$ has an [[independent-set|independent set]] of $m$ vertices. So INDEPENDENT-SET is NP-complete.
:::

::: proof
Let an assignment satisfy $\varphi$. Choose in each clause one literal that it makes true, and let $I$ be the set of the $m$ chosen vertices. Two of them are in different triangles. They are not opposite, since both literals are true. So $I$ is independent.

Conversely, let $I$ be an independent set of $m$ vertices. A triangle holds at most one vertex of $I$, so each triangle holds exactly one. The literals of $I$ contain no opposite pair. So the assignment that makes each literal of $I$ true is well defined. Give the other variables any values. It makes a literal of each clause true, so it satisfies $\varphi$. The graph has $3m$ vertices and $O(m^2)$ edges and is built in polynomial time. INDEPENDENT-SET is in NP by Chapter 11, so it is NP-complete by @thm:npc-complete-in-p.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-independent-set
m := len(f.Clauses)
g := np.NewGraph(3*m, nil) // the vertex 3j+t is the literal t of the clause j
join := func(u, v int) { g[u][v], g[v][u] = true, true }
for j := range m {
    join(3*j, 3*j+1)
    join(3*j, 3*j+2)
    join(3*j+1, 3*j+2)
}
for u := range 3 * m {
    for v := range 3 * m {
        if f.Clauses[u/3][u%3] == f.Clauses[v/3][v%3]^1 {
            join(u, v) // opposite literals
        }
    }
}
return g, m
```

The gadget does two jobs at once. The triangle allows one vertex from each clause, and the edges between opposite literals force the choices to agree. The construction is from R. M. Karp's paper of 1972 [@karp1972], where satisfiability reduces to CLIQUE with the complement of this graph.

::: corollary cor:ckl-clique-cover (Clique and vertex cover) {lean="none: the proof needs the NP-completeness of 3-SAT, which this library has not stated yet"}
CLIQUE and VERTEX-COVER are NP-complete.
:::

::: proof
Both are in NP. INDEPENDENT-SET reduces to CLIQUE by @prop:npc-independent-clique and to VERTEX-COVER by @prop:npc-cover-independent. Part 2 of @thm:npc-complete-in-p finishes the proof.
:::

The three problems differ when one asks for approximations. A vertex cover at most twice the least size is found in polynomial time, from a maximal matching. For cliques no constant factor is possible unless $\mathrm{P} = \mathrm{NP}$, and D25 Probabilistically Checkable Proofs explains why. NP-completeness of a decision problem does not settle how well its optimization form can be approximated.

::: check chk:ckl-independent-set
1. How many vertices and edges does $G_\varphi$ have for the running example?
2. Find another independent set of three vertices in @fig:ckl-independent-set, and read off the assignment.
3. Why must each triangle hold exactly one vertex of an independent set of $m$ vertices?
:::
