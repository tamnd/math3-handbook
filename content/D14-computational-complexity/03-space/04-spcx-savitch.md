---
title: Savitch's theorem
---

For time, the best known way to replace guesses by a deterministic machine costs an exponential factor. For space, the method of the maze gives much more.

::: theorem thm:spcx-savitch (Savitch) {lean="none: Mathlib has no space classes"}
Let $S$ be space-constructible with $S(n) \geq \log n$. Then
$$ \mathrm{NSPACE}(S) \subseteq \mathrm{SPACE}(S^2) . $$
This is [[savitch-theorem|**Savitch's theorem**]].
:::

The proof runs the maze method on the graph of configurations. This graph is too large for the memory, but its edges can be computed.

::: algorithm alg:spcx-savitch (Paths by halving)
Reach($C$, $D$, $i$) says if there is a path with at most $2^i$ edges from $C$ to $D$ in a graph whose vertices are the words of length $m$.

1. if $i = 0$: return yes if $C = D$ or if there is an edge from $C$ to $D$, and return no otherwise
2. for each word $E$ of length $m$:
3. $\quad$ if Reach($C$, $E$, $i - 1$) and Reach($E$, $D$, $i - 1$): return yes
4. return no
:::

::: proof
Let $N$ decide $A$ in space $c \, S(n)$. As in the proof of @thm:spcx-space-time we write a configuration of $N$ as a word of one length $m = O(S(n))$, with $m$ at least $1$. The graph $G_x$ has the $2^m$ words of length $m$ as its vertices, and the edges are the steps of $N$ on $x$. Words that are no configurations have no edges. As in the proof of @thm:spcx-path-nl-complete, $N$ has a single accepting configuration $C_{\mathrm{acc}}$.

*The algorithm is right.* A path with at most $2^i$ edges, $i \geq 1$, has a vertex $E$ that cuts it into two parts with at most $2^{i-1}$ edges each. Conversely, two such parts form a path with at most $2^i$ edges. By induction on $i$, Reach gives the right answer. If $N$ accepts $x$, then there is a path from the start configuration $C_0$ to $C_{\mathrm{acc}}$ without a repeated vertex. It has fewer than $2^m$ edges. So $N$ accepts $x$ exactly if Reach($C_0$, $C_{\mathrm{acc}}$, $m$) says yes.

*The tapes.* A deterministic machine first marks $m$ cells. Then it keeps a stack on one tape. For each question that is open now, the stack has one record: the words $C$, $D$ and $E$, and one sign that says if the first or the second half is being asked. The level $i$ follows from the number of records. To ask a new question, the machine adds a record. When the answer comes, it erases the record and goes on with the sign or with the next word $E$ in the record below.

*The count.* There are at most $m$ records with a middle $E$, for the levels $m, \dots, 1$, and one short record for the level $0$. For the level $0$ the machine compares $C$ with $D$ and looks into the table of $N$ and at one letter of $x$. A record has at most $3m + 1$ letters, so the space is $O(m^2) = O(S(n)^2)$. The machine halts, because each loop has $2^m$ rounds and the depth is at most $m$.
:::

Only the marks at the start use the hypothesis that $S$ is space-constructible. One can do without it. The machine tries $s = 1, 2, 3, \dots$ as the bound. For each $s$ it asks with Reach if $N$ on $x$ gets from the start to a configuration with more than $s$ visited cells, by a path whose other configurations have at most $s$. The first $s$ with the answer no is large enough, and $s \leq c \, S(n)$.

::: example ex:spcx-savitch-path (A path with eight vertices)
Let the graph be the path $1 \to 2 \to \dots \to 8$, and ask Reach($1$, $8$, $3$). The middle $E$ goes through $1, 2, \dots, 8$ in this order. Both halves can have at most $4$ edges, so the first middle that works is $E = 4$. For $E = 1$, $2$ and $3$ the second half fails. Below, Reach($1$, $4$, $2$) finds the middle $2$, and Reach($4$, $8$, $2$) finds the middle $6$. @fig:spcx-savitch shows the tree of the middles.

The three open questions hold three numbers of $3$ bits each, so at most $3 \cdot 3 \cdot 3 = 27$ bits at any moment. In all there are $443$ calls of Reach. A search with marks needs $8$ bits for the marks and $7$ steps. For so small a graph Savitch's method saves nothing.
:::

::: figure fig:spcx-savitch {fig=d14-spcx-savitch width=0.95}
The question Reach($1$, $8$, $3$) on a path with eight vertices, with the middles that work. The dark boxes are the questions that are in the memory at one moment, while the machine looks at the edge from $5$ to $6$. The light boxes are erased or not yet written.
:::

In Go the recursion is short. The type `Graph` is a table of the edges, and the meter counts the calls and the bits of $u$, $v$ and $w$ at all open levels.

```go file=examples/D14/space/space.go region=reach
// Reach says if g has a path from u to v with at most 2^i edges. The meter counts
// the bits of u, v and w at each level that has not ended.
func (g Graph) Reach(u, v, i int, m *Meter) bool {
    m.Calls++
    if i == 0 {
        return u == v || g[u][v]
    }
    size := 3 * bits.Len(uint(len(g)-1))
    m.Bits += size
    m.MaxBits = max(m.MaxBits, m.Bits)
    defer func() { m.Bits -= size }()
    for w := range g {
        if g.Reach(u, w, i-1, m) && g.Reach(w, v, i-1, m) {
            return true
        }
    }
    return false
}
```

## Consequences

::: corollary cor:spcx-npspace (Guesses in polynomial space) {lean="none: Mathlib has no space classes"}
$\mathrm{NPSPACE} = \mathrm{PSPACE}$. Moreover $\mathrm{NL} \subseteq \mathrm{SPACE}(\log^2 n)$, and $\mathrm{NL} \subsetneq \mathrm{PSPACE}$.
:::

::: proof
The square of $n^k$ is $n^{2k}$. This gives the first statement. The second is the case $S(n) = \ell(n)$. Since $\log^2 n = o(n)$, @thm:spcx-hierarchy gives $\mathrm{SPACE}(\log^2 n) \subsetneq \mathrm{SPACE}(n) \subseteq \mathrm{PSPACE}$.
:::

So with polynomial space, a machine that guesses can do no more than one that does not. For time the same question is the question if $\mathrm{P} = \mathrm{NP}$. @fig:spcx-classes shows what we know about the classes of @eq:spcx-chain.

::: figure fig:spcx-classes {fig=d14-spcx-classes width=0.95}
The classes from $\mathrm{L}$ to $\mathrm{EXP}$. Each one contains those to its left. The two arcs join classes that are known to be different, so all pairs around these are different too. For every other pair the question was open on 24 December 2026.
:::

Savitch's machine for $\mathrm{NL}$ is not a machine with polynomial time. It needs $n^{O(\log n)}$ steps. The breadth-first search needs polynomial time, but about $n$ bits of memory. On 24 December 2026 no method was known that solves $\mathrm{PATH}$ in polynomial time and in space $O(\log^2 n)$ at once.

The proof asks only if one configuration follows from another. So it relativizes, and with every oracle polynomial space with guesses is polynomial space without guesses.

::: check chk:spcx-savitch
1. A nondeterministic machine uses $5 n$ cells. What does @thm:spcx-savitch say about a deterministic machine?
2. Why does the sign in a record need only one bit, although Reach asks many questions?
3. Cut the path into four parts at each level and not into two. How does the space change?
:::
