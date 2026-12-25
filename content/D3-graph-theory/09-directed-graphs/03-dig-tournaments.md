---
title: Tournaments and Hamiltonian paths
---

A round robin gives a directed graph with exactly one arc between any two vertices. These graphs have a rich theory of their own, and they are the subject of the rest of the first half of this chapter.

::: definition def:dig-tournament (Tournament)
A **tournament** is an orientation of a complete graph $K_n$. The [score]{.idx} $s(v)$ of a vertex $v$ is its out-degree, the number of vertices that $v$ beats.
:::

::: lean def:dig-tournament
:::

A tournament on $n$ vertices has $\binom{n}{2}$ arcs, so the scores add up to $\binom{n}{2}$ by @prop:dig-degree-sum. On a fixed set of $n$ vertices there are $2^{\binom{n}{2}}$ tournaments, one for each choice of the winners.

## Transitive tournaments

::: definition def:dig-transitive-tournament (Transitive tournament)
A **transitive tournament** is a tournament in which $u \to v$ and $v \to w$ imply $u \to w$, where $u \to v$ means that $uv$ is an arc.
:::

::: lean def:dig-transitive-tournament
:::

A linear order $v_1, \dots, v_n$ gives a transitive tournament: $v_i \to v_j$ when $i < j$. The next proposition says that every transitive tournament arises in this way.

::: proposition prop:dig-transitive (Transitive tournaments) {lean="none: Mathlib has no tournaments, and its Digraph library has no walks or cycles"}
For a tournament $T$ on $n$ vertices the following are equivalent:

1. $T$ is transitive;
2. $T$ is acyclic;
3. the scores of $T$ are $0, 1, \dots, n - 1$ in some order.
:::

::: proof
Let $T$ be transitive, and suppose $v_1, v_2, \dots, v_k, v_1$ is a directed cycle. Transitivity along $v_1 \to v_2 \to \dots \to v_k$ gives $v_1 \to v_k$, but $v_k \to v_1$, and only one of the two arcs is there. So 1 implies 2.

Let $T$ be acyclic. By @thm:dig-topological-order it has a topological order $v_1, \dots, v_n$. Each pair is joined by an arc, and every arc goes forward, so $v_i$ beats exactly the $n - i$ vertices after it. So 2 implies 3.

Let the scores be $0, \dots, n - 1$. The vertex $u$ with score $n - 1$ beats all others. In $T - u$ every other vertex keeps its score, so the scores of $T - u$ are $0, \dots, n - 2$. By induction on $n$, $T - u$ is transitive, and since $u$ beats everybody, $T$ is transitive. So 3 implies 1.
:::

So up to isomorphism there is exactly one transitive tournament on $n$ vertices, and on a fixed set of $n$ vertices there are $n!$ of them, one for each order. A tournament is transitive if and only if it has no directed cycle of length 3 (@exr:dig-transitive-triangle).

## Hamiltonian paths

A [Hamiltonian path]{.idx} of a directed graph is a directed path through all its vertices, and a Hamiltonian cycle is a directed cycle through all its vertices. Chapter 4 showed how hard these are to find in graphs. In tournaments a path always exists. L. Rédei proved this in 1934 [@redei1934].

::: theorem thm:dig-redei (Rédei's theorem) {lean="none: Mathlib has no tournaments, and its Digraph library has no paths"}
Every tournament has a Hamiltonian path.
:::

::: proof
We use induction on the number $n$ of vertices. For $n = 1$ the path is one vertex. Let $n \ge 2$, take a vertex $v$, and let $v_1 \to v_2 \to \dots \to v_{n-1}$ be a Hamiltonian path of $T - v$. If $v \to v_1$, put $v$ in front. If $v_{n-1} \to v$, put $v$ at the end. Otherwise $v_1 \to v$ and $v \to v_{n-1}$. Let $i$ be the least index with $v \to v_i$. Then $i \ge 2$ and $v_{i-1} \to v$, so
$$ v_1 \to \dots \to v_{i-1} \to v \to v_i \to \dots \to v_{n-1} $$
is a Hamiltonian path of $T$.
:::

@fig:dig-redei shows the step. Rédei proved more: the number of Hamiltonian paths of a tournament is always odd. A transitive tournament has exactly one, by @prop:dig-transitive and @exr:dig-unique-path.

::: figure fig:dig-redei {fig=d3-dig-redei width=0.8}
The insertion step. The path $v_1 \to \dots \to v_5$ runs along the bottom. The new vertex $v$ loses to $v_1$ and $v_2$ and beats $v_3$, so it goes in between $v_2$ and $v_3$. The two arcs at $v$ that the new path uses are thick.
:::

The proof needs only a place $i$ with $v_{i-1} \to v \to v_i$, and binary search finds one quickly. Keep two positions $lo \le hi$ with the property that $v$ loses to the vertex immediately before $lo$, or $lo$ is the start, and $v$ beats the vertex at $hi$, or $hi$ is the end. Test the vertex in the middle and move one of the two positions to it.

::: algorithm alg:dig-tournament-path (Hamiltonian path by binary insertion)
Input: a tournament on the vertices $v_1, \dots, v_n$.

1. start with the empty path
2. for $j = 1, \dots, n$: find by binary search a place in the path where $v_j$ loses to the vertex before and beats the vertex after, and insert $v_j$ there
:::

The vertex $v_j$ needs at most $\lceil \log_2 j \rceil$ games to find its place. So the algorithm asks at most $n \lceil \log_2 n \rceil$ times who won. On a transitive tournament it is binary insertion sort, and the path is the sorted order. So no method can ask fewer than $\log_2 n!$ times in general (@exr:dig-insertion-count). In `examples/D3/digraph` the function `TournamentPath` asks a function `beats`:

```go file=examples/D3/digraph/digraph.go region=insertion
for v := range n {
    // Keep: lo = 0 or path[lo-1] -> v, and hi = len(path) or v -> path[hi].
    lo, hi := 0, len(path)
    for lo < hi {
        mid := (lo + hi) / 2
        if beats(v, path[mid]) {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    path = slices.Insert(path, lo, v) // now path[lo-1] -> v -> path[lo+1]
}
```

## Hamiltonian cycles

A Hamiltonian cycle passes through every vertex, so a tournament with one is strong. P. Camion proved the converse in 1959 [@camion1959].

::: theorem thm:dig-camion (Camion's theorem) {lean="none: Mathlib has no tournaments, and its Digraph library has no cycles and no strong connectivity"}
A tournament with at least three vertices has a Hamiltonian cycle if and only if it is strong.
:::

J. W. Moon proved a stronger result in 1966 [@moon1966]. A directed graph on $n$ vertices is [vertex-pancyclic]{.idx} if each vertex lies on a directed cycle of each length $3, 4, \dots, n$.

::: theorem thm:dig-moon (Moon's theorem) {lean="none: Mathlib has no tournaments, and its Digraph library has no cycles and no strong connectivity"}
Every strong tournament with at least three vertices is vertex-pancyclic.
:::

::: proof
Let $T$ be a strong tournament on $n \ge 3$ vertices, and let $v$ be a vertex. First, $v$ lies on a directed cycle of length 3. Let $O$ be the set of the vertices that $v$ beats, and $I$ the set of those that beat $v$. Both are not empty, since $v$ reaches every vertex and every vertex reaches $v$. No arc goes from $v$ to $I$. If no arc went from $O$ to $I$ either, then $\{v\} \cup O$ would not reach $I$. So some $o \in O$ beats some $i \in I$, and $v \to o \to i \to v$ is a directed cycle.

Now let $C = v_0 \to v_1 \to \dots \to v_{k-1} \to v_0$ be a directed cycle with $v_0 = v$ and $3 \le k < n$. We find a directed cycle of length $k + 1$ through $v$. Two cases arise.

Case 1: some vertex $x$ off $C$ beats a vertex of $C$ and loses to another one. Go around $C$. Somewhere the arc between $x$ and $v_i$ goes into $x$ and the arc between $x$ and $v_{i+1}$ goes out of $x$, with $v_k = v_0$. Then $v_i \to x \to v_{i+1}$, and we insert $x$ into $C$ between $v_i$ and $v_{i+1}$. The new cycle still contains $v$.

Case 2: each vertex off $C$ beats all of $C$ or loses to all of $C$. Let $A$ be the set of those that beat all of $C$, and $B$ the set of those that lose to all of $C$. All arcs between $C$ and $B$ go into $B$, and $C$ reaches the vertices off $C$, so $B$ is not empty. In the same way $A$ is not empty. A path from $B$ to $C$ must use an arc from $B$ to $A$, since no arc goes from $B$ to $C$. So some $b \in B$ beats some $a \in A$. Then
$$ v_0 \to b \to a \to v_2 \to v_3 \to \dots \to v_{k-1} \to v_0 $$
is a directed cycle of length $k + 1$ through $v$. It drops $v_1$ and adds $a$ and $b$.

Start from the cycle of length 3 and apply the step $n - 3$ times.
:::

The case $k = n$ of the theorem gives the hard half of @thm:dig-camion, and @exr:dig-camion-direct asks for a direct proof. @fig:dig-camion shows a Hamiltonian cycle of a strong tournament. Every tournament splits into strong components, and the condensation is acyclic by @thm:dig-condensation. The condensation of a tournament is again a tournament, so it is transitive by @prop:dig-transitive. So the strong components come in a line $T_1, T_2, \dots, T_k$, and every vertex of $T_i$ beats every vertex of $T_j$ for $i < j$. Hamiltonian cycles of the components, each opened at one arc, join into a Hamiltonian path of $T$. This is a second proof of @thm:dig-redei.

::: figure fig:dig-camion {fig=d3-dig-camion width=0.42}
A strong tournament on six vertices. The thick arcs form a Hamiltonian cycle $0 \to 1 \to 2 \to 3 \to 4 \to 5 \to 0$, and the thin arcs are the other nine arcs.
:::

::: check chk:dig-tournaments
1. How many tournaments are there on the vertex set $\{1, 2, 3\}$, and how many of them are transitive?
2. Insert the vertex $v$ into the path $1 \to 2 \to 3 \to 4$ when $v$ beats only the vertices 1 and 4. Which place does binary insertion find, and which does the proof of @thm:dig-redei find?
3. Is a tournament on two vertices strong?
:::
