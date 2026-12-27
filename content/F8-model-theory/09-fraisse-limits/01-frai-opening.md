---
title: A graph from coins
---

In this chapter a *graph* is a set of vertices with a symmetric relation $E$ that no vertex has with itself. It is a structure for the language with one binary predicate $E$. A substructure of a graph is an induced subgraph: it keeps all edges between its vertices.

## Coins

Let the vertices be the natural numbers $0, 1, 2, \dots$. For each pair $i < j$ we throw a coin, and we join $i$ and $j$ if it shows heads. Two people who do this get two different graphs. Here is a property that both graphs have, for all practical purposes.

*Property (\*).* For any two disjoint finite sets $U$ and $V$ of vertices, there is a vertex $z \notin U \cup V$ that is joined to each vertex of $U$ and to no vertex of $V$.

Why should a graph from coins have (*)? We count instead of speaking of chance. Fix $U$ and $V$ with $k$ vertices together, and look at the graphs with the vertices $0, 1, \dots, n - 1$, where $n > k$ and $U \cup V$ lies among these vertices. There are $2^{\binom{n}{2}}$ such graphs, one for each set of pairs. A vertex $z$ outside $U \cup V$ is a witness for $U$ and $V$ for exactly one of the $2^k$ choices of its edges to $U \cup V$. The pairs that join different vertices $z$ to $U \cup V$ are different pairs, so the choices are free and independent of each other. The number of graphs in which no vertex below $n$ is a witness is therefore
$$ 2^{\binom{n}{2}} \left( 1 - 2^{-k} \right)^{n - k} . $$
The part of all graphs is $(1 - 2^{-k})^{n - k}$, and it goes to $0$ as $n$ grows. So in almost all large finite graphs this one pair $(U, V)$ has a witness. Section 9.7 counts all pairs at the same time.

In the language of probability, a graph from coins has (*) with probability 1; this volume does not use that language, and no proof of this chapter needs it.

A finite graph never has (*): take $U$ to be the set of all vertices and $V$ empty. There is no vertex outside $U$. So the property speaks about infinite graphs, and the count says that large finite graphs come close to it.

## Why two such graphs are isomorphic

Let $\mathfrak{G}$ and $\mathfrak{G}'$ be countable graphs with (*). We build an isomorphism step by step. Suppose that $p$ is an isomorphism between finite induced subgraphs, and let $a$ be a vertex of $\mathfrak{G}$ that is not in the domain of $p$. Let $U$ be the neighbors of $a$ in the domain $D$ of $p$, and let $V = D \setminus U$. By (*) in $\mathfrak{G}'$ there is a vertex $b$ outside $p(D)$ joined to all of $p(U)$ and to none of $p(V)$. Then $p \cup \{(a, b)\}$ is again an isomorphism between finite induced subgraphs. The same works in the other direction. List both vertex sets, and alternate: at the even steps add the first vertex of $\mathfrak{G}$ not in the domain, at the odd steps the first vertex of $\mathfrak{G}'$ not in the range. The union of the maps is an isomorphism. This is the back and forth of F2 (@lem:dfn-extension), and Section 9.6 writes it out.

So there is exactly one countable graph with (*), up to isomorphism. We call it the *random graph* $\mathfrak{R}$, which is also called the Rado graph. Section 9.6 gives the definition in the language of this chapter.

## Binary digits

There is a graph with (*) that needs no coins. Let the vertices be the natural numbers again. For $i < j$, join $i$ and $j$ if the binary digit of $j$ at the place $2^i$ is $1$. We call this the *digits graph*. For example $5 = 2^2 + 2^0$, so $5$ is joined to $0$ and $2$, and it has no other neighbor below $5$. @fig:frai-digits shows the vertices $0$ to $7$.

::: figure fig:frai-digits {fig=f8-frai-digits width=0.72}
The digits graph on the vertices $0$ to $7$, each vertex with its binary digits. It has the twelve edges $01$, $03$, $05$, $07$, $12$, $13$, $16$, $17$, $24$, $25$, $26$ and $27$. The picture leaves out the larger vertices; the vertex $3$ has no further neighbor among $4$ to $7$, but it is joined to $8 + 3 = 11$, for example.
:::

::: example ex:frai-digits-witness (A witness in the digits graph)
Let $U = \{0, 1\}$ and $V = \{2\}$. A witness $z$ must have the digits $1$ at the places $2^0$ and $2^1$, and the digit $0$ at the place $2^2$, if $z > 2$. The number $3 = 11_2$ does it, and it is the smallest witness. A rule that always works is
$$ z = 2^m + \sum_{u \in U} 2^u , $$
where $m$ is larger than each element of $U \cup V$. Here $m = 3$ gives $z = 11 = 1011_2$, also a witness. Section 9.6 proves that the rule always works, so the digits graph is isomorphic to the coin graphs.
:::

The coin graph and the digits graph look different, and the second one has no chance in it at all. The isomorphism between them is not explicit: it comes from the back and forth. The rest of the chapter asks which other structures arise in this way, from their finite pieces.

::: check chk:frai-opening

1. Which vertices below $8$ are joined to $6$ in the digits graph?
2. Why does a graph with (*) have infinitely many vertices?
3. In the count above, for $k = 1$ and $n = 11$, what part of the graphs has no witness?

:::
