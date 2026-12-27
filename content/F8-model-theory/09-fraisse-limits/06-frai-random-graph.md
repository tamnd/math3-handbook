---
title: The random graph
---

We return to the graph of Section 9.1 with the tools of Sections 9.3 and 9.5. Property (*) becomes a list of first-order sentences, and the theorems of the chapter give the random graph all at once.

## The extension property

::: definition def:frai-extension-property (Extension property of a graph)
Let $k, l \geq 0$. The **extension axiom** for $k$ and $l$ is the sentence
$$ \forall u_1 \cdots \forall u_k \, \forall v_1 \cdots \forall v_l \, \Big( \bigwedge \text{distinct} \to \exists z \, \big( \bigwedge_{i} (z \neq u_i \wedge E(z, u_i)) \wedge \bigwedge_{j} (z \neq v_j \wedge \neg E(z, v_j)) \big) \Big) , $$
where "distinct" stands for the formulas $w \neq w'$ for any two different variables $w, w'$ among the $u_i$ and $v_j$. A graph has the *extension property* if it satisfies the extension axioms for all $k$ and $l$. In other words, for any disjoint finite sets $U$ and $V$ of vertices there is a vertex $z \notin U \cup V$ joined to each vertex of $U$ and to no vertex of $V$.
:::

@fig:frai-extension shows one case. The vertex $z$ is required to lie outside $U \cup V$. For a vertex in $V$ this follows from the rest, since a vertex is not joined to itself, but a vertex of $U$ could otherwise serve as its own witness. The proof of @prop:frai-pieces needs a witness outside the sets.

::: figure fig:frai-extension {fig=f8-frai-extension width=0.7}
A set $U$ of three vertices, a set $V$ of two vertices, and a vertex $z$ that the extension axiom for $k = 3$ and $l = 2$ gives. It is joined to each vertex of $U$ and to no vertex of $V$. The picture leaves out the edges inside $U \cup V$, which play no part.
:::

The **random graph** $\mathfrak{R}$ is the countable graph with the extension property. The next theorem shows that it exists and is unique up to isomorphism.

::: theorem thm:frai-random-graph (The random graph)

1. There is a countable graph with the extension property, and any two such graphs are isomorphic.
2. A countable graph has the extension property if and only if it is the Fraïssé limit of the class of finite graphs. So $\mathfrak{R}$ is ultrahomogeneous.
3. Each countable graph is isomorphic to an induced subgraph of $\mathfrak{R}$.
4. The axioms of graphs and the extension axioms form a complete theory. It eliminates quantifiers, and its countable models are the copies of $\mathfrak{R}$.

:::

::: proof
Let $\mathcal{K}$ be the class of finite graphs; it is a Fraïssé class by @ex:frai-graphs.

Let $\mathfrak{G}$ be a graph with the extension property. Then $\mathfrak{G}$ has the extension property for $\mathcal{K}$ in the sense of Section 9.3. Indeed, let $\mathfrak{A} \subseteq \mathfrak{B}$ be finite graphs and $f \colon \mathfrak{A} \to \mathfrak{G}$ an embedding. Add the vertices of $B \setminus A$ one at a time. For a new vertex $b$, let $U$ be the images of its neighbors among the vertices already mapped, and $V$ the images of the others. A witness $z \notin U \cup V$ is a new vertex with the right edges, and we map $b$ to $z$. Applied to a one-vertex subgraph, this also shows that each finite graph embeds into $\mathfrak{G}$, since $\mathfrak{G}$ has a vertex by the axiom with $k = l = 0$. So $\operatorname{Age}(\mathfrak{G}) = \mathcal{K}$.

Conversely let $\mathfrak{M}$ be the limit of $\mathcal{K}$, and let $U$ and $V$ be disjoint finite sets of its vertices. Let $\mathfrak{A}$ be the induced subgraph on $U \cup V$, and let $\mathfrak{B}$ be $\mathfrak{A}$ with one new vertex joined to the vertices of $U$ only. The extension property for $\mathfrak{A} \subseteq \mathfrak{B}$ gives an embedding of $\mathfrak{B}$ over $\mathfrak{A}$. The image of the new vertex is a witness, and it is not in $U \cup V$, since an embedding is injective. If $U \cup V$ is empty, any vertex is a witness.

Now part 2 follows from part 3 of @lem:frai-extension-homogeneous and @thm:frai-fraisse, and part 1 follows from part 2. Part 3 is part 2 of @lem:frai-extension-homogeneous, since the age of each graph lies in $\mathcal{K}$. For part 4, the theory of the graphs with the extension property is $T_{\mathcal{K}}$ of Section 9.5 up to equivalence. Both say that the substructures are graphs and that each finite graph extends by one vertex in each possible way. So part 4 is @thm:frai-theory.
:::

## The digits graph

::: proposition prop:frai-digits (The digits graph is the random graph)
Let the vertices be the natural numbers, and join $i < j$ if the binary digit of $j$ at the place $2^i$ is $1$. This graph has the extension property, so it is isomorphic to $\mathfrak{R}$.
:::

::: proof
Let $U$ and $V$ be disjoint finite sets. Choose $m$ larger than each element of $U \cup V$, and let $z = 2^m + \sum_{u \in U} 2^u$. Each $w \in U \cup V$ satisfies $w < m < 2^m \leq z$, so $z \notin U \cup V$, and $w$ is joined to $z$ exactly when the digit of $z$ at the place $2^w$ is $1$. The binary digits of $z$ are $1$ at the places $2^m$ and $2^u$ for $u \in U$, and $0$ elsewhere. So $z$ is joined to each $u \in U$ and to no $v \in V$, since $v \notin U$ and $v \neq m$.
:::

## Cutting the random graph

::: proposition prop:frai-pieces (One part is the whole)
Let the vertex set of $\mathfrak{R}$ be cut into finitely many disjoint parts. Then the induced subgraph on one of the parts is isomorphic to $\mathfrak{R}$.
:::

::: proof
First let there be two parts $P_1$ and $P_2$. If one part is empty, the other is all of $\mathfrak{R}$. Otherwise, a part whose induced subgraph has the extension property is a copy of $\mathfrak{R}$ by @thm:frai-random-graph. So suppose that neither induced subgraph has it; we derive a contradiction. There are disjoint finite sets $U_1, V_1 \subseteq P_1$ without a witness in $P_1 \setminus (U_1 \cup V_1)$, and disjoint finite sets $U_2, V_2 \subseteq P_2$ without a witness in $P_2 \setminus (U_2 \cup V_2)$. The sets $U = U_1 \cup U_2$ and $V = V_1 \cup V_2$ are disjoint, so $\mathfrak{R}$ has a witness $z \notin U \cup V$. If $z \in P_1$, then $z \notin U_1 \cup V_1$ and $z$ is a witness for $U_1$ and $V_1$ in $P_1$, a contradiction. If $z \in P_2$, the same holds for $U_2$ and $V_2$.

For $r > 2$ parts, cut into $P_1$ and the union of the others. If $P_1$ is not a copy of $\mathfrak{R}$, then the union of the others is one, and it is cut into $r - 1$ parts. Induction on $r$ finishes the proof.
:::

The proof uses only the extension property, and not the way the parts are chosen. The complement of a coin graph is again a coin graph, and the same holds for $\mathfrak{R}$. Exchange edges and non-edges; then the extension property for $U$ and $V$ becomes the one for $V$ and $U$.

::: check chk:frai-random-graph

1. Which vertex does the rule of @prop:frai-digits give for $U = \{2\}$ and $V = \{0, 1\}$?
2. Does the graph with the vertices $\mathbb{N}$ in which each pair is joined have the extension property for $k = 0$ and $l = 1$?
3. Let $P_1$ be the even numbers and $P_2$ the odd numbers in the digits graph. Which part does @prop:frai-pieces choose, or can both parts be copies of $\mathfrak{R}$?

:::
