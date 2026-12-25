---
title: Eulerian directed graphs and de Bruijn sequences
---

A door lock opens when the last four digits typed are the code. A thief who types all $10^4$ codes one after another needs $40000$ keystrokes. Can a shorter sequence contain every code as four consecutive digits? The answer comes from Euler's theorem for directed graphs.

## Euler circuits

In this section a directed graph may have [loops]{.idx}, arcs $vv$ from a vertex to itself. A loop adds 1 to the out-degree and 1 to the in-degree of its vertex.

::: definition def:dig-eulerian (Eulerian directed graph)
An [Euler circuit]{.idx} of a directed graph $D$ is a closed directed walk that uses each arc of $D$ exactly once. The graph $D$ is an **Eulerian directed graph** if it has an Euler circuit.
:::

::: lean def:dig-eulerian
:::

The [underlying graph]{.idx} of $D$ forgets the directions of the arcs and drops the loops.

::: theorem thm:dig-euler-directed (Euler's theorem for directed graphs) {lean="none: the Digraph library of Mathlib has no walks and no Euler circuits"}
Let $D$ be a directed graph with at least one arc, whose underlying graph is connected. Then $D$ has an Euler circuit if and only if $\deg^{+}(v) = \deg^{-}(v)$ for every vertex $v$.
:::

::: proof
An Euler circuit enters and leaves each vertex equally often, so the condition is necessary. For the converse we follow the proof of @thm:euler-trail, with one change. Start a walk at a vertex $v$ with an arc, and go along an unused arc as long as there is one. When the walk arrives at a vertex $w \ne v$, it has used one more arc into $w$ than out of $w$. Since $\deg^{+}(w) = \deg^{-}(w)$, an unused arc leaves $w$. So the walk can stop only at $v$, and it is a closed walk $C$. The arcs not on $C$ again satisfy $\deg^{+} = \deg^{-}$ at every vertex. Each component of what remains has an Euler circuit by induction on the number of arcs, and it shares a vertex with $C$, since the underlying graph is connected. Splice these circuits into $C$ as in D1.
:::

A connected $D$ with $\deg^{+} = \deg^{-}$ everywhere is strong, since each arc lies on the Euler circuit. The proof is Hierholzer's algorithm. The function `EulerCircuit` in `examples/D3/digraph` runs it with a stack: it walks forward on unused arcs, and when it is stuck it moves the vertex to the circuit and steps back.

```go file=examples/D3/digraph/digraph.go region=euler
next := make([]int, n) // out[v][next[v]] is the first arc at v not used yet
stack := []int{start}
var circuit []int
for len(stack) > 0 {
    v := stack[len(stack)-1]
    if next[v] < len(out[v]) { // go on along an unused arc
        stack = append(stack, out[v][next[v]])
        next[v]++
    } else { // v is stuck: it is the next vertex of the circuit, read backwards
        circuit = append(circuit, v)
        stack = stack[:len(stack)-1]
    }
}
slices.Reverse(circuit)
```

The circuit comes out backwards: a vertex is written when no unused arc leaves it, and that happens last for the first vertex.

## De Bruijn sequences

Fix an alphabet of $k \ge 2$ letters $0, 1, \dots, k - 1$, and a length $n \ge 2$.

::: definition def:dig-de-bruijn-graph (De Bruijn graph and de Bruijn sequence)
A **de Bruijn sequence** for $k$ and $n$ is a cyclic sequence of $k^n$ letters in which each word of length $n$ appears exactly once as $n$ consecutive letters, reading around the end. The **de Bruijn graph** $B(k, n)$ has the $k^{n-1}$ words of length $n - 1$ as its vertices. For each word $a_1 a_2 \dots a_n$ of length $n$ it has the arc from $a_1 \dots a_{n-1}$ to $a_2 \dots a_n$.
:::

::: lean def:dig-de-bruijn-graph
:::

So an arc drops the first letter of its tail and adds a letter at the end. Each vertex has out-degree $k$, one arc for each added letter, and in-degree $k$, one arc for each dropped letter. The graph has $k^n$ arcs, one for each word of length $n$. The words $0 \dots 0$ and $(k-1) \dots (k-1)$ carry loops. @fig:dig-de-bruijn shows $B(2, 3)$.

::: theorem thm:dig-de-bruijn (De Bruijn sequences exist) {lean="none: rests on Euler's theorem for directed graphs"}
For all $k \ge 2$ and $n \ge 2$ there is a de Bruijn sequence for $k$ and $n$.
:::

::: proof
The underlying graph of $B(k, n)$ is connected: from a word $x$ we reach a word $y$ in $n - 1$ steps, by adding the letters of $y$ one at a time. Every vertex has $\deg^{+} = \deg^{-} = k$. So $B(k, n)$ has an Euler circuit $e_1, e_2, \dots, e_N$ with $N = k^n$ by @thm:dig-euler-directed. Let $x_i$ be the last letter of the word of $e_i$. The head of $e_i$ is the tail of $e_{i+1}$, so the word of $e_{i+1}$ is the word of $e_i$ without its first letter, followed by $x_{i+1}$. By induction, the word of $e_i$ is $x_{i-n+1} \dots x_{i-1} x_i$, with the indices taken modulo $N$. Each word of length $n$ is the word of exactly one arc, so it appears exactly once in the cyclic sequence $x_1, \dots, x_N$.
:::

N. G. de Bruijn counted these sequences in 1946 [@debruijn1946]. For $k = 2$ there are $2^{2^{n-1} - n}$ of them, up to rotation. Chapter 10 counts the Euler circuits of a directed graph by the BEST theorem, and gets the number $(k!)^{k^{n-1}} / k^n$ for every $k$. The function `DeBruijn` reads the sequence off the circuit:

```go file=examples/D3/digraph/digraph.go region=debruijn
circuit := EulerCircuit(DeBruijnGraph(k, n), 0)
seq := make([]int, 0, len(circuit)-1)
for _, v := range circuit[1:] {
    seq = append(seq, v%k) // the letter that the arc into v adds
}
```

For the lock, a de Bruijn sequence for $k = 10$ and $n = 4$ has $10^4$ digits. Typed with its first three digits repeated at the end, it tries all codes with $10003$ keystrokes. No sequence does better, since each keystroke after the third ends at most one new code.

::: figure fig:dig-de-bruijn {fig=d3-dig-de-bruijn width=0.62}
The de Bruijn graph $B(2, 3)$. Its vertices are the four words of length 2, and its eight arcs are the words of length 3, with loops at $00$ and $11$. The numbers on the arcs give an Euler circuit from $00$. The last letters of the arcs, in this order, give the de Bruijn sequence $0\,1\,0\,1\,1\,1\,0\,0$, which `DeBruijn(2, 3)` returns.
:::

::: check chk:dig-de-bruijn
1. Check that every binary word of length 3 appears once in the cyclic sequence $0\,0\,0\,1\,0\,1\,1\,1$.
2. How many vertices and arcs does $B(3, 2)$ have?
3. A directed graph has the arcs $12$, $23$, $31$, $14$ and $41$. Does it have an Euler circuit?
:::
