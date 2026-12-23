---
title: Subproblems and memoization
---

## Fibonacci numbers by recursion

The recursion $F_n = F_{n-1} + F_{n-2}$ with $F_0 = 0$ and $F_1 = 1$ (@def:fibonacci) becomes a program at once. The Go function `FibNaive` calls itself for $n - 1$ and for $n - 2$. Let $C(n)$ be the number of calls that it makes for $n$. Then $C(0) = C(1) = 1$ and $C(n) = 1 + C(n-1) + C(n-2)$ for $n \ge 2$. So $C(n) + 1 = (C(n-1) + 1) + (C(n-2) + 1)$, and $C(n) + 1$ satisfies the Fibonacci recurrence with the start values 2 and 2. By induction, $C(n) = 2F_{n+1} - 1$. For $n = 6$ this gives the 25 calls of @fig:dyp-opening. Since $F_{n+1} \ge \varphi^{n-1}$ with $\varphi = (1 + \sqrt 5)/2 \approx 1.618$, the time grows exponentially.

The calls repeat. The call for $F_n$ makes a call for $F_{n-2}$, and its call for $F_{n-1}$ makes another one. Each repeated call does all its work again. There are only $n + 1$ different calls, one for each $k \le n$.

## Memoization

The first cure keeps the recursion and adds a table. Before a call computes $F_k$, it looks in the table. If $F_k$ is there, the call returns it. Otherwise the call computes $F_k$ by the recursion and stores it. This technique is **memoization**: a recursive function stores the answer to each call, and the next call with the same argument looks it up. In the Go function `FibMemo` the table is a map from $k$ to $F_k$.

```go file=examples/D12/dynprog/fib.go region=fib-memo
var f func(k int) int
f = func(k int) int {
    if k < 2 {
        return k
    }
    if v, ok := memo[k]; ok { // solved before: look it up
        return v
    }
    memo[k] = f(k-1) + f(k-2)
    return memo[k]
}
```

Each $k \le n$ now does the work of the addition once. Every later call for $k$ costs one lookup. There are at most two calls from each $k$, so the whole computation takes $O(n)$ steps on the word RAM, as long as the numbers fit in a word. The recursion still has $n$ levels, and that needs a stack of $n$ frames.

The second cure drops the recursion. It fills the table from the bottom: $F_0$ and $F_1$ first, then $F_2$, and so on. Each entry needs only entries that are already there. For Fibonacci only the last two entries matter, so two variables are enough. The Go function `FibTable` takes $O(n)$ steps and $O(1)$ space.

```go file=examples/D12/dynprog/fib.go region=fib-table
a, b := 0, 1 // F(k) and F(k+1), for k = 0
for k := 0; k < n; k++ {
    a, b = b, a+b
}
return a
```

## The subproblem graph

The two programs share a structure. A problem is solved by the answers to smaller problems, its subproblems. Some subproblems are shared. A table holds the answer to each subproblem, and each answer is computed once. This method is **dynamic programming**. The answer to a problem is written in terms of the answers to subproblems of the same kind, and each of these answers is computed once and stored in a table. The name is from R. Bellman, who used it for problems of decisions in stages. "Programming" meant planning, as in linear programming, and not writing code.

::: definition def:dyp-subproblem-graph (Subproblem graph)
The **subproblem graph** of a recurrence is the directed graph with a vertex for each subproblem and an arc from $P$ to $Q$ when the recurrence for $P$ uses the answer to $Q$ directly.
:::

::: lean def:dyp-subproblem-graph
:::

The subproblem graph of the Fibonacci recursion has the vertices $0, \dots, n$ and, for each $k \ge 2$, the arcs from $k$ to $k - 1$ and to $k - 2$. @fig:dyp-opening draws it for $n = 6$, next to the tree of calls. The tree unfolds the graph: each path from the root of the graph becomes a node of the tree. A small graph can have an exponential number of paths, and the plain recursion pays for each path.

The graph must be acyclic. A cycle $P \to \dots \to P$ would mean that the answer to $P$ depends on itself, and the recursion would not stop. Memoization visits the graph in the order of a depth-first search from the top problem, and a subproblem is finished after all subproblems that it uses. Bottom-up filling needs an order in which each subproblem comes after the subproblems that it uses. This is a topological order of the reversed graph (@def:gra-topological). In most problems the order is natural: increasing $k$, increasing prefixes, or increasing lengths of intervals.

::: proposition prop:dyp-memo-cost (The cost of a dynamic program) {lean="none: the statement counts the calls of a recursion with memoization, and this library has no model of memoization yet"}
Let a recurrence have the set $V$ of subproblems, and let the answer to $P \in V$ take $w(P)$ steps once the answers that it uses are known. If each table lookup takes $O(1)$ steps, then memoization and bottom-up filling in a topological order both take $O\bigl(\sum_{P \in V} (1 + w(P))\bigr)$ steps.
:::

::: proof
Bottom-up filling visits each $P$ once, and each visit takes $O(1 + w(P))$ steps, since the answers that it uses are already in the table. With memoization, a call for $P$ either finds $P$ in the table or computes it. It computes $P$ only once, at a cost of $O(1 + w(P))$ steps beside the calls that it makes. Each such computation makes at most $w(P)$ calls. So the number of calls that find their answer in the table is at most $\sum_P w(P)$, and each costs $O(1)$ steps.
:::

Usually $w(P)$ is about the out-degree of $P$ in the subproblem graph. Then the cost is $O(|V| + |A|)$ for the set $A$ of arcs, as for a search of the graph. For Fibonacci, $|V| = n + 1$ and $|A| = 2n - 2$, so the cost is $O(n)$.

## Optimal substructure

Most problems of this chapter ask for a best solution: a set of largest value, a path of least weight, a shortest tour. A recurrence for the best value needs a property of the problem. A problem has **optimal substructure** when an optimal solution is made of optimal solutions to subproblems. Then the best value of a problem comes from the few choices of the first or last step. It is the best, over these choices, of the cost of the step plus the best value of the subproblem that is left.

Each section below follows the same plan.

1. Define the subproblems, usually by a few integers, such as a prefix length or an interval of indices.
2. Write the recurrence and prove it, by optimal substructure and an exchange of a part of a solution.
3. Fill the table in an order in which each entry uses only earlier entries.
4. Walk back through the table to recover a solution, not only its value.
5. Bound the cost by @prop:dyp-memo-cost.

@sec:dyp-shortest-paths returns to optimal substructure, under the name of the principle of optimality. It also gives a problem where the property fails, so that no recurrence of this form exists.

::: check chk:dyp-subproblems
1. How many calls does `FibNaive` make for $n = 10$, and how many additions does `FibTable` make?
2. Draw the subproblem graph of the recurrence $T_n = T_{n-1} + T_{n-2} + T_{n-3}$ for $n = 5$. How many arcs does it have?
3. The binomial coefficients satisfy $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$. What are the subproblems for $\binom{n}{k}$, and how many steps does the table take?
:::
