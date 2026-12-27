---
title: An infinite map with four colors
---

We need few words about graphs. A *graph* is a set $V$ of vertices with a set of edges, and an edge is a pair $\{v, w\}$ of different vertices. For $W \subseteq V$ the *induced subgraph* on $W$ has the vertices $W$ and all edges between them. Let $k \geq 1$. A *$k$-coloring* gives each vertex one of the colors $1, \dots, k$, such that the two ends of each edge have different colors.

## Three graphs with a pattern

::: example ex:cpct-grids (A path and two grids)

1. The infinite path has the vertices $\mathbb{Z}$ and the edges $\{n, n + 1\}$. Color the even numbers with 1 and the odd numbers with 2. This is a 2-coloring.
2. The infinite grid has the vertices $\mathbb{Z}^2$, and $(x, y)$ is joined to $(x + 1, y)$ and to $(x, y + 1)$. The parity of $x + y$ is a 2-coloring, because it changes along each edge.
3. Add one diagonal to each square: join also $(x, y)$ to $(x + 1, y + 1)$. Now $(0, 0)$, $(1, 0)$ and $(1, 1)$ are joined to each other, so two colors are not enough. The remainder of $x + y$ after division by 3 is a 3-coloring, because along the edges $x + y$ grows by 1 or by 2.
:::

Here a formula gives the color of each vertex. For a graph without a pattern we cannot hope for a formula. We only assume that the finite induced subgraphs have colorings.

## From finite pieces to the whole

::: theorem thm:cpct-de-bruijn-erdos (De Bruijn and Erdős)
Let $k \geq 1$, and let $G$ be a graph with any set $V$ of vertices. If each finite induced subgraph of $G$ has a $k$-coloring, then $G$ has a $k$-coloring.
:::

::: proof
If $V$ is empty, there is nothing to color. Let $V$ be nonempty.

*Step 1, the new symbols.* Take a constant $c_v$ for each vertex $v$, and unary predicates $P_1, \dots, P_k$. Read $P_i(c_v)$ as "$v$ has the color $i$".

*Step 2, the sentences.* Let $\Sigma$ contain these sentences:

- $P_1(c_v) \vee \dots \vee P_k(c_v)$ for each vertex $v$;
- $\neg (P_i(c_v) \wedge P_i(c_w))$ for each edge $\{v, w\}$ and each $i \leq k$.

*Step 3, a finite part.* A finite part of $\Sigma$ contains constants for finitely many vertices only. Let $W$ be a finite nonempty set that contains them all.

*Step 4, a model of the finite part.* Take a $k$-coloring of the induced subgraph on $W$. Let the universe be $V$, let $c_v$ have the value $v$, and let $P_i$ be the set of the vertices in $W$ with the color $i$. The sentences of the finite part speak about vertices in $W$ only, and there they are true.

By compactness (@thm:lsk-compactness) $\Sigma$ has a model $\mathfrak{M}$. Give the vertex $v$ the least $i$ with $\mathfrak{M} \models P_i(c_v)$. By the first kind of sentences there is such an $i$. By the second kind, two ends of an edge never get the same $i$. So this is a $k$-coloring of $G$.
:::

The model $\mathfrak{M}$ can have a strange universe with elements that are no vertices. This does no harm. We look at the names $c_v$ only, and each vertex has a name.

An edge gives $k$ sentences, one for each color. The language has $\lvert V \rvert$ constants, and it is uncountable if $V$ is. The compactness theorem allows this.

F2 treats the countable case with propositional variables (@ex:psc-four-colors), and @exr:psc-de-bruijn-erdos asks for the general one. The predicates $P_i(c_v)$ do the work of the variables. From Section 2.4 on we need sentences with quantifiers, and then propositional logic is not enough.

## The map

Now let $G$ be drawn in the plane without crossings, as in @fig:cpct-opening. Each finite induced subgraph is then drawn without crossings too. The *four color theorem* says that each finite graph of this kind has a 4-coloring [@appel1977; @robertson1997]. It has a long proof with much computer work, and we take it from there without proof. With $k = 4$, @thm:cpct-de-bruijn-erdos answers the question of the opening: the infinite graph has a 4-coloring. No other result of this chapter uses the four color theorem.

The coloring of the whole graph does not contain the three colorings that we drew. It gives a coloring to each piece, and at the common vertices these colorings agree. The proof does not say which colorings they are.

## Where the finiteness enters

The theorem is false for infinitely many colors. Let $V$ be uncountable, and join each two vertices. Each finite induced subgraph can be colored with colors from $\mathbb{N}$. A coloring of the whole graph with colors from $\mathbb{N}$ would be an injective map from $V$ to $\mathbb{N}$, and there is none. The proof breaks in Step 2. The condition "$v$ has one of the colors $0, 1, 2, \dots$" would be a disjunction of infinitely many formulas, and this is no first-order sentence.

::: check chk:cpct-opening

1. How many sentences does the proof write for a triangle and $k = 3$?
2. Must $P_i$ and $P_j$ be disjoint in a model of $\Sigma$? Where does the proof deal with this?
3. A graph has a 3-coloring for each finite induced subgraph, but no 2-coloring for one of them. What does the theorem say about the whole graph?
:::
