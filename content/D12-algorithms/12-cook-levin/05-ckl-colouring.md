---
title: Colouring with three colours
---

## The problem

For a fixed $k$, the **colouring problem** with $k$ colours, $k$-COLOURING, asks whether a graph has a [[coloring|colouring]] with $k$ colours (@def:coloring). For $k = 2$ it is in P: a graph has a colouring with two colours exactly when it is bipartite (@def:bipartite-graph), and breadth-first search tests this in $O(n + m)$ steps, as D1 shows. For $k = 3$ the problem is NP-complete. The reduction from 3-SAT builds a graph from three kinds of gadgets.

1. The palette is a triangle with vertices $T$, $F$ and $B$. Its three vertices get three different colours, and we name the colours after them: true, false and base.
2. Each variable $x_i$ has two vertices, $x_i$ and $\neg x_i$, joined to each other and to $B$. So one of them gets the colour of $T$ and the other the colour of $F$.
3. The "or" gadget takes two vertices $a$ and $b$. It adds a triangle $p$, $q$, $r$ and the edges $ap$ and $bq$, and $r$ is its output. Each clause $(\ell_1 \vee \ell_2 \vee \ell_3)$ gets two "or" gadgets in a row: the first on $\ell_1$ and $\ell_2$, the second on its output and $\ell_3$. The final output is joined to $F$ and $B$.

@fig:ckl-colouring shows the gadgets for one clause. The graph has $3 + 2n + 6m$ vertices for $n$ variables and $m$ clauses.

::: figure fig:ckl-colouring {fig=d12-ckl-colouring width=0.95}
The graph for the clause $C_1 = (x_1 \vee \neg x_2 \vee x_3)$. The palette triangle is at the top, and each variable has a pair of vertices joined to $B$. Two "or" triangles below the literals lead to the output, which dashed edges join to $F$ and $B$, so it must get the colour of $T$. The colours come from $x_1 = x_2 = 1$ and $x_3 = 0$.
:::

::: lemma lem:ckl-or-gadget (The "or" gadget)
Take a colouring with the three colours of $T$, $F$ and $B$.

1. If $a$ and $b$ both have the colour of $F$, then $r$ has the colour of $F$.
2. Let $a$ and $b$ have colours in $\{T, F\}$, and let at least one of them have the colour of $T$. Then the colours of $a$ and $b$ extend to a colouring of the gadget in which $r$ has the colour of $T$.
:::

::: proof
1. The vertices $p$ and $q$ are joined to $a$ and $b$, so neither has the colour of $F$. They differ, so they have the colours of $T$ and $B$, and $r$ has the third colour, that of $F$.
2. If $a$ has the colour of $T$, give $p$ the colour of $F$, $q$ the colour of $B$ and $r$ the colour of $T$. The edge $bq$ is fine, since $b$ is not coloured $B$. If $b$ has the colour of $T$, exchange the roles of $p$ and $q$.
:::

::: lean lem:ckl-or-gadget
:::

## The reduction

::: theorem thm:ckl-colouring (Colouring with three colours is NP-complete) {lean="none: the proof needs the NP-completeness of 3-SAT, which this library has not stated yet"}
3-COLOURING is NP-complete, and so is $k$-COLOURING for each $k \ge 3$.
:::

::: proof
A colouring is a certificate that a verifier checks edge by edge, so $k$-COLOURING is in NP. Let $G$ be the graph above for a formula $\varphi$ of 3-SAT. It is built in time $O(n + m)$.

Let an assignment satisfy $\varphi$. Colour the palette, give each true literal the colour of $T$, and give each false literal the colour of $F$. The edges of the pairs and the edges to $B$ are fine. Take a clause. If $\ell_1$ or $\ell_2$ is true, the first gadget has output coloured $T$ by part 2 of @lem:ckl-or-gadget, and the second one too, by part 2 again. If $\ell_1$ and $\ell_2$ are false, the colours of $p$ and $q$ in the first gadget are forced as in part 1, and its output has the colour of $F$. Then $\ell_3$ is true, and the second gadget has output coloured $T$ by part 2. The output is coloured $T$, so its edges to $F$ and $B$ are fine.

Conversely, take a colouring of $G$ with three colours, and name the colours after the palette. Each literal vertex is joined to $B$, so it has the colour of $T$ or $F$, and the two vertices of a variable differ. Set $x_i$ true when the vertex $x_i$ has the colour of $T$. Suppose that a clause has three false literals. Part 1 of @lem:ckl-or-gadget gives the first output the colour of $F$, and then the second output too. But the final output is joined to $F$. This contradiction shows that every clause has a true literal, so $\varphi$ is satisfiable.

For $k > 3$, add $k - 3$ new vertices joined to each other and to all vertices of a graph $H$. The new graph has a colouring with $k$ colours if and only if $H$ has a colouring with three colours, since the new vertices use $k - 3$ colours that no vertex of $H$ may use.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-colouring
const T, F, B = 0, 1, 2 // the palette triangle: true, false, base
n, m := f.N, len(f.Clauses)
g := np.NewGraph(3+2*n+6*m, nil)
join := func(u, v int) { g[u][v], g[v][u] = true, true }
lit := func(l int) int { return 3 + l } // the vertex of the literal l
join(T, F)
join(T, B)
join(F, B)
for i := range n {
    join(lit(Pos(i)), lit(Neg(i)))
    join(lit(Pos(i)), B)
    join(lit(Neg(i)), B)
}
// or joins a and b to two corners of a new triangle and returns its third corner
next := 3 + 2*n
or := func(a, b int) int {
    p, q, r := next, next+1, next+2
    next += 3
    join(p, q)
    join(p, r)
    join(q, r)
    join(a, p)
    join(b, q)
    return r
}
for _, c := range f.Clauses {
    out := or(or(lit(c[0]), lit(c[1])), lit(c[2]))
    join(out, F)
    join(out, B) // so out must have the colour of T
}
return g
```

The tests compare `Colourable` on the graph, a search by backtracking, with `DPLL` on the formula, for 400 random formulas of 3-SAT with 3 or 4 variables. Karp's paper reduced 3-SAT to the chromatic number with $n + 1$ colours for $n$ variables, so the number of colours grew with the formula [@karp1972]. L. Stockmeyer proved in 1973 that three colours are already hard, even for planar graphs [@stockmeyer1973], and @exr:ckl-planar shows how a gadget for crossings gives this result. M. R. Garey, D. S. Johnson and L. Stockmeyer gave more reductions of this kind in 1976 [@garey1976]. The gadgets above are a common form of the proof in textbooks [@kleinberg2006]. For planar graphs, four colours always suffice, so 4-COLOURING is trivial there, while 3-COLOURING is hard.

So the chromatic number (@def:chromatic-number) is hard to compute: the question "is $\chi(G) \le 3$?" is NP-complete. The step from two to three colours repeats the step from 2-SAT to 3-SAT.

::: check chk:ckl-colouring
1. Why are the literal vertices joined to $B$?
2. In the "or" gadget, let $a$ have the colour of $B$ and $b$ the colour of $F$. Which colours can $r$ get?
3. Give the vertex count of the graph for the running example (@ex:ckl-running).
:::
