---
title: Kernels and semi-kernels
---

Chapter 7 used kernels to color graphs from lists. Recall (@def:lcol-kernel) that a kernel of a directed graph $D$ is an independent set $K$ such that every vertex outside $K$ has an arc into $K$. Not every directed graph has one: the directed cycle of length 3 has none. This section finds kernels in directed acyclic graphs, and proves that a weaker form of kernel always exists.

## Kernels of acyclic graphs

A set $K$ is a kernel exactly when each vertex $v$ satisfies the rule
$$ v \in K \iff \text{no arc goes from } v \text{ into } K . $$ {#eq:dig-kernel-rule}
Indeed, the direction from left to right says that $K$ is independent, and the other direction says that each vertex outside $K$ has an arc into $K$.

::: proposition prop:dig-acyclic-kernel (Acyclic graphs have one kernel) {lean="none: the Digraph library of Mathlib has no kernels and no cycles"}
Every directed acyclic graph has exactly one kernel.
:::

::: proof
Take a topological order $v_1, \dots, v_n$ by @thm:dig-topological-order, so every arc at $v_i$ that leaves $v_i$ ends at a later vertex. Decide $v_n, v_{n-1}, \dots, v_1$ in turn by @eq:dig-kernel-rule. When we come to $v_i$, all heads of the arcs that leave $v_i$ are decided, so the rule fixes whether $v_i \in K$. The set built in this way satisfies the rule at every vertex, so it is a kernel. Every kernel satisfies the rule, so it is built in the same way, and the kernel is unique.
:::

In particular each sink lies in the kernel. The function `AcyclicKernel` in `examples/D3/digraph` follows the proof. M. Richardson extended the existence part to a much larger class in 1953 [@richardson1953]. We state his theorem without proof. @exr:dig-richardson-strong proves the case of a strong graph.

::: theorem thm:dig-richardson (Richardson's theorem) {lean="none: Richardson's theorem is not in Mathlib; the proof is long"}
Every directed graph with no directed cycle of odd length has a kernel.
:::

The directed cycle of length 3 shows that the odd cycles must be excluded. In a tournament a kernel is a single vertex that every other vertex beats, so most tournaments have no kernel.

## Semi-kernels

A kernel asks each outside vertex to reach $K$ in one step. If we allow two steps, every directed graph has such a set. V. Chvátal and L. Lovász proved this in a paper of one page [@chvatal1974].

::: definition def:dig-semi-kernel (Semi-kernel)
A **semi-kernel** of a directed graph $D$ is an independent set $S$ such that every vertex outside $S$ reaches $S$ along a directed path of length at most 2.
:::

::: lean def:dig-semi-kernel
:::

Every kernel is a semi-kernel. Chvátal and Lovász used the arcs the other way round, with paths from $S$ to the other vertices. The two forms are the same theorem, applied to $D$ and to $D$ with all arcs reversed.

::: theorem thm:dig-semi-kernel (Chvátal and Lovász) {lean="none: Mathlib has no semi-kernels; the proof is long"}
Every directed graph has a semi-kernel.
:::

::: proof
We use induction on the number of vertices. The empty graph has the empty semi-kernel. Let $D$ have a vertex $x$. Let $D'$ be $D$ without $x$ and without every vertex $u$ that has an arc $ux$. By induction $D'$ has a semi-kernel $S'$. Two cases arise.

Case 1: no arc goes from $x$ into $S'$. Let $S = S' \cup \{x\}$. No arc goes from $S'$ to $x$, since the tails of the arcs into $x$ are not in $D'$. So $S$ is independent. A vertex of $D'$ reaches $S'$ in at most two steps, and a removed vertex $u$ has the arc $ux$ into $S$.

Case 2: some arc goes from $x$ to a vertex $y \in S'$. Let $S = S'$. Then $x$ reaches $S$ in one step, and each removed vertex $u$ reaches it in two steps, along $u \to x \to y$. The vertices of $D'$ reach $S'$ as before.

In both cases $S$ is a semi-kernel of $D$.
:::

The induction is an algorithm. Take the least vertex $x$ that is left, remove $x$ and the tails of the arcs into $x$, and repeat. Then decide the vertices taken, the last one first: $x$ joins $S$ unless it has an arc into $S$. This is `SemiKernel` in `examples/D3/digraph`:

```go file=examples/D3/digraph/digraph.go region=semikernel
gone := make([]bool, n)
var taken []int
for x := range n {
    if gone[x] {
        continue
    }
    taken = append(taken, x)
    gone[x] = true
    for _, u := range into[x] { // the vertices with an arc into x
        gone[u] = true
    }
}
in := make([]bool, n)
for i := len(taken) - 1; i >= 0; i-- {
    x := taken[i]
    // x joins S unless x has an arc into S; no arc of S enters x, since those tails were removed with x
    in[x] = !slices.ContainsFunc(out[x], func(w int) bool { return in[w] })
}
```

In a tournament an independent set has one vertex. So a semi-kernel is a vertex $w$ that every other vertex reaches in at most two steps. Reverse all arcs, and $w$ becomes a vertex that reaches every other vertex in at most two steps, a king. So @thm:dig-semi-kernel gives a second proof that every tournament has a king, although it does not say which vertex.

::: check chk:dig-kernels
1. Find the kernel of the directed path $1 \to 2 \to 3 \to 4 \to 5$.
2. Find a semi-kernel of the directed cycle $1 \to 2 \to 3 \to 1$. Is it unique?
3. Why is the kernel of a directed acyclic graph not empty when the graph has a vertex?
:::
