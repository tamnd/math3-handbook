---
title: Constraint graphs
---

Constraints on two variables can be drawn as edges. Then walks and eigenvalues are at our service. The price is a larger alphabet.

## Letters on the vertices

In this chapter a graph is finite and undirected, and it may have loops and parallel edges, as in @sec:bppr-expanders. A loop at $v$ counts once in the degree of $v$. In this section and in @sec:pcpg-powering the letter $n$ stands for the number of vertices.

::: definition def:pcpg-constraint-graph (Constraint graph, unsat value) {lean="none: used only with polynomial-time reductions"}
A [[constraint-graph|**constraint graph**]] $G = (V, E, \Sigma, C)$ is a graph $(V, E)$ with $n \geq 1$ vertices, an *alphabet* $\Sigma$ with at least two letters, and a *constraint* for each edge. The constraint $C_e$ of an edge $e$ between $u$ and $v$ is a set of pairs $(a, b) \in \Sigma \times \Sigma$, where $a$ belongs to $u$ and $b$ to $v$.

An *assignment* is a function $\sigma \colon V \to \Sigma$. It *violates* $e$ if $(\sigma(u), \sigma(v)) \notin C_e$. The [[unsat-value|**unsat value**]] $\mathrm{UNSAT}(G)$ is the least part of the edges that an assignment violates,
$$ \mathrm{UNSAT}(G) = \min_{\sigma} \frac{ | \{ e \in E : \sigma \text{ violates } e \} | }{|E|} , $$ {#eq:pcpg-unsat}
and $\mathrm{UNSAT}(G) = 0$ if $E$ is empty.
:::

At a loop both letters are the same letter $\sigma(v)$. For $|\Sigma| = 2^w$ a constraint graph is a constraint satisfaction problem with $2w$ bits in each constraint, and $\mathrm{UNSAT} = 1 - \mathrm{val}$. The number of violated edges is an integer, so $\mathrm{UNSAT}(G) = 0$ or $\mathrm{UNSAT}(G) \geq \frac{1}{|E|}$.

::: example ex:pcpg-colouring (Colours)
Let $H$ be a graph without loops. Take its vertices and edges, the alphabet $\{1, 2, 3\}$, and the constraint "the two letters are different" for each edge. The unsat value is $0$ exactly if $H$ has a colouring with three colours. By @thm:ckl-colouring it is $\mathrm{NP}$-hard to tell $\mathrm{UNSAT}(G) = 0$ from $\mathrm{UNSAT}(G) \geq \frac{1}{|E|}$. This is where the proof of the PCP theorem starts.

Take two colours and a cycle with $n = 5$ vertices. Around an odd cycle the colours cannot alternate, so one edge is violated, and one is enough. So the unsat value is $\frac15$.
:::

::: example ex:pcpg-formula-graph (A formula)
Let $\varphi$ be a formula with clauses of three literals on three different variables. The constraint graph $G_\varphi$ has a vertex for each variable and one for each clause. Its alphabet is $\{0, 1\}^3$. The first bit of the letter of a variable is its value, and the other two bits are ignored. The letter of a clause proposes values for its three variables. An edge joins each clause to each of its variables. Its constraint says that the proposed values satisfy the clause and that the proposed value of this variable is its value. @fig:pcpg-graph shows such a graph.

If an assignment $\sigma$ of $G_\varphi$ violates $k$ edges, then the values at the variables violate at most $k$ clauses: a clause without a violated edge is satisfied. Conversely, a clause that is violated by the values costs only one edge, because the clause can propose the values with one bit changed. So the least number of violated edges is the least number of violated clauses. If $\varphi$ has $m$ clauses and each assignment violates at least $\varepsilon m$ of them, then $\mathrm{UNSAT}(G_\varphi) \geq \frac{\varepsilon}{3}$.
:::

::: figure fig:pcpg-graph {fig=d14-pcpg-graph width=0.95}
The constraint graph of $(x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee x_4) \wedge (x_1 \vee \neg x_3 \vee \neg x_4)$ with an assignment that violates no edge.
:::

The program finds the unsat value by a full search. It gives the letters $0, \dots, K - 1$ to the vertices one after the other and stops a branch when it already has as many violated edges as the best assignment so far. The method `costs` returns a table: the entry `[v][u][a*K+b]` for $u \leq v$ is the number of edges between $u$ and $v$ that are violated by $a$ at $v$ and $b$ at $u$.

```go file=examples/D14/pcp/pcp.go region=graph
// Graph is a constraint graph. The vertices are 0, ..., N-1, and the letters are 0, ..., K-1.
type Graph struct {
    N, K  int
    Edges []Edge
}

// Edge joins U and V. OK says if the letter a at U and the letter b at V satisfy the constraint.
type Edge struct {
    U, V int
    OK   func(a, b int) bool
}

// Unsat returns the least number of violated edges over all assignments, and the first assignment
// that reaches it.
func (g Graph) Unsat() (least int, best []int) {
    cost := g.costs()
    least = len(g.Edges) + 1
    sigma := make([]int, g.N)
    var place func(v, bad int)
    place = func(v, bad int) {
        if bad >= least {
            return // no assignment that begins like this is better
        }
        if v == g.N {
            least, best = bad, slices.Clone(sigma)
            return
        }
        for a := range g.K {
            sigma[v] = a
            sum := bad
            for u := range v + 1 {
                sum += cost[v][u][a*g.K+sigma[u]]
            }
            place(v+1, sum)
        }
    }
    place(0, 0)
    return least, best
}
```

The search looks at up to $K^n$ assignments. If some algorithm did the same in polynomial time, then $\mathrm{P} = \mathrm{NP}$ by @ex:pcpg-colouring.

## A constant degree

The next two lemmas change the graph so that walks on it behave well. A vertex with many edges is replaced by many vertices that must agree. An expander inside the group makes it expensive to disagree. @fig:pcpg-degree shows this for one vertex.

As in @sec:bppr-walks, $\lambda(G)$ is the largest absolute value of an eigenvalue of the regular graph $G$ other than the first one, which is the degree. We use the graphs $H_k$ of @cor:bppr-expander-every-size, built from the graphs of @thm:bppr-gabber-galil. They exist for each $k \geq 1$, they have $k$ vertices and the degree $32$, and $\lambda(H_k) \leq 24 + 5 \sqrt 2 < 31.08$. In particular $H_1$ is one vertex with $32$ loops.

::: lemma lem:pcpg-degree (Constant degree) {lean="none: rests on the expander graphs, which are not in Mathlib"}
There is an algorithm in polynomial time that turns each constraint graph $G$ with at least one edge and without loops into a constraint graph $G'$ over the same alphabet with these properties.

1. $G'$ is $33$-regular, it has $2|E|$ vertices, and $|E'| \leq 65 |E|$. Each letter satisfies the constraint of each loop.
2. If $\mathrm{UNSAT}(G) = 0$, then $\mathrm{UNSAT}(G') = 0$.
3. $\mathrm{UNSAT}(G') \geq \frac{1}{600} \mathrm{UNSAT}(G)$.
:::

::: figure fig:pcpg-degree {fig=d14-pcpg-degree width=0.95}
A vertex of degree $5$ becomes a cloud of $5$ points. The heavy lines are the old edges. The thin lines inside the cloud demand equal letters.
:::

::: proof
*Construction* (@fig:pcpg-degree). Drop the vertices without edges. A vertex $v$ of degree $k \geq 1$ becomes a *cloud* of $k$ points, one for each edge at $v$. The point of $v$ and $e$ is $(v, e)$. An old edge $e$ between $u$ and $v$ becomes an edge between $(u, e)$ and $(v, e)$ with its old constraint. On each cloud with $k$ points we put a copy of $H_k$ with the constraint "the two letters are equal". Each point has degree $1 + 32$. There are $\sum_v \deg v = 2|E|$ points, since $G$ has no loops, so there are at most $32 \cdot 2 |E|$ new edges. This gives Part 1. The graphs $H_k$ are computed in polynomial time, and an equality holds at each loop.

*Part 2.* If $\sigma$ violates no edge of $G$, give all points of the cloud of $v$ the letter $\sigma(v)$.

*Part 3.* Let $\sigma'$ be *any* assignment of $G'$. We show that it violates at least $\frac{1}{600} \mathrm{UNSAT}(G) |E'|$ edges. Let $\sigma(v)$ be the letter that occurs most often in the cloud of $v$. If there is more than one, take the first in a fixed order. Let $F$ be the set of the edges of $G$ that $\sigma$ violates, so that $|F| \geq \mathrm{UNSAT}(G) |E|$. Let $S$ be the set of the points $(v, e)$ with $\sigma'(v, e) \neq \sigma(v)$.

Let $e \in F$. If $\sigma'$ does not violate the copy of $e$ in $G'$, then one of the two ends of the copy is in $S$. Different edges have different ends in $G'$. So $\sigma'$ violates at least $|F| - |S|$ old edges. If $|S| \leq \frac{|F|}{2}$, these are at least $\frac{|F|}{2}$ edges.

Now let $|S| > \frac{|F|}{2}$. Look at the cloud of $v$ with $k$ points. For a letter $a \neq \sigma(v)$ let $S_a$ be the set of its points with the letter $a$. The letter $\sigma(v)$ occurs at least as often, so $|S_a| \leq \frac k2$. By @cor:bppr-edge-expansion at least
$$ \frac{32 - \lambda(H_k)}{2} |S_a| \geq \frac{8 - 5 \sqrt 2}{2} |S_a| > 0.464 \, |S_a| $$
edges of the cloud lead from $S_a$ to its complement, and $\sigma'$ violates all of them. An edge is counted for at most two letters $a$. So $\sigma'$ violates more than $0.232 \, |S|$ edges in the clouds, and this is more than $0.116 \, |F|$.

In both cases $\sigma'$ violates at least $0.116 \, |F| \geq 0.116 \, \mathrm{UNSAT}(G) \, |E| \geq \frac{0.116}{65} \mathrm{UNSAT}(G) \, |E'|$ edges, and $\frac{0.116}{65} > \frac{1}{600}$. If $F$ is empty, there is nothing to prove.
:::

The clouds with one or two points need no extra care. For $k = 1$ there is no letter other than $\sigma(v)$, and for $k = 2$ the bound $|S_a| \leq \frac k2$ holds with $|S_a| \leq 1$.

## An expander

::: lemma lem:pcpg-expanderize (A gap for the eigenvalues) {lean="none: rests on the expander graphs, which are not in Mathlib"}
There is an algorithm in polynomial time that turns the graph $G'$ of @lem:pcpg-degree into a constraint graph $G''$ on the same vertices and over the same alphabet with these properties.

1. $G''$ is $130$-regular, $\lambda(G'') \leq 122 + 5 \sqrt 2 < 129.08$, and $|E''| \leq 7 |E'|$. At each vertex there are at least $65$ loops, and each letter satisfies the constraint of each loop.
2. If $\mathrm{UNSAT}(G') = 0$, then $\mathrm{UNSAT}(G'') = 0$.
3. $\mathrm{UNSAT}(G'') \geq \frac17 \mathrm{UNSAT}(G')$.
:::

::: proof
Let $G'$ have $n$ vertices. Add the edges of $H_n$ and $65$ loops at each vertex. All new edges get the constraint $\Sigma \times \Sigma$, which is always true. The degree is $33 + 32 + 65 = 130$.

*Eigenvalues.* The adjacency matrix is $A' + A_H + 65 I$, where $A'$ belongs to $G'$ and $A_H$ to $H_n$. All three matrices have the eigenvector $\mathbf{1}$, so they map the vectors orthogonal to $\mathbf{1}$ to such vectors. On these vectors $A'$ stretches lengths by at most $33$, $A_H$ by at most $\lambda(H_n) \leq 24 + 5 \sqrt 2$, and the loops by $65$. So each eigenvalue of $G''$ other than the first is at most $33 + 24 + 5 \sqrt 2 + 65 = 122 + 5 \sqrt 2$ in absolute value.

*Edges.* An edge gives at most $2$ to the sum of the degrees, so $33 n \leq 2 |E'|$. At most $32 n + 65 n = 97 n \leq \frac{194}{33} |E'| < 6 |E'|$ edges are new. This gives Part 1.

Each assignment violates the same edges in $G'$ and in $G''$. So Part 2 holds, and for Part 3 only the number of all edges has changed, by a factor of at most $7$.
:::

The two lemmas together lose a factor of $7 \cdot 600 = 4200$. That is much, but it is a constant. The next section wins it back.

::: check chk:pcpg-constraint-graphs
1. What is the unsat value of a triangle with two colours and the constraint "different"?
2. Why does the constant in @lem:pcpg-degree not depend on the size of the alphabet?
3. Why must the loops in @lem:pcpg-expanderize have a constraint that is always true?
:::
