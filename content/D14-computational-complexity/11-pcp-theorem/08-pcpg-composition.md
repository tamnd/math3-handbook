---
title: A small alphabet again
---

After powering, the letters are long words, but their length is a constant. A constraint on two such letters is a circuit of constant size. We replace each edge by the tester of its circuit. The old letters disappear, and only bits and the ten answers of a test remain.

## Letters as words

A tester needs words that are far apart. So we do not write a letter as a short word. Let $h \geq 1$ and let $\Sigma$ be an alphabet with at most $2^h$ letters. Give different letters different words of $\mathbb{F}_2^h$, and identify each letter with its word. The *long word* $H(a)$ of a letter $a$ is the table of the linear function $x \mapsto a \cdot x$. It has $2^h$ bits. By @sec:pcpg-linearity the long words of two different letters have the relative distance $\frac12$.

Let $e$ be an edge between $u$ and $v$ with the constraint $C_e \subseteq \Sigma \times \Sigma$. Let $D_e$ be a circuit with $2 \cdot 2^h$ inputs that accepts exactly the words $(H(a), H(b))$ with $(a, b) \in C_e$. It checks two things at once: both halves are long words, and their letters satisfy the constraint. Each function of $k$ bits has a circuit, which asks one bit after the other. There are only finitely many functions of $2 \cdot 2^h$ bits. So we can take circuits for all of them, and we add unused gates until all have the same number of gates. Then by @lem:pcpg-tester the numbers $N$ and $R$ depend only on $h$.

::: theorem thm:pcpg-composition (Composition with a tester) {lean="none: uses circuits and constraint graphs, which are not in Mathlib"}
For each $h \geq 1$ there are a constant $K_h$ and an algorithm in polynomial time with the following properties. The algorithm turns each constraint graph $G$ with at least one edge and at most $2^h$ letters into a constraint graph $G'$ over $\Sigma_0 = \{0, 1\}^{10}$.

1. $G'$ has no loops, and $|E'| = K_h |E|$.
2. If $\mathrm{UNSAT}(G) = 0$, then $\mathrm{UNSAT}(G') = 0$.
3. $\mathrm{UNSAT}(G') \geq \frac{1}{1600} \mathrm{UNSAT}(G)$.
:::

The loss of $1600$ does not depend on $h$. This is the reason for the whole construction: a large alphabet costs size, but no gap. @fig:pcpg-composition shows what happens to one edge. The replacement of large letters by letters of a fixed size is the [[alphabet-reduction|**alphabet reduction**]].

::: figure fig:pcpg-composition {fig=d14-pcpg-composition width=0.95}
One edge is replaced by a tester. The blocks of $u$ and $v$ hold long words, and the other edges at $u$ and $v$ use the same blocks.
:::

::: proof
*Construction* (@fig:pcpg-composition). Each vertex $v$ of $G$ that has an edge becomes a *block* of $2^h$ bit vertices. For each edge $e$ between $u$ and $v$ we take the graph $T_e$ of @lem:pcpg-tester-graph for the circuit $D_e$, with new vertices for the added proof and for the tests. The first $2 \cdot 2^h$ bit vertices of $T_e$ are not new. They are the block of $u$ followed by the block of $v$. For a loop, both halves are the block of the one vertex $v$. All edges at $v$ share the block of $v$.

Each edge of $G$ gives exactly $10 R$ edges, so $K_h = 10 R$. Each new edge joins a test vertex to a bit vertex, so there is no loop. For a fixed $h$ the tester of each of the finitely many circuits is a finite table, so the algorithm runs in polynomial time.

*Part 2.* If $\sigma$ violates no edge of $G$, write $H(\sigma(v))$ into the block of $v$. For each edge $e$ the circuit $D_e$ accepts the two blocks. By @lem:pcpg-tester-graph the other vertices of $T_e$ get letters that violate no edge.

*Part 3.* Let $\sigma'$ be any assignment of $G'$. Let $w_v$ be the word with $2^h$ bits in the block of $v$. Let $\sigma(v)$ be a letter $a \in \Sigma$ for which $H(a)$ has the least distance to $w_v$. Let $F$ be the set of the edges of $G$ that $\sigma$ violates, so $|F| \geq \mathrm{UNSAT}(G) |E|$.

Let $e \in F$ be an edge between $u$ and $v$. We claim that $(w_u, w_v)$ is $\frac18$-far from $D_e$. Take a word $(H(a), H(b))$ that $D_e$ accepts. Then $(a, b) \in C_e$, and $(\sigma(u), \sigma(v)) \notin C_e$. So $a \neq \sigma(u)$ or $b \neq \sigma(v)$. Let $a \neq \sigma(u)$; the other case is the same. The words $H(a)$ and $H(\sigma(u))$ have the distance $\frac12$. By the triangle inequality, one of them has at least the distance $\frac14$ from $w_u$. Since $H(\sigma(u))$ is a nearest one, $H(a)$ has at least this distance. The block $w_u$ is half of the word $(w_u, w_v)$, so the relative distance of the whole words is at least $\frac18$.

By @lem:pcpg-tester-graph, $\sigma'$ violates at least the part $\frac{1}{8 \cdot 200} = \frac{1}{1600}$ of the $10 R$ edges of $T_e$. The graphs $T_e$ for different $e$ have no edge in common. So $\sigma'$ violates at least $\frac{1}{1600} |F| \cdot 10 R \geq \frac{1}{1600} \mathrm{UNSAT}(G) \, |E'|$ edges.
:::

The proof never asks if a block is a correct long word. A block that is far from all long words is far from each accepted word, so it is covered by the same argument.

::: pitfall pit:pcpg-shared-blocks (The blocks must be shared)
Give each edge its own copy of the two blocks. Then a vertex can use a different letter for each edge, and each tester can be satisfied if each constraint accepts at least one pair. The unsat value falls to $0$. The common block forces one letter for all edges at a vertex.
:::

::: check chk:pcpg-composition
1. An alphabet has $1000$ letters. How long is a long word?
2. Why does the circuit $D_e$ check that both halves are long words?
3. For a loop at $v$ the word $w_v$ is used twice. Where does the proof of Part 3 treat this case?
:::
