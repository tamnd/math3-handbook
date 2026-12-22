---
title: The 2-choosable graphs
---

Which graphs are 2-choosable? A 2-choosable graph is bipartite, by @prop:lcol-choice-bounds, but $K_{3,3}$ shows that this is not enough. Erdős, Rubin and Taylor found the complete answer [@erdos1979]. It says that the 2-choosable graphs are few and thin.

## The core

A vertex of degree 1 has one neighbour. Whatever color the neighbour gets, a list of size 2 still has a color for the vertex. So vertices of degree 1 do not matter, and we remove them.

::: definition def:lcol-core (Core)
Let $G$ be a connected graph. Remove a vertex of degree 1, and repeat as long as the graph has a vertex of degree 1 and more than one vertex. The graph that is left is the [core]{.idx} of $G$.
:::

::: lean def:lcol-core
:::

A tree shrinks to a single vertex, so the core of a tree is $K_1$. If $G$ has a cycle, the core is the largest subgraph of $G$ in which every vertex has degree at least 2. The union of all such subgraphs is one of them, and the removal of a vertex of degree 1 never touches a vertex of this union. So the core does not depend on the order of the removals.

::: lemma lem:lcol-core (The core decides) {lean="none: Mathlib has no list coloring; the reduction to the core is long"}
A connected graph is 2-choosable if and only if its core is 2-choosable.
:::

::: proof
The core is a subgraph, and a coloring of $G$ from lists colors the core too. Conversely, color the core from its lists. Then put back the removed vertices in the reverse order of their removal. Each vertex comes back with exactly one neighbour already present, so one of its two colors is free.
:::

## The theorem of Erdős, Rubin and Taylor

Let $a, b, c \ge 1$, with at most one of them equal to 1. The graph $\theta_{a,b,c}$ consists of two vertices $x$ and $y$ joined by three paths of lengths $a$, $b$ and $c$ that share only their ends. So $\theta_{2,2,2}$ is $K_{2,3}$, and $\theta_{1,2,2}$ is $K_4$ minus an edge.

::: theorem thm:lcol-ert (The 2-choosable graphs) {lean="none: rests on lem:lcol-core and the list coloring of theta graphs; the proof is long"}
A connected graph is 2-choosable if and only if its core is $K_1$, an even cycle $C_{2m+2}$ or $\theta_{2,2,2m}$, for some $m \ge 1$.
:::

We prove that $K_1$, the even cycles and $\theta_{2,2,2}$ are 2-choosable. For $K_1$ this is clear. The proof for $\theta_{2,2,2m}$ with $m \ge 2$ and the proof that no other core is 2-choosable are in [@erdos1979]. The second part builds bad lists on each other core. An odd cycle is not even 2-colorable. Two cycles joined at a vertex or by a path admit bad lists, and so do the theta graphs other than $\theta_{2,2,2m}$.

::: proposition prop:lcol-even-cycle (Even cycles are 2-choosable) {lean="none: Mathlib has no list coloring; the proof for even cycles is long"}
Every cycle of even length is 2-choosable.
:::

::: proof
Let the cycle be $v_1 v_2 \dots v_{2n}$, and let $L$ give each vertex a list of size 2. If all lists are equal, say $\{\alpha, \beta\}$, give $\alpha$ to the vertices with odd index and $\beta$ to the others. Since the length is even, this is proper.

Otherwise two consecutive vertices have different lists. Number the cycle so that $L(v_1) \ne L(v_{2n})$. Both lists have size 2, so $L(v_1)$ has a color $\alpha$ that is not in $L(v_{2n})$. Give $v_1$ the color $\alpha$. Then color $v_2, v_3, \dots, v_{2n}$ in this order. Each $v_i$ with $i \le 2n - 1$ has one colored neighbour, $v_{i-1}$, so one of its two colors is free. The last vertex $v_{2n}$ has two colored neighbours, $v_{2n-1}$ and $v_1$. But $c(v_1) = \alpha$ is not in $L(v_{2n})$, so only $v_{2n-1}$ blocks a color, and $v_{2n}$ gets the other one.
:::

The parity of the length enters only when all lists are equal. This explains the odd cycles: they fail with equal lists, and only with them.

::: proposition prop:lcol-k23 ($K_{2,3}$ is 2-choosable) {lean="none: Mathlib has no list coloring; the case analysis is long"}
The graph $\theta_{2,2,2} = K_{2,3}$ is 2-choosable.
:::

::: proof
Let $x$ and $y$ be the two vertices of degree 3, and let $w_1, w_2, w_3$ be the middle vertices, each adjacent to $x$ and $y$. Let all lists have size 2.

Suppose first that $L(x)$ and $L(y)$ share a color $\alpha$. Give $\alpha$ to both $x$ and $y$, which are not adjacent. Each $w_i$ then has one blocked color, and its list has another.

Suppose next that $L(x)$ and $L(y)$ are disjoint. There are four pairs $(\sigma, \tau)$ with $\sigma \in L(x)$ and $\tau \in L(y)$, and in each pair $\sigma \ne \tau$. If $x$ gets $\sigma$ and $y$ gets $\tau$, a middle vertex $w_i$ is stuck exactly when $L(w_i) = \{\sigma, \tau\}$. Since $L(x)$ and $L(y)$ are disjoint, the set $L(w_i)$ determines the pair $(\sigma, \tau)$, so each middle vertex is stuck for at most one pair. Three middle vertices block at most three of the four pairs. Choose a pair that no middle vertex blocks, and then give each $w_i$ a free color.
:::

With four middle vertices the count fails. The lists $L(x) = \{1, 2\}$ and $L(y) = \{3, 4\}$ and the middle lists $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$, $\{2, 4\}$ block all four pairs, so $K_{2,4}$ is not 2-choosable. @fig:lcol-theta shows these lists, and next to them a graph $\theta_{2,2,4}$ that the theorem says is 2-choosable.

::: figure fig:lcol-theta {fig=d3-lcol-theta width=0.8}
Left: $K_{2,4}$ with lists of size 2 that admit no coloring. The left vertex $x$ and the right vertex $y$ have disjoint lists, and each of the four pairs of colors for $x$ and $y$ is the list of a middle vertex. Right: $\theta_{2,2,4}$, with lists and a coloring from them in bold.
:::

The program in `examples/D3/listcolor` checks these facts by search. `BadLists` finds bad lists for $K_{3,3}$ and $K_{2,4}$, and `Choosable` finds none for $C_4$, $C_6$, $K_{2,3}$ and $\theta_{2,2,4}$ with small palettes.

::: check chk:lcol-two-choosable
1. Find the core of the graph made of a 4-cycle $abcd$, a path $d e f$ and a triangle $f g h$. Is the graph 2-choosable?
2. Give lists of size 2 on $C_5$ that admit no coloring, and lists of size 2 on $C_5$ in which all lists differ and that admit a coloring.
3. In the proof of @prop:lcol-even-cycle, why must $v_1$ get a color that is not in $L(v_{2n})$?
:::
