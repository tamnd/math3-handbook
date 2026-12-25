---
title: Hypergraphs and k-SAT
---

Chapter 1 showed that a $k$-uniform hypergraph with fewer than $2^{k - 1}$ edges has [[property-b|property B]] (@thm:fmm-property-b-lower). The local lemma puts no bound on the number of edges. It asks only that each edge meet few others.

## Property B

::: theorem thm:lll-property-b (Property B from few intersections) {lean="none: rests on cor:lll-symmetric"}
Let $k \ge 2$, and let $H$ be a finite $k$-uniform hypergraph in which each edge meets at most $d$ other edges. If
$$ e (d + 1) \le 2^{k - 1} , $$ {#eq:lll-property-b}
then $H$ has property B.
:::

::: proof
Color each vertex in one of two colors, independently and uniformly. For an edge $E$ let $A_E$ be the event that $E$ is [[monochromatic|monochromatic]]. Then $\mathbb{P}(A_E) = 2 \cdot 2^{-k} = 2^{1 - k}$. The event $A_E$ is determined by the colors of the vertices of $E$. By @lem:lll-variables the graph that joins two events when their edges meet is a dependency graph of events, and its degrees are at most $d$. Now @eq:lll-property-b is @eq:lll-symmetric with $p = 2^{1 - k}$, and @cor:lll-symmetric gives a coloring in which no edge is monochromatic.
:::

For $k = 10$ the condition allows $d \le 2^9/e - 1 \approx 187.4$, so each edge may meet 187 others, with any number of edges. If each vertex lies in at most $\Delta$ edges, then an edge meets at most $k(\Delta - 1)$ others, and the theorem applies when $\Delta$ is about $2^{k - 1}/(ek)$ (@exr:lll-property-b-degree).

The condition can fail for small $k$ even when a good coloring exists. The ring of @ex:lll-ring has $k = 4$ and $d = 2$, and $3e \approx 8.15 > 8$. The general lemma covers it with the weights of @ex:lll-ring-weights. The Fano plane of @prop:fmm-m3 has $k = 3$ and $d = 6$, and $7e \approx 19.0 > 4$; it has no property B, so no form of the lemma can apply to it.

The proof gives no way to find the coloring. The following search draws the colors again on a bad edge until no bad edge is left. @thm:lll-moser-tardos shows that under @eq:lll-property-b it stops, after at most $m/d$ resamplings on average for a hypergraph with $m$ edges and $d \ge 1$.

::: algorithm alg:lll-hypergraph-coloring (Coloring a hypergraph by resampling)
1. color each vertex 0 or 1, independently and uniformly
2. while some edge is monochromatic, take the first such edge in a fixed order and color its $k$ vertices again, independently and uniformly
3. return the coloring
:::

The program `ColorHypergraph` makes one event for each edge and passes the list to `Resample`, the general loop of @alg:lll-resample. The closure of each event keeps its own edge `f`.

```go file=examples/D4/locallemma/locallemma.go region=hypergraph
events := make([]Event, len(edges))
for i, f := range edges {
    events[i] = Event{Vars: f, Holds: func(x []int) bool { return Monochromatic(f, x) }}
}
return Resample(n, 2, events, maxSteps, rng)
```

## Satisfying formulas

A formula of $k$-SAT has Boolean variables $x_1, \dots, x_n$ and a list of clauses. Each clause is an "or" of $k$ literals on $k$ different variables, where a literal is a variable $x_j$ or its negation $\neg x_j$. An assignment of the values 0 and 1 to the variables satisfies the formula when each clause has a true literal. A clause is violated by exactly one of the $2^k$ assignments of its variables.

::: theorem thm:lll-ksat (Satisfiable formulas) {lean="none: rests on cor:lll-symmetric"}
Let $k \ge 2$. If each clause of a formula of $k$-SAT shares a variable with at most $d$ other clauses and
$$ e (d + 1) \le 2^{k} , $$ {#eq:lll-ksat}
then the formula is satisfiable.
:::

::: proof
Give each variable the value 0 or 1, independently and uniformly. For a clause $C$ let $A_C$ be the event that $C$ is violated. Only one assignment of the $k$ variables of $C$ violates it, so $\mathbb{P}(A_C) = 2^{-k}$. The event $A_C$ is determined by the variables of $C$. By @lem:lll-variables the graph that joins two events when their clauses share a variable is a dependency graph of events. Its degrees are at most $d$, and @eq:lll-ksat is @eq:lll-symmetric with $p = 2^{-k}$. By @cor:lll-symmetric some assignment violates no clause.
:::

A formula with $m < 2^k$ clauses is satisfiable by the union bound, since the mean number of violated clauses is $m 2^{-k} < 1$. @thm:lll-ksat allows any number of clauses. Its condition holds when each variable lies in at most $2^k/(ek)$ clauses (@exr:lll-ksat-variable-degree).

::: example ex:lll-ksat-small (A formula of 4-SAT)
The formula of @fig:lll-ksat has 10 variables and 6 clauses of 4 literals. Each clause shares a variable with at most $d = 4$ others, and $e \cdot 5 = 13.6 \le 16$, so @thm:lll-ksat applies. With the weights $x_C = 1/5$, @eq:lll-general holds, since $2^{-4} = 0.0625 \le \frac{1}{5} (4/5)^4 \approx 0.082$. So by @eq:lll-product at least $0.8^6 \approx 0.262$ of the 1024 assignments satisfy the formula, at least 269 of them. A count of all assignments gives 664.
:::

::: figure fig:lll-ksat {fig=d4-lll-ksat width=1}
A formula of 4-SAT with the variables $x_1, \dots, x_{10}$ and the 6 clauses $C_1, \dots, C_6$, drawn as a bipartite graph. Each clause is joined to its 4 variables, by a solid line for a literal $x_j$ and by a dashed line for $\neg x_j$. Each clause shares a variable with at most $d = 4$ others, and $e \cdot 2^{-4} (d + 1) \approx 0.85 \le 1$. Of the $2^{10} = 1024$ assignments, 664 satisfy the formula.
:::

The search of @alg:lll-hypergraph-coloring works for formulas too.

::: algorithm alg:lll-ksat (Satisfying a formula by resampling)
1. give each variable the value 0 or 1, independently and uniformly
2. while some clause is violated, take the first such clause and give its $k$ variables new values, independently and uniformly
3. return the assignment
:::

In the program a `Literal` is a variable with a sign, and `Violated` tests whether all literals of a clause are false.

```go file=examples/D4/locallemma/locallemma.go region=ksat
events := make([]Event, len(clauses))
for i, c := range clauses {
    vars := make([]int, len(c))
    for j, l := range c {
        vars[j] = l.Var
    }
    events[i] = Event{Vars: vars, Holds: func(x []int) bool { return Violated(c, x) }}
}
return Resample(n, 2, events, maxSteps, rng)
```

## Satisfiability in logic {#sec:lll-link-f2 link=F2}

F2 writes a formula in [[conjunctive-normal-form|conjunctive normal form]] as an "and" of [[clause|clauses]], each an "or" of [[literal|literals]]. The formula is [[satisfiable-formula|satisfiable]] when some [[truth-assignment|truth assignment]] makes it true. @thm:lll-ksat is a test of satisfiability that looks only at how the clauses overlap. It does not look at the signs of the literals.

## Hard and easy formulas {#sec:lll-link-d12 link=D12}

D12 proves that [[cnf-sat|CNF-SAT]] and [[three-sat|3-SAT]] are NP-complete, so no fast algorithm is known for all formulas. @alg:lll-ksat is fast on the formulas of @thm:lll-ksat: the mean number of resamplings is at most $m/d$ for $m$ clauses and $d \ge 1$. For $k = 3$ the theorem asks $d \le 1$, and such formulas are easy anyway (@exr:lll-3sat-dependencies).

::: check chk:lll-property-b
1. For $k = 6$, what is the largest $d$ that @thm:lll-property-b allows?
2. Why does a clause of $k$ literals on different variables have probability exactly $2^{-k}$ to be violated? What changes if a clause contains both $x_1$ and $\neg x_1$?
3. A $5$-uniform hypergraph has 1000 edges, and each edge meets at most 4 others. Which of @thm:fmm-property-b-lower and @thm:lll-property-b shows that it has property B?
:::
